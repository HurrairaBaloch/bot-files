#!/usr/bin/env python3
"""tts.py — script.txt -> audio/narration.wav + timings.json + captions.json (word-synced).

Engine order: ElevenLabs (if ELEVENLABS_API_KEY set) -> Edge-TTS fallback (en-US-AndrewNeural).
Script format: paragraphs separated by blank lines. Lines starting with '#' are ignored.
Mark gold-emphasis words/phrases with *asterisks*:  "You are *not* behind. *Keep going.*"
Usage: python scripts/tts.py --script script.txt [--engine auto|elevenlabs|edge] [--voice ID] [--lead 0.6 --tail 1.5]
"""
import argparse, asyncio, base64, io, json, os, re, subprocess, sys, tempfile, urllib.request, urllib.error
from pathlib import Path
import numpy as np

SR = 48000
GAPS = {}
ROOT = Path(__file__).resolve().parent.parent
EL_DEFAULT_VOICE = os.environ.get("ELEVENLABS_VOICE_ID", "pNInz6obpgDQGcFmaJgB")  # "Adam": deep, warm male
EL_MODEL = os.environ.get("ELEVENLABS_MODEL", "eleven_multilingual_v2")
EDGE_VOICE = "en-US-AndrewNeural"

def norm(w): return re.sub(r"[^a-z0-9']", "", w.lower())

def parse_script(text):
    """-> list of paragraphs; each = list of (token, gold) in order."""
    paras, cur = [], []
    global GAPS
    GAPS, pend = {}, None
    for line in text.splitlines() + [""]:
        m = re.match(r"\s*#gap\s+([\d.]+)", line)
        if m: pend = float(m.group(1)); continue
        if line.strip().startswith("#"): continue
        if line.strip(): cur.append(line.strip())
        elif cur:
            paras.append(" ".join(cur)); cur = []
            if pend is not None: GAPS[len(paras) - 1] = pend; pend = None
    out = []
    for p in paras:
        toks, gold = [], False
        for part in re.split(r"(\*)", p):
            if part == "*": gold = not gold; continue
            for w in part.split():
                toks.append((w, gold))
        out.append(toks)
    return out

def to_wav_f32(audio_bytes, ext):
    with tempfile.NamedTemporaryFile(suffix=ext) as f:
        f.write(audio_bytes); f.flush()
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", f.name, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()

# ---------------- engines: return (samples, [(word, start, end)]) ----------------
def edge_para(text, voice, rate, pitch):
    import edge_tts
    async def run():
        c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
        audio, words = b"", []
        async for ch in c.stream():
            if ch["type"] == "audio": audio += ch["data"]
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7; words.append((ch["text"], s, s + ch["duration"] / 1e7))
        return audio, words
    last = None
    for _ in range(3):
        try:
            audio, words = asyncio.run(run())
            if audio: return to_wav_f32(audio, ".mp3"), words
        except Exception as e: last = e
    raise RuntimeError(f"edge-tts failed: {last}")

def el_para(text, voice, key, prev_text=None):
    body = {"text": text, "model_id": EL_MODEL,
            "voice_settings": {"stability": 0.55, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True}}
    if prev_text: body["previous_text"] = prev_text[-400:]
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps(body).encode(), headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r: j = json.loads(r.read())
    audio = base64.b64decode(j["audio_base64"])
    al = j.get("normalized_alignment") or j["alignment"]
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, s0, e0 = [], "", None, 0
    for ch, a, b in zip(chars, st, en):
        if ch.isspace():
            if cur: words.append((cur, s0, e0)); cur = ""; s0 = None
        else:
            if s0 is None: s0 = a
            cur += ch; e0 = b
    if cur: words.append((cur, s0, e0))
    return to_wav_f32(audio, ".mp3"), words

