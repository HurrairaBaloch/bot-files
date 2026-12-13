"""
MindStick Short #09 "YOU CAN'T SEE THE WAY." — 100% self-generated soundtrack.
Numpy/scipy synthesis only. No samples, no TTS, no licensed tracks.
New key (A minor -> C major lift, transposed +2 semitones vs #08), new tempo (84 BPM),
kalimba / frame drum / bowed drone / foggy air / rock-thud / lantern-ignite palette.
Output: public/audio/short09_master.wav (48 kHz stereo), loudnormed to I=-14, TP=-2.0.
Cue times come from src/short09/timeline.json (+ sim.ts walk/footfall rule).
"""
import json, math, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import lfilter

BASE = Path(__file__).resolve().parent.parent
TL = json.loads((BASE / "src" / "short09" / "timeline.json").read_text())
SR = 48000
DUR = float(TL["duration"])
N = int(DUR * SR)
BPM = 84.0
BEAT = 60.0 / BPM
WALK_W = 6.6
PUSH_W = 5.6
TRIES = [float(x) for x in TL["tries"]]
JERK = float(TL["jerkDur"])
BACK = [float(x) for x in TL["backEnds"]]
SLUMP_END = float(TL["slumpEnd"])
INSPECT_END = float(TL["inspectEnd"])
SNAP = float(TL["snap"])
WALK_FREE_END = float(TL["walkFreeEnd"])
ARMS_END = float(TL["armsUpEnd"])
CTA = float(TL["ctaStart"])
BUB = TL["bubble"]
rng = np.random.default_rng(109)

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
def frame_drum(heavy=True):
    t = t_arr(0.45)
    f = (70 if heavy else 110) + 50 * np.exp(-t * 30)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (8 if heavy else 13))
    skin = bp = hp(lp(noise(len(t)), 2500), 300) * np.exp(-t * 35) * 0.35
    return np.tanh((body + skin) * 1.6) * 0.7

def step(first=False):
    t = t_arr(0.18)
    thud = np.sin(2 * np.pi * np.cumsum(90 + 40 * np.exp(-t * 30)) / SR) * np.exp(-t * 22)
    grit = hp(noise(len(t)), 2200) * np.exp(-t * 40)
    return np.tanh(lp(thud, 400) * 1.5 + grit * 0.3) * 0.6

def kalimba(freq, d=1.6):
    t = t_arr(d)
    s = (np.sin(2 * np.pi * freq * t) * np.exp(-t * 3.2)
         + 0.35 * np.sin(2 * np.pi * freq * 5.95 * t) * np.exp(-t * 18)
         + 0.15 * np.sin(2 * np.pi * freq * 2.01 * t) * np.exp(-t * 6))
    click = hp(noise(len(t)), 3500) * np.exp(-t * 120) * 0.2
    return (s + click) * np.minimum(1, t / 0.002) * 0.55

def drone(freq, d, bright=900):
    t = t_arr(d)
    ph = 2 * np.pi * freq * t + 0.4 * np.sin(2 * np.pi * 4.6 * t) * 0.02
    saw = sum(((-1) ** (k + 1)) * np.sin(k * ph) / k for k in range(1, 9))
    env = np.minimum(1, t / 0.7) * np.minimum(1, (d - t) / 0.8)
    return lp(lp(saw, bright), bright) * env * 0.33

def pad(freqs, d, bright=1500):
    t = t_arr(d)
    s = np.zeros_like(t)
    for i, f in enumerate(freqs):
        det = 1 + 0.0025 * (i - 1)
        s += np.sin(2 * np.pi * f * det * t + i) * (0.7 / (1 + 0.2 * i))
        s += 0.1 * np.sin(2 * np.pi * f * 2.0 * det * t)
    env = np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.7)
    return lp(s, bright) * env * 0.28

def sub(freq, d):
    t = t_arr(d)
    s = np.sin(2 * np.pi * freq * t)
    env = np.minimum(1, t / 0.04) * np.minimum(1, (d - t) / 0.2)
    return np.tanh(s * 1.2) * env * 0.7

def air(d):
    t = t_arr(d)
    env = np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)
    return bandnoise(d, 600, 2.0) * env * 0.1

def creak(d=0.45):
    """Rope going taut: rough stick-slip squeak."""
    t = t_arr(d)
    f = 240 + 140 * np.sin(np.pi * t / d)
    pulses = (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.6).astype(float)
    s = lp(pulses, 1800) * np.sin(np.pi * t / d) ** 0.7
    return hp(s, 150) * 0.5

def yank():
    t = t_arr(0.5)
    f = 60 + 70 * np.exp(-t * 18)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    return np.tanh(body * 1.8 + hp(noise(len(t)), 600) * np.exp(-t * 25) * 0.4) * 0.8

def twang(freq=95, d=1.0):
    t = t_arr(d)
    f = freq * (1 + 0.06 * np.exp(-t * 8))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR)
    return s * np.exp(-t * 5) * 0.5

