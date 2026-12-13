"""
MindStick Short #04 "IT LOOKS TOO FAR." — 100% self-generated soundtrack.
Numpy synthesis only. No samples, no TTS, no licensed tracks.
New key (D minor -> F major lift), new tempo (100 BPM), plucked-string / wood / air palette —
not a copy of Short #01 (A minor phonk), #02 (E minor pulse), or #03 (F# minor mallet/drip).
Output: public/audio/short04_master.wav (48 kHz stereo).
Loudnorm target I=-14, TP=-2.0 so the AAC-muxed mp4 stays at or below -1.5 dBTP.
"""
import json, subprocess, wave
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent.parent
TL = json.loads((BASE / "src" / "short04" / "timeline.json").read_text())
SR = 48000
DUR = float(TL["duration"])
N = int(DUR * SR)
BPM = 100.0
BEAT = 60.0 / BPM
PLANT = {int(k): float(v) for k, v in TL["stepPlants"].items()}
LOOK_S = float(TL["lookUpStart"])
LOOK_E = float(TL["lookUpEnd"])
TIRED = float(TL["tiredStart"])
REVEAL = float(TL["revealStart"])
LAST = float(TL["lastStepsStart"])
ARRIVE = float(TL["arriveT"])
rng = np.random.default_rng(47)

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

# -------- instruments: wood step, soft kick, plucked string, air pad, exhale, chime --------
def kick():
    t = t_arr(0.34)
    f = 40 + 55 * np.exp(-t * 18)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(np.sin(ph) * np.exp(-t * 6.2) * 1.4) * 0.62

def wood_step(bright=0.0):
    t = t_arr(0.28)
    # mid thud (stair tread) + short wood click
    f = 90 + 40 * np.exp(-t * 30)
    thud = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18)
    click = hp(rng.standard_normal(len(t)), 1800 + bright * 800) * np.exp(-t * 55)
    body = onepole_lp(thud, 420)
    return np.tanh(body * 1.6 + click * (0.45 + 0.25 * bright)) * 0.7

def pluck(freq, d=1.15):
    # Karplus-ish: burst + decaying harmonic comb, not the short03 mallet
    t = t_arr(d)
    burst = rng.standard_normal(len(t))
    delay = max(2, int(SR / freq))
    y = np.zeros(len(t))
    for i in range(len(t)):
        y[i] = burst[i] if i < delay else 0.48 * (y[i - delay] + y[i - delay + 1 if i - delay + 1 < i else i - delay])
    y = onepole_lp(y, min(4200, freq * 8))
    env = np.minimum(1, t / 0.004) * np.exp(-t * 2.8)
    tone = np.sin(2 * np.pi * freq * t) * np.exp(-t * 3.5) * 0.35
    return np.tanh((y * 2.2 + tone) * env) * 0.9

def pad(freqs, d):
    t = t_arr(d)
    s = np.zeros_like(t)
    for i, f in enumerate(freqs):
        det = 1 + 0.002 * (i - 1)
        s += np.sin(2 * np.pi * f * det * t + i) * (0.7 / (1 + 0.2 * i))
        s += 0.18 * np.sin(2 * np.pi * f * 2.01 * det * t)
    env = np.minimum(1, t / 0.35) * np.minimum(1, (d - t) / 0.5)
    return onepole_lp(s, 1800) * env * 0.28

def air(d):
    n = bandnoise(d, 900, 2.2)
    t = t_arr(d)
    env = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
    return n * env * 0.12

def exhale(d=0.7):
    t = t_arr(d)
    n = onepole_lp(rng.standard_normal(len(t)), 700)
    env = np.minimum(1, t / 0.08) * np.exp(-t * 3.2)
    return n * env * 0.9

def chime(freq, d=2.4):
    t = t_arr(d)
    s = (
        np.sin(2 * np.pi * freq * t)
        + 0.55 * np.sin(2 * np.pi * freq * 2.003 * t) * np.exp(-t * 1.8)
        + 0.22 * np.sin(2 * np.pi * freq * 2.997 * t) * np.exp(-t * 3.2)
        + 0.12 * np.sin(2 * np.pi * freq * 4.02 * t) * np.exp(-t * 5)
    )
    env = np.minimum(1, t / 0.01) * np.exp(-t * 1.15)
    return s * env * 0.7

def shimmer(freq, d=2.6):
    t = t_arr(d)
    s = np.sin(2 * np.pi * freq * t) * np.exp(-t * 0.7)
    s += 0.4 * np.sin(2 * np.pi * freq * 2.01 * t) * np.exp(-t * 1.2)
    trem = 0.7 + 0.3 * np.sin(2 * np.pi * 5.5 * t)
    return onepole_lp(s * trem, 3500) * np.minimum(1, t / 0.02) * 0.45

def hook_hit():
    t = t_arr(0.55)
    f = 55 + 120 * np.exp(-t * 14)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 5)
    noise = hp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 16)
    return np.tanh(body * 1.4 + noise * 0.3) * 0.85

def bass(freq, d):
    t = t_arr(d)
    s = np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 3)
    env = np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.12)
    return np.tanh(s * 1.3) * env * 0.7

# -------- D minor palette, lift to F major at the reveal --------
# D3=146.83, F3=174.61, A3=220, C4=261.63, D4=293.66, F4=349.23, A4=440, C5=523.25
# F major: F3 A3 C4, then A4 C5 F5
roots_dm = [146.83, 174.61, 196.00, 220.00]  # D F G A
roots_f = [174.61, 220.00, 261.63, 349.23]   # F A C F

