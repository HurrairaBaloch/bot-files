"""Short #13 audio: Kevin MacLeod "The Descent" (CC BY 4.0) bed + synthesized SFX. No voiceover."""
import subprocess, json, math, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 48000; DUR = 26.0; N = int(SR * DUR)
ROOT = r"C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\stick-channel\short13"
MUSIC = r"C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\stick-channel\music\KevinMacLeod_The_Descent.mp3"
OFF = 68.943  # 103 BPM (beat 0.5825 s); the track beat at 69.243 s lands on t = 0.3 s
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

def splash(g=1.0):
    n = int(0.35 * SR); return g * bp(rng.standard_normal(n), 900, 6000) * env(n, 0.002, 0.07) * 0.7
def growl(g=1.0, d=2.0, f0=48):
    n = int(d * SR); x = np.arange(n) / SR
    s = np.sin(2 * np.pi * f0 * x + 3 * np.sin(2 * np.pi * 7 * x)) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * x))
    s += 0.5 * bp(rng.standard_normal(n), 80, 400)
    return g * s * np.sin(np.pi * x / d) ** 1.5 * 0.6
def shrink(g=1.0, d=0.35):
    n = int(d * SR); x = np.arange(n) / SR
    return g * np.sin(2 * np.pi * (500 * np.exp(-x * 6)) * x) * env(n, 0.003, 0.12) * 0.5
Bt = 60 / 103
bt = lambda k: 0.3 + k * Bt
TRIP = bt(8); STEPS = [bt(15), bt(17), bt(19), bt(21)]; POOF = bt(23); CTA = bt(36)
# rain bed: continuous, quiet, under the music
rn = bp(rng.standard_normal(N), 1500, 9000) * 0.05
fx += rn.astype(np.float32)
put(growl(0.5, 5.2, 42), -0.3)                       # the fear chasing (already mid-chase at frame 0)
t = 0.12
while t < TRIP - 0.26: put(step(0.55), t); put(splash(0.25), t); t += math.pi / 14
put(whoosh(0.5, 0.3), TRIP - 0.3)
put(thud(1.1), TRIP); put(splash(0.9), TRIP)
put(growl(0.7, 2.8, 36), TRIP + 0.3)                 # looming over him
put(whoosh(0.35, 0.5), bt(13))
for s in STEPS:
    put(thud(1.0), s); put(splash(0.7), s); put(shrink(0.8), s + 0.04)
put(whoosh(0.7, 0.3), POOF - 0.25)
put(slap(1.0), POOF); put(boom(1.0), POOF); put(swell(0.45), POOF + 0.05)
put(tick(0.4), bt(26)); put(tick(0.4), bt(30)); put(tick(0.4), bt(34))
put(tick(0.5), CTA); put(whoosh(0.4, 0.6), CTA)
t = CTA + 0.3
while t < 26.0: put(step(0.55), t); put(splash(0.25), t); t += math.pi / 14
put(growl(0.45, 3.4, 42), 23.0)                      # a new fear rises behind him (loop)
fx = lp(fx, 12000).astype(np.float32)
mix = m * 0.85 + fx[:, None] * 0.8
mix = mix / np.abs(mix).max() * 0.5  # headroom; loudnorm (linear) sets the level
wavfile.write(f"{ROOT}/audio/short13_raw.wav", SR, (mix * 32767).astype(np.int16))
def meas(path, pre=""):
    af = (pre + "," if pre else "") + "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", af, "-f", "null", "-"], capture_output=True, text=True)
    e = r.stderr; k = e.rfind("{"); return json.loads(e[k:e.find("}", k) + 1])
raw = f"{ROOT}/audio/short13_raw.wav"
gain = -14.0 - float(meas(raw)["input_i"])
for it in range(4):  # gain + brickwall limiter (no dynamic loudnorm), iterate to hit -14 LUFS
    pre = f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.76:attack=0.5:release=40:level=false,aresample=48000"
    js = meas(raw, pre)
    print(it, gain, js["input_i"], js["input_tp"])
    if abs(float(js["input_i"]) + 14.0) < 0.08: break
    gain += -14.0 - float(js["input_i"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", pre, "-ar", "48000", "-c:a", "pcm_s16le", f"{ROOT}/public/audio/short13_master.wav"], check=True)