def el_list_voices(key):
    req = urllib.request.Request("https://api.elevenlabs.io/v1/voices", headers={"xi-api-key": key})
    with urllib.request.urlopen(req, timeout=30) as r: j = json.loads(r.read())
    for v in j["voices"]:
        lab = v.get("labels", {})
        print(v["voice_id"], v["name"], lab.get("gender", ""), lab.get("age", ""), lab.get("descriptive", ""), lab.get("accent", ""))

def close_gaps(wav, words, toks, max_gap=0.22, keep=0.10):
    """Remove unnatural mid-phrase pauses (gap after a word with no punctuation) from the audio + timings."""
    punct = {norm(w) for w, _ in toks if re.search(r"[,.;:!?—–]$", w)}
    tokp = [re.search(r"[,.;:!?—–]$", w) is not None for w, _ in toks]
    out_w, cut_total, segs, last = [], 0.0, [], 0
    ti = 0
    for i, (w, st, en) in enumerate(words):
        if i > 0:
            pw, pst, pen = words[i - 1]
            gap = st - pen
            # punctuation of the previous script token (aligned by order)
            prev_p = tokp[min(i - 1, len(tokp) - 1)] if len(tokp) == len(words) else bool(re.search(r"[,.;:!?]", pw))
            if gap > max_gap and not prev_p:
                a = int((pen + keep / 2) * 48000); b = int((st - keep / 2) * 48000)
                seg = wav[a:b]
                if len(seg) and np.abs(seg).max() < 0.05:
                    segs.append((last, a)); last = b; cut_total += (b - a) / 48000
                    print(f"    closed {gap:.2f}s pause after '{pw}'", flush=True)
        out_w.append((w, st - cut_total, en - cut_total))
    if not segs: return wav, words
    segs.append((last, len(wav)))
    return np.concatenate([wav[a:b] for a, b in segs]), out_w

def align(tokens, words):
    """Map engine words onto script tokens (keeps punctuation + gold flags)."""
    out, p = [], 0
    for (w, s, e) in words:
        disp, gold = None, False
        for look in range(0, 4):
            if p + look < len(tokens) and norm(tokens[p + look][0]) == norm(w):
                disp, gold = tokens[p + look]; p += look + 1; break
        if disp is None:
            if p < len(tokens): disp, gold = tokens[p]; p += 1
            else: disp = w
        out.append({"w": disp, "start": s, "end": e, "gold": gold})
    return out

