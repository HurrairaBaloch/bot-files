"""
MindStick Short #02 "ONE STRIKE DOES NOTHING." — 100% self-generated soundtrack.
Synthesised with numpy only (oscillators, noise, envelopes, filters).
No samples, no loops, no third-party recordings, no TTS.
New key (E minor), new tempo (96 BPM), no phonk cowbell — not a copy of Short #01.
Output: public/audio/short02_master.wav (48 kHz stereo, ~-14 LUFS / -1.5 dBTP).
"""
import json, subprocess, wave
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent.parent
TL = json.loads((BASE / "src" / "short02" / "timeline.json").read_text())
SR = 48000
DUR = float(TL["duration"])
N = int(DUR * SR)
BPM = 96.0
BEAT = 60.0 / BPM
STRIKES = [float(x) for x in TL["strikes"]]
FINAL_T = float(TL["finalT"])
LOOK_END = float(TL["lookEnd"])
rng = np.random.default_rng(21)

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

# ---------------- instruments (new palette vs short01) ----------------
def kick():
    t = t_arr(0.42)
    f = 38 + 90 * np.exp(-t * 24)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 5.8)
    click = rng.standard_normal(len(t)) * np.exp(-t * 260) * 0.18
    return np.tanh((body + click) * 1.7)

def tom(freq=90.0, d=0.32):
    t = t_arr(d)
    f = freq * (1 + 0.8 * np.exp(-t * 20))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(np.sin(ph) * np.exp(-t * 7) * 1.4) * 0.55

def hat(open_=False):
    d = 0.16 if open_ else 0.045
    t = t_arr(d)
    return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * (12 if open_ else 80)) * 0.42

def snare():
    t = t_arr(0.22)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 18)
    n = hp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 16)
    return np.tanh((tone * 0.35 + n) * 1.6) * 0.7

def bass(freq, d):
    t = t_arr(d)
    f = freq * (1 + 0.35 * np.exp(-t * 22))
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.minimum(1, t / 0.008) * np.exp(-t * 1.6)
    return np.tanh(np.sin(ph) * env * 2.0) * 0.75

def pad(freqs, d):
    t = t_arr(d)
    s = sum(
        np.sin(2 * np.pi * f * t + i * 0.4) + 0.4 * np.sin(2 * np.pi * f * 1.005 * t)
        for i, f in enumerate(freqs)
    )
    env = np.minimum(1, t / 0.8) * np.minimum(1, (d - t) / 0.7)
    return onepole_lp(s, 1400) * env * 0.11

def pluck(freq, d=0.35):
    # muted plucked fifth — not a cowbell
    t = t_arr(d)
    s = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 1.5 * t)
    env = np.minimum(1, t / 0.004) * np.exp(-t * 10)
    return onepole_lp(s, 2200) * env * 0.45

def shimmer(freq, d=2.4):
    t = t_arr(d)
    s = (
        np.sin(2 * np.pi * freq * t)
        + 0.4 * np.sin(2 * np.pi * freq * 2.01 * t) * np.exp(-t * 2.2)
        + 0.2 * np.sin(2 * np.pi * freq * 3.01 * t) * np.exp(-t * 3.5)
    )
    return s * np.exp(-t * 1.6) * 0.32

def stone_hit(pitch=1.0):
    t = t_arr(0.28)
    body = np.sin(2 * np.pi * 140 * pitch * t) * np.exp(-t * 28)
    mid = np.sin(2 * np.pi * 410 * pitch * t) * np.exp(-t * 40)
    grit = bandnoise(0.28, 1800, 2.2) * np.exp(-t * 22)
    return np.tanh((body + 0.55 * mid + 0.7 * grit) * 1.8) * 0.7

def whoosh(d=0.22, up=True):
    t = t_arr(d)
    env = np.sin(np.pi * t / d) ** 2
    return bandnoise(d, 2000 if up else 900, 3) * env * 0.55

def hairline():
    t = t_arr(0.45)
    s = bandnoise(0.45, 4000, 3) * np.exp(-t * 16) + np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 20) * 0.2
    return np.tanh(s * 1.6) * 0.55

