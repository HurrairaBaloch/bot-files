"""Script JSON -> per-scene TTS -> stitched VO + word-timed data JSON for Remotion.

Usage: python make_voiceover.py <script.json> [--skip-tts]
"""
import asyncio
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

import edge_tts
import numpy as np
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parents[1]  # studio root = parent of 05_scripts
FPS = 30
LEAD_S = 0.35   # silence before first word
TAIL_S = 1.6    # hold after last word


# Topic -> theme. Matched against category + title + optional "tags" (NOT the narration, to avoid false hits).
# First match wins; no match -> "mint". An explicit "theme" in the script always overrides.
THEME_RULES = [
    ("purple", r"\b(ai|llm|llms|ml|gpt|claude|agent|agents|neural|prompt|prompts|model|models|machine learning)\b"),
    ("orange", r"\b(security|password|passwords|encrypt\w*|attack|ddos|hack\w*|auth\w*|vulnerab\w*|firewall|malware|breach|crypto\w*)\b"),
    ("cyan", r"\b(network\w*|http\w*|dns|tcp|api|apis|rest|graphql|web|browser|request|server|latency|cdn|protocol)\b"),
    ("lime", r"\b(docker|kubernetes|devops|cloud|linux|deploy\w*|ci/cd|container\w*|terminal|shell|bash|git)\b"),
    ("paper", r"\b(career|habit|habits|clean code|senior|mindset|productivity|interview|advice|opinion|roadmap)\b"),
]


