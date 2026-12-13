"""v5 voice: Kokoro-82M af_heart (CPU, kokoro-onnx) per scene, faster-whisper word timestamps, RMS envelope."""
from __future__ import annotations

import asyncio
import difflib
import json
import re
import subprocess
import wave
from pathlib import Path

import numpy as np

from theme import V5

SR = 24000
KOKORO_DIR = V5 / "assets" / "kokoro"
VOICE = "af_heart"
SPEED = 0.82          # Kokoro default reads ~185 wpm after trimming; 0.82 -> ~150-155 wpm
FALLBACK_VOICE = "en-US-AvaNeural"
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]")

_SPOKEN = [(r"\bN\s*\+\s*1\b", "N plus one"), (r"\+", " plus "), (r"&", " and "), (r"=", " equals "),
           (r"%", " percent"), (r"\be\.g\.", "for example"), (r"\bvs\.?\b", "versus")]


def spoken(text: str) -> str:
    t = EMOJI.sub("", text)
    t = re.sub(r"[*_`#]", "", t)                      # no markdown
    for a, b in _SPOKEN:
        t = re.sub(a, b, t)
    return re.sub(r"\s+", " ", t).strip()


_kok = None


def _kokoro():
    global _kok
    if _kok is None:
        from kokoro_onnx import Kokoro
        _kok = Kokoro(str(KOKORO_DIR / "kokoro-v1.0.onnx"), str(KOKORO_DIR / "voices-v1.0.bin"))
    return _kok


def ensure_kokoro_files():
    KOKORO_DIR.mkdir(parents=True, exist_ok=True)
    base = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        p = KOKORO_DIR / f
        if not p.exists() or p.stat().st_size < 1_000_000:
            subprocess.run(["curl", "-sSLf", "-o", str(p), base + f], check=True)


def trim(x: np.ndarray, thr_db=-42.0, pad=0.03) -> np.ndarray:
    win = int(0.01 * SR)
    n = len(x) // win
    if n == 0:
        return x
    e = np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(e / (np.abs(x).max() + 1e-9))
    idx = np.where(db > thr_db)[0]
    if not len(idx):
        return x
    a = max(0, idx[0] * win - int(pad * SR))
    b = min(len(x), (idx[-1] + 1) * win + int(pad * SR))
    return x[a:b]


def synth_kokoro(text: str) -> np.ndarray:
    k = _kokoro()
    s, sr = k.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    assert sr == SR
    return np.asarray(s, dtype=np.float32)


def synth_edge(text: str, out_mp3: Path) -> np.ndarray:
    import edge_tts

    async def go():
        await edge_tts.Communicate(text, FALLBACK_VOICE, rate="-4%").save(str(out_mp3))
    asyncio.run(go())
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(out_mp3), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def write_wav(path: Path, x: np.ndarray, sr=SR):
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def read_wav(path: Path) -> np.ndarray:
    with wave.open(str(path)) as wf:
        return np.frombuffer(wf.readframes(wf.getnframes()), dtype="<i2").astype(np.float32) / 32767


def voice_scenes(scenes: list, adir: Path, force=False) -> dict:
    """Voice FIRST: one wav per scene. Returns {engine, voice, files, durations}."""
    adir.mkdir(parents=True, exist_ok=True)
    meta_p = adir / "voice_meta.json"
    texts = [spoken(s["narration"]) for s in scenes]
    if meta_p.exists() and not force:
        m = json.loads(meta_p.read_text())
        if m.get("texts") == texts and all((adir / f).exists() for f in m["files"]):
            return m
    engine, voice = "kokoro-onnx (Kokoro-82M v1.0)", VOICE
    try:
        ensure_kokoro_files()
        _kokoro()
    except Exception as e:  # pragma: no cover
        print("KOKORO UNAVAILABLE -> edge-tts fallback:", e)
        engine, voice = "edge-tts", FALLBACK_VOICE
    files, durs = [], []
    for i, t in enumerate(texts):
        x = synth_kokoro(t) if engine.startswith("kokoro") else synth_edge(t, adir / f"s{i}.mp3")
        x = trim(x)
        pk = np.abs(x).max() or 1
        x = x / pk * 0.89
        f = f"scene_{i:02d}.wav"
        write_wav(adir / f, x)
        files.append(f); durs.append(len(x) / SR)
    m = {"engine": engine, "voice": voice, "speed": SPEED, "texts": texts, "files": files, "durations": durs}
    meta_p.write_text(json.dumps(m, indent=1))
    return m


def _norm(w: str) -> str:
    return re.sub(r"[^a-z0-9]", "", w.lower())


