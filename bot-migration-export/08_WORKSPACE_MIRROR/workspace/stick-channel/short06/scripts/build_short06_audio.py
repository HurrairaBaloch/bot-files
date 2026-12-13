"""
MindStick Short #06 "YOU'RE NOT BROKEN." — 100% self-generated soundtrack.
Numpy/scipy synthesis only. No samples, no TTS, no licensed tracks.
New key (F minor -> relative Db major lift), new tempo (76 BPM), fired-clay / singing-bowl /
reed-flute palette — not a copy of #01 (A minor phonk), #02 (E minor pulse), #03 (F# minor mallets),
#04 (D minor plucks), #05 (C minor bowed drone / gravel).
Output: public/audio/short06_master.wav (48 kHz stereo), loudnormed to I=-14, TP=-2.0.
Cue times come from src/short06/timeline.json (+ sim.ts footfall rule).
"""
import json, math, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import lfilter

BASE = Path(__file__).resolve().parent.parent
TL = json.loads((BASE / "src" / "short06" / "timeline.json").read_text())
SR = 48000
DUR = float(TL["duration"])
N = int(DUR * SR)
BPM = 76.0
BEAT = 60.0 / BPM
WALK_W = 6.0
WALK_END = float(TL["walkEnd"])
KNEEL = float(TL["kneelStart"])
DROPS_S = float(TL["dropsStart"])
FLICKS = [float(x) for x in TL["flicks"]]
LAG = float(TL["seamLag"])
STAND = float(TL["standUp"])
W2S, W2E = float(TL["walk2Start"]), float(TL["walk2End"])
CTA = float(TL["ctaStart"])
rng = np.random.default_rng(106)

L = np.zeros(N)
R = np.zeros(N)

def t_arr(d):
    return np.arange(max(1, int(d * SR))) / SR

def place(sig, start, gain=1.0, pan=0.0):
    i0 = int(round(start * SR))
    if i0 >= N:
        return
    if i0 < 0:
        sig = sig[-i0:]
        i0 = 0
    n = min(len(sig), N - i0)
    gl = gain * math.sqrt(0.5 * (1 - pan))
    gr = gain * math.sqrt(0.5 * (1 + pan))
    L[i0:i0 + n] += sig[:n] * gl * 1.414
    R[i0:i0 + n] += sig[:n] * gr * 1.414

def lp(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x)

def hp(x, fc):
    return x - lp(x, fc)

def noise(n):
    return rng.standard_normal(n)

def bandnoise(d, fc, q=2.0):
    return hp(lp(noise(int(d * SR)), fc * 1.3), fc / 1.3) * q

# ---------- instruments ----------
def udu(heavy=True):
    """Hollow clay-jar thump: pitch-dropping sine through a resonant tube."""
    t = t_arr(0.5)
    f = (92 if heavy else 130) + 60 * np.exp(-t * 26)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (7.5 if heavy else 11))
    tube = np.sin(2 * np.pi * (f * 2.4) * t) * np.exp(-t * 20) * 0.25
    return np.tanh((body + tube) * 1.5) * 0.7

def sandal_step(first=False):
    t = t_arr(0.2)
    thud = np.sin(2 * np.pi * np.cumsum(95 + 40 * np.exp(-t * 30)) / SR) * np.exp(-t * 20)
    grit = hp(noise(len(t)), 1800) * np.exp(-t * 34)
    return np.tanh(lp(thud, 420) * 1.5 + grit * 0.25) * 0.6

def clay_tap(freq=520):
    """Fired-ceramic tink: short inharmonic ping."""
    t = t_arr(0.5)
    s = (np.sin(2 * np.pi * freq * t) * np.exp(-t * 14)
         + 0.5 * np.sin(2 * np.pi * freq * 2.76 * t) * np.exp(-t * 26)
         + 0.3 * np.sin(2 * np.pi * freq * 5.4 * t) * np.exp(-t * 40))
    click = hp(noise(len(t)), 3000) * np.exp(-t * 90) * 0.3
    return (s + click) * np.minimum(1, t / 0.002) * 0.7

def bowl(freq, d=3.2):
    """Singing bowl: inharmonic partials, slow beating, long bloom."""
    t = t_arr(d)
    s = np.zeros_like(t)
    for m, a, dec in ((1.0, 1.0, 0.9), (2.71, 0.5, 1.5), (5.15, 0.24, 2.4), (8.3, 0.1, 3.6)):
        s += a * np.sin(2 * np.pi * freq * m * t + 0.3 * m) * np.exp(-t * dec)
        s += 0.4 * a * np.sin(2 * np.pi * freq * m * 1.004 * t) * np.exp(-t * dec)
    env = np.minimum(1, t / 0.012)
    return s * env * 0.42

