"""
MindStick Short #01 "WHO CROSSES THE GAP?" — 100% self-generated soundtrack.
Every sound here is synthesised from scratch with numpy (sine/square/noise oscillators,
envelopes, filters). No samples, no loops, no third-party recordings, no TTS.
Timing of SFX comes from audio/events.json, exported from the video timeline (src/short01/sim.ts)
via scripts/export_events.ts, so hits land on the exact frames.
Output: public/audio/short01_master.wav (48 kHz stereo, loudness-normalised to about -14 LUFS / -1.5 dBTP).
"""
import json, subprocess
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent.parent
EV = json.loads((BASE / "audio" / "events.json").read_text())
SR = 48000
DUR = float(EV["duration"])
N = int(DUR * SR)
BPM = 105.0
BEAT = 60.0 / BPM
rng = np.random.default_rng(7)

L = np.zeros(N); R = np.zeros(N)

def t_arr(d): return np.arange(int(d * SR)) / SR

def place(sig, start, gain=1.0, pan=0.0):
    i0 = int(round(start * SR))
    if i0 >= N: return
    if i0 < 0:
        sig = sig[-i0:]; i0 = 0
    n = min(len(sig), N - i0)
    gl = gain * np.sqrt(0.5 * (1 - pan)); gr = gain * np.sqrt(0.5 * (1 + pan))
    L[i0:i0+n] += sig[:n] * gl * 1.414; R[i0:i0+n] += sig[:n] * gr * 1.414

def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)):
        s = (1 - a) * x[i] + a * s; y[i] = s
    return y

def hp(x, fc): return x - onepole_lp(x, fc)

def bandnoise(d, fc, q=4.0):
    n = rng.standard_normal(int(d * SR))
    return hp(onepole_lp(n, fc * 1.3), fc / 1.3) * q

# ---------------- instruments ----------------
def kick():
    t = t_arr(0.45)
    f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 6.5)
    click = rng.standard_normal(len(t)) * np.exp(-t * 300) * 0.25
    return np.tanh((body + click) * 1.8)

def clap():
    t = t_arr(0.25)
    n = rng.standard_normal(len(t))
    env = np.exp(-t * 22) * (1 + 0.6 * (np.sin(2*np.pi*90*t) > 0) * np.exp(-t * 60))
    return hp(n, 900) * env * 0.8

def hat(open_=False):
    d = 0.18 if open_ else 0.05
    t = t_arr(d)
    return hp(rng.standard_normal(len(t)), 6000) * np.exp(-t * (14 if open_ else 70)) * 0.5

def cowbell(freq, d=0.28):
    # classic 808-style: two detuned square waves through a bandpass-ish shaping
    t = t_arr(d)
    sq = np.sign(np.sin(2*np.pi*freq*t)) + np.sign(np.sin(2*np.pi*freq*1.48*t))
    sig = hp(onepole_lp(sq, 2600), 500) * np.exp(-t * 9)
    return np.tanh(sig * 1.2) * 0.5

def bass808(freq, d):
    t = t_arr(d)
    f = freq * (1 + 0.6 * np.exp(-t * 30))
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.minimum(1, t / 0.005) * np.exp(-t * 1.2)
    return np.tanh(np.sin(ph) * env * 2.2) * 0.8

def pad(freqs, d):
    t = t_arr(d)
    s = sum(np.sin(2*np.pi*f*t + i) + 0.5*np.sin(2*np.pi*f*1.003*t) for i, f in enumerate(freqs))
    env = np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)
    return onepole_lp(s, 1800) * env * 0.12

def bell(freq, d=1.8):
    t = t_arr(d)
    s = np.sin(2*np.pi*freq*t) + 0.5*np.sin(2*np.pi*freq*2.76*t)*np.exp(-t*3) + 0.3*np.sin(2*np.pi*freq*5.4*t)*np.exp(-t*6)
    return s * np.exp(-t * 2.2) * 0.4

