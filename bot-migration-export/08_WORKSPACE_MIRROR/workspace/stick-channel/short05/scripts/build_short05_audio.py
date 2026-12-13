"""
MindStick Short #05 "YOU'RE CARRYING TOO MUCH." — 100% self-generated soundtrack.
Numpy synthesis only. No samples, no TTS, no licensed tracks.
New key (C minor -> Eb major lift), new tempo (88 BPM), bowed-drone / gravel / leather / stone palette —
not a copy of Short #01 (A minor phonk), #02 (E minor pulse), #03 (F# minor mallet/drip),
or #04 (D minor plucked / wood / air).
Output: public/audio/short05_master.wav (48 kHz stereo).
Loudnorm target I=-14, TP=-2.0 so the AAC-muxed mp4 stays at or below -1.5 dBTP.
"""
import json, subprocess, wave
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent.parent
TL = json.loads((BASE / "src" / "short05" / "timeline.json").read_text())
SR = 48000
DUR = float(TL["duration"])
N = int(DUR * SR)
BPM = 88.0
BEAT = 60.0 / BPM
FOOT = [float(t) for t in TL["footfalls"]]
DROPS = [float(t) for t in TL["stoneDrops"]]
COLLAPSE = float(TL["collapseStart"])
TIRED = float(TL["tiredStart"])
LOOK = float(TL["lookStart"])
DROPS_S = float(TL["dropsStart"])
STAND = float(TL["standUpStart"])
FREE = float(TL["freeWalkStart"])
BAG_DOWN = float(TL["bagDownT"])
ARRIVE = float(TL["arriveT"])
rng = np.random.default_rng(105)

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

# -------- instruments: gravel step, leather creak, bowed drone, stone thud, glass bell --------
def kick():
    t = t_arr(0.36)
    f = 38 + 50 * np.exp(-t * 16)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(np.sin(ph) * np.exp(-t * 5.8) * 1.4) * 0.62

def gravel_step(heavy=True):
    t = t_arr(0.32 if heavy else 0.22)
    f = (70 if heavy else 110) + 35 * np.exp(-t * 28)
    thud = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (14 if heavy else 18))
    grit = hp(rng.standard_normal(len(t)), 900 if heavy else 1600) * np.exp(-t * 28)
    body = onepole_lp(thud, 380)
    return np.tanh(body * (1.8 if heavy else 1.3) + grit * (0.55 if heavy else 0.28)) * 0.72

def leather_creak(d=0.28):
    t = t_arr(d)
    f = 180 + 90 * np.sin(2 * np.pi * 6 * t) + 40 * np.exp(-t * 8)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    n = hp(rng.standard_normal(len(t)), 1200) * 0.35
    env = np.minimum(1, t / 0.02) * np.exp(-t * 7)
    return onepole_lp(s * 0.55 + n, 2400) * env * 0.7

def bow(freq, d, rough=0.2):
    # Slow-attack stacked sine + a little noise rasp — not a pluck, mallet, or phonk bass
    t = t_arr(d)
    s = np.zeros_like(t)
    for i, m in enumerate((1.0, 2.003, 3.01, 4.02)):
        s += (0.7 / (1 + 0.45 * i)) * np.sin(2 * np.pi * freq * m * t + i * 0.3)
    rasp = onepole_lp(rng.standard_normal(len(t)), 800) * rough
    env = np.minimum(1, t / 0.18) * np.minimum(1, (d - t) / 0.28)
    return np.tanh((s + rasp) * 1.1) * env * 0.55

def pad(freqs, d):
    t = t_arr(d)
    s = np.zeros_like(t)
    for i, f in enumerate(freqs):
        det = 1 + 0.0018 * (i - 1)
        s += np.sin(2 * np.pi * f * det * t + i) * (0.7 / (1 + 0.2 * i))
        s += 0.14 * np.sin(2 * np.pi * f * 2.01 * det * t)
    env = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.5)
    return onepole_lp(s, 1600) * env * 0.30

def air(d):
    n = bandnoise(d, 700, 2.0)
    t = t_arr(d)
    env = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
    return n * env * 0.12

