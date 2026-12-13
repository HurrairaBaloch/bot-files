#!/usr/bin/env python3
"""mix.py — narration.wav + music (synth'd to length) -> ducked mix -> master.wav at -14 LUFS / TP <= -1.5 dBTP.
Also updates timeline.json "duration" (so the Remotion composition length follows the voiceover).
Usage: python scripts/mix.py [--music-db -17] [--duck-db 9] [--tp -2.0]
"""
import argparse, json, re, subprocess, math
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter

ROOT = Path(__file__).resolve().parent.parent
SR = 48000

def rd(p):
    sr, x = wavfile.read(p); assert sr == SR, sr
    x = x.astype(np.float32) / (32768.0 if x.dtype == np.int16 else 1.0)
    return x if x.ndim == 2 else np.stack([x, x], 1)

def wr(p, x): wavfile.write(p, SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio-dir", default=str(ROOT / "audio"))
    ap.add_argument("--music-db", type=float, default=-17.0)   # bed level before ducking, rel. to voice peak
    ap.add_argument("--duck-db", type=float, default=9.0)      # extra reduction while voice is active
    ap.add_argument("--lufs", type=float, default=-14.0); ap.add_argument("--tp", type=float, default=-2.0)
    ap.add_argument("--end-pad", type=float, default=0.0)
    ap.add_argument("--seed", type=int, default=5)
    ap.add_argument("--music-cmd", default=None, help="custom music command; {dur} and {out} are substituted")
    ap.add_argument("--sfx", default=None, help="optional stereo wav (same length) mixed in un-ducked")
    a = ap.parse_args()
    d = Path(a.audio_dir)
    # voice: HPF + gentle compression
    run(["ffmpeg", "-y", "-v", "error", "-i", str(d / "narration.wav"), "-af",
         "highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160:makeup=3,alimiter=limit=0.9",
         "-ar", str(SR), "-ac", "1", str(d / "_voice.wav")])
    v = rd(d / "_voice.wav")[:, :1]
    dur = len(v) / SR + a.end_pad
    N = int(dur * SR)
    v = np.pad(v, ((0, N - len(v)), (0, 0)))
    if a.music_cmd:
        r = subprocess.run(a.music_cmd.format(dur=f"{dur:.3f}", out=str(d / "music.wav")), shell=True)
        assert r.returncode == 0, "music cmd failed"
    else:
        run(["python3", str(ROOT / "scripts" / "music.py"), "--duration", f"{dur:.3f}", "--out", str(d / "music.wav"), "--seed", str(a.seed)])
    m = rd(d / "music.wav")[:N]
    m = np.pad(m, ((0, N - len(m)), (0, 0)))
    # duck envelope: voice RMS-ish follower, fast attack / slow release
    e = np.abs(v[:, 0])
    at, rl = math.exp(-1 / (0.03 * SR)), math.exp(-1 / (0.45 * SR))
    # vectorised via two-pass smoothing: lowpass of abs then max-hold look-ahead
    env = lfilter([1 - at], [1, -at], e)
    hold = int(0.25 * SR)
    from scipy.ndimage import maximum_filter1d
    env = maximum_filter1d(env, size=hold, origin=-(hold // 2))  # look-ahead hold
    env = lfilter([1 - rl], [1, -rl], env)
    env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
    duck = 10 ** (-(a.duck_db * env) / 20)
    vpk = np.abs(v).max()
    base = 10 ** (a.music_db / 20) * vpk / (np.abs(m).max() + 1e-9) * 1.0
    mix = np.zeros((N, 2), np.float32)
    mix += m * (base * duck)[:, None]
    mix += v * 1.0
    if a.sfx:
        sx = rd(a.sfx)[:N]; mix[:len(sx)] += sx
    pk = np.abs(mix).max()
    if pk > 0.95: mix *= 0.95 / pk
    wr(d / "_premix.wav", mix)
    # two-pass loudnorm -> linear
    f1 = run(["ffmpeg", "-hide_banner", "-i", str(d / "_premix.wav"), "-af", f"loudnorm=I={a.lufs}:TP={a.tp}:LRA=11:print_format=json", "-f", "null", "-"])
    j = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", f1.stderr, re.S).group(0))
    af = (f"loudnorm=I={a.lufs}:TP={a.tp}:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
          f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit={10 ** ((a.tp - 0.3) / 20):.4f}:level=disabled")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(d / "_premix.wav"), "-af", af, "-ar", str(SR), "-ac", "2", str(d / "master.wav")])
    for tmp in ("_voice.wav", "_premix.wav"): (d / tmp).unlink(missing_ok=True)
    # update timeline duration
    tp = ROOT / "timeline.json"
    if tp.exists():
        t = json.loads(tp.read_text()); t["duration"] = round(dur, 3); tp.write_text(json.dumps(t, indent=1))
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(d / "master.wav"), "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = r.stderr.split("Summary:")[-1]
    print(f"master.wav {dur:.2f}s\n" + "\n".join(l for l in tail.splitlines() if re.search(r"I:|Peak:|LRA:", l)))

if __name__ == "__main__":
    main()
