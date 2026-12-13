"""Non-English Reels: script JSON with Roman-script captions ("text") + native-script narration per language
("ur" Nastaliq / "hi" Devanagari, same whitespace token count) -> edge-tts per scene with WordBoundary events ->
stitched VO + word-timed data.json (same format as make_voiceover.py). Whisper is NOT used for timing because
it cannot align Roman captions to Urdu/Hindi audio; edge-tts word boundaries are exact.

Usage: python make_voiceover_multilang.py <script.json> <lang> [--force]
Writes src/videos/<id>/data_<lang>.json and public/audio/<id>-<lang>-vo.mp3 (data id = <id>-<lang>).
"""
import asyncio, difflib, json, re, subprocess, sys
from pathlib import Path
import edge_tts
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FPS, LEAD_S, TAIL_S = 30, 0.35, 1.6
PUNCT = re.compile(r"[\s\-.,!?;:'\"()\u06d4\u060c\u061f\u0964\u200c*]+")
MAX_PAUSE = 0.32   # sentence pauses from edge-tts (~0.9-1.3 s) are shortened to this
TAIL_KEEP = 0.12   # silence kept after a scene's last word (then gap_s is added)
SR = 44100

def run(cmd): subprocess.run(cmd, check=True, capture_output=True)
def duration(p):
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)],capture_output=True,text=True,check=True).stdout)
def nrm(s): return PUNCT.sub("", s.lower())

def parse_tokens(text):
    out, key = [], False
    for raw in text.split():
        starts = raw.startswith("*"); ends = raw.rstrip(".,!?;:").endswith("*")
        out.append({"text": raw.replace("*", ""), "key": key or starts})
        if starts and not ends: key = True
        if ends: key = False
    return out

async def synth(text, voice, rate, dest):
    for attempt in range(1, 6):
        try:
            wb = []
            c = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
            with open(dest, "wb") as f:
                async for ch in c.stream():
                    if ch["type"] == "audio": f.write(ch["data"])
                    elif ch["type"] == "WordBoundary":
                        wb.append({"t": ch["text"], "s": ch["offset"] / 1e7, "d": ch["duration"] / 1e7})
            return wb
        except edge_tts.exceptions.NoAudioReceived:
            await asyncio.sleep(2 * attempt)
    raise RuntimeError("TTS failed")

def align(speak_tokens, wb):
    """Map each speak token to [start,end] via a character-level alignment of token text vs boundary text."""
    tok_txt = [nrm(t) for t in speak_tokens]
    b_txt = [nrm(b["t"]) for b in wb]
    A = "".join(tok_txt); B = "".join(b_txt)
    # char index in B -> time
    ctime = []
    for b, t in zip(wb, b_txt):
        n = max(1, len(t))
        for k in range(len(t)):
            ctime.append((b["s"] + b["d"] * k / n, b["s"] + b["d"] * (k + 1) / n))
    amap = [None] * len(A)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1): amap[i1 + k] = j1 + k
    times, pos = [], 0
    for t in tok_txt:
        idx = [amap[p] for p in range(pos, pos + len(t)) if amap[p] is not None]
        times.append((ctime[idx[0]][0], ctime[idx[-1]][1]) if idx else None)
        pos += len(t)
    # interpolate gaps
    for i, v in enumerate(times):
        if v is None:
            l = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.1)
            r = next((times[j][0] for j in range(i + 1, len(times)) if times[j]), l + 0.4)
            times[i] = (l, max(l + 0.05, r))
    misses = sum(1 for p in amap if p is None)
    return times, misses, len(A)

