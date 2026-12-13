"""Self-generated SFX bank for the infographic Reels (numpy only, no samples -> no licence issues; CC0-equivalent,
made by us). Run once (the builder calls ensure()); writes pipeline/infographic/sfx/*.wav at 24 kHz mono.
Sounds: whoosh (scene transition), pop (icon appears), tick (packet), glitch + alarm + crash (broken/red state),
chime (green fix / check), riser (0.9 s build-up before the fix reveal), stamp (red stamp thud)."""
from pathlib import Path
import numpy as np
import wave

SR = 24000
DIR = Path(__file__).resolve().parent / "sfx"
VERSION = "2"
rng = np.random.default_rng(7)


def _t(d): return np.arange(int(SR * d)) / SR


def _env(n, a=0.005, r=0.1, shape=4.0):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(r, 1e-4) * (shape / 4))
    return e


def _lp(x, k):
    if k <= 1:
        return x
    return np.convolve(x, np.ones(k) / k, mode="same")


def whoosh(d=0.45):
    n = int(SR * d); t = _t(d)
    noise = rng.standard_normal(n)
    out = np.zeros(n)
    # sweeping band: crude moving lowpass difference
    for i, k in enumerate((40, 18, 8, 4)):
        seg = _lp(noise, k) - _lp(noise, k * 4)
        w = np.exp(-((t / d - (0.25 + i * 0.15)) ** 2) / 0.02)
        out += seg * w
    return out * np.sin(np.pi * t / d) ** 2


def pop(d=0.12):
    t = _t(d)
    f = 900 * np.exp(-t * 30) + 380
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38)


def tick(d=0.04):
    t = _t(d)
    return (np.sin(2 * np.pi * 2600 * t) * 0.7 + rng.standard_normal(len(t)) * 0.3) * np.exp(-t * 160)


def glitch(d=0.55):
    n = int(SR * d); t = _t(d)
    out = np.zeros(n)
    i = 0
    while i < n:
        L = int(SR * rng.uniform(0.015, 0.06))
        kind = rng.integers(0, 3)
        seg = t[: min(L, n - i)]
        if kind == 0:
            s = np.sign(np.sin(2 * np.pi * rng.uniform(80, 900) * seg))       # square buzz
        elif kind == 1:
            s = np.round(rng.standard_normal(len(seg)) * 2) / 2                 # bitcrushed noise
        else:
            s = np.zeros(len(seg))                                             # dropout
        out[i:i + len(seg)] = s * rng.uniform(0.4, 1)
        i += L
    return out * np.minimum(1, (d - t) / 0.08)


def alarm(d=0.9):
    t = _t(d)
    f = np.where((t * 4.4) % 1 < 0.5, 880, 660)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5
    return _lp(s, 3) * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.15)


def crash(d=0.7):
    t = _t(d)
    boom = np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 20)) * t) * np.exp(-t * 7)
    nz = _lp(rng.standard_normal(len(t)), 2) * np.exp(-t * 9)
    return boom * 0.9 + nz * 0.5


def chime(d=1.1):
    t = _t(d)
    out = np.zeros(len(t))
    for j, f in enumerate((784.0, 987.8, 1318.5)):            # G5 B5 E6 arpeggio
        t0 = j * 0.09
        tt = np.maximum(0, t - t0)
        on = t >= t0
        out += on * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 4.5)
    return out


def riser(d=0.9):
    t = _t(d)
    f = 220 * (4 ** (t / d))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    nz = _lp(rng.standard_normal(len(t)), 3)
    e = (t / d) ** 2
    return (tone * 0.5 + nz * 0.5) * e * np.minimum(1, (d - t) / 0.03)


def stamp(d=0.35):
    t = _t(d)
    return (np.sin(2 * np.pi * 90 * t) * 0.8 + _lp(rng.standard_normal(len(t)), 4) * 0.5) * np.exp(-t * 18)


BANK = {"whoosh": whoosh, "pop": pop, "tick": tick, "glitch": glitch, "alarm": alarm, "crash": crash,
        "chime": chime, "riser": riser, "stamp": stamp}


def write(path, x):
    x = np.asarray(x, np.float64)
    x = x / (np.abs(x).max() or 1) * 0.9
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def ensure(force=False):
    DIR.mkdir(parents=True, exist_ok=True)
    stamp_f = DIR / ".version"
    if force or not stamp_f.exists() or stamp_f.read_text() != VERSION or not all((DIR / f"{k}.wav").exists() for k in BANK):
        for k, fn in BANK.items():
            write(DIR / f"{k}.wav", fn())
        (DIR / "LICENSE.md").write_text("All SFX here are synthesised by pipeline/infographic/sfx_gen.py (numpy). "
                                        "No third-party samples. Dedicated to the public domain (CC0) by ByteCode Media.\n")
        stamp_f.write_text(VERSION)
    return DIR


if __name__ == "__main__":
    print(ensure(force=True))