# constant air bed so there is never a >0.4s silence
place(air(DUR), 0.0, 1.15)

# opening pad, D minor, slightly tense
place(pad([146.83, 174.61, 220.00, 293.66], 8.5), 0.0, 1.05)
place(bass(73.42, 2.4), 0.0, 0.55)

# pulse: muted kick + offbeat tick through the climb, thinning on the look-up
t = 0.0
beat_i = 0
while t < TIRED:
    if not (LOOK_S <= t < LOOK_E):
        if beat_i % 4 == 0:
            place(kick(), t, 0.32 if t < 8 else 0.22, 0.0)
        # soft off-beat wood, not a metronome on the stairs themselves
        if beat_i % 2 == 1 and t < LANDING if (LANDING := float(TL["landingT"])) else True:
            place(bandnoise(0.05, 2200, 2) * np.exp(-t_arr(0.05) * 70), t, 0.12, 0.15)
    t += BEAT
    beat_i += 1

# climbing ostinato: plucked D minor figures, denser in the montage
# early: D F A, mid: pattern walks, late lower: tighter
climb_notes = [
    (0.2, 293.66, 0.35),
    (0.55, 349.23, 0.28),
    (1.25, 220.00, 0.32),
    (2.20, 261.63, 0.30),
    (3.20, 293.66, 0.34),
]
# after look-up, a repeating 2-bar figure until the landing
pat = [293.66, 349.23, 392.00, 349.23, 440.00, 349.23, 293.66, 261.63]
t = LOOK_E + 0.05
idx = 0
while t < TIRED - 0.3:
    f = pat[idx % len(pat)]
    g = 0.38 if t < 12 else 0.48
    place(pluck(f, 0.85), t, g, -0.12 + 0.24 * ((idx % 4) / 3))
    t += BEAT * 0.5
    idx += 1

for ts, f, g in climb_notes:
    place(pluck(f, 1.0), ts, g, -0.1)

# look-up swell (no drip, no mallet)
rd = LOOK_E - LOOK_S
tt = t_arr(rd)
look = bandnoise(rd, 1400, 1.8) * (tt / rd) + np.sin(2 * np.pi * np.cumsum(90 + 220 * (tt / rd)) / SR) * 0.12 * (tt / rd)
place(look, LOOK_S, 0.55)
place(pad([196.00, 246.94, 293.66], rd + 1.2), LOOK_S, 0.9)

# early hook + first plucks already placed
place(hook_hit(), 0.0, 1.0)

# stair footfalls at each plant
for n, ts in PLANT.items():
    bright = 0.0 if n <= 4 else (0.25 if n <= 16 else 0.7)
    g = 0.62 if n <= 4 else (0.42 if n <= 10 else (0.5 if n <= 16 else 0.7))
    pan = -0.15 if n <= 16 else 0.12
    place(wood_step(bright), ts, g, pan)
    if n >= 17:
        place(kick(), ts, 0.28)

# tired / doubt: thinner pad, low drone, exhale
place(exhale(0.85), TIRED, 0.85, -0.1)
place(pad([110.00, 146.83, 174.61], 6.2), TIRED, 0.8)
place(bass(55.00, 3.5), TIRED, 0.5)
# a second weary breath
place(exhale(0.7), TIRED + 2.4, 0.55, 0.12)

# reveal riser (starts a beat before the cut)
r_s = REVEAL - 1.6
r_d = 1.75
tt = t_arr(r_d)
riser = bandnoise(r_d, 1600, 2) * (tt / r_d) ** 2 + np.sin(2 * np.pi * np.cumsum(100 + 700 * (tt / r_d) ** 2) / SR) * 0.18 * (tt / r_d)
place(riser, r_s, 0.58)

# F major lift + chimes (not A-major shimmer stack from #03)
place(pad([174.61, 220.00, 261.63, 349.23], 8.5), REVEAL, 1.45)
place(chime(349.23, 2.6), REVEAL + 0.08, 0.7, -0.15)
place(chime(440.00, 2.4), REVEAL + 0.22, 0.6, 0.05)
place(chime(523.25, 2.8), REVEAL + 0.38, 0.5, 0.18)
place(kick(), REVEAL, 0.55)

# last three steps: hopeful plucked F-major arpeggio
last_notes = [349.23, 440.00, 523.25, 698.46]
for i, n in enumerate((17, 18, 19)):
    place(pluck(last_notes[i], 1.4), LAST + i * 2.05, 0.62, -0.1 + i * 0.1)
    place(bass(87.31, 1.6), LAST + i * 2.05, 0.4)

# arrival
place(chime(698.46, 3.2), ARRIVE, 0.75, 0.0)
place(shimmer(523.25, 3.0), ARRIVE + 0.06, 0.55, -0.15)
place(shimmer(698.46, 3.2), ARRIVE + 0.2, 0.45, 0.15)
place(shimmer(880.00, 2.8), ARRIVE + 0.36, 0.35, 0.05)
place(pad([174.61, 220.00, 261.63, 349.23, 440.00], 9.0), ARRIVE, 1.5)
place(kick(), ARRIVE, 0.5)

# a gentle pulse under the CTA so the bed never drops out
t = ARRIVE + 1.0
while t < DUR - 0.4:
    place(bass(87.31, 1.4), t, 0.32)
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
raw = audio_dir / "short04_raw.wav"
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
out = BASE / "public" / "audio" / "short04_master.wav"
subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out)],
    check=True,
)
print("wrote", out, "first-pass:", js["input_i"], js["input_tp"])