def exhale(d=0.7):
    t = t_arr(d)
    n = onepole_lp(rng.standard_normal(len(t)), 650)
    env = np.minimum(1, t / 0.08) * np.exp(-t * 3.0)
    return n * env * 0.9

def stone_thud():
    t = t_arr(0.42)
    f = 110 + 80 * np.exp(-t * 22)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 10)
    crack = hp(rng.standard_normal(len(t)), 2000) * np.exp(-t * 32)
    return np.tanh(onepole_lp(body, 500) * 1.7 + crack * 0.5) * 0.85

def glass(freq, d=2.2):
    # Inharmonic partials, closer to glass than the #04 harmonic chime
    t = t_arr(d)
    s = (
        np.sin(2 * np.pi * freq * t)
        + 0.42 * np.sin(2 * np.pi * freq * 2.51 * t) * np.exp(-t * 1.6)
        + 0.22 * np.sin(2 * np.pi * freq * 5.43 * t) * np.exp(-t * 3.4)
        + 0.12 * np.sin(2 * np.pi * freq * 8.15 * t) * np.exp(-t * 5.2)
    )
    env = np.minimum(1, t / 0.008) * np.exp(-t * 1.05)
    return s * env * 0.65

def shimmer(freq, d=2.6):
    t = t_arr(d)
    s = np.sin(2 * np.pi * freq * t) * np.exp(-t * 0.65)
    s += 0.35 * np.sin(2 * np.pi * freq * 2.51 * t) * np.exp(-t * 1.1)
    trem = 0.7 + 0.3 * np.sin(2 * np.pi * 4.8 * t)
    return onepole_lp(s * trem, 3200) * np.minimum(1, t / 0.02) * 0.42

def hook_hit():
    t = t_arr(0.6)
    f = 49 + 100 * np.exp(-t * 12)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 4.6)
    noise = hp(rng.standard_normal(len(t)), 900) * np.exp(-t * 14)
    return np.tanh(body * 1.4 + noise * 0.28) * 0.85

def bass(freq, d):
    t = t_arr(d)
    s = np.sin(2 * np.pi * freq * t) + 0.28 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 2.8)
    env = np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.14)
    return np.tanh(s * 1.25) * env * 0.7

# -------- C minor palette, lift to Eb major at the free walk --------
# C3=130.81, Eb3=155.56, G3=196.00, Bb3=233.08, C4=261.63, Eb4=311.13, G4=392.00, Bb4=466.16
# Eb major: Eb3 G3 Bb3, then G4 Bb4 Eb5

# constant air bed so there is never a >0.4s silence
place(air(DUR), 0.0, 1.15)

# opening pad, C minor, slightly tense and heavy
place(pad([130.81, 155.56, 196.00, 233.08], 10.0), 0.0, 1.1)
place(bow(130.81, 6.5, 0.28), 0.15, 0.7, -0.08)
place(bass(65.41, 2.6), 0.0, 0.6)
place(hook_hit(), 0.0, 1.0)

# slow bowed ostinato under the heavy walk (half notes, not a plucked arpeggio)
walk_notes = [196.00, 233.08, 196.00, 174.61, 155.56, 196.00, 233.08, 261.63]
t = 0.4
idx = 0
while t < TIRED - 0.4:
    f = walk_notes[idx % len(walk_notes)]
    g = 0.42 if t < 8 else 0.50
    place(bow(f, 1.5, 0.18), t, g, -0.12 + 0.2 * ((idx % 4) / 3))
    t += BEAT * 2
    idx += 1

# sparse low pulse, thinning as the figure tires
t = 0.0
beat_i = 0
while t < TIRED:
    if beat_i % 4 == 0:
        place(kick(), t, 0.28 if t < 8 else 0.18, 0.0)
    t += BEAT
    beat_i += 1

# heavy footfalls + leather creak of the bag
for i, ts in enumerate(FOOT):
    if ts < FREE:
        place(gravel_step(True), ts, 0.70 if ts < COLLAPSE else 0.55, -0.08 + 0.04 * (i % 3))
        place(leather_creak(0.30), ts + 0.04, 0.42, 0.12)
    else:
        place(gravel_step(False), ts, 0.45, -0.05 + 0.04 * (i % 3))

