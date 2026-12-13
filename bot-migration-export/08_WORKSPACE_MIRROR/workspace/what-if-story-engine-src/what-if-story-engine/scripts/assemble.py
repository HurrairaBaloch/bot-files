#!/usr/bin/env python3
"""Stitch picture clips + per-clip dialogue mixes into a final Short."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from shutil import which


def ffmpeg() -> str:
    w = which("ffmpeg")
    if not w:
        raise SystemExit("ffmpeg not found on PATH")
    return w


def ffprobe() -> str:
    w = which("ffprobe")
    if not w:
        raise SystemExit("ffprobe not found on PATH")
    return w


def duration(path: Path) -> float:
    out = subprocess.check_output(
        [ffprobe(), "-v", "error", "-show_entries", "format=duration", "-of", "default=nk=1:nw=1", str(path)],
        text=True,
    ).strip()
    return float(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True, type=Path)
    ap.add_argument("--fade", type=float, default=0.35)
    ap.add_argument("--size", default="1080x1920", help="output WxH (default 1080x1920, 9:16)")
    args = ap.parse_args()
    root: Path = args.project
    pkg = json.loads((root / "artifacts" / "package.json").read_text(encoding="utf-8"))
    n = pkg["story"]["clip_count"]
    vid_dir = root / "assets" / "video"
    aud_dir = root / "assets" / "audio"
    renders = root / "renders"
    renders.mkdir(parents=True, exist_ok=True)

    clips = []
    for i in range(1, n + 1):
        v = vid_dir / f"clip{i}.mp4"
        if not v.exists():
            # also accept clip01 naming
            v = vid_dir / f"clip{i:02d}.mp4"
        if not v.exists():
            raise SystemExit(f"Missing picture clip: {vid_dir / f'clip{i}.mp4'} (generate from CLIP prompts first)")
        clips.append(v)

    W, H = (int(x) for x in args.size.lower().split("x"))
    ff = ffmpeg()
    # Normalize each clip to WxH (default 1080x1920) + attach dialogue mix (or silence)
    norm = []
    for i, v in enumerate(clips, start=1):
        a = aud_dir / f"clip{i:02d}_mix.wav"
        out = renders / f"_norm_{i:02d}.mp4"
        if a.exists():
            cmd = [
                ff, "-y", "-i", str(v), "-i", str(a),
                "-filter_complex",
                f"[0:v]fps=24,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,format=yuv420p[v];"
                "[1:a]aformat=sample_rates=44100:channel_layouts=stereo,apad,atrim=0:10[a]",
                "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "18", "-preset", "fast",
                "-c:a", "aac", "-b:a", "192k", "-t", "10",
                str(out),
            ]
        else:
            cmd = [
                ff, "-y", "-i", str(v), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                "-filter_complex",
                f"[0:v]fps=24,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,format=yuv420p[v]",
                "-map", "[v]", "-map", "1:a",
                "-c:v", "libx264", "-crf", "18", "-preset", "fast",
                "-c:a", "aac", "-b:a", "128k", "-shortest", "-t", "10",
                str(out),
            ]
        subprocess.run(cmd, check=True)
        norm.append(out)

    # xfade chain
    if len(norm) == 1:
        final = renders / "FINAL.mp4"
        norm[0].replace(final)
        print(final)
        return

    fade = args.fade
    # Build filter
    inputs = []
    for p in norm:
        inputs.extend(["-i", str(p)])
    parts = []
    # first pair
    offset = 10.0 - fade
    parts.append(f"[0:v][1:v]xfade=transition=fadeblack:duration={fade}:offset={offset}[v1]")
    parts.append(f"[0:a][1:a]acrossfade=d={fade}[a1]")
    last_v, last_a = "v1", "a1"
    for i in range(2, len(norm)):
        # duration so far after previous xfade ≈ 10*i - fade*(i-1)
        offset_i = 10.0 * i - fade * (i - 1) - fade
        # simpler: cumulative length of previous chain
        prev_len = 10.0 * i - fade * (i - 1)
        offset_i = prev_len - fade
        nv, na = f"v{i}", f"a{i}"
        parts.append(f"[{last_v}][{i}:v]xfade=transition=fadeblack:duration={fade}:offset={offset_i}[{nv}]")
        parts.append(f"[{last_a}][{i}:a]acrossfade=d={fade}[{na}]")
        last_v, last_a = nv, na

    final = renders / "FINAL.mp4"
    filt = ";".join(parts)
    cmd = [
        ff, "-y", *inputs,
        "-filter_complex", filt,
        "-map", f"[{last_v}]", "-map", f"[{last_a}]",
        "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        str(final),
    ]
    subprocess.run(cmd, check=True)
    print("Wrote", final, "duration≈", duration(final))


if __name__ == "__main__":
    main()