# ---------------- music arrangement ----------------
# A minor: Am - F - C - G (one chord per bar of 4 beats)
ROOTS = [55.0, 43.65, 65.41, 49.0]
CHORDS = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]
# phonk-style cowbell riff (per bar, 16th positions -> note)
RIFF = {0: 880, 3: 880, 6: 784, 8: 659, 10: 698, 12: 659, 14: 587}

DROP_S, DROP_E = EV["scJump"] + 0.15, EV["scImpact"]   # music drops out while Shortcut is in the air
RISER_S, ARRIVE = EV["lastLaid"], EV["arrive"]
FINAL_Q = 43.4

bar = 4 * BEAT
nbars = int(np.ceil(DUR / bar)) + 1
K, C, H, HO = kick(), clap(), hat(), hat(True)
for b in range(nbars):
    t0 = b * bar
    chord = b % 4
    sect_full = t0 >= DROP_E - 0.01
    outro = t0 >= ARRIVE - 0.2
    # pad always (dark bed)
    place(pad(CHORDS[chord], bar + 0.4), t0 - 0.2, 0.9 if not outro else 1.2)
    for s16 in range(16):
        ts = t0 + s16 * BEAT / 4
        if ts >= DUR: break
        if DROP_S <= ts < DROP_E: continue
        if RISER_S + 0.6 <= ts < ARRIVE: continue  # breath before the arrival hit
        # tamborzao-ish kick pattern
        if s16 in (0, 3, 6, 10) or (sect_full and s16 in (13,)):
            place(K, ts, 0.8 if sect_full else 0.65)
        if s16 in (4, 12):
            place(C, ts, 0.55 if sect_full else 0.35, 0.05)
        if s16 % 2 == 0:
            place(HO if s16 % 8 == 6 else H, ts, 0.22 if sect_full else 0.14, 0.3)
        if (sect_full or t0 >= 2 * bar) and s16 in RIFF and not (outro and b % 2):
            place(cowbell(RIFF[s16] * (0.5 if chord in (1, 3) else 1) if chord == 1 else RIFF[s16]), ts, 0.30 if sect_full else 0.2, -0.25)
        if s16 in (0, 6, 10) and ts >= 0:
            place(bass808(ROOTS[chord], BEAT * 1.4), ts, 0.75 if sect_full else 0.55)

# frame-0 hook impact so the very first frame has energy
place(kick() * 1.2, 0.0, 1.0)
place(bandnoise(0.6, 3000, 2) * np.exp(-t_arr(0.6) * 6), 0.0, 0.25)

# riser into the arrival
rd = ARRIVE - (RISER_S + 0.2)
t = t_arr(rd)
riser = bandnoise(rd, 2500, 2) * (t / rd) ** 2 + np.sin(2*np.pi*np.cumsum(200 + 900*(t/rd)**2)/SR) * 0.15 * (t/rd)
place(riser, RISER_S + 0.2, 0.5)

# ---------------- SFX ----------------
def knock(pitch=1.0):
    t = t_arr(0.18)
    s = (np.sin(2*np.pi*180*pitch*t)*np.exp(-t*40) + 0.6*np.sin(2*np.pi*420*pitch*t)*np.exp(-t*60)
         + bandnoise(0.18, 1500, 1.5)*np.exp(-t*80))
    return np.tanh(s * 1.5) * 0.6

def crack():
    t = t_arr(0.5)
    s = bandnoise(0.5, 2500, 3) * np.exp(-t * 18) + bandnoise(0.5, 700, 2) * np.exp(-t * 8) * 0.6
    return np.tanh(s * 2) * 0.8

def whoosh(d=0.8, up=True):
    t = t_arr(d)
    env = np.sin(np.pi * t / d) ** 2
    return bandnoise(d, 1800 if up else 900, 3) * env * 0.6

def fall_whistle(d=0.85):
    t = t_arr(d)
    f = 1400 * np.exp(-t * 1.6)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * 0.25 * np.minimum(1, t / 0.05) * np.exp(-t * 0.8)