def crack_grow():
    t = t_arr(0.4)
    s = bandnoise(0.4, 2800, 2.6) * np.exp(-t * 12) + bandnoise(0.4, 700, 1.8) * np.exp(-t * 7) * 0.5
    return np.tanh(s * 1.8) * 0.65

def rock_break():
    t = t_arr(2.8)
    f = 28 + 70 * np.exp(-t * 5)
    rumble = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.3)
    split = bandnoise(2.8, 2200, 3) * np.exp(-t * 4.5)
    gravel = bandnoise(2.8, 600, 2) * np.exp(-t * 2.4) * 0.7
    return np.tanh((rumble * 0.9 + split * 0.7 + gravel) * 1.7) * 0.95

def step():
    t = t_arr(0.12)
    s = bandnoise(0.12, 400, 2) * np.exp(-t * 30) + np.sin(2 * np.pi * 80 * t) * np.exp(-t * 40) * 0.4
    return s * 0.45

def hammer_drop():
    t = t_arr(0.5)
    clink = np.sin(2 * np.pi * 620 * t) * np.exp(-t * 18) + np.sin(2 * np.pi * 980 * t) * np.exp(-t * 24) * 0.5
    thud = bandnoise(0.5, 500, 2) * np.exp(-t * 14)
    return np.tanh((clink * 0.6 + thud) * 1.5) * 0.6

def hook_hit():
    t = t_arr(0.7)
    k = kick()
    grit = bandnoise(0.7, 2400, 2) * np.exp(-t * 7)
    return np.pad(k, (0, max(0, len(t) - len(k))))[: len(t)] * 1.1 + grit * 0.3

# ---------------- music arrangement ----------------
# E minor: Em - C - G - D  (dark, then a lift into the last phrase)
# E2=82.41, C2=65.41, G2=98.00, D2=73.42
ROOTS = [82.41, 65.41, 98.00, 73.42]
CHORDS = [
    [164.81, 196.00, 246.94],   # E3 G3 B3
    [130.81, 164.81, 196.00],   # C3 E3 G3
    [196.00, 246.94, 293.66],   # G3 B3 D4
    [146.83, 185.00, 220.00],   # D3 F#3 A3
]
# sparse plucked ostinato (16th slots per bar)
PLUCKS = {0: 329.63, 6: 246.94, 10: 196.00, 12: 293.66}  # E4 B3 G3 D4

BREATH_S = FINAL_T - 1.55
BREATH_E = FINAL_T

bar = 4 * BEAT
nbars = int(np.ceil(DUR / bar)) + 1
K, SN, H, HO, TM = kick(), snare(), hat(), hat(True), tom()

for b in range(nbars):
    t0 = b * bar
    chord = b % 4
    montage = t0 >= 11.4
    late = t0 >= 28.0
    outro = t0 >= FINAL_T
    in_breath = (t0 + bar > BREATH_S) and (t0 < BREATH_E)

    place(pad(CHORDS[chord], bar + 0.5), t0 - 0.15, 1.15 if outro else (0.7 if t0 < 8 else 1.0))

    for s16 in range(16):
        ts = t0 + s16 * BEAT / 4
        if ts >= DUR:
            break
        if BREATH_S <= ts < BREATH_E:
            continue
        # pulse: kick on 1 and 3 early; denser in the montage; half-time after the break
        if outro:
            if s16 == 0:
                place(K, ts, 0.55)
            if s16 == 8:
                place(TM, ts, 0.3, 0.1)
            continue
        if s16 in (0, 8) or (montage and s16 in (4, 12)) or (late and s16 in (6, 14)):
            place(K, ts, 0.72 if late else (0.62 if montage else 0.48))
        if s16 in (4, 12) and montage:
            place(SN, ts, 0.40 if late else 0.28, 0.08)
        if s16 % 2 == 0:
            place(HO if (s16 % 8 == 6 and montage) else H, ts, 0.20 if late else (0.14 if montage else 0.08), 0.35)
        if montage and s16 in PLUCKS and not outro:
            freq = PLUCKS[s16]
            if chord in (1, 3):
                freq *= 0.75
            place(pluck(freq), ts, 0.28 if late else 0.2, -0.2)
        if s16 in (0, 8) and ts >= 0:
            place(bass(ROOTS[chord], BEAT * (2.2 if outro else 1.6)), ts, 0.8 if late else 0.58)