def tighten(mp3, wav, wb, times, gap):
    """Shorten long pauses between words to MAX_PAUSE and trim the tail; shift token times accordingly."""
    raw = subprocess.run(["ffmpeg","-v","error","-i",str(mp3),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    cuts = []  # (start_s, end_s) to remove
    for x, y in zip(wb, wb[1:]):
        e, st = x["s"] + x["d"], y["s"]
        if st - e > MAX_PAUSE:
            mid = (e + st) / 2; rm = (st - e) - MAX_PAUSE
            cuts.append((mid - rm / 2, mid + rm / 2))
    last_end = wb[-1]["s"] + wb[-1]["d"]
    cuts.append((last_end + TAIL_KEEP, len(a) / SR + 1))
    keep, prev = [], 0.0
    for c0, c1 in cuts:
        keep.append((prev, c0)); prev = c1
    segs = []
    fade = int(0.008 * SR)
    for k0, k1 in keep:
        seg = a[int(k0 * SR):int(min(k1, len(a) / SR) * SR)].copy()
        if len(seg) > 2 * fade:
            seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
        segs.append(seg)
    segs.append(np.zeros(int(gap * SR), np.float32))
    out = np.concatenate(segs)
    subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","pcm_s16le",str(wav)],input=out.tobytes(),check=True)
    def shift(t):
        return t - sum(min(c1, max(c0, t)) - c0 for c0, c1 in cuts[:-1])
    return [(shift(x), shift(y)) for x, y in times]

def main():
    script = Path(sys.argv[1]); lang = sys.argv[2]; force = "--force" in sys.argv
    cfg = json.loads(script.read_text(encoding="utf-8"))
    base = cfg["id"]; sid = f"{base}-{lang}"
    v = cfg["voices"][lang]; gap = cfg.get("gap_s", 0.25)
    vo_dir = ROOT / "07_assets" / "audio" / sid; vo_dir.mkdir(parents=True, exist_ok=True)
    wavs, offsets, cursor, out_words, out_scenes = [], [], LEAD_S, [], []
    for s in cfg["scenes"]:
        mp3 = vo_dir / f"{s['id']}.mp3"; wbf = vo_dir / f"{s['id']}.wb.json"
        if force or not (mp3.exists() and wbf.exists()):
            wb = asyncio.run(synth(s[lang], v["voice"], v["rate"], mp3)); wbf.write_text(json.dumps(wb, ensure_ascii=False))
        wb = json.loads(wbf.read_text())
        toks = parse_tokens(s["text"]); sp = s[lang].split()
        assert len(toks) == len(sp), (s["id"], len(toks), len(sp))
        times, misses, n = align(sp, wb)
        print(f"{s['id']:8s} tokens={len(toks)} boundaries={len(wb)} unmatched_chars={misses}/{n}", flush=True)
        wav = vo_dir / f"{s['id']}.wav"
        times = tighten(mp3, wav, wb, times, gap)
        off = cursor; cursor += duration(wav); wavs.append(wav)
        sh = v.get("sync_shift", 0.0)  # edge-tts boundaries lead the audible onset by a voice-specific constant
        times = [(x + sh, y + sh) for x, y in times]
        for t, (a, b) in zip(toks, times):
            out_words.append({"text": t["text"], "key": t["key"], "scene": s["id"], "start": round(off + a, 3), "end": round(off + b, 3)})
        out_scenes.append({"id": s["id"], "firstWord": round(off + times[0][0], 3), "lastWord": round(off + times[-1][1], 3)})
    lead = vo_dir / "_lead.wav"
    run(["ffmpeg","-y","-v","error","-f","lavfi","-i","anullsrc=r=44100:cl=mono","-t",str(LEAD_S),str(lead)])
    lst = vo_dir / "_list.txt"; lst.write_text("\n".join(f"file '{p.as_posix()}'" for p in [lead] + wavs))
    vo = vo_dir / f"{sid}-vo.wav"
    run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(lst),"-c","copy",str(vo)])
    vo_len = duration(vo)
    for i, sc in enumerate(out_scenes):
        sc["start"] = 0.0 if i == 0 else round(max(sc["firstWord"] - 0.18, out_scenes[i-1]["lastWord"] + 0.02), 3)
    for i, sc in enumerate(out_scenes):
        sc["end"] = out_scenes[i+1]["start"] if i + 1 < len(out_scenes) else round(vo_len + TAIL_S, 3)
    total = out_scenes[-1]["end"]
    data = {"id": sid, "title": cfg["title"], "category": cfg["category"], "short": cfg["short"], "theme": cfg["theme"],
            "fps": FPS, "width": 1080, "height": 1920, "durationInFrames": int(round(total * FPS)), "voiceDuration": round(vo_len, 3),
            "voice": v,
            "scenes": [{**sc, "startFrame": int(round(sc["start"] * FPS)), "endFrame": int(round(sc["end"] * FPS))} for sc in out_scenes],
            "words": out_words}
    dst = ROOT / "04_projects" / "remotion-studio" / "src" / "videos" / base; dst.mkdir(parents=True, exist_ok=True)
    (dst / f"data_{lang}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    pub = ROOT / "04_projects" / "remotion-studio" / "public" / "audio"
    # match the English pipeline's VO level (~-20.4 LUFS) so the music bed / SFX balance is the same
    meas = subprocess.run(["ffmpeg","-hide_banner","-i",str(vo),"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", meas)[-1]); gain = -20.4 - lufs
    run(["ffmpeg","-y","-v","error","-i",str(vo),"-af",f"volume={gain:.2f}dB","-c:a","libmp3lame","-q:a","2",str(pub / f"{sid}-vo.mp3")])
    print(f"VO {lufs:.1f} LUFS -> gain {gain:+.1f} dB")
    print(f"DONE {sid} voice={vo_len:.1f}s video={total:.1f}s frames={data['durationInFrames']} words={len(out_words)} wps={len(out_words)/vo_len:.2f}")

if __name__ == "__main__": main()