def snap_crack():
    t = t_arr(0.35)
    crack = hp(noise(len(t)), 1500) * np.exp(-t * 60)
    thump = np.sin(2 * np.pi * np.cumsum(55 + 120 * np.exp(-t * 25)) / SR) * np.exp(-t * 9)
    return np.tanh(crack * 1.6 + thump * 1.2) * 0.9

def sparkle(base=1568.0, n=8, d=1.2):
    out = np.zeros(int(d * SR) + int(0.6 * SR))
    for i in range(n):
        f = base * (2 ** (rng.integers(0, 12) / 12))
        s = kalimba(f, 0.6) * (0.6 - 0.05 * i)
        i0 = int(i * d / n * SR)
        out[i0:i0 + len(s)] += s[:len(out) - i0]
    return out

def exhale(d=0.8):
    t = t_arr(d)
    return lp(noise(len(t)), 600) * np.minimum(1, t / 0.08) * np.exp(-t * 3.0) * 0.9

def hook_hit():
    t = t_arr(0.7)
    f = 44 + 90 * np.exp(-t * 11)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.2)
    return np.tanh(body * 1.4 + hp(noise(len(t)), 900) * np.exp(-t * 16) * 0.22) * 0.85

def bubble_pop():
    t = t_arr(0.1)
    return np.sin(2 * np.pi * (300 + 700 * t / 0.1) * t) * np.exp(-t * 55) * 0.35

# ---------- notes: G minor (G Bb D) -> Bb major (Bb D F) ----------
G2, Bb2, D3, Eb3, F3, G3, Bb3, C4, D4, Eb4, F4 = 82.41, 98.0, 123.47, 130.81, 146.83, 164.81, 196.0, 220.0, 246.94, 261.63, 293.66
G4, A4, Bb4, C5, D5, Eb5, F5, G5, Bb5 = 329.63, 369.99, 392.0, 440.0, 493.88, 523.25, 587.33, 659.25, 783.99
TR = 2 ** (2 / 12)  # +2 semitones: new key vs #08
G2, Bb2, D3, Eb3, F3, G3, Bb3, C4, D4, Eb4, F4 = [x * TR for x in (G2, Bb2, D3, Eb3, F3, G3, Bb3, C4, D4, Eb4, F4)]
G4, A4, Bb4, C5, D5, Eb5, F5, G5, Bb5 = [x * TR for x in (G4, A4, Bb4, C5, D5, Eb5, F5, G5, Bb5)]

def whoosh(d=1.2, peak=0.4):
    """Wind gust: band noise whose cutoff sweeps up then down."""
    t = t_arr(d)
    x = noise(len(t))
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    y = hp(lp(x, 900), 120) * env
    y2 = hp(lp(x, 2600), 800) * env * 0.4
    return (y + y2) * 1.4

place(air(DUR), 0.0, 1.4)
place(hook_hit(), 0.0, 1.0)
place(sub(G2 / 2 * 2, 2.5), 0.0, 0.55)
place(drone(G2, 17.5), 0.0, 0.8)
place(pad([G3, Bb3, D4], 12.0), 0.0, 0.9)

# pulse + kalimba ostinato while pacing (G minor)
ost = [G4, Bb4, D5, Bb4, A4, Bb4, G4, D4]
t = 0.0; bi = 0
while t < SLUMP_END - 1.0:
    if bi % 4 == 0:
        place(frame_drum(True), t, 0.32 if t < 11 else 0.18)
    elif bi % 4 == 2 and t < TRIES[2]:
        place(frame_drum(False), t, 0.14, 0.1)
    if t < TRIES[2] + 1.0:
        place(kalimba(ost[bi % 8]), t, 0.26, -0.25 + 0.5 * ((bi % 3) / 2))
    t += BEAT / 2 if False else BEAT
    bi += 1

def steps(t0, t1, w, g):
    k = 0
    while True:
        ts = t0 + (math.pi / 2 + k * math.pi) / w
        if ts >= t1:
            break
        place(step(), ts, g, -0.06 + 0.05 * (k % 3))
        k += 1
steps(0.0, TRIES[0], WALK_W, 0.5)
steps(TRIES[0] + JERK, TRIES[1], PUSH_W, 0.35)
steps(TRIES[1] + JERK, TRIES[2], PUSH_W, 0.35)

for i, tr in enumerate(TRIES):
    place(yank(), tr, 0.8)
    place(frame_drum(True), tr, 0.35)
    for m in range(3):
        place(step(), tr + 0.15 + 0.18 * m, 0.35, -0.1)
    place(twang(90 + 6 * i, 0.9), tr, 0.25, -0.2)
    place(exhale(0.6), tr + 0.15, 0.4, 0.1)