def phrases(words, max_words=11, max_chars=60):
    """Sentence-aware caption phrases: whole sentence if it fits, else split at commas, else balanced halves."""
    def mk(ws): return {"start": ws[0]["start"], "end": ws[-1]["end"], "words": [{k: w[k] for k in ("w", "start", "end", "gold")} for w in ws]}
    def fits(ws): return len(ws) <= max_words and len(" ".join(w["w"] for w in ws)) <= max_chars
    def split(ws):
        if fits(ws): return [ws]
        cuts = [i + 1 for i, w in enumerate(ws[:-1]) if re.search(r"[,;:—–]$", w["w"]) and 2 <= i + 1 <= len(ws) - 2]
        if cuts:
            mid = min(cuts, key=lambda c: abs(c - len(ws) / 2))
            return split(ws[:mid]) + split(ws[mid:])
        conj = {"and", "but", "then", "while", "so", "because", "until"}
        cc = [i for i, w in enumerate(ws) if norm(w["w"]) in conj and 3 <= i <= len(ws) - 2]
        if cc:
            mid = min(cc, key=lambda c: abs(c - len(ws) / 2))
            return split(ws[:mid]) + split(ws[mid:])
        mid = len(ws) // 2
        # avoid ending a line on a weak word
        weak = {"a", "an", "the", "to", "of", "and", "in", "on", "for", "his", "her", "my", "your", "i", "he", "she", "it", "was"}
        for d in (0, 1, -1, 2, -2):
            m = mid + d
            if 2 <= m <= len(ws) - 2 and norm(ws[m - 1]["w"]) not in weak: mid = m; break
        return split(ws[:mid]) + split(ws[mid:])
    out, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r"[.!?]$", w["w"]): out += split(cur); cur = []
    if cur: out += split(cur)
    return [mk(x) for x in out]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", default=str(ROOT / "script.txt"))
    ap.add_argument("--out", default=str(ROOT / "audio"))
    ap.add_argument("--engine", default="auto", choices=["auto", "elevenlabs", "edge"])
    ap.add_argument("--voice", default=None)
    ap.add_argument("--edge-voice", default=EDGE_VOICE)
    ap.add_argument("--rate", default="-6%"); ap.add_argument("--pitch", default="-2Hz")
    ap.add_argument("--lead", type=float, default=0.6); ap.add_argument("--tail", type=float, default=1.5)
    ap.add_argument("--para-gap", type=float, default=0.55)
    ap.add_argument("--list-voices", action="store_true")
    a = ap.parse_args()
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if a.list_voices:
        if not key: sys.exit("ELEVENLABS_API_KEY not set")
        return el_list_voices(key)
    paras = parse_script(Path(a.script).read_text())
    if not paras: sys.exit("empty script")
    engine = a.engine
    if engine == "auto": engine = "elevenlabs" if key else "edge"
    if engine == "elevenlabs" and not key: sys.exit("ELEVENLABS_API_KEY not set")
    voice = (a.voice or EL_DEFAULT_VOICE) if engine == "elevenlabs" else (a.voice or a.edge_voice)

    def synth_all(engine, voice):
        chunks, allwords, ptimes, t = [np.zeros(int(a.lead * SR), dtype=np.float32)], [], [], a.lead
        prev = None
        for i, toks in enumerate(paras):
            text = " ".join(w for w, _ in toks)
            if engine == "elevenlabs": wav, words = el_para(text, voice, key, prev)
            else: wav, words = edge_para(text, voice, a.rate, a.pitch)
            prev = text
            # trim leading silence (>0.12s) so paragraph gaps are controlled by us
            thr = 0.01; nz = np.flatnonzero(np.abs(wav) > thr); lead_off = max(0, (nz[0] / SR if len(nz) else 0) - 0.08)
            wav = wav[int(lead_off * SR):]
            if len(nz):
                end_i = nz[-1] + int(0.15 * SR); wav = wav[: max(1, end_i - int(lead_off * SR))]
            words = [(w, max(0, s - lead_off), max(0, e - lead_off)) for (w, s, e) in words]
            wav, words = close_gaps(wav, words, toks)
            aw = align(toks, words)
            for w in aw: w["start"] += t; w["end"] += t; w["para"] = i
            ptimes.append({"start": t, "end": t + len(wav) / SR, "text": text})
            allwords += aw; chunks.append(wav); t += len(wav) / SR
            gap = GAPS.get(i + 1, a.para_gap) if i < len(paras) - 1 else a.tail
            chunks.append(np.zeros(int(gap * SR), dtype=np.float32)); t += gap
            print(f"  para {i+1}/{len(paras)} {len(words)} words  {ptimes[-1]['start']:.1f}-{ptimes[-1]['end']:.1f}s", flush=True)
        return np.concatenate(chunks), allwords, ptimes

    try:
        wav, words, ptimes = synth_all(engine, voice)
    except Exception as e:
        if engine == "elevenlabs":
            print(f"!! ElevenLabs failed ({e}); falling back to Edge-TTS", file=sys.stderr)
            engine, voice = "edge", a.edge_voice
            wav, words, ptimes = synth_all(engine, voice)
        else: raise
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(wav, -1, 1) * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", str(out / "narration.wav")], input=pcm, check=True)
    dur = len(wav) / SR
    caps = phrases(words)
    (out / "timings.json").write_text(json.dumps({"engine": engine, "voice": voice, "duration": dur, "paragraphs": ptimes, "words": words}, indent=1))
    (ROOT / "captions.json").write_text(json.dumps(caps, indent=1))
    print(f"engine={engine} voice={voice} duration={dur:.2f}s words={len(words)} phrases={len(caps)}")

if __name__ == "__main__":
    main()
