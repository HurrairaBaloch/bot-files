"""
MindStick Short #03 "NOTHING IS GROWING." — 100% self-generated soundtrack.
Numpy synthesis only. No samples, no TTS, no licensed tracks.
New key (F# minor -> A major lift), new tempo (88 BPM), mallet/drip palette —
not a copy of Short #01 (A minor phonk) or Short #02 (E minor pulse).
Output: public/audio/short03_master.wav (48 kHz stereo).
Loudnorm target I=-14, TP=-2.0 so the AAC-muxed mp4 stays at or below -1.5 dBTP.
"""
import json, subprocess, wave
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent.parent
TL = json.loads((BASE / "src" / "short03" / "timeline.json").read_text())
SR = 48000
DUR = float(TL["duration"])
N = int(DUR * SR)
BPM = 88.0
BEAT = 60.0 / BPM
DAY = {int(k): float(v) for k, v in TL["dayStarts"].items()}
SPROUT = float(TL["sproutT"])
LOOK_S = float(TL["lookUnderStart"])
LOOK_E = float(TL["lookUnderEnd"])
rng = np.random.default_rng(33)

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
    gl = gain * np.sqrt(0.5 * (1 - pan))
    gr = gain * np.sqrt(0.5 * (1 + pan))
    L[i0:i0 + n] += sig[:n] * gl * 1.414
    R[i0:i0 + n] += sig[:n] * gr * 1.414

def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    s = 0.0
    for i in range(len(x)):
        s = (1 - a) * x[i] + a * s
        y[i] = s
    return y

def hp(x, fc):
    return x - onepole_lp(x, fc)

def bandnoise(d, fc, q=4.0):
    n = rng.standard_normal(int(d * SR))
    return hp(onepole_lp(n, fc * 1.3), fc / 1.3) * q

# -------- new instruments: soft kick, wooden tick, mallet, drip, warm pad --------
def kick():
    t = t_arr(0.38)
    f = 36 + 70 * np.exp(-t * 22)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(np.sin(ph) * np.exp(-t * 5.5) * 1.5) * 0.7

def tick():
    t = t_arr(0.08)
    s = hp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 70)
    return s * 0.35

def mallet(freq, d=1.4):
    t = t_arr(d)
    s = (
        np.sin(2 * np.pi * freq * t)
        + 0.45 * np.sin(2 * np.pi * freq * 2.003 * t) * np.exp(-t * 4)
        + 0.18 * np.sin(2 * np.pi * freq * 3.01 * t) * np.exp(-t * 7)
    )
    env = np.minimum(1, t / 0.006) * np.exp(-t * 2.4)
    return onepole_lp(s * env, 2800) * 0.7

def drip(freq=1240.0):
    t = t_arr(0.28)
    f = freq * (1 + 0.15 * np.exp(-t * 30))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
    click = hp(rng.standard_normal(len(t)), 4000) * np.exp(-t * 80) * 0.2
    return (s + click) * 0.45

def pad(freqs, d):
    t = t_arr(d)
    s = sum(np.sin(2 * np.pi * f * t + i * 0.5) + 0.35 * np.sin(2 * np.pi * f * 1.004 * t) for i, f in enumerate(freqs))
    env = np.minimum(1, t / 1.0) * np.minimum(1, (d - t) / 0.9)
    return onepole_lp(s, 1200) * env * 0.13

def bass(freq, d):
    t = t_arr(d)
    f = freq * (1 + 0.25 * np.exp(-t * 18))
    env = np.minimum(1, t / 0.01) * np.exp(-t * 1.4)
    return np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * env * 1.8) * 0.55

def hook_hit():
    t = t_arr(0.7)
    k = kick()
    air = bandnoise(0.7, 1800, 2) * np.exp(-t * 6)
    out = np.zeros(len(t))
    out[: len(k)] += k * 1.05
    return out + air * 0.25

