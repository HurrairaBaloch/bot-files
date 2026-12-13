#!/usr/bin/env python3
"""music.py — numpy-synthesised evolving motivational bed (no samples, no loops).
Usage: python scripts/music.py --duration 240 [--out audio/music.wav] [--seed 5] [--key 57]
Sections (fractions of total length) change texture + modulate, so a 4-min bed never feels looped:
 intro pad -> A (pad+sub, sparse pluck) -> B (arp joins) -> C (key lift +2, pulse, shimmer) -> D (breakdown) -> E (full, climax) -> outro resolve.
"""
import argparse, math
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve, lfilter

SR = 48000
ROOT = Path(__file__).resolve().parent.parent

def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, fc):
    a = math.exp(-2 * math.pi * fc / SR); return lfilter([1 - a], [1, -a], x)

def build(dur, seed=5, root=57, bpm=72):
    rng = np.random.default_rng(seed)
    N = int(dur * SR); L = np.zeros(N); R = np.zeros(N)
    beat = 60 / bpm; bar = beat * 4
    def put(sig, t0, g=1.0, pan=0.0):
        i = int(t0 * SR)
        if i >= N or i < 0: return
        n = min(len(sig), N - i)
        L[i:i + n] += sig[:n] * g * math.sqrt(0.5 * (1 - pan)) * 1.41
        R[i:i + n] += sig[:n] * g * math.sqrt(0.5 * (1 + pan)) * 1.41
    # progression (minor, hopeful): i - VI - III - VII  (semitones from root; triad intervals)
    prog = [(0, [0, 3, 7]), (-4, [0, 4, 7]), (3, [0, 4, 7]), (-2, [0, 4, 7])]
    # section map (fractions); lifts add semitones to the root
    secs = [(0.00, 0.08, "intro", 0), (0.08, 0.28, "A", 0), (0.28, 0.48, "B", 0), (0.48, 0.68, "C", 2),
            (0.68, 0.80, "D", 2), (0.80, 0.95, "E", 4), (0.95, 1.01, "out", 0)]
    def sec_at(t):
        f = t / dur
        for a, b, n, tr in secs:
            if a <= f < b: return n, tr
        return secs[-1][2], secs[-1][3]
    def pad_note(freq, d, bright):
        t = np.arange(int(d * SR)) / SR
        sig = np.zeros_like(t)
        for det in (-0.07, 0.0, 0.07):
            f = freq * 2 ** (det / 12)
            for h in range(1, 7):
                sig += np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6.28)) / (h ** (1.4 - 0.5 * bright))
        att = np.minimum(1, t / (0.9 * (d / bar)**0)) ; rel = np.minimum(1, (d - t) / 1.2)
        env = np.minimum(att, rel) ** 1.5
        return sig * env / 6
    def pluck(freq, d=1.8):
        t = np.arange(int(d * SR)) / SR
        sig = sum(np.sin(2 * np.pi * freq * h * t) * math.exp(-0.0) * np.exp(-t * (3 + 2.2 * h)) / h ** 1.2 for h in range(1, 6))
        return sig * np.minimum(1, t / 0.004) * 0.5
    def sub(freq, d):
        t = np.arange(int(d * SR)) / SR
        env = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.6)
        return np.tanh(np.sin(2 * np.pi * freq * t) * 1.4) * env * 0.5
    def kick():
        t = np.arange(int(0.5 * SR)) / SR
        f = 48 + 70 * np.exp(-t * 28)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) * 0.8
    def shimmer(freq, d):
        t = np.arange(int(d * SR)) / SR
        env = np.sin(np.pi * t / d) ** 2
        return (np.sin(2 * np.pi * freq * 2 * t) + 0.5 * np.sin(2 * np.pi * freq * 3 * t + 1)) * env * 0.12
    def swell(d=3.0):
        n = int(d * SR); t = np.arange(n) / SR
        x = lp(rng.standard_normal(n), 1800); x = x - lp(x, 120)
        x = x / (np.abs(x).max() + 1e-9)
        return x * (t / d) ** 2.5 * 0.5
    # --- schedule per bar ---
    nb = int(dur / bar) + 1
    last_sec = None
    for b in range(nb):
        t0 = b * bar
        if t0 >= dur: break
        name, tr = sec_at(t0)
        rt, tri = prog[b % 4]
        r = root + tr + rt
        # pad (every section, brighter later)
        bright = {"intro": 0.1, "A": 0.3, "B": 0.4, "C": 0.7, "D": 0.4, "E": 1.0, "out": 0.2}[name]
        pg = {"intro": 0.9, "A": 0.8, "B": 0.75, "C": 0.8, "D": 1.0, "E": 0.85, "out": 0.9}[name]
        for k, iv in enumerate(tri):
            put(pad_note(mtof(r + 12 + iv), bar + 1.2, bright), t0, 0.16 * pg, pan=(k - 1) * 0.35)
        if name in ("A", "B", "C", "D", "E", "out"):
            put(sub(mtof(r - 12), bar), t0, 0.5 if name != "D" else 0.3)
        # sections change at boundaries -> reverse-swell riser into new section
        if name != last_sec and last_sec is not None:
            put(swell(min(3.0, bar)), max(0, t0 - min(3.0, bar)), 0.5)
            put(kick(), t0, 0.35)
        last_sec = name
        # sparse pluck melody (A): one note per 2 beats from the triad, deterministic-random
        if name in ("A", "out"):
            for q in range(0, 8, 2):
                if rng.random() < 0.6:
                    n = r + 24 + int(rng.choice(tri)) + (12 if rng.random() < 0.2 else 0)
                    put(pluck(mtof(n), 2.2), t0 + q * beat / 2, 0.22, pan=rng.uniform(-0.5, 0.5))
        # arpeggio 8ths (B, C, E; thinner in D)
        if name in ("B", "C", "E", "D"):
            pat = [0, 1, 2, 1, 2, 1, 0, 2] if b % 2 == 0 else [0, 2, 1, 2, 0, 2, 1, 2]
            for q in range(8):
                if name == "D" and q % 2: continue
                n = r + 24 + tri[pat[q]] + (12 if (name == "E" and q in (3, 7)) else 0)
                put(pluck(mtof(n), 1.6), t0 + q * beat / 2, 0.2 if name != "D" else 0.16, pan=math.sin(q + b) * 0.5)
        # pulse: soft kick on 1 and 3 (C, E); heartbeat (D)
        if name in ("C", "E"):
            for q in (0, 2): put(kick(), t0 + q * beat, 0.38 if name == "C" else 0.5)
        if name == "D":
            put(kick(), t0, 0.22); put(kick(), t0 + beat * 0.75, 0.14)
        if name in ("C", "E") and b % 2 == 0:
            put(shimmer(mtof(r + 36 + tri[2]), bar * 2), t0, 0.5, pan=rng.uniform(-0.7, 0.7))
    # stereo reverb (synthetic IR)
    n_ir = int(2.6 * SR); t = np.arange(n_ir) / SR
    def ir():
        x = rng.standard_normal(n_ir) * np.exp(-t * 2.4); x = lp(x, 5000); return x / np.sqrt(np.sum(x ** 2))
    wl = fftconvolve(L, ir())[:N]; wr = fftconvolve(R, ir())[:N]
    L = L * 0.7 + wl * 0.55 * 1.0; R = R * 0.7 + wr * 0.55 * 1.0
    # fades + gentle master tame
    fi, fo = int(2.0 * SR), int(min(4.0, dur * 0.2) * SR)
    env = np.ones(N); env[:fi] = np.linspace(0, 1, fi) ** 2; env[-fo:] = np.linspace(1, 0, fo) ** 1.5
    L, R = np.tanh(L * env * 0.9), np.tanh(R * env * 0.9)
    pk = max(np.abs(L).max(), np.abs(R).max()); L, R = L / pk * 0.8, R / pk * 0.8
    return np.stack([L, R], 1).astype(np.float32)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--duration", type=float, required=True)
    ap.add_argument("--out", default=str(ROOT / "audio" / "music.wav"))
    ap.add_argument("--seed", type=int, default=5); ap.add_argument("--key", type=int, default=57)
    ap.add_argument("--bpm", type=float, default=72)
    a = ap.parse_args()
    from scipy.io import wavfile
    x = build(a.duration, a.seed, a.key, a.bpm)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(a.out, SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))
    print(f"music {a.duration:.1f}s -> {a.out}")

if __name__ == "__main__":
    main()