# collapse / doubt
place(exhale(0.9), TIRED, 0.9, -0.1)
place(pad([98.00, 130.81, 155.56], 6.5), TIRED, 0.85)
place(bass(49.00, 3.6), TIRED, 0.55)
place(bow(98.00, 4.8, 0.3), TIRED + 0.2, 0.55)
place(exhale(0.7), TIRED + 2.5, 0.55, 0.12)

# rummage / look inside
place(leather_creak(0.45), LOOK, 0.6, -0.1)
place(leather_creak(0.4), LOOK + 0.55, 0.45, 0.15)
place(bandnoise(0.35, 1400, 2) * np.exp(-t_arr(0.35) * 8), LOOK + 0.2, 0.3)

# each stone: a short dark bow, then the thud, glass gets brighter as the bag lightens
glass_notes = [311.13, 392.00, 466.16, 622.25, 783.99]  # Eb4 G4 Bb4 Eb5 G5
for i, ts in enumerate(DROPS):
    place(bow(196.00 + i * 20, 0.9, 0.15), ts - 0.55, 0.4, -0.1)
    place(stone_thud(), ts, 0.72 + i * 0.05, -0.15 + i * 0.07)
    place(kick(), ts, 0.22)
    place(glass(glass_notes[i], 1.8 + i * 0.15), ts + 0.04, 0.35 + i * 0.08, -0.12 + i * 0.06)

# bag set down
place(leather_creak(0.4), BAG_DOWN, 0.55, -0.08)
place(gravel_step(True), BAG_DOWN + 0.05, 0.35)

# free-walk lift: C minor resolves to Eb major
r_s = FREE - 1.4
r_d = 1.55
tt = t_arr(r_d)
riser = bandnoise(r_d, 1500, 2) * (tt / r_d) ** 2 + np.sin(2 * np.pi * np.cumsum(90 + 620 * (tt / r_d) ** 2) / SR) * 0.16 * (tt / r_d)
place(riser, r_s, 0.52)

place(pad([155.56, 196.00, 233.08, 311.13], 9.0), FREE, 1.45)
place(glass(311.13, 2.6), FREE + 0.06, 0.65, -0.15)
place(glass(392.00, 2.4), FREE + 0.20, 0.55, 0.05)
place(glass(466.16, 2.8), FREE + 0.36, 0.45, 0.18)
place(bow(155.56, 4.5, 0.1), FREE + 0.1, 0.55)
place(kick(), FREE, 0.5)

# arrival / CTA bed
place(glass(622.25, 3.0), ARRIVE, 0.7, 0.0)
place(shimmer(466.16, 3.0), ARRIVE + 0.08, 0.5, -0.15)
place(shimmer(622.25, 3.2), ARRIVE + 0.22, 0.4, 0.15)
place(shimmer(783.99, 2.8), ARRIVE + 0.38, 0.32, 0.05)
place(pad([155.56, 196.00, 233.08, 311.13, 392.00], 8.5), ARRIVE, 1.5)
place(kick(), ARRIVE, 0.45)

t = ARRIVE + 1.0
while t < DUR - 0.4:
    place(bass(77.78, 1.5), t, 0.32)
    t += BEAT * 4

mix = np.stack([L, R], 1)
peak = np.abs(mix).max() + 1e-9
mix = np.tanh(mix / peak * 1.12) * 0.80
f = int(0.010 * SR)
mix[:f] *= np.linspace(0, 1, f)[:, None]
f2 = int(0.08 * SR)
mix[-f2:] *= np.linspace(1, 0.7, f2)[:, None]

audio_dir = BASE / "audio"
audio_dir.mkdir(exist_ok=True)
raw = audio_dir / "short05_raw.wav"
pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2")
with wave.open(str(raw), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())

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
out = BASE / "public" / "audio" / "short05_master.wav"
out.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out)],
    check=True,
)
print("wrote", out, "first-pass:", js["input_i"], js["input_tp"])