def reed(freq, d, vib=5.2, depth=0.006):
    """Breathy reed flute: sine + odd harmonics, vibrato, breath noise."""
    t = t_arr(d)
    ph = 2 * np.pi * np.cumsum(freq * (1 + depth * np.sin(2 * np.pi * vib * t) * np.minimum(1, t / 0.5))) / SR
    s = np.sin(ph) + 0.28 * np.sin(3 * ph) + 0.1 * np.sin(5 * ph)
    breath = lp(noise(len(t)), 2400) * 0.12
    env = np.minimum(1, t / 0.22) * np.minimum(1, (d - t) / 0.35)
    return lp(s + breath, 3200) * env * 0.5

def pad(freqs, d, bright=1500):
    t = t_arr(d)
    s = np.zeros_like(t)
    for i, f in enumerate(freqs):
        det = 1 + 0.002 * (i - 1)
        s += np.sin(2 * np.pi * f * det * t + i) * (0.7 / (1 + 0.2 * i))
        s += 0.12 * np.sin(2 * np.pi * f * 2.0 * det * t)
    env = np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.6)
    return lp(s, bright) * env * 0.30

def sub(freq, d):
    t = t_arr(d)
    s = np.sin(2 * np.pi * freq * t) + 0.2 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 3)
    env = np.minimum(1, t / 0.04) * np.minimum(1, (d - t) / 0.2)
    return np.tanh(s * 1.2) * env * 0.7

def air(d):
    t = t_arr(d)
    env = np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)
    return bandnoise(d, 650, 2.0) * env * 0.11

def exhale(d=0.8):
    t = t_arr(d)
    return lp(noise(len(t)), 600) * np.minimum(1, t / 0.08) * np.exp(-t * 3.0) * 0.9

def whoosh(d=0.35):
    t = t_arr(d)
    k = t / d
    n = noise(len(t))
    # rising band: crude by mixing two low-pass cutoffs
    out = lp(n, 700) * (1 - k) + hp(lp(n, 3600), 600) * k
    return out * np.sin(np.pi * k) ** 1.5 * 0.9

def sizzle(d=0.9):
    t = t_arr(d)
    k = t / d
    n = hp(noise(len(t)), 3500) * (np.sin(np.pi * k) ** 2)
    sweep = np.sin(2 * np.pi * np.cumsum(500 + 1700 * k) / SR) * 0.1 * np.sin(np.pi * k)
    return lp(n, 9000) * 0.28 + sweep

def hook_hit():
    t = t_arr(0.7)
    f = 46 + 90 * np.exp(-t * 11)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.2)
    return np.tanh(body * 1.4 + hp(noise(len(t)), 900) * np.exp(-t * 16) * 0.22) * 0.85

def bubble_pop():
    t = t_arr(0.1)
    return np.sin(2 * np.pi * (300 + 700 * t / 0.1) * t) * np.exp(-t * 55) * 0.35

# ---------- notes: F minor (F Ab C) -> Db major (Db F Ab) ----------
F2, Ab2, C3, Db3, F3, Ab3, C4, Db4, Eb4 = 87.31, 103.83, 130.81, 138.59, 174.61, 207.65, 261.63, 277.18, 311.13
F4, Ab4, Bb4, C5, Db5, Eb5, F5, Ab5 = 349.23, 415.30, 466.16, 523.25, 554.37, 622.25, 698.46, 830.61

place(air(DUR), 0.0, 1.15)

# opening: F minor pad + sub, hook hit on frame 0
place(pad([F3, Ab3, C4, F4], 11.0), 0.0, 1.1)
place(sub(F2, 3.0), 0.0, 0.6)
place(hook_hit(), 0.0, 1.0)
place(reed(C5, 3.0), 0.5, 0.55, -0.1)
place(reed(Ab4, 2.6), 3.6, 0.5, 0.1)

# soft clay-drum pulse under the walk, thinning as the figure tires
t = 0.0
bi = 0
while t < KNEEL:
    if bi % 4 == 0:
        place(udu(True), t, 0.30 if t < 8 else 0.18)
    elif bi % 4 == 2 and t < WALK_END:
        place(udu(False), t, 0.14, 0.1)
    t += BEAT
    bi += 1

# walk footfalls (touchdown at phase = pi/2 + k*pi)
def steps(t0, t1, g):
    k = 0
    while True:
        ts = t0 + (math.pi / 2 + k * math.pi) / WALK_W
        if ts >= t1:
            break
        place(sandal_step(), ts, g, -0.06 + 0.05 * (k % 3))
        k += 1
steps(0.0, WALK_END, 0.55)

# slump / "it's ruined"
place(exhale(0.9), WALK_END, 0.9, -0.1)
place(pad([Db3, F3, Ab3, C4], 5.0), WALK_END, 0.95)       # Dbmaj7 shadow -> sad colour
place(reed(F4, 2.4), 8.0, 0.5, 0.05)
place(sub(Db3 / 2, 3.0), WALK_END, 0.55)
place(exhale(0.7), 9.3, 0.5, 0.12)

