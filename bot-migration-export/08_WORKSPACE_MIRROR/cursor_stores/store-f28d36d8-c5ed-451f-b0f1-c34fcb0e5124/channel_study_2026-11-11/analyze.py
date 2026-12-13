#!/usr/bin/env python3
"""Extract audio, transcribe, scene-cut, and contact sheets for all study videos."""
import os, sys, subprocess, json, math
from pathlib import Path

BASE = Path("/workspace/research/channel_study_2026-11-11")
VIDEOS = [
    "ig_DfMYnLZyQOE",  # given, Nov 1
    "ig_Dfhb_pOynzZ",  # Nov 9 newest
    "ig_DfehgUPvc5a",  # Nov 8
    "ig_DfUSgLdyC2L",  # Nov 4
    "ig_DfPWAoNS0AL",  # Nov 2
    "ig_DfKH360zRG4",  # Oct 31
    "ig_DfEpwT9SRHe",  # Oct 29 high engagement
    "ig_DfIHU6NT8jj",  # Oct 30
    "ig_DfCb3XDSo8J",  # Oct 28
    "ig_DfkN13cNOZ2",  # user reference meme
]

def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd[:8]), "...")
    subprocess.check_call(cmd, **kw)

# 1) extract audio wavs
for vid in VIDEOS:
    src = BASE / f"{vid}.mp4"
    wav = BASE / "audio" / f"{vid}.wav"
    if not wav.exists():
        run(["ffmpeg","-y","-i",str(src),"-vn","-ac","1","-ar","16000",str(wav)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(" audio", wav.name)

# 2) hook + mid + end frames, and 1/2 fps thumbs
for vid in VIDEOS:
    src = BASE / f"{vid}.mp4"
    hookdir = BASE / "hooks" / vid
    hookdir.mkdir(parents=True, exist_ok=True)
    # first frames at 0, 0.5, 1, 2, 3s and last 3 seconds
    for t in [0, 0.5, 1, 2, 3]:
        out = hookdir / f"t{t:04.1f}.png"
        if not out.exists():
            run(["ffmpeg","-y","-ss",str(t),"-i",str(src),"-frames:v","1","-q:v","2",str(out)],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # duration
    probe = subprocess.check_output([
        "ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(src)
    ], text=True).strip()
    dur = float(probe)
    for t in [max(0,dur-3), max(0,dur-2), max(0,dur-1), max(0,dur-0.05)]:
        out = hookdir / f"end_{t:06.2f}.png"
        if not out.exists():
            run(["ffmpeg","-y","-ss",str(t),"-i",str(src),"-frames:v","1","-q:v","2",str(out)],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # 1/2 fps contact sheet frames (scale down for tiling)
    framedir = BASE / "frames" / vid
    if not framedir.exists() or not list(framedir.glob("*.png")):
        framedir.mkdir(parents=True, exist_ok=True)
        run(["ffmpeg","-y","-i",str(src),"-vf","fps=1/2,scale=270:480",
             str(framedir / "f_%03d.png")],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(" frames", vid, "dur", f"{dur:.2f}s")

# 3) scene cuts
for vid in VIDEOS:
    src = BASE / f"{vid}.mp4"
    log = BASE / "scenes" / f"{vid}.txt"
    if not log.exists() or log.stat().st_size < 50:
        # showinfo on scene changes
        proc = subprocess.run(
            ["ffmpeg","-i",str(src),
             "-filter:v","select='gt(scene,0.3)',showinfo",
             "-an","-f","null","-"],
            capture_output=True, text=True)
        times=[]
        import re
        for line in (proc.stderr or "").splitlines():
            m=re.search(r"pts_time:([0-9.]+)", line)
            if m:
                times.append(float(m.group(1)))
        log.write_text("\n".join(f"{t:.3f}" for t in times) + (f"\n# n={len(times)}\n"))
        print(" scenes", vid, len(times))
    else:
        n=sum(1 for l in log.read_text().splitlines() if l and not l.startswith("#"))
        print(" scenes cached", vid, n)

print("extract done")