def slide_whistle(t_leap):
    # starts exactly on the leap frame: rises to the apex, then dives until the impact
    up = (EV["scFall"] - t_leap) * 0.55
    d = EV["scImpact"] - t_leap
    t = t_arr(d)
    f = np.where(t < up, 700 + 500 * (t / up), 1200 * np.exp(-(t - up) * 2.2))
    env = np.minimum(1, t / 0.008) * np.minimum(1, (d - t) / 0.05)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * 0.28 * env

def boom():
    t = t_arr(2.2)
    f = 30 + 60 * np.exp(-t * 6)
    s = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t * 1.6) + bandnoise(2.2, 400, 2) * np.exp(-t * 5) * 0.5
    return np.tanh(s * 2.0) * 0.9

def sigh_down():
    t = t_arr(1.2)
    f = 520 * np.exp(-t * 1.4)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t * 2) * 0.25

def door():
    out = np.zeros(int(3.2 * SR))
    for i, f in enumerate([880, 1108.7, 1318.5, 1760]):
        b = bell(f, 3.0); o = int(i * 0.06 * SR); out[o:o+len(b)] += b[:len(out)-o]
    shimmer = bandnoise(3.2, 8000, 1.5) * np.exp(-t_arr(3.2) * 1.5) * 0.15
    return out + shimmer

def hit():
    return np.tanh(kick() * 1.3) * 0.9

for e in EV["events"]:
    tt, ty = e["t"], e["type"]
    if ty == "knock_disc": place(knock(1.0), tt, 0.55, 0.15)
    elif ty == "knock_mot": place(knock(1.15), tt, 0.32, -0.2)
    elif ty == "crack": place(crack(), tt, 0.9); place(whoosh(0.9, False), tt + 0.15, 0.4)
    elif ty == "sigh_down": place(sigh_down(), tt, 0.8, -0.2)
    elif ty == "leap": place(slide_whistle(tt), tt, 0.8); place(whoosh(0.5), tt, 0.5)
    elif ty == "door_through": place(whoosh(0.9), tt - 0.2, 0.35); place(bell(1318.5, 2.0), tt, 0.5)
    elif ty == "boom": place(boom(), tt, 1.0)
    elif ty == "door": place(door(), tt, 0.9); place(hit(), tt, 0.9)
    elif ty == "hit": place(hit(), tt, 0.8)

# soft-clip, 25ms edge fades (end flows into the loop)
mix = np.stack([L, R], 1)
mix = np.tanh(mix / (np.abs(mix).max() + 1e-9) * 1.1) * 0.8
# loop bridge: last LOOP_XFADE seconds duck the beat to ~35% and swell a soft reverse-noise lift
xf = float(EV["loopXfade"]); nx = int(xf * SR)
duck = np.linspace(1.0, 0.35, nx) ** 1.5
mix[-nx:] *= duck[:, None]
tt = np.arange(nx) / SR
swell = bandnoise(xf, 3000, 1.5) * (tt / xf) ** 2 * 0.25
mix[-nx:, 0] += swell; mix[-nx:, 1] += swell
f = int(0.012 * SR); ramp = np.linspace(0, 1, f)
mix[-f:] *= ramp[::-1, None]

audio_dir = BASE / "audio"; audio_dir.mkdir(exist_ok=True)
raw = audio_dir / "short01_raw.wav"
pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2")
import wave
with wave.open(str(raw), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# two-pass loudnorm -> -14 LUFS, -1.5 dBTP (headroom for the AAC encode)
target = "I=-14:TP=-1.5:LRA=14"
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", f"loudnorm={target}:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
js = json.loads(p.stderr[p.stderr.rindex("{"):p.stderr.rindex("}") + 1])
af = (f"loudnorm={target}:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
      f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000")
out = BASE / "public" / "audio" / "short01_master.wav"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out)], check=True)
print("wrote", out, "first-pass:", js["input_i"], js["input_tp"])