# slump: darker chord, "I can't leave"
place(pad([Eb3, G3, Bb3, D4], 6.5), TRIES[2] + 0.6, 0.95)
place(sub(Eb3 / 2, 4.0), TRIES[2] + 0.6, 0.5)
place(exhale(0.9), TRIES[2] + 0.8, 0.8, -0.1)
place(bubble_pop(), BUB["s"], 0.3)
place(kalimba(D5, 2.0), BUB["s"] + 0.1, 0.25)
place(kalimba(Bb4, 2.0), BUB["s"] + 0.9, 0.22)
place(pad([G3, Bb3, D4, F4], 5.5), 15.0, 0.85)

# inspect: curious high kalimba figure, close-up shimmer
for i, f in enumerate([D5, F5, G5, F5, D5, C5, Bb4, D5]):
    place(kalimba(f, 1.4), SLUMP_END + 0.4 + i * BEAT * 0.75, 0.22, -0.3 + 0.08 * i)
place(pad([Bb2 * 2, D4, F4, A4], 5.8), SLUMP_END, 0.7)
place(sparkle(2093.0, 5, 0.8), float(TL["ignite"]), 0.24)
place(kalimba(G5, 2.4), float(TL["ignite"]) + 0.05, 0.3)
place(bandnoise(0.5, 2500, 1.5) * np.exp(-t_arr(0.5) * 9), float(TL["ignite"]) - 0.05, 0.25)  # match strike
place(step(), float(TL["pickup"]), 0.3)  # lantern lifted

# the big pull: riser + taut creaks + heartbeat drum
rs = INSPECT_END
dur = SNAP - rs
tt = t_arr(dur)
riser = bandnoise(dur, 1500, 2) * (tt / dur) ** 2 + np.sin(2 * np.pi * np.cumsum(90 + 500 * (tt / dur) ** 2) / SR) * 0.16 * (tt / dur)
place(riser, rs, 0.55)
place(whoosh(2.2, 0.3), rs + 0.1, 0.25, 0.0)
t = rs
while t < SNAP - 0.1:
    place(frame_drum(True), t, 0.28)
    t += BEAT * 0.75
place(drone(G2, dur + 0.2), rs, 0.7)

# SNAP -> Bb major lift
place(snap_crack(), SNAP, 0.8)
place(twang(140, 1.2), SNAP, 0.4, 0.2)
place(sparkle(1568.0, 8, 1.0), SNAP + 0.05, 0.3)
place(sub(Bb2 / 2, 4.0), SNAP, 0.6)
place(pad([Bb2, D3, F3, Bb3, D4], 11.5), SNAP, 1.3)
place(pad([Eb3, G3, Bb3, D4], 6.5), SNAP + 11.0, 1.1)
place(pad([Bb2, D3, F3, Bb3, D4, F4], 8.5), CTA - 2.0, 1.1)

steps(SNAP, WALK_FREE_END, WALK_W, 0.42)

# free walk groove: drum + bright kalimba melody, Bb major
mel = [Bb4, D5, F5, D5, C5, D5, Bb4, F4, G4, Bb4, C5, D5, F5, D5, C5, Bb4]
t = SNAP + BEAT; bi = 0
while t < DUR - 0.5:
    if bi % 4 == 0:
        place(frame_drum(True), t, 0.28)
    elif bi % 4 == 2:
        place(frame_drum(False), t, 0.13, 0.15)
    place(kalimba(mel[bi % len(mel)], 1.5), t, 0.22, -0.3 + 0.6 * ((bi % 5) / 4))
    t += BEAT
    bi += 1

# arms up: bright lift
place(sparkle(2349.0, 6, 1.0), WALK_FREE_END + 0.6, 0.18)
place(kalimba(F5, 2.2), WALK_FREE_END + 0.9, 0.3)
place(kalimba(Bb5, 2.4), WALK_FREE_END + 1.2, 0.26)

# CTA: resolved chord + drum
place(frame_drum(True), CTA, 0.45)
place(kalimba(Bb4, 2.5), CTA, 0.4, -0.1)
place(kalimba(D5, 2.5), CTA + 0.08, 0.35, 0.1)
place(kalimba(F5, 2.5), CTA + 0.16, 0.32)
place(sub(Bb2 / 2, 5.0), CTA, 0.45)

mix = np.stack([L, R], 1)
peak = np.abs(mix).max() + 1e-9
mix = np.tanh(mix / peak * 1.12) * 0.80
f = int(0.010 * SR)
mix[:f] *= np.linspace(0, 1, f)[:, None]
f2 = int(0.08 * SR)
mix[-f2:] *= np.linspace(1, 0.7, f2)[:, None]

audio_dir = BASE / "audio"
audio_dir.mkdir(exist_ok=True)
raw = audio_dir / "short09_raw.wav"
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
out = BASE / "public" / "audio" / "short09_master.wav"
out.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out)], check=True)
print("wrote", out, "first-pass:", js["input_i"], js["input_tp"])