def step():
    t = t_arr(0.11)
    return (bandnoise(0.11, 350, 2) * np.exp(-t * 28) + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 36) * 0.35) * 0.4

def pat_soil():
    t = t_arr(0.2)
    return (bandnoise(0.2, 500, 2.2) * np.exp(-t * 18) + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 25) * 0.3) * 0.55

def pour(d=0.7):
    t = t_arr(d)
    # soft water hiss + drip grains
    hiss = onepole_lp(hp(rng.standard_normal(len(t)), 800), 5000) * (0.3 + 0.7 * np.sin(np.pi * t / d) ** 2)
    return hiss * 0.28

def sprout_pop():
    t = t_arr(1.8)
    body = np.sin(2 * np.pi * 220 * t) * np.exp(-t * 4) + np.sin(2 * np.pi * 330 * t) * np.exp(-t * 5) * 0.5
    dirt = bandnoise(1.8, 700, 2) * np.exp(-t * 6)
    return np.tanh((body + dirt * 0.6) * 1.5) * 0.8

def shimmer(freq, d=2.6):
    t = t_arr(d)
    s = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2.01 * t) * np.exp(-t * 2)
    return s * np.exp(-t * 1.4) * 0.3

def can_set():
    t = t_arr(0.35)
    clink = np.sin(2 * np.pi * 480 * t) * np.exp(-t * 16) + np.sin(2 * np.pi * 720 * t) * np.exp(-t * 22) * 0.4
    thud = bandnoise(0.35, 400, 2) * np.exp(-t * 14)
    return (clink * 0.5 + thud) * 0.5

# -------- arrangement: F# minor (early) lifting toward A major after the sprout --------
# F#2=92.50, D2=73.42, A2=110.00, E2=82.41
# After sprout: A, E, F#m, D — brighter
ROOTS_A = [92.50, 73.42, 110.00, 82.41]
CHORDS_A = [
    [185.00, 220.00, 277.18],  # F#3 A3 C#4
    [146.83, 185.00, 220.00],  # D3 F#3 A3
    [220.00, 277.18, 329.63],  # A3 C#4 E4
    [164.81, 207.65, 246.94],  # E3 G#3 B3
]
ROOTS_B = [110.00, 82.41, 92.50, 73.42]
CHORDS_B = [
    [220.00, 277.18, 329.63],
    [164.81, 207.65, 246.94],
    [185.00, 220.00, 277.18],
    [146.83, 185.00, 220.00],
]
MALLETS = {0: 369.99, 6: 277.18, 10: 220.00, 12: 329.63}  # F#4 C#4 A3 E4

bar = 4 * BEAT
nbars = int(np.ceil(DUR / bar)) + 1
K, TK = kick(), tick()
BREATH_S, BREATH_E = SPROUT - 1.4, SPROUT