def pick_theme(cfg: dict) -> str:
    explicit = cfg.get("theme", "auto")
    if explicit != "auto":
        return explicit
    hay = " ".join([cfg.get("category", ""), cfg.get("title", ""), " ".join(cfg.get("tags", []))]).lower()
    for name, pattern in THEME_RULES:
        if re.search(pattern, hay):
            return name
    return "mint"


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def duration(path: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def load_audio(path: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def norm(w: str) -> str:
    return re.sub(r"[^a-z0-9]", "", w.lower())


def parse_tokens(text: str):
    """'a *big* day.' -> [{'text':'a','key':False}, {'text':'big','key':True}, ...]"""
    tokens, key = [], False
    for raw in text.split():
        starts = raw.startswith("*")
        ends = raw.rstrip(".,!?;:").endswith("*")
        clean = raw.replace("*", "")
        tokens.append({"text": clean, "key": key or starts})
        if starts and not ends:
            key = True
        if ends:
            key = False
    return tokens


async def synth(scenes, voice, rate, outdir: Path):
    outdir.mkdir(parents=True, exist_ok=True)
    for s in scenes:
        plain = s.get("speak") or s["text"].replace("*", "")
        dest = outdir / f"{s['id']}.mp3"
        if dest.exists() and dest.stat().st_size > 1000 and "--force" not in sys.argv:
            print("tts (cached)", s["id"], flush=True)
            continue
        for attempt in range(1, 6):
            try:
                await edge_tts.Communicate(plain, voice, rate=rate).save(str(dest))
                break
            except edge_tts.exceptions.NoAudioReceived:
                print(f"  retry {attempt} for {s['id']}", flush=True)
                await asyncio.sleep(2 * attempt)
        else:
            raise RuntimeError(f"TTS failed for scene {s['id']}")
        print("tts", s["id"], flush=True)


def align(script_tokens, whisper_words, t0, t1):
    """Copy whisper timings onto script tokens via sequence matching; interpolate the rest."""
    a = [norm(t["text"]) for t in script_tokens]
    b = [norm(w["w"]) for w in whisper_words]
    times = [None] * len(a)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                times[i1 + k] = (whisper_words[j1 + k]["s"], whisper_words[j1 + k]["e"])
    i = 0
    while i < len(times):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(times) and times[j] is None:
            j += 1
        left = times[i - 1][1] if i > 0 else t0
        right = times[j][0] if j < len(times) else t1
        n = j - i
        step = max(right - left, 0.05 * n) / n
        for k in range(n):
            times[i + k] = (left + k * step, left + (k + 1) * step)
        i = j
    return times


def main():
    script_path = Path(sys.argv[1])
    skip_tts = "--skip-tts" in sys.argv
    cfg = json.loads(script_path.read_text(encoding="utf-8"))
    sid = cfg["id"]
    scenes = cfg["scenes"]
    gap = cfg.get("gap_s", 0.3)

    vo_dir = ROOT / "07_assets" / "audio" / sid
    if not skip_tts:
        asyncio.run(synth(scenes, cfg["voice"], cfg.get("rate", "+0%"), vo_dir))

    # stitch: each scene decoded to 44.1k mono wav, padded with `gap` seconds, then concatenated
    wavs, offsets, cursor = [], [], LEAD_S
    for s in scenes:
        mp3 = vo_dir / f"{s['id']}.mp3"
        wav = vo_dir / f"{s['id']}.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", "44100", "-af", f"apad=pad_dur={gap}", str(wav)])
        offsets.append(cursor)
        cursor += duration(wav)
        wavs.append(wav)
    lead = vo_dir / "_lead.wav"
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=mono", "-t", str(LEAD_S), str(lead)])
    listfile = vo_dir / "_list.txt"
    listfile.write_text("\n".join(f"file '{p.as_posix()}'" for p in [lead] + wavs), encoding="utf-8")
    vo_out = vo_dir / f"{sid}-vo.wav"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(listfile), "-c", "copy", str(vo_out)])
    vo_len = duration(vo_out)

    model = WhisperModel("small", device="cpu", compute_type="int8")
    out_words, out_scenes = [], []
    for idx, (s, off) in enumerate(zip(scenes, offsets)):
        toks = parse_tokens(s["text"])
        audio = load_audio(vo_dir / f"{s['id']}.mp3")
        segs, _ = model.transcribe(audio, language="en", word_timestamps=True, vad_filter=False)
        ww = []
        for seg in segs:
            for w in (seg.words or []):
                # whisper splits "16-bit" / "llama.cpp" into "16" + "-bit": glue such suffixes back onto the previous word
                if ww and w.word.strip()[:1] in "-." and w.word.strip()[:1] != "":
                    ww[-1] = {"w": ww[-1]["w"] + w.word.strip(), "s": ww[-1]["s"], "e": w.end}
                else:
                    ww.append({"w": w.word, "s": w.start, "e": w.end})
        scene_len = len(audio) / 16000
        times = align(toks, ww, 0.0, scene_len)
        for t, (a, b) in zip(toks, times):
            out_words.append({"text": t["text"], "key": t["key"], "scene": s["id"], "start": round(off + a, 3), "end": round(off + b, 3)})
        out_scenes.append({"id": s["id"], "firstWord": round(off + times[0][0], 3), "lastWord": round(off + times[-1][1], 3)})
        print("aligned", s["id"], len(toks), "tokens /", len(ww), "whisper words", flush=True)

    # visual scene boundaries: start slightly before first word, end at next scene's start
    for i, sc in enumerate(out_scenes):
        sc["start"] = 0.0 if i == 0 else round(max(sc["firstWord"] - 0.18, out_scenes[i - 1]["lastWord"] + 0.02), 3)
    for i, sc in enumerate(out_scenes):
        sc["end"] = out_scenes[i + 1]["start"] if i + 1 < len(out_scenes) else round(vo_len + TAIL_S, 3)

    total_s = out_scenes[-1]["end"]
    data = {
        "id": sid, "title": cfg["title"], "category": cfg.get("category", "EXPLAINER"),
        "short": cfg.get("short", cfg["title"].upper()), "theme": pick_theme(cfg),
        "fps": FPS, "width": 1080, "height": 1920,
        "durationInFrames": int(round(total_s * FPS)), "voiceDuration": round(vo_len, 3),
        "scenes": [{**sc, "startFrame": int(round(sc["start"] * FPS)), "endFrame": int(round(sc["end"] * FPS))} for sc in out_scenes],
        "words": out_words,
    }
    dst = ROOT / "04_projects" / "remotion-studio" / "src" / "videos" / sid
    dst.mkdir(parents=True, exist_ok=True)
    (dst / "data.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    pub = ROOT / "04_projects" / "remotion-studio" / "public" / "audio"
    pub.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(vo_out), "-c:a", "libmp3lame", "-q:a", "2", str(pub / f"{sid}-vo.mp3")])
    print(f"DONE  voice={vo_len:.1f}s  video={total_s:.1f}s  frames={data['durationInFrames']}", flush=True)


if __name__ == "__main__":
    main()
