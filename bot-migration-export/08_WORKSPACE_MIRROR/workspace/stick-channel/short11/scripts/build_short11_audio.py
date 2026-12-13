"""Short #11 audio: Kevin MacLeod "Darkest Child" (CC BY 4.0) bed + synthesized SFX. No voiceover."""
import subprocess, json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 48000; DUR = 26.0; N = int(SR * DUR)
ROOT = "/workspace/stick-channel/short11"
MUSIC = "/workspace/stick-channel/music/KevinMacLeod_Darkest_Child.mp3"
OFF = 54.168  # a beat of the track lands on t=0.3 s (first chop); beat = 0.465 s (129 BPM)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(OFF), "-t", str(DUR + 0.5), "-i", MUSIC, "-ac", "2", "-ar", str(SR), f"{ROOT}/audio/music_cut.wav"], check=True)
sr, m = wavfile.read(f"{ROOT}/audio/music_cut.wav"); m = m.astype(np.float32) / 32768.0
m = np.pad(m, ((0, max(0, N - len(m))), (0, 0)))[:N]
fx = np.zeros(N, np.float32)
rng = np.random.default_rng(11)
def env(n, a, d): x = np.arange(n) / SR; return (1 - np.exp(-x / max(a, 1e-4))) * np.exp(-x / d)
def put(sig, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(sig))
    if i < 0: sig = sig[-i:]; i = 0
    fx[i:j] += g * sig[: j - i]
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def bp(x, f1, f2): return lp(hp(x, f1), f2)
def thunk(g=1.0, ring=0.6):
    n = int(0.8 * SR); x = np.arange(n) / SR
    body = np.sin(2 * np.pi * (90 + 80 * np.exp(-x * 30)) * x) * env(n, 0.001, 0.12)
    knock = bp(rng.standard_normal(n), 300, 2500) * env(n, 0.0005, 0.035)
    clank = sum(np.sin(2 * np.pi * f * x) * a for f, a in [(1240, .3), (1975, .2), (2810, .12)]) * env(n, 0.001, 0.18) * ring
    return g * (body * 1.1 + knock + clank)
def whoosh(g=1.0, d=0.45):
    n = int(d * SR); x = np.arange(n) / SR
    s = rng.standard_normal(n); out = np.zeros(n); seg = n // 8
    for k in range(8): out[k*seg:(k+1)*seg] = lp(s[k*seg:(k+1)*seg], 500 + 3500 * (k / 8))
    return g * out * np.sin(np.pi * x / d) ** 2 * 0.6
def scrape(g=1.0, d=0.22):
    n = int(d * SR); x = np.arange(n) / SR
    return g * bp(rng.standard_normal(n), 2500, 9000) * np.sin(np.pi * x / d) ** 1.5 * 0.5
def ting(g=1.0):
    n = int(1.4 * SR); x = np.arange(n) / SR
    return g * sum(a * np.sin(2 * np.pi * f * x) for f, a in [(2093, .5), (3136, .3), (4186, .15)]) * env(n, 0.002, 0.4)
def crack(g=1.0):
    n = int(1.0 * SR); x = np.arange(n) / SR
    pops = np.zeros(n)
    for k in range(14):
        i = int((0.05 + k * 0.06 + rng.random() * 0.03) * SR); r = hp(rng.standard_normal(int(0.03 * SR)), 800) * np.exp(-np.arange(int(0.03 * SR)) / SR / 0.008)
        pops[i:i + len(r)] += r * (0.4 + 0.6 * k / 14)
    return g * pops
def crash(g=1.0):
    n = int(2.0 * SR); x = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (45 + 40 * np.exp(-x * 8)) * x) * env(n, 0.003, 0.45)
    rustle = bp(rng.standard_normal(n), 600, 6000) * env(n, 0.01, 0.5) * 0.6
    return g * (boom * 1.3 + rustle)
def swell(g=1.0):
    n = int(2.6 * SR); x = np.arange(n) / SR
    tone = sum(np.sin(2 * np.pi * f * x) for f in [220.0, 277.2, 329.6, 440.0]) / 4
    return g * tone * np.minimum(1, x / 0.3) * np.exp(-np.maximum(0, x - 0.5) / 1.0)
def tick(g=1.0):
    n = int(0.12 * SR); return g * hp(rng.standard_normal(n), 2500) * env(n, 0.0005, 0.02)
CH = [0.3, 2.625, 4.95]; FINAL = 13.785; FALL = 14.715
put(whoosh(0.5, 0.3), 0.0)                  # frame 0: the swing is already coming down
for c in CH: put(thunk(1.0, 0.7), c)       # dull blade: thunk + clank
for c in CH[1:]: put(whoosh(0.45, 0.4), c - 0.4)
for k in range(int((12.855 - 10.93) / 0.2618)):  # whetstone strokes (2 per sharpen cycle)
    put(scrape(0.55), 10.93 + k * 0.2618)
put(ting(0.4), 12.6)                        # the edge gleams
put(whoosh(0.6, 0.4), FINAL - 0.4)
put(thunk(1.2, 0.15), FINAL)               # sharp blade: deep bite
put(crack(0.7), FINAL + 0.05)
put(whoosh(0.5, 0.8), FINAL + 0.2)
put(crash(1.0), FALL)
put(swell(0.35), FALL + 0.05)
put(tick(0.5), 22.62)
put(whoosh(0.4, 0.6), 22.62)
put(whoosh(0.45, 0.4), 25.6)               # wind-up into the loop's first swing
fx = lp(fx, 12000).astype(np.float32)
mix = m * 0.85 + fx[:, None] * 0.9
tail = int(0.2 * SR); mix[-tail:] *= np.linspace(1, 0.5, tail)[:, None]
wavfile.write(f"{ROOT}/audio/short11_raw.wav", SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/audio/short11_raw.wav", "-af", "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
s = r.stderr; i = s.rfind("{"); js = json.loads(s[i:s.find("}", i) + 1])
af = (f"loudnorm=I=-14:TP=-2.0:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{ROOT}/audio/short11_raw.wav", "-af", af, "-ar", "48000", "-c:a", "pcm_s16le", f"{ROOT}/public/audio/short11_master.wav"], check=True)
print(js)