for b in range(nbars):
    t0 = b * bar
    outro = t0 >= SPROUT
    chords = CHORDS_B if outro else CHORDS_A
    roots = ROOTS_B if outro else ROOTS_A
    chord = b % 4
    mid = t0 >= 9.0
    late = t0 >= 24.0
    place(pad(chords[chord], bar + 0.6), t0 - 0.2, 1.2 if outro else (0.75 if t0 < 6 else 1.0))
    for s16 in range(16):
        ts = t0 + s16 * BEAT / 4
        if ts >= DUR:
            break
        if BREATH_S <= ts < BREATH_E:
            continue
        if outro:
            if s16 == 0:
                place(K, ts, 0.4)
            if s16 in (0, 8):
                place(mallet(list(MALLETS.values())[s16 // 8], 1.6), ts, 0.22, -0.1)
            continue
        if s16 in (0, 8) or (late and s16 in (4, 12)):
            place(K, ts, 0.48 if late else (0.38 if mid else 0.28))
        if s16 % 2 == 0:
            place(TK, ts, 0.16 if late else 0.1, 0.35)
        if mid and s16 in MALLETS:
            freq = MALLETS[s16] * (0.75 if chord in (1, 3) else 1.0)
            place(mallet(freq), ts, 0.22 if late else 0.16, -0.18)
        if s16 in (0, 8):
            place(bass(roots[chord], BEAT * 1.8), ts, 0.7 if late else 0.45)

place(hook_hit(), 0.0, 1.0)

# riser into the sprout
rd = BREATH_E - BREATH_S
tt = t_arr(rd)
riser = bandnoise(rd, 1800, 2) * (tt / rd) ** 2 + np.sin(2 * np.pi * np.cumsum(120 + 900 * (tt / rd) ** 2) / SR) * 0.16 * (tt / rd)
place(riser, BREATH_S, 0.5)

# post-sprout shimmer: rising (hope), not short02's descending fifths
for i, f in enumerate([440.00, 554.37, 659.25, 880.00]):  # A4 C#5 E5 A5
    place(shimmer(f, 2.8), SPROUT + 0.04 + i * 0.16, 0.5 - i * 0.05, -0.2 + i * 0.12)
place(pad([220.00, 277.18, 329.63, 440.00], 7.0), SPROUT, 1.4)

# SFX
for ft in (0.12, 0.42, 0.72, 1.02, 1.32, 1.62, 1.92):
    place(step(), ft, 0.5, -0.12)
place(pat_soil(), 2.35, 0.6)
place(pat_soil(), 2.90, 0.7)

def day_end(n):
    return DAY[n + 1] if n < 30 else DUR

for n in range(1, 30):
    s = DAY[n]
    e = day_end(n)
    dur = e - s
    pour_dur = 1.35 if n == 1 else (0.9 if n in (15, 29) else min(0.55, dur * 0.45))
    pour_s = s + (0.2 if n <= 3 else 0.04)
    g = 0.85 if n in (1, 15, 29) else (0.55 if n <= 3 else 0.28)
    place(pour(pour_dur), pour_s, g, 0.15)
    # a few drips in the pour
    if n <= 3 or n in (15, 29) or n % 4 == 0:
        for k in range(3):
            place(drip(1100 + (n % 5) * 40), pour_s + 0.12 + k * 0.11, 0.55 * g, 0.1)

place(pad([185.00, 220.00, 277.18], 4.5), LOOK_S, 0.9)
place(sprout_pop(), SPROUT, 1.0)
place(kick(), SPROUT, 0.7)
place(can_set(), SPROUT + 0.5, 0.7, -0.25)

mix = np.stack([L, R], 1)
peak = np.abs(mix).max() + 1e-9
mix = np.tanh(mix / peak * 1.12) * 0.80
f = int(0.010 * SR)
mix[:f] *= np.linspace(0, 1, f)[:, None]
f2 = int(0.08 * SR)
mix[-f2:] *= np.linspace(1, 0.7, f2)[:, None]

audio_dir = BASE / "audio"
audio_dir.mkdir(exist_ok=True)
raw = audio_dir / "short03_raw.wav"
pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2")
with wave.open(str(raw), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())

# Conservative true-peak target so AAC muxing stays <= -1.5 dBTP
target = "I=-14:TP=-2.0:LRA=14"
p = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", str(raw), "-af", f"loudnorm={target}:print_format=json", "-f", "null", "-"],
    capture_output=True, text=True,
)
js = json.loads(p.stderr[p.stderr.rindex("{"): p.stderr.rindex("}") + 1])
af = (
    f"loudnorm={target}:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
    f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,"
    f"alimiter=limit=0.7943:level=false,aresample=48000"
)
# alimiter 0.7943 ~= -2.0 dBFS hard cap before the encode
out = BASE / "public" / "audio" / "short03_master.wav"
subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out)],
    check=True,
)
print("wrote", out, "first-pass:", js["input_i"], js["input_tp"])