# frame-0 hook energy
place(hook_hit(), 0.0, 1.0)

# riser into the last strike (music is ducked in this window above)
rd = BREATH_E - BREATH_S
t = t_arr(rd)
riser = bandnoise(rd, 2200, 2) * (t / rd) ** 2 + np.sin(2 * np.pi * np.cumsum(160 + 1100 * (t / rd) ** 2) / SR) * 0.18 * (t / rd)
place(riser, BREATH_S, 0.55)

# resolve shimmer after the break (descending fifths, not short01's rising arpeggio)
for i, f in enumerate([659.25, 493.88, 329.63, 246.94]):  # E5 B4 E4 B3
    place(shimmer(f, 2.6), FINAL_T + 0.05 + i * 0.18, 0.55 - i * 0.06, -0.15 + i * 0.1)
place(pad([164.81, 196.00, 246.94, 329.63], 6.0), FINAL_T, 1.35)

# ---------------- SFX from the locked timeline ----------------
def windup_dur(i):
    t = STRIKES[i]
    prev = LOOK_END if i == 0 else STRIKES[i - 1]
    gap = t - prev
    if i == 99:
        return 1.55
    if i < 3:
        return min(1.15, max(0.7, gap - 0.45))
    return max(0.08, min(0.72, gap * 0.72))

for ft in (0.12, 0.42, 0.72, 1.02, 1.32, 1.62, 1.92):
    place(step(), ft, 0.55, -0.15)

for i, ts in enumerate(STRIKES):
    n = i + 1
    wu = windup_dur(i)
    t_down = 0.16 if wu > 0.3 else min(0.12, wu * 0.55)
    if n <= 3 or n >= 86:
        place(whoosh(0.20 if n < 100 else 0.32, True), ts - t_down, 0.7 if n == 100 else 0.45)
    pitch = 1.0 + 0.04 * ((n % 7) - 3)
    if n >= 86:
        pitch *= 0.92
    if n == 100:
        pitch = 0.78
    g = 0.95 if n == 100 else (0.7 if n <= 3 or n >= 86 else 0.42)
    place(stone_hit(pitch), ts, g, 0.12)
    if n % 5 == 0 and 8 <= n <= 85:
        place(stone_hit(pitch * 0.9) * 0.4, ts, 0.25)

place(hairline(), STRIKES[69], 0.85, 0.05)
for n in (86, 90, 94, 99):
    place(crack_grow(), STRIKES[n - 1] + 0.02, 0.7)
place(rock_break(), FINAL_T, 1.0)
place(kick() * 1.1, FINAL_T, 0.9)
place(hammer_drop(), FINAL_T + 0.28, 0.8, -0.25)

# soft edges, no hard cut into a loop (ending holds, it does not rewind)
mix = np.stack([L, R], 1)
peak = np.abs(mix).max() + 1e-9
mix = np.tanh(mix / peak * 1.15) * 0.82
f = int(0.010 * SR)
ramp = np.linspace(0, 1, f)
mix[:f] *= ramp[:, None]
# very short tail fade so the last frame isn't a click; keep energy in the CTA hold
f2 = int(0.08 * SR)
mix[-f2:] *= np.linspace(1, 0.72, f2)[:, None]

audio_dir = BASE / "audio"
audio_dir.mkdir(exist_ok=True)
raw = audio_dir / "short02_raw.wav"
pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2")
with wave.open(str(raw), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())

target = "I=-14:TP=-1.5:LRA=14"
p = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", str(raw), "-af", f"loudnorm={target}:print_format=json", "-f", "null", "-"],
    capture_output=True,
    text=True,
)
js = json.loads(p.stderr[p.stderr.rindex("{"): p.stderr.rindex("}") + 1])
af = (
    f"loudnorm={target}:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
    f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000"
)
out = BASE / "public" / "audio" / "short02_master.wav"
subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out)],
    check=True,
)
print("wrote", out, "first-pass:", js["input_i"], js["input_tp"])
