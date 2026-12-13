#!/usr/bin/env python3
"""Low-level SFX for Long #01: two soft knocks + a match strike/flare. Placed between words, very quiet."""
import json, math, re
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
from scipy.io import wavfile
ROOT = Path(__file__).resolve().parent.parent; SR = 48000
T = json.loads((ROOT / "audio" / "timings.json").read_text()); W = T["words"]; N = int(T["duration"] * SR)
rng = np.random.default_rng(3)
def lp(x, fc): a = math.exp(-2 * math.pi * fc / SR); return lfilter([1 - a], [1, -a], x)
def word_end(w0, w1):
    for i in range(len(W) - 1):
        if re.sub(r"\W", "", W[i]["w"].lower()) == w0 and re.sub(r"\W", "", W[i + 1]["w"].lower()) == w1: return W[i]
    raise SystemExit(w0)
out = np.zeros((N, 2))
def put(sig, t, g, pan=0.0):
    i = int(t * SR); n = min(len(sig), N - i)
    out[i:i + n, 0] += sig[:n] * g * (1 - pan) ; out[i:i + n, 1] += sig[:n] * g * (1 + pan)
def knock():
    t = np.arange(int(0.25 * SR)) / SR
    return (np.sin(2 * np.pi * np.cumsum(140 + 80 * np.exp(-t * 60)) / SR) * np.exp(-t * 30) + lp(rng.standard_normal(len(t)), 1500) * np.exp(-t * 70) * 0.4)
def strike():
    t = np.arange(int(1.4 * SR)) / SR
    scr = lp(rng.standard_normal(len(t)), 6000); scr = scr - lp(scr, 1200)
    scr *= np.exp(-((t - 0.08) / 0.07) ** 2)
    flare = lp(rng.standard_normal(len(t)), 900) * np.minimum(1, np.maximum(0, t - 0.12) / 0.06) * np.exp(-np.maximum(0, t - 0.18) * 3.5)
    return scr * 1.2 + flare * 0.8
k = word_end("he", "knocked")  # "He knocked." -> knocks right after
for j in range(2): put(knock(), k["end"] + 0.35 + j * 0.32 if False else W[W.index(k) + 1]["end"] + 0.12 + j * 0.3, 0.10, -0.2)
hits = [i for i in range(len(W) - 1) if re.sub(r"\W", "", W[i]["w"].lower()) == "struck"]
for n, i in enumerate(hits):
    put(strike(), (0.2 if n == 0 else W[i + 1]["end"] + 0.05), 0.07 if n == 0 else 0.06, 0.1)  # cold-open strike under the hook shot + the real strike
wavfile.write(str(ROOT / "audio" / "sfx.wav"), SR, (np.clip(out, -1, 1) * 32767).astype(np.int16)); print("sfx ok")
