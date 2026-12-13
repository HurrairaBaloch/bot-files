#!/usr/bin/env python3
"""music_cinematic.py — calm cinematic bed for story videos (numpy only, original, no samples).
Cold part: sparse felt-piano in D minor over a low pad. Rehook: thinning breath. At --lift (match strike):
warm major lift (F major / Bb), bowed cello line + soft rolling piano, gentle pulse; then a quiet resolve.
Usage: python scripts/music_cinematic.py --duration 205 --lift 150 [--rehook 88] --out audio/music.wav
"""
import argparse, math
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve, lfilter
from scipy.io import wavfile

SR = 48000
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, fc):
    a = math.exp(-2 * math.pi * fc / SR); return lfilter([1 - a], [1, -a], x)

def build(dur, lift, rehook, seed=11, bpm=66):
    rng = np.random.default_rng(seed)
    N = int(dur * SR); L = np.zeros(N); R = np.zeros(N)
    beat = 60 / bpm; bar = beat * 4
    def put(sig, t0, g=1.0, pan=0.0):
        i = int(t0 * SR)
        if i >= N or i < 0: return
        n = min(len(sig), N - i)
        L[i:i + n] += sig[:n] * g * math.sqrt(0.5 * (1 - pan)) * 1.41
        R[i:i + n] += sig[:n] * g * math.sqrt(0.5 * (1 + pan)) * 1.41
    def piano(f, d=3.5, vel=1.0):
        t = np.arange(int(d * SR)) / SR
        inh = 0.0004
        sig = np.zeros_like(t)
        for h in range(1, 9):
            fh = f * h * math.sqrt(1 + inh * h * h)
            sig += np.sin(2 * np.pi * fh * t) * np.exp(-t * (0.9 + 0.55 * h)) / h ** 1.5
        ham = lp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 80) * 0.05
        sig = (sig + ham) * np.minimum(1, t / 0.003)
        return lp(sig, 2600 + 1800 * vel) * 0.45 * vel   # felt: soft top end
    def pad(f, d, warm):
        t = np.arange(int(d * SR)) / SR; sig = np.zeros_like(t)
        for det in (-0.06, 0.06):
            for h in range(1, 6):
                sig += np.sin(2 * np.pi * f * 2 ** (det / 12) * h * t + rng.uniform(0, 6.3)) / h ** (1.8 - 0.6 * warm)
        env = np.minimum(np.minimum(1, t / 1.5), np.minimum(1, (d - t) / 1.5)) ** 1.3
        return lp(sig * env, 900 + 1400 * warm) / 5
    def cello(f, d):
        t = np.arange(int(d * SR)) / SR
        vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.8)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        sig = sum(np.sin(h * ph) / h ** 1.15 for h in range(1, 10))
        bow = lp(rng.standard_normal(len(t)), 3000) * 0.02
        env = np.minimum(np.minimum(1, t / 0.7) ** 1.5, np.minimum(1, (d - t) / 0.9))
        return lp(sig + bow, 1800) * env * 0.22
    def kick():
        t = np.arange(int(0.6 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(45 + 40 * np.exp(-t * 22)) / SR) * np.exp(-t * 6) * 0.5
    # harmony
    cold = [(50, [0, 3, 7]), (46, [0, 4, 7]), (53, [0, 4, 7]), (45, [0, 3, 7])]      # Dm Bb F Am
    warm = [(53, [0, 4, 7]), (48, [0, 4, 7]), (50, [0, 3, 7]), (46, [0, 4, 7, 11])]  # F C Dm Bbmaj7
    t0, b = 0.0, 0
    while t0 < dur:
        is_warm = t0 >= lift - 0.5
        prog = warm if is_warm else cold
        r, tri = prog[b % 4]
        breath = (not is_warm) and abs(t0 - rehook) < bar * 1.5
        k_in = min(1, t0 / 30)  # cold section slowly fills in over the first 30s
        # pad
        for j, iv in enumerate(tri[:3]):
            put(pad(mtof(r + 12 + iv), bar + 1.6, 0.8 if is_warm else 0.2), t0, (0.15 if is_warm else 0.12), pan=(j - 1) * 0.4)
        put(pad(mtof(r - 12), bar + 1.6, 0.1), t0, 0.13)
        if not breath:
            if not is_warm:
                # sparse piano: 2-4 notes per bar, more after 30s, occasional high answer
                n = 2 + int(k_in * 2)
                slots = sorted(rng.choice(8, size=n, replace=False))
                for q in slots:
                    m = r + 24 + int(rng.choice(tri)) + (12 if rng.random() < 0.15 else 0)
                    put(piano(mtof(m), 4.0, 0.6 + 0.3 * rng.random()), t0 + q * beat / 2 + rng.uniform(0, 0.03), 0.5, pan=rng.uniform(-0.4, 0.4))
                if b % 2 == 0: put(piano(mtof(r + 12), 5, 0.5), t0, 0.35, pan=-0.2)
            else:
                # rolling warm piano 8ths + cello melody (half notes)
                pat = [0, 1, 2, 1, 2, 1, 0, 1]
                for q in range(8):
                    m = r + 24 + tri[pat[q] % len(tri)] + (12 if q == 4 else 0)
                    put(piano(mtof(m), 3.0, 0.55 + 0.1 * (q % 2 == 0)), t0 + q * beat / 2, 0.42, pan=math.sin(q * 0.9) * 0.4)
                put(piano(mtof(r), 5, 0.6), t0, 0.4)
                mel = [r + 12 + tri[2], r + 12 + tri[1]] if b % 2 == 0 else [r + 12 + tri[1], r + 12 + tri[0] + 12 - 12]
                for h, m in enumerate(mel):
                    put(cello(mtof(m), beat * 2 + 0.4), t0 + h * beat * 2, 0.55, pan=0.15)
                if t0 > lift + 4 and dur - t0 > bar * 2:
                    put(kick(), t0, 0.35); put(kick(), t0 + beat * 2, 0.22)
        t0 += bar; b += 1
    # lift accent: soft swell into the strike
    n = int(3.0 * SR); t = np.arange(n) / SR
    sw = lp(rng.standard_normal(n), 1500); sw = (sw - lp(sw, 150)) / 3
    i0 = int(max(0, lift - 3.0) * SR); m_ = min(n, N - i0)
    L[i0:i0 + m_] += (sw * (t / 3) ** 3)[:m_] * 0.35; R[i0:i0 + m_] += (sw * (t / 3) ** 3)[:m_] * 0.35
    # reverb
    n_ir = int(3.2 * SR); t = np.arange(n_ir) / SR
    def ir():
        x = rng.standard_normal(n_ir) * np.exp(-t * 2.0); x = lp(x, 4500); return x / np.sqrt(np.sum(x ** 2))
    wl = fftconvolve(L, ir())[:N]; wr = fftconvolve(R, ir())[:N]
    L = L * 0.65 + wl * 0.6; R = R * 0.65 + wr * 0.6
    fi, fo = int(1.5 * SR), int(min(5.0, dur * 0.1) * SR)
    env = np.ones(N); env[:fi] = np.linspace(0, 1, fi) ** 2; env[-fo:] = np.linspace(1, 0, fo) ** 1.5
    L, R = np.tanh(L * env), np.tanh(R * env)
    pk = max(np.abs(L).max(), np.abs(R).max()); return (np.stack([L, R], 1) / pk * 0.8).astype(np.float32)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--duration", type=float, required=True); ap.add_argument("--lift", type=float, required=True)
    ap.add_argument("--rehook", type=float, default=-100); ap.add_argument("--out", required=True); ap.add_argument("--seed", type=int, default=11)
    a = ap.parse_args()
    x = build(a.duration, a.lift, a.rehook, a.seed)
    wavfile.write(a.out, SR, (np.clip(x, -1, 1) * 32767).astype(np.int16)); print("music", a.duration, "->", a.out)
