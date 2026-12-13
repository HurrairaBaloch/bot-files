"""Verify a finalized Reel hits the delivery targets: integrated -14 LUFS (+/-1) and true peak <= -1.5 dBTP.

Usage: python check_loudness.py <final.mp4> [--tp-max=-1.5]
Exit code 0 = pass, 1 = fail. Run after finalize_video.py ... --tp=-2.0 (added 2026-11-27).
"""
import re
import subprocess
import sys

src = sys.argv[1]
tp_max = float(next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--tp-max=")), "-1.5"))
err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-af", "ebur128=peak=true", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
summary = err[err.rfind("Summary:"):]
I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1))
TP = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary).group(1))
ok = abs(I + 14) <= 1.0 and TP <= tp_max
print(f"{src}: I={I} LUFS  TP={TP} dBTP  -> {'PASS' if ok else 'FAIL'} (target -14 +/-1 LUFS, TP <= {tp_max})")
sys.exit(0 if ok else 1)
