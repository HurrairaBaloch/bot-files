"""Short #12 audio: Kevin MacLeod "Volatile Reaction" (CC BY 4.0) bed + synthesized SFX. No voiceover."""
import subprocess, json, math, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 48000; DUR = 26.0; N = int(SR * DUR)
ROOT = "/workspace/stick-channel/short12"
MUSIC = "/workspace/stick-channel/music/KevinMacLeod_Volatile_Reaction.mp3"
OFF = 27.785  # 155 BPM (beat 0.3871 s); a strong beat of the track lands on t = 0.3 s (first slap)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(OFF), "-t", str(DUR + 0.5), "-i", MUSIC, "-ac", "2", "-ar", str(SR), f"{ROOT}/audio/music_cut.wav"], check=True)
sr, m = wavfile.read(f"{ROOT}/audio/music_cut.wav"); m = m.astype(np.float32) / 32768.0
m = np.pad(m, ((0, max(0, N - len(m))), (0, 0)))[:N]
fx = np.zeros(N, np.float32)
rng = np.random.default_rng(12)
def env(n, a, d): x = np.arange(n) / SR; return (1 - np.exp(-x / max(a, 1e-4))) * np.exp(-x / d)
def put(sig, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(sig))
    if i < 0: sig = sig[-i:]; i = 0
    fx[i:j] += g * sig[: j - i]
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def bp(x, f1, f2): return lp(hp(x, f1), f2)
def slap(g=1.0):
    n = int(0.5 * SR); x = np.arange(n) / SR
    crack = bp(rng.standard_normal(n), 700, 5000) * env(n, 0.0004, 0.025)
    body = np.sin(2 * np.pi * (110 + 70 * np.exp(-x * 30)) * x) * env(n, 0.001, 0.09)
    return g * (crack * 1.2 + body)
def thud(g=1.0):
    n = int(0.7 * SR); x = np.arange(n) / SR
    body = np.sin(2 * np.pi * (60 + 60 * np.exp(-x * 25)) * x) * env(n, 0.002, 0.16)
    dirt = bp(rng.standard_normal(n), 200, 2500) * env(n, 0.001, 0.06) * 0.6
    return g * (body * 1.3 + dirt)
def whoosh(g=1.0, d=0.45):
    n = int(d * SR); x = np.arange(n) / SR
    s = rng.standard_normal(n); out = np.zeros(n); seg = n // 8
    for k in range(8): out[k*seg:(k+1)*seg] = lp(s[k*seg:(k+1)*seg], 500 + 3500 * (k / 8))
    return g * out * np.sin(np.pi * x / d) ** 2 * 0.6
def scrape(g=1.0, d=0.4):
    n = int(d * SR); x = np.arange(n) / SR
    grit = bp(rng.standard_normal(n), 1500, 7000) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 23 * x)))
    return g * grit * np.sin(np.pi * x / d) ** 0.8 * 0.5
def step(g=1.0):
    n = int(0.12 * SR); x = np.arange(n) / SR
    return g * (bp(rng.standard_normal(n), 150, 2000) * env(n, 0.001, 0.02) + 0.6 * np.sin(2 * np.pi * 90 * x) * env(n, 0.001, 0.03))
def boom(g=1.0):
    n = int(2.0 * SR); x = np.arange(n) / SR
    b = np.sin(2 * np.pi * (45 + 40 * np.exp(-x * 8)) * x) * env(n, 0.003, 0.45)
    air = bp(rng.standard_normal(n), 600, 6000) * env(n, 0.01, 0.35) * 0.5
    return g * (b * 1.3 + air)
def swell(g=1.0):
    n = int(2.6 * SR); x = np.arange(n) / SR
    tone = sum(np.sin(2 * np.pi * f * x) for f in [220.0, 277.2, 329.6, 440.0]) / 4
    return g * tone * np.minimum(1, x / 0.3) * np.exp(-np.maximum(0, x - 0.5) / 1.0)
def tick(g=1.0):
    n = int(0.12 * SR); return g * hp(rng.standard_normal(n), 2500) * env(n, 0.0005, 0.02)
def pebbles(g=1.0):
    n = int(1.2 * SR); out = np.zeros(n)
    for k in range(10):
        i = int((0.1 + k * 0.09 + rng.random() * 0.04) * SR); L = int(0.03 * SR)
        out[i:i + L] += hp(rng.standard_normal(L), 1500) * np.exp(-np.arange(L) / SR / 0.006) * (1 - k / 12)
    return g * out
Bt = 60 / 155
T = [0.3, 0.3 + 6 * Bt, 0.3 + 12 * Bt]
put(whoosh(0.35, 0.3), 0.0)                       # frame 0: already springing up
for i, tr in enumerate(T):
    if i: put(whoosh(0.45, 0.45), tr - 0.45)
    put(slap(1.0), tr); put(pebbles(0.35), tr)
    put(scrape(0.6), tr + 0.15)
    put(thud(1.0), tr + 0.55)
    put(step(0.5), tr + 1.25); put(step(0.45), tr + 1.45)
TURN = 0.3 + 20 * Bt + 0.21; JOG_END = 0.3 + 26 * Bt; SPRINT0 = 0.3 + 27 * Bt; TAKEOFF = 0.3 + 30 * Bt; GRAB = 0.3 + 31 * Bt; TOP = 0.3 + 34 * Bt
t = TURN + 0.1
while t < JOG_END: put(step(0.55), t); t += math.pi / 11.5
put(tick(0.5), SPRINT0)
t = SPRINT0 + 0.1
while t < TAKEOFF: put(step(0.75), t); t += math.pi / 15
put(whoosh(0.8, 0.45), TAKEOFF - 0.05)
put(slap(1.1), GRAB); put(thud(0.6), GRAB); put(pebbles(0.5), GRAB)
put(scrape(0.35, 0.25), GRAB + 0.3); put(scrape(0.35, 0.25), GRAB + 0.7)
put(boom(1.0), TOP); put(swell(0.4), TOP + 0.05)
CTA = 0.3 + 54 * Bt; EDGE = 0.3 + 56 * Bt; DROP_END = EDGE + 1.5 * Bt; RECOVER = DROP_END + 0.34; ARRIVE = 26.3 - 0.45 - 0.32
put(tick(0.5), CTA); put(whoosh(0.4, 0.6), CTA)
t = CTA + 0.1
while t < EDGE: put(step(0.5), t); t += math.pi / 14
put(whoosh(0.6, 0.5), EDGE); put(thud(0.9), DROP_END)
t = RECOVER + 0.05
while t < ARRIVE: put(step(0.5), t); t += math.pi / 12.5
put(whoosh(0.4, 0.3), 25.85)                       # springs at the next wall (loop)
fx = lp(fx, 12000).astype(np.float32)
mix = m * 0.85 + fx[:, None] * 0.85
mix = mix / np.abs(mix).max() * 0.5  # headroom; loudnorm (linear) sets the level
wavfile.write(f"{ROOT}/audio/short12_raw.wav", SR, (mix * 32767).astype(np.int16))
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/audio/short12_raw.wav", "-af", "loudnorm=I=-14:TP=-1.9:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
s = r.stderr; i = s.rfind("{"); js = json.loads(s[i:s.find("}", i) + 1])
af = (f"loudnorm=I=-14:TP=-1.9:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{ROOT}/audio/short12_raw.wav", "-af", af, "-ar", "48000", "-c:a", "pcm_s16le", f"{ROOT}/public/audio/short12_master.wav"], check=True)
print(js)
