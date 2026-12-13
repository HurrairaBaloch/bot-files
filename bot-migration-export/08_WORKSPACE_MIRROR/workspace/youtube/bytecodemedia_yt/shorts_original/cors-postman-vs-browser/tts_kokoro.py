#!/usr/bin/env python3
"""Kokoro-82M af_heart TTS + faster-whisper word timings. Runs in /workspace/ai_venvs/kokoro.
usage: tts_kokoro.py jobs.json   (list of {text, wav, words, speed})"""
import difflib, json, re, sys, wave
import numpy as np
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel

KDIR = "/workspace/instagram/pipeline/v5/assets/kokoro"
jobs = json.load(open(sys.argv[1]))
k = Kokoro(f"{KDIR}/kokoro-v1.0.onnx", f"{KDIR}/voices-v1.0.bin")
m = WhisperModel("small.en", device="cpu", compute_type="float32", cpu_threads=4)
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
for job in jobs:
    text, final_p, wj_p, speed = job["text"], job["wav"], job["words"], job.get("speed", 0.97)
    wav_p = final_p + ".tmp.wav"   # real .wav extension so PyAV/whisper decodes it correctly
    x, sr = k.create(text, voice="af_heart", speed=speed, lang="en-us")
    x = np.asarray(x, dtype=np.float32)
    x = x / (np.abs(x).max() or 1) * 0.89
    with wave.open(wav_p, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    dur = len(x) / sr
    script = text.split()
    a = [norm(w) for w in script]
    best = None
    for prompt in (None, text):
        segs, _ = m.transcribe(wav_p, word_timestamps=True, language="en", beam_size=5, initial_prompt=prompt,
                               condition_on_previous_text=False)
        cand = [(w.word.strip(), float(w.start), float(w.end)) for s in segs for w in s.words]
        sm0 = difflib.SequenceMatcher(None, a, [norm(w[0]) for w in cand], autojunk=False)
        ratio = sum(bl.size for bl in sm0.get_matching_blocks()) / max(1, len(a))
        cov = (cand[-1][2] - cand[0][1]) / dur if cand else 0
        print(f"  prompt={'yes' if prompt else 'no'} match={ratio:.2f} cover={cov:.2f}")
        if best is None or ratio > best[0]:
            best = (ratio, cand)
        if ratio >= 0.9:
            break
    ww = best[1]
    b = [norm(w[0]) for w in ww]
    times = [None] * len(script)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            for q in range(i2 - i1):
                times[i1 + q] = (ww[j1 + q][1], ww[j1 + q][2])
        elif tag == "replace" and j2 > j1:
            t0, t1 = ww[j1][1], ww[j2 - 1][2]
            wts = [max(1, len(script[i1 + q])) for q in range(i2 - i1)]
            tot, acc = sum(wts), 0
            for q in range(i2 - i1):
                s0 = t0 + (t1 - t0) * acc / tot; acc += wts[q]
                times[i1 + q] = (s0, t0 + (t1 - t0) * acc / tot)
    for i in range(len(script)):
        if times[i] is None:
            pe = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0)
            nx = next((j for j in range(i + 1, len(script)) if times[j]), None)
            ns = times[nx][0] if nx is not None else dur
            gap = list(range(i, nx if nx is not None else len(script)))
            st = (ns - pe) / max(1, len(gap))
            for q, j in enumerate(gap):
                times[j] = (pe + q * st, pe + (q + 1) * st)
    words = [[round(s, 3), round(e, 3), w] for w, (s, e) in zip(script, times)]
    json.dump(words, open(wj_p, "w")); json.dump({"words": words, "heard": " ".join(w[0] for w in ww), "dur": dur, "voice": "af_heart", "speed": speed, "match": best[0]},
              open(wj_p + ".meta.json", "w"), indent=1)
    import os; os.replace(wav_p, final_p)
    print("heard:", " ".join(w[0] for w in ww))