# crucible: molten-gold bubbles
t = KNEEL + 0.1
bi = 0
while t < STAND - 0.3:
    if bi % 3 != 2:
        place(bubble_pop(), t, 0.18 + 0.08 * (bi % 2), -0.15 + 0.1 * (bi % 4))
    t += 0.43 + 0.17 * ((bi * 7) % 3)
    bi += 1
place(pad([F3, Ab3, C4], 2.8), KNEEL, 0.7)

# five gold seams: flick whoosh -> ceramic tap -> bowl note, climbing the scale
notes = [F4, Ab4, C5, Db5, F5]
for i, f in enumerate(FLICKS):
    place(whoosh(LAG), f, 0.55, -0.3 + 0.1 * i)
    ts = f + LAG
    place(clay_tap(480 + 40 * i), ts, 0.65, 0.0)
    place(udu(True), ts, 0.30)
    place(bowl(notes[i], 3.2 + 0.2 * i), ts + 0.02, 0.5 + 0.06 * i, -0.2 + 0.1 * i)
    place(sizzle(0.9), ts + 0.05, 0.40, 0.05)
    if i >= 2:
        place(reed(notes[i - 1] * (1.0 if i < 4 else 1.0), 1.9), ts + 0.3, 0.32, 0.18)

# mid-mend sustained bed
place(pad([F3, Ab3, C4, Eb4], 6.5), 15.0, 0.9)
place(pad([Db3, F3, Ab3, C4], 6.0), 21.0, 0.9)

# standing up: relative-major lift, Db major
rs = STAND - 1.2
tt = t_arr(1.4)
riser = bandnoise(1.4, 1800, 2) * (tt / 1.4) ** 2 + np.sin(2 * np.pi * np.cumsum(120 + 700 * (tt / 1.4) ** 2) / SR) * 0.14 * (tt / 1.4)
place(riser, rs, 0.5)
place(pad([Db3, F3, Ab3, Db4, F4], 9.5), STAND, 1.4)
place(sub(Db3 / 2, 4.0), STAND, 0.6)
place(bowl(Db5, 3.4), STAND + 0.03, 0.55, -0.1)
place(bowl(F5, 3.4), STAND + 0.2, 0.45, 0.12)
place(bowl(Ab5, 3.6), STAND + 0.38, 0.38, 0.0)
place(udu(True), STAND, 0.35)

# short second walk
steps(W2S, W2E, 0.38)

# lantern rising: soft glass shimmer arpeggio over the recap
arp = [Db5, F5, Ab5, F5, Db5, Ab4, F5, Ab5]
t = 29.6
i = 0
while t < CTA - 0.5:
    place(bowl(arp[i % len(arp)] * (2 if i % 8 == 7 else 1) / (2 if i % 8 == 7 else 1), 2.4), t, 0.26, -0.3 + 0.6 * ((i % 5) / 4))
    t += BEAT * 1.5
    i += 1
place(reed(F4, 3.4), 31.4, 0.5, -0.1)
place(reed(Ab4, 3.4), 35.2, 0.5, 0.1)
place(reed(Db5, 3.6), 36.4, 0.45, 0.0)
place(pad([Db3, F3, Ab3, Db4, F4, Ab4], 9.0), 32.0, 0.9)

# CTA: bowl strike + resolved chord
place(bowl(Db5 / 2, 4.5), CTA, 0.7, 0.0)
place(bowl(Db5, 4.2), CTA + 0.05, 0.6, -0.1)
place(bowl(F5, 4.0), CTA + 0.15, 0.45, 0.15)
place(udu(True), CTA, 0.4)
place(pad([Db3, F3, Ab3, Db4, F4], 5.0), CTA, 1.2)
t = CTA + 1.2
while t < DUR - 0.4:
    place(sub(Db3 / 2, 1.9), t, 0.32)
    t += BEAT * 3
place(bowl(Ab5, 2.4), CTA + 2.6, 0.22, 0.2)

mix = np.stack([L, R], 1)
peak = np.abs(mix).max() + 1e-9
mix = np.tanh(mix / peak * 1.12) * 0.80
f = int(0.010 * SR)
mix[:f] *= np.linspace(0, 1, f)[:, None]
f2 = int(0.08 * SR)
mix[-f2:] *= np.linspace(1, 0.7, f2)[:, None]

audio_dir = BASE / "audio"
audio_dir.mkdir(exist_ok=True)
raw = audio_dir / "short06_raw.wav"
pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2")
with wave.open(str(raw), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes())

target = "I=-14:TP=-2.0:LRA=14"
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", f"loudnorm={target}:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
js = json.loads(p.stderr[p.stderr.rindex("{"): p.stderr.rindex("}") + 1])
af = (f"loudnorm={target}:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
      f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,"
      f"alimiter=limit=0.7943:level=false,aresample=48000")
out = BASE / "public" / "audio" / "short06_master.wav"
out.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out)], check=True)
print("wrote", out, "first-pass:", js["input_i"], js["input_tp"])
