#!/usr/bin/env python3
"""v4 audio assets (2026-09-29): 5 new music beds + 4 new SFX sets, pure numpy synthesis (CC0, no samples).

Why: every v2 Reel used the same bed (bcm_upbeat_loop_112bpm) and the same 6 SFX. build_reel_v4 rotates the bed and
the SFX set so consecutive Reels never sound the same. Deterministic (fixed seeds). See LICENSES.md.
Run: /workspace/.venv-ig/bin/python /workspace/instagram/pipeline/assets/make_audio_assets_v4.py
Outputs: music/<bed>.wav  and  sfx_v4/<set>/<role>.wav  with roles cut, pop, stamp, reveal, typing, tick, good, bad.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_audio_assets import (SR, t_of, norm, write, fft_filter, sweep_noise, midi_hz,  # noqa: E402
                               whoosh, pop, click, stamp, typing, ding)

MUSIC = HERE / "music"
SFXV4 = HERE / "sfx_v4"


def env_adsr(n, a=0.005, d=0.1, s=0.6, r=0.1):
    t = np.arange(n) / SR
    dur = n / SR
    e = np.where(t < a, t / a, np.where(t < a + d, 1 - (1 - s) * (t - a) / d, s))
    rel = np.clip((dur - t) / r, 0, 1)
    return e * rel


def tone(f, dur, harm=(1.0,), decay=6.0, vib=0.0):
    t = t_of(dur)
    ph = 2 * np.pi * f * t + (vib * np.sin(2 * np.pi * 5.5 * t) if vib else 0)
    x = sum(a * np.sin((k + 1) * ph) for k, a in enumerate(harm))
    x = x * np.exp(-t * decay)
    x[:32] *= np.linspace(0, 1, 32)
    return x


def glide(f0, f1, dur, decay=8.0, shape="exp"):
    t = t_of(dur)
    f = f0 * (f1 / f0) ** (t / dur) if shape == "exp" else f0 + (f1 - f0) * t / dur
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * decay)
    x[:32] *= np.linspace(0, 1, 32)
    return x


def noise(dur, seed, lo=None, hi=None, decay=20.0):
    rng = np.random.default_rng(seed)
    t = t_of(dur)
    return fft_filter(rng.standard_normal(len(t)), lo=lo, hi=hi) * np.exp(-t * decay)


def cat(*xs, gap=0.0):
    g = np.zeros(int(gap * SR))
    out = []
    for i, x in enumerate(xs):
        if i:
            out.append(g)
        out.append(x)
    return np.concatenate(out)


def pad_to(x, n):
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def mixat(base_len, parts):
    x = np.zeros(int(base_len * SR))
    for t0, sig in parts:
        i = int(t0 * SR)
        e = min(len(x), i + len(sig))
        x[i:e] += sig[:e - i]
    return x


# ---------------- SFX sets ----------------
def set_punchy():          # BOLD MEME: thwack cuts, boing pops, bass-drop stamps, riser reveals
    return {
        "cut": norm(np.tanh(2.5 * (glide(180, 45, 0.35, 9) + 0.8 * noise(0.35, 31, lo=200, hi=6000, decay=35))), -2),
        "pop": norm(glide(300, 900, 0.18, 10) * (1 + 0.3 * np.sin(2 * np.pi * 30 * t_of(0.18))), -3),
        "stamp": norm(np.tanh(3 * (glide(110, 38, 0.55, 6) + 0.5 * noise(0.55, 32, lo=100, hi=2500, decay=18))), -1),
        "reveal": norm(sweep_noise(0.5, 400, 7000, seed=33) * np.linspace(0.2, 1, int(0.5 * SR)) ** 2
                       + 0.4 * glide(200, 1600, 0.5, 1), -3),
        "typing": typing(),
        "tick": norm(tone(1900, 0.05, decay=90), -6),
        "good": norm(cat(tone(1047, 0.16, (1, .4), 12), tone(1568, 0.35, (1, .4), 7)), -3),
        "bad": norm(np.sign(np.sin(2 * np.pi * 150 * t_of(0.45))) * np.exp(-t_of(0.45) * 3) * 0.6, -6),
    }


def set_digital():         # FULL-SCREEN CODE: glitch zaps, UI blips, error buzz, success chime, mech keys
    rng = np.random.default_rng(41)
    t = t_of(0.3)
    glitch = np.sign(np.sin(2 * np.pi * (600 + 400 * rng.integers(0, 4, len(t)) // 1) * t)) * np.exp(-t * 12)
    glitch *= (np.floor(t * 60) % 2 == 0)
    keys = np.zeros(int(0.9 * SR)); tt = 0.02
    while tt < 0.84:
        k = noise(0.03, int(tt * 1000), lo=1500, hi=9000, decay=200) + 0.5 * tone(rng.uniform(180, 260), 0.03, decay=150)
        i = int(tt * SR); keys[i:i + len(k)] += k[:len(keys) - i] * rng.uniform(0.5, 1); tt += rng.uniform(0.045, 0.1)
    return {
        "cut": norm(0.6 * glitch + 0.5 * sweep_noise(0.3, 3000, 600, seed=42) * np.exp(-t * 6), -3),
        "pop": norm(tone(1760, 0.07, (1, 0, .3), 45), -5),
        "stamp": norm(np.sign(np.sin(2 * np.pi * 98 * t_of(0.4))) * 0.5 * np.exp(-t_of(0.4) * 5)
                      + 0.5 * np.sign(np.sin(2 * np.pi * 104 * t_of(0.4))) * np.exp(-t_of(0.4) * 5), -6),
        "reveal": norm(mixat(0.7, [(0, tone(880, .5, (1, .3), 8)), (.08, tone(1109, .5, (1, .3), 8)),
                                   (.16, tone(1319, .5, (1, .3), 7))]), -4),
        "typing": norm(keys, -5),
        "tick": norm(tone(2400, 0.03, decay=160), -7),
        "good": norm(mixat(0.8, [(0, tone(1319, .5, (1, .2), 7)), (.1, tone(1976, .6, (1, .2), 6))]), -4),
        "bad": norm(np.sign(np.sin(2 * np.pi * 120 * t_of(0.5))) * np.exp(-t_of(0.5) * 4), -8),
    }


def set_paper():           # WHITEBOARD: paper swish, marker squeak/taps, soft thump, scribble
    t = t_of(0.35)
    rng = np.random.default_rng(51)
    scrib_n = int(0.6 * SR)
    am = (0.5 + 0.5 * np.sin(2 * np.pi * 9 * np.arange(scrib_n) / SR)) ** 2
    scrib = fft_filter(rng.standard_normal(scrib_n), lo=1800, hi=6500) * am
    squeak = glide(2200, 2600, 0.12, 12) * 0.5 + noise(0.12, 52, lo=2500, hi=7000, decay=25) * 0.6
    return {
        "cut": norm(sweep_noise(0.35, 1800, 500, bw=0.9, seed=53) * np.sin(np.pi * t / 0.35) ** 1.2, -4),
        "pop": norm(squeak, -5),
        "stamp": norm(glide(140, 70, 0.25, 16) + 0.3 * noise(0.25, 54, lo=200, hi=1500, decay=30), -3),
        "reveal": norm(scrib * np.minimum(1, np.linspace(0, 6, scrib_n)) * np.minimum(1, np.linspace(6, 0, scrib_n)), -5),
        "typing": norm(scrib, -6),
        "tick": norm(noise(0.04, 55, lo=1000, hi=5000, decay=120), -6),
        "good": norm(mixat(0.7, [(0, tone(784, .5, (1, .5, .2), 7)), (.12, tone(1175, .55, (1, .5, .2), 6))]), -5),
        "bad": norm(glide(300, 160, 0.4, 5) * (1 + 0.5 * np.sin(2 * np.pi * 14 * t_of(0.4))), -6),
    }


def set_gameshow():        # VERSUS / QUIZ: slide whoosh, clock tick, gong, correct ding, wrong buzzer
    return {
        "cut": norm(sweep_noise(0.3, 600, 5000, bw=0.5, seed=61) * np.sin(np.pi * t_of(0.3) / 0.3), -3),
        "pop": norm(tone(1200, 0.09, (1, .5), 35), -4),
        "stamp": norm(tone(98, 1.0, (1, .7, .5, .3, .2), 3.5) + 0.3 * noise(1.0, 62, lo=300, hi=3000, decay=6), -2),
        "reveal": norm(mixat(0.9, [(0, tone(1047, .4, (1, .3), 9)), (.12, tone(1319, .4, (1, .3), 9)),
                                   (.24, tone(1568, .6, (1, .3), 6))]), -3),
        "typing": typing(),
        "tick": norm(cat(noise(0.03, 63, lo=2000, hi=8000, decay=150), np.zeros(int(0.02 * SR))), -5),
        "good": norm(mixat(0.9, [(0, tone(1568, .7, (1, .6, .2), 5)), (0, tone(1976, .7, (1, .6), 5))]), -3),
        "bad": norm(np.tanh(3 * (np.sin(2 * np.pi * 110 * t_of(0.6)) + np.sin(2 * np.pi * 116 * t_of(0.6))))
                    * np.minimum(1, (0.6 - t_of(0.6)) / 0.1), -6),
    }


def set_classic():         # the original v2 sounds, mapped onto v4 roles
    return {"cut": whoosh(), "pop": pop(), "stamp": stamp(), "reveal": ding(), "typing": typing(),
            "tick": click(), "good": ding(), "bad": stamp()}


# ---------------- music beds ----------------
def _finish(x):
    fade = int(0.02 * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    rms = np.sqrt(np.mean(x ** 2)) or 1
    return np.clip(x / rms * 10 ** (-16 / 20), -0.98, 0.98)


def _kick(dur=0.3, f0=150, f1=50, dec=12):
    tk = t_of(dur)
    return np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-tk * 30)) / SR) * np.exp(-tk * dec)


class Bed:
    def __init__(self, bpm, bars):
        self.beat = 60 / bpm
        self.n = int(SR * bars * 4 * self.beat)
        self.x = np.zeros(self.n)

    def add(self, sig, start, g=1.0):
        i = int(start * SR) % self.n
        e = min(self.n, i + len(sig))
        self.x[i:e] += g * sig[:e - i]
        if i + len(sig) > self.n:                     # wrap tail to the head (seamless loop)
            rest = sig[self.n - i:]
            self.x[:len(rest)] += g * rest[:self.n]


def lofi_chill(bpm=86, bars=8):
    B = Bed(bpm, bars); b = B.beat; rng = np.random.default_rng(71)
    chords = [(62, 65, 69, 72), (60, 64, 67, 71), (57, 60, 64, 67), (59, 62, 65, 69)]   # Dm9-ish, Cmaj7, Am7, Bdim
    for bar in range(bars):
        bs = bar * 4 * b; ch = chords[bar % 4]
        tp = t_of(4 * b)
        keys = sum(np.sin(2 * np.pi * midi_hz(m) * tp) * (1 + 0.15 * np.sin(2 * np.pi * 4.5 * tp)) for m in ch)
        B.add(0.035 * keys * np.exp(-tp * 0.6) * np.minimum(1, tp / 0.02), bs)
        B.add(0.25 * tone(midi_hz(ch[0] - 24), 2 * b, (1, .2), 1.2), bs)
        B.add(0.25 * tone(midi_hz(ch[0] - 24 + 7), 2 * b, (1, .2), 1.2), bs + 2 * b)
        for k in range(4):
            if k in (0, 2):
                B.add(0.4 * _kick(0.3, 120, 45, 10), bs + k * b + (0.02 if k == 2 else 0))
            else:
                B.add(0.12 * noise(0.2, 72 + bar * 4 + k, lo=800, hi=5000, decay=22), bs + k * b)
            for h in range(2):
                B.add(0.04 * noise(0.04, 80 + bar * 8 + k * 2 + h, lo=6000, decay=80), bs + k * b + h * b / 2 + (0.03 if h else 0))
    crackle = np.zeros(B.n)
    idx = rng.integers(0, B.n, 300); crackle[idx] = rng.uniform(-0.2, 0.2, 300)
    B.x += fft_filter(crackle, lo=1500) * 0.5
    return _finish(B.x)


def electro_drive(bpm=124, bars=8):
    B = Bed(bpm, bars); b = B.beat
    roots = [45, 45, 41, 43]   # A A F G
    for bar in range(bars):
        bs = bar * 4 * b; r = roots[bar % 4]
        for k in range(4):
            B.add(0.5 * _kick(0.25, 160, 50, 14), bs + k * b)
            tb = t_of(b * 0.45)
            f = midi_hz(r)
            saw = sum(np.sin(2 * np.pi * f * j * tb) / j for j in range(1, 8))
            B.add(0.12 * saw * np.exp(-tb * 7), bs + k * b + b / 2)
            B.add(0.06 * noise(0.05, 90 + bar * 4 + k, lo=7000, decay=70), bs + k * b + b / 2)
            if k in (1, 3):
                B.add(0.14 * noise(0.16, 95 + bar * 4 + k, lo=1000, hi=6000, decay=26), bs + k * b)
        for s in range(16):
            m = [r + 24, r + 31, r + 36, r + 31][s % 4] + (3 if bar % 4 == 0 else 0)
            B.add(0.035 * tone(midi_hz(m), b / 4, (1, .5, .25), 14), bs + s * b / 4)
    return _finish(B.x)


def marimba_bounce(bpm=100, bars=8):
    B = Bed(bpm, bars); b = B.beat
    prog = [(60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62)]   # C Am F G
    pat = [0, 2, 1, 2, 0, 2, 1, 0]
    for bar in range(bars):
        bs = bar * 4 * b; ch = prog[bar % 4]
        for s in range(8):
            m = ch[pat[s]] + 12
            B.add(0.12 * tone(midi_hz(m), b * 0.6, (1, 0, 0, .35), 11), bs + s * b / 2)
        B.add(0.22 * tone(midi_hz(ch[0] - 12), b * 1.5, (1, .1), 3), bs)
        B.add(0.22 * tone(midi_hz(ch[2] - 12), b * 1.5, (1, .1), 3), bs + 2 * b)
        for k in range(4):
            if k in (0, 2):
                B.add(0.3 * _kick(0.2, 130, 55, 16), bs + k * b)
            for h in range(4):
                B.add(0.03 * noise(0.05, 100 + bar * 16 + k * 4 + h, lo=5000, decay=60), bs + k * b + h * b / 4)
            if k == 3:
                B.add(0.08 * tone(700, 0.08, (1,), 40), bs + k * b + b / 2)   # woodblock
    return _finish(B.x)


def synth_pulse(bpm=118, bars=8):
    B = Bed(bpm, bars); b = B.beat
    roots = [40, 40, 36, 38]   # E E C D (minor tension)
    for bar in range(bars):
        bs = bar * 4 * b; r = roots[bar % 4]
        tp = t_of(4 * b)
        pad = sum(np.sin(2 * np.pi * midi_hz(m) * tp) + 0.5 * np.sin(2 * np.pi * midi_hz(m) * 1.004 * tp)
                  for m in (r + 24, r + 27, r + 31))
        B.add(0.03 * pad * np.minimum(1, tp / 0.6) * np.minimum(1, (4 * b - tp) / 0.4), bs)
        for s in range(16):
            tb = t_of(b / 4 * 0.9)
            f = midi_hz(r + (12 if s % 8 == 7 else 0))
            sq = np.sign(np.sin(2 * np.pi * f * tb)) * 0.5 + np.sin(2 * np.pi * f * tb)
            B.add(0.06 * fft_filter(np.pad(sq * np.exp(-tb * 10), (0, 64)), hi=900)[:len(tb)], bs + s * b / 4)
        for k in range(4):
            B.add(0.42 * _kick(0.28, 140, 45, 11), bs + k * b)
            if k in (1, 3):
                B.add(0.13 * (noise(0.25, 110 + bar * 4 + k, lo=400, hi=7000, decay=14)), bs + k * b)
    return _finish(B.x)


def quiz_pizzicato(bpm=96, bars=8):
    B = Bed(bpm, bars); b = B.beat
    prog = [(62, 65, 69), (60, 64, 67), (58, 62, 65), (57, 61, 64)]   # Dm C Bb A (sneaky quiz)
    for bar in range(bars):
        bs = bar * 4 * b; ch = prog[bar % 4]
        for s in range(8):
            m = (ch[0] - 12) if s % 2 == 0 else ch[(s // 2) % 3]
            B.add(0.14 * tone(midi_hz(m), b * 0.35, (1, .5, .3, .15), 18), bs + s * b / 2)
        for k in range(4):
            B.add(0.07 * noise(0.03, 120 + bar * 4 + k, lo=2500, hi=8000, decay=150), bs + k * b)        # clock tick
            B.add(0.05 * noise(0.03, 130 + bar * 4 + k, lo=1500, hi=5000, decay=150), bs + k * b + b / 2)  # tock
            if k == 0:
                B.add(0.3 * _kick(0.25, 110, 50, 12), bs)
    return _finish(B.x)


SETS = {"punchy": set_punchy, "digital": set_digital, "paper": set_paper, "gameshow": set_gameshow,
        "classic": set_classic}
BEDS = {"lofi_chill_86bpm": lofi_chill, "electro_drive_124bpm": electro_drive,
        "marimba_bounce_100bpm": marimba_bounce, "synth_pulse_118bpm": synth_pulse,
        "quiz_pizzicato_96bpm": quiz_pizzicato}

if __name__ == "__main__":
    for name, fn in SETS.items():
        for role, x in fn().items():
            write(SFXV4 / name / f"{role}.wav", x)
    for name, fn in BEDS.items():
        write(MUSIC / f"{name}.wav", fn())