_whisper = {}
WHISPER_PAD = 0.3     # s of silence prepended before transcription (clips start right on the first phoneme)


def _whisper_model(threads: int):
    # 2026-10-06: cpu_threads=8 gave empty/partial transcripts when the shared box was under load (ratio 0.0-0.5 ->
    # proportional fallback = captions/reveals off the voice). 4 threads (then 1) is stable; results are retried.
    if threads not in _whisper:
        from faster_whisper import WhisperModel
        _whisper[threads] = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=threads)
    return _whisper[threads]


def _load16k(wav: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    return np.concatenate([np.zeros(int(WHISPER_PAD * 16000), np.float32), x])


def align_scene(wav: Path, text: str) -> list:
    """Word timestamps for the SCRIPT words (correct spelling), timed by faster-whisper."""
    script = text.split()
    dur = len(read_wav(wav)) / SR
    a = [_norm(w) for w in script]
    x16 = _load16k(wav)
    best = None
    for threads, prompt in ((4, None), (4, text), (1, None), (1, text)):   # plain first (a prompt can skip words)
        segs, _ = _whisper_model(threads).transcribe(x16, word_timestamps=True, language="en", beam_size=5,
                                                     initial_prompt=prompt, condition_on_previous_text=False)
        cand = [(w.word.strip(), float(w.start) - WHISPER_PAD, float(w.end) - WHISPER_PAD) for s in segs for w in s.words]
        sm0 = difflib.SequenceMatcher(None, a, [_norm(w[0]) for w in cand], autojunk=False)
        ratio = sum(bl.size for bl in sm0.get_matching_blocks()) / max(1, len(a))
        if best is None or ratio > best[0]:
            best = (ratio, cand)
        if ratio >= 0.8:
            break
    ww = best[1]
    b = [_norm(w[0]) for w in ww]
    times = [None] * len(script)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                times[i1 + k] = (ww[j1 + k][1], ww[j1 + k][2])
        elif tag == "replace" and j2 > j1:
            t0, t1 = ww[j1][1], ww[j2 - 1][2]
            n = i2 - i1
            wts = [max(1, len(script[i1 + k])) for k in range(n)]
            tot = sum(wts); acc = 0
            for k in range(n):
                s = t0 + (t1 - t0) * acc / tot; acc += wts[k]
                times[i1 + k] = (s, t0 + (t1 - t0) * acc / tot)
    # interpolate leftovers
    for i in range(len(script)):
        if times[i] is None:
            prev_end = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0)
            nxt = next((j for j in range(i + 1, len(script)) if times[j]), None)
            nxt_start = times[nxt][0] if nxt is not None else dur
            gap = [j for j in range(i, nxt if nxt is not None else len(script))]
            step = (nxt_start - prev_end) / max(1, len(gap))
            for k, j in enumerate(gap):
                times[j] = (prev_end + k * step, prev_end + (k + 1) * step)
    out = []
    for w, (s, e) in zip(script, times):
        out.append({"w": w, "s": round(float(max(0, min(s, dur))), 3), "e": round(float(max(s, min(e, dur))), 3)})
    for i in range(1, len(out)):                        # monotonic
        if out[i]["s"] < out[i - 1]["s"]:
            out[i]["s"] = out[i - 1]["s"]
    # sanity: if alignment collapsed (many words squeezed together), fall back to length-proportional timing
    squeezed = sum(1 for i in range(1, len(out)) if out[i]["s"] - out[i - 1]["s"] < 0.02)
    if best[0] < 0.5 or squeezed > len(out) * 0.25:
        wts = [len(w) + 2 for w in script]; tot = sum(wts); acc = 0
        out = []
        for w, k in zip(script, wts):
            s0 = dur * acc / tot; acc += k
            out.append({"w": w, "s": round(s0, 3), "e": round(dur * acc / tot, 3), "fallback": True})
        print(f"  WARNING align fallback (proportional) for {wav.name}: match {best[0]:.2f}")
    return out


def rms_envelope(x: np.ndarray, fps: int, sr=SR) -> np.ndarray:
    hop = sr / fps
    n = int(np.ceil(len(x) / hop))
    env = np.zeros(n, dtype=np.float32)
    for i in range(n):
        a = int(i * hop); b = int(min(len(x), a + hop * 1.5))
        if b > a:
            env[i] = np.sqrt((x[a:b] ** 2).mean())
    ref = np.percentile(env[env > 0], 95) if (env > 0).any() else 1
    env = np.clip(env / (ref + 1e-9), 0, 1)
    return env
