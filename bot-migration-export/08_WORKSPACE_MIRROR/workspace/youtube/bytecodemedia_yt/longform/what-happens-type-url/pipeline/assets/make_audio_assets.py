#!/usr/bin/env python3
"""Generate Bytecodemedia's SFX + music-bed assets from scratch (pure numpy synthesis, no samples).

Everything written by this script is original, procedurally generated audio, dedicated to the public domain
(CC0 1.0). See LICENSES.md. Deterministic (fixed seeds) so re-running reproduces identical files.
Run: /workspace/.venv-ig/bin/python /workspace/instagram/pipeline/assets/make_audio_assets.py
"""
import wave
from pathlib import Path

import numpy as np

SR = 48000
HERE = Path(__file__).resolve().parent
SFX = HERE / "sfx"
MUSIC = HERE / "music"


def t_of(dur):
    return np.arange(int(SR * dur)) / SR


def norm(x, peak_db=-1.0):
    m = np.max(np.abs(x)) or 1.0
    return x / m * (10 ** (peak_db / 20))


def write(path, x):
    path.parent.mkdir(parents=True, exist_ok=True)
    x = np.clip(x, -1, 1)
    pcm = (x * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("wrote", path, f"{len(x) / SR:.2f}s")


def fft_filter(x, lo=None, hi=None):
    """Brick-ish band filter with soft (cosine) edges, done in the frequency domain."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if lo:
        g *= np.clip((f - lo * 0.7) / (lo * 0.3), 0, 1)
    if hi:
        g *= np.clip((hi * 1.3 - f) / (hi * 0.3), 0, 1)
    return np.fft.irfft(X * g, len(x))


def sweep_noise(dur, f0, f1, bw=0.6, seed=1):
    """Noise whose pass-band centre glides f0 -> f1 (overlap-add STFT filtering)."""
    rng = np.random.default_rng(seed)
    n = int(SR * dur)
    x = rng.standard_normal(n + 2048)
    out = np.zeros_like(x)
    N, hop = 1024, 256
    win = np.hanning(N)
    f = np.fft.rfftfreq(N, 1 / SR)
    for i in range(0, n, hop):
        k = i / max(1, n)
        fc = f0 * (f1 / f0) ** k
        g = np.exp(-0.5 * (np.log(np.maximum(f, 1) / fc) / bw) ** 2)
        seg = np.fft.irfft(np.fft.rfft(x[i:i + N] * win) * g, N)
        out[i:i + N] += seg * win
    return out[:n]


def whoosh():
    t = t_of(0.42)
    x = sweep_noise(0.42, 350, 4200, seed=3)
    env = np.sin(np.pi * np.clip(t / 0.42, 0, 1)) ** 1.6
    return norm(x * env, -3)


def pop():
    t = t_of(0.13)
    f = 950 * np.exp(-t * 18) + 260
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t * 32)
    x[:48] *= np.linspace(0, 1, 48)
    return norm(x, -3)


def click():
    t = t_of(0.045)
    rng = np.random.default_rng(7)
    n = fft_filter(rng.standard_normal(len(t)), lo=1800) * np.exp(-t * 260)
    s = np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 180)
    return norm(0.6 * n + s, -4)


def stamp():
    """Sticker 'thud': low body + short slap."""
    t = t_of(0.38)
    f = 120 * np.exp(-t * 9) + 48
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)
    rng = np.random.default_rng(11)
    slap = fft_filter(rng.standard_normal(len(t)), lo=300, hi=3500) * np.exp(-t * 70)
    x = body + 0.55 * slap
    x[:24] *= np.linspace(0, 1, 24)
    return norm(np.tanh(1.6 * x), -2)


def typing():
    rng = np.random.default_rng(21)
    dur = 0.9
    x = np.zeros(int(SR * dur))
    tt = 0.02
    while tt < dur - 0.06:
        c = click() * rng.uniform(0.45, 1.0)
        c = fft_filter(np.pad(c, (0, 256)), hi=rng.uniform(3500, 7000))[:len(c)]
        i = int(tt * SR)
        x[i:i + len(c)] += c[:len(x) - i]
        tt += rng.uniform(0.055, 0.12)
    return norm(x, -5)


def ding():
    t = t_of(0.7)
    x = (np.sin(2 * np.pi * 1318.5 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 6)
    x[:48] *= np.linspace(0, 1, 48)
    return norm(x, -4)


# ---------------- music bed: 112 BPM, A-minor pop loop (Am F C G), 8 bars ----------------
def midi_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def music_bed(bpm=112, bars=8):
    beat = 60 / bpm
    dur = bars * 4 * beat
    n = int(SR * dur)
    x = np.zeros(n)
    t_all = np.arange(n) / SR
    chords = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]  # Am F C G
    rng = np.random.default_rng(5)

    def add(sig, start):
        i = int(start * SR)
        e = min(n, i + len(sig))
        x[i:e] += sig[:e - i]

    for b in range(bars):
        ch = chords[b % 4]
        bs = b * 4 * beat
        # pad: soft detuned sines with slow swell
        tp = t_of(4 * beat)
        pad = sum(np.sin(2 * np.pi * midi_hz(m) * tp) + 0.6 * np.sin(2 * np.pi * midi_hz(m) * 1.003 * tp) for m in ch)
        pad *= np.minimum(1, tp / 0.4) * np.minimum(1, (4 * beat - tp) / 0.3)
        add(0.05 * pad, bs)
        # bass: root on each beat, plucky
        for k in range(4):
            tb = t_of(beat * 0.9)
            f = midi_hz(ch[0] - 24 + (12 if k == 3 else 0))
            bass = (np.sin(2 * np.pi * f * tb) + 0.3 * np.sin(4 * np.pi * f * tb)) * np.exp(-tb * 4)
            add(0.22 * bass, bs + k * beat)
        # arp pluck on 8ths
        pattern = [0, 1, 2, 1, 0, 2, 1, 2]
        for k in range(8):
            ta = t_of(beat * 0.5)
            m = ch[pattern[k]] + 12
            pl = (np.sin(2 * np.pi * midi_hz(m) * ta) + 0.25 * np.sin(6 * np.pi * midi_hz(m) * ta)) * np.exp(-ta * 9)
            pl[:24] *= np.linspace(0, 1, 24)
            add(0.07 * pl, bs + k * beat / 2)
        # drums: kick on 1-4, clap on 2 & 4, hats on offbeats
        for k in range(4):
            tk = t_of(0.3)
            fk = 55 + 90 * np.exp(-tk * 30)
            kick = np.sin(2 * np.pi * np.cumsum(fk) / SR) * np.exp(-tk * 12)
            add(0.45 * kick, bs + k * beat)
            th = t_of(0.05)
            hat = fft_filter(rng.standard_normal(len(th)), lo=7000) * np.exp(-th * 90)
            add(0.08 * hat, bs + k * beat + beat / 2)
            if k in (1, 3):
                tc = t_of(0.18)
                clap = fft_filter(rng.standard_normal(len(tc)), lo=900, hi=5000) * np.exp(-tc * 28)
                add(0.16 * clap, bs + k * beat)
    # loop-safe: tiny crossfade of tail into head
    fade = int(0.02 * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    # normalise to ~-16 dBFS RMS (the builder sets the final level relative to the voice anyway)
    rms = np.sqrt(np.mean(x ** 2)) or 1
    x = x / rms * 10 ** (-16 / 20)
    return np.clip(x, -0.98, 0.98)


if __name__ == "__main__":
    write(SFX / "whoosh.wav", whoosh())
    write(SFX / "pop.wav", pop())
    write(SFX / "click.wav", click())
    write(SFX / "stamp.wav", stamp())
    write(SFX / "typing.wav", typing())
    write(SFX / "ding.wav", ding())
    write(MUSIC / "bcm_upbeat_loop_112bpm.wav", music_bed())
