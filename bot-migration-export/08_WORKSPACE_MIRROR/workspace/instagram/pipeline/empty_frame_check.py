#!/usr/bin/env python3
"""HARD gate (tech expert 2026-10-21): no near-empty frames. Samples every 0.5s; a frame FAILS if, outside the
top caption band (y<400), less than MIN_FRAC of pixels are lit (luma > 40 on dark styles / differ from bg on light).
Usage: empty_frame_check.py reel.mp4 [--min 0.02]"""
import subprocess, sys, json
import numpy as np
W, H = 270, 480  # downscaled analysis

def check(video, step=0.5, min_frac=0.02):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={1/step},scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
    fails, fracs = [], []
    for i, f in enumerate(fr):
        body = f[int(H * 400 / 1920):int(H * 1600 / 1920)].astype(int)
        bg = np.median(body)
        frac = float((np.abs(body - bg) > 40).mean())
        fracs.append(round(frac, 4))
        if frac < min_frac:
            fails.append(f"empty_frame: t={i*step:.1f}s only {frac*100:.2f}% of body lit (< {min_frac*100:.1f}%)")
    return {"fails": fails, "min_frac": min(fracs) if fracs else 0, "min_at": fracs.index(min(fracs)) * step if fracs else None,
            "samples": len(fracs), "empty_frame_ok": not fails}

if __name__ == "__main__":
    mf = float(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 0.02
    r = check(sys.argv[1], min_frac=mf); print(json.dumps(r, indent=1)); sys.exit(1 if r["fails"] else 0)
