"""Synthesize the UI 'click' SFX (public/audio/sfx/click.wav). Pure numpy synthesis = no licence issues.
Added 2026-11-27 for the reference upgrades (click on UI changes). Never overwrites the other SFX.
Usage: python3 09_tools/make_sfx_click.py [--force]
"""
import sys
import wave
from pathlib import Path

import numpy as np

SR = 44100
out = Path(__file__).resolve().parents[1] / "04_projects/remotion-studio/public/audio/sfx/click.wav"
if out.exists() and "--force" not in sys.argv:
    sys.exit(f"exists: {out} (use --force)")

t = np.arange(int(SR * 0.07)) / SR
rng = np.random.default_rng(7)
# two short transients (press + release) = a crisp mouse/UI click
body = np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 180) + 0.5 * np.sin(2 * np.pi * 4100 * t) * np.exp(-t * 260)
noise = rng.standard_normal(t.size) * np.exp(-t * 400) * 0.35
sig = body + noise
rel = int(SR * 0.028)
sig[rel:] += 0.45 * (np.sin(2 * np.pi * 3000 * t[: t.size - rel]) * np.exp(-t[: t.size - rel] * 260))
sig *= 10 ** (-2.0 / 20) / np.max(np.abs(sig))  # peak -2 dBFS, like the other SFX
pcm = (sig * 32767).astype(np.int16)
with wave.open(str(out), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote", out)
