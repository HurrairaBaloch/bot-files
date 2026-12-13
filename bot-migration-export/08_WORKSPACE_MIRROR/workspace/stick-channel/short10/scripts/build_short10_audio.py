"""Short #10 audio: Kevin MacLeod "Hitman" (CC BY 4.0) bed + synthesized SFX. No voiceover."""
import subprocess, json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 48000; DUR = 26.0; N = int(SR * DUR)
ROOT = "/workspace/stick-channel/short10"
MUSIC = "/workspace/stick-channel/music/KevinMacLeod_Hitman.mp3"
OFF = 52.0
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(OFF), "-t", str(DUR), "-i", MUSIC, "-ac", "2", "-ar", str(SR), f"{ROOT}/audio/music_cut.wav"], check=True)
sr, m = wavfile.read(f"{ROOT}/audio/music_cut.wav"); m = m.astype(np.float32) / 32768.0
m = np.pad(m, ((0, max(0, N - len(m))), (0, 0)))[:N]
t = np.arange(N) / SR
fx = np.zeros(N, np.float32)
rng = np.random.default_rng(10)
def env(n, a, d): x = np.arange(n) / SR; return (1 - np.exp(-x / max(a, 1e-4))) * np.exp(-x / d)
def put(sig, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(sig)); fx[i:j] += g * sig[: j - i]
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def thud(g=1.0):
    n = int(0.9 * SR); x = np.arange(n) / SR
    body = np.sin(2 * np.pi * (55 + 60 * np.exp(-x * 25)) * x) * env(n, 0.002, 0.22)
    knock = lp(rng.standard_normal(n), 900) * env(n, 0.001, 0.05) * 0.9
    rattle = np.zeros(n)
    for k in range(9):
        i = int((0.09 + k * 0.045) * SR); r = hp(rng.standard_normal(int(0.02 * SR)), 1500) * np.exp(-np.arange(int(0.02 * SR)) / SR / 0.006)
        rattle[i:i + len(r)] += r * 0.35 * (1 - k / 9)
    return g * (body * 1.1 + knock + rattle)
def chime(g=1.0):
    n = int(1.6 * SR); x = np.arange(n) / SR
    return g * sum(a * np.sin(2 * np.pi * f * x) for f, a in [(1318.5, .5), (1760, .35), (2637, .18)]) * env(n, 0.003, 0.45)
def creak(g=1.0):
    n = int(0.75 * SR); x = np.arange(n) / SR
    f = 180 + 140 * np.sin(2 * np.pi * 1.6 * x) + 40 * np.sin(2 * np.pi * 11 * x)
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
    return g * lp(hp(saw, 300), 2500) * env(n, 0.05, 0.35) * 0.6
def whoosh(g=1.0, d=0.9):
    n = int(d * SR); x = np.arange(n) / SR
    s = rng.standard_normal(n); out = np.zeros(n); seg = n // 8
    for k in range(8): out[k*seg:(k+1)*seg] = lp(s[k*seg:(k+1)*seg], 400 + 3000 * np.sin(np.pi * k / 8))
    return g * out * np.sin(np.pi * x / d) ** 2 * 0.6
def swell(g=1.0):
    n = int(2.4 * SR); x = np.arange(n) / SR
    tone = sum(np.sin(2 * np.pi * f * x) for f in [261.6, 329.6, 392.0, 523.3]) / 4
    return g * tone * np.minimum(1, x / 0.25) * np.exp(-np.maximum(0, x - 0.4) / 0.9)
def tick(g=1.0):
    n = int(0.12 * SR); return g * hp(rng.standard_normal(n), 2500) * env(n, 0.0005, 0.02)
put(thud(0.9), 0.0)              # frame-0 hit
for tr in [1.0, 3.7, 6.4]: put(thud(1.0), tr)
put(chime(0.35), 10.4)
put(creak(0.7), 12.6)
put(whoosh(0.6), 12.75)
put(swell(0.45), 12.85)
put(tick(0.5), 21.9)
put(whoosh(0.35, 0.6), 22.95)
fx = lp(fx, 12000).astype(np.float32)
mix = m * 0.85 + fx[:, None] * 0.9
# 0.25s tail fade only (music never drops out)
tail = int(0.25 * SR); mix[-tail:] *= np.linspace(1, 0.35, tail)[:, None]
wavfile.write(f"{ROOT}/audio/short10_raw.wav", SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
# two-pass loudnorm to -14 LUFS / -1.5 dBTP
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/audio/short10_raw.wav", "-af", "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
s = r.stderr; i = s.rfind("{"); js = json.loads(s[i:s.find("}", i) + 1])
af = (f"loudnorm=I=-14:TP=-2.0:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{ROOT}/audio/short10_raw.wav", "-af", af, "-ar", "48000", "-c:a", "pcm_s16le", f"{ROOT}/public/audio/short10_master.wav"], check=True)
print(js)
