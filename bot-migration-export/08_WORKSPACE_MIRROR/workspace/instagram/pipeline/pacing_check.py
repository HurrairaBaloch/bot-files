#!/usr/bin/env python3
"""Pacing / hook QA for a finished @bytecodemedia Reel (read-only; never modifies the video).

Added 2026-09-25 for the VIRAL-QUALITY STANDARD. It does NOT enforce a fixed length:
the Reel runs as long as the topic needs. It checks HOW the time is used.

Checks (FAIL = do not publish):
  1. speech_onset     first audible voice <= 0.20 s          (spoken hook starts at ~0.0 s)
  2. frame0_content   frame 0 is not blank/flat               (bold visual on frame 0)
  3. motion_first_1s  visible change between 0.0 s and 1.0 s  (motion on the hook)
  4. max_static_gap   no stretch > 3.0 s without a visible change (hard fail); aim ~2.0 s beats (growth tips 2026-10-16 16:15)
  5. dead_air         no silence > 0.8 s inside the voice track
  6. tail_silence     silent tail after last word <= 0.8 s    (loopable ending, no dead air)
  7. rec_limit        duration < 180 s                        (Instagram only recommends Reels <= 3 min)
Duration itself is only REPORTED (length = whatever completes the topic, zero filler).

Usage:
  python3 pipeline/pacing_check.py reels/<folder>/out/reel.mp4 [--json out/pacing_report.json] [--voice audio/voice_v2.wav]
  --voice (2026-09-26, Reference style v3): run the AUDIO checks (speech_onset, dead_air, tail_silence) on the
  voice-only track. build_reel_v2 passes it when a music bed / SFX are mixed in, because the bed would otherwise
  mask dead air and fake an early speech onset. Visual checks always use the video. Without --voice, a Reel folder
  that has audio/mix_v3.wav uses its audio/voice_v2.wav automatically.
Exit code 0 = PASS, 1 = FAIL.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

SAMPLE_FPS = 10          # frames per second analysed
SW, SH = 108, 192        # downscaled analysis size (drifting 1px bg dots vanish at this size)
CHANGE_THRESH = 1.2      # mean abs luma diff (0-255) vs last change point that counts as "visible change"
MAX_STATIC_GAP = 3.0
TARGET_STATIC_GAP = 2.0  # advisory aim; growth tips 2026-10-16 16:15
MAX_ONSET = 0.20
MAX_INTERNAL_SILENCE = 0.8
MAX_TAIL_SILENCE = 0.8
SILENCE_DB = -40


def probe_duration(p: Path) -> float:
    out = subprocess.check_output(["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                                   "-of", "default=nk=1:nw=1", str(p)], text=True)
    return float(out.strip())


def silences(p: Path, min_d: float = 0.3):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-vn", "-af",
                        f"silencedetect=n={SILENCE_DB}dB:d={min_d}", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    out = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else None
        out.append((s, e))
    return out


def speech_onset(p: Path) -> float:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-vn", "-t", "5", "-af",
                        f"silencedetect=n={SILENCE_DB}dB:d=0.02", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    if starts and starts[0] <= 0.01 and ends:
        return ends[0]
    return 0.0


def frames(p: Path) -> np.ndarray:
    raw = subprocess.check_output(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(p),
                                   "-vf", f"fps={SAMPLE_FPS},scale={SW}:{SH},format=gray",
                                   "-f", "rawvideo", "-"])
    arr = np.frombuffer(raw, dtype=np.uint8)
    n = arr.size // (SW * SH)
    return arr[: n * SW * SH].reshape(n, SH, SW).astype(np.float32)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--json", default=None)
    ap.add_argument("--voice", default=None, help="voice-only audio for the audio checks (music bed in the mix)")
    a = ap.parse_args(argv)
    vid = Path(a.video)
    dur = probe_duration(vid)
    if not a.voice:   # auto: a v3 build (music bed mixed in) keeps its voice-only track next to the mix
        vv, mx = vid.parent.parent / "audio" / "voice_v2.wav", vid.parent.parent / "audio" / "mix_v3.wav"
        if vv.exists() and mx.exists():
            a.voice = str(vv)
    aud = Path(a.voice) if a.voice else vid
    adur = probe_duration(aud) if a.voice else dur
    res: dict = {"video": str(vid), "duration_sec": round(dur, 2), "audio_checks_on": str(aud), "checks": {}}
    C = res["checks"]

    onset = speech_onset(aud)
    C["speech_onset"] = {"value": round(onset, 3), "limit": MAX_ONSET, "pass": onset <= MAX_ONSET}

    fr = frames(vid)
    f0 = fr[0]
    C["frame0_content"] = {"value": round(float(f0.std()), 2), "limit": ">= 8 luma std", "pass": float(f0.std()) >= 8}
    one = fr[: SAMPLE_FPS + 1]
    m1 = float(max(np.abs(one[i] - one[0]).mean() for i in range(1, len(one)))) if len(one) > 1 else 0.0
    C["motion_first_1s"] = {"value": round(m1, 2), "limit": f">= {CHANGE_THRESH}", "pass": m1 >= CHANGE_THRESH}

    # longest stretch without visible change (compare each frame to the last change point)
    ref, ref_t, gap, gap_at = fr[0], 0.0, 0.0, 0.0
    for i in range(1, len(fr)):
        t = i / SAMPLE_FPS
        if float(np.abs(fr[i] - ref).mean()) >= CHANGE_THRESH:
            ref, ref_t = fr[i], t
        elif t - ref_t > gap:
            gap, gap_at = t - ref_t, ref_t
    C["max_static_gap"] = {"value": round(gap, 2), "starts_at": round(gap_at, 2), "limit": MAX_STATIC_GAP,
                           "pass": gap <= MAX_STATIC_GAP}

    sil = silences(aud, 0.3)
    internal = [(s, e) for s, e in sil if s > 0.05 and e is not None and e < adur - 0.05]
    worst = max(internal, key=lambda x: x[1] - x[0], default=None)
    wd = (worst[1] - worst[0]) if worst else 0.0
    C["dead_air"] = {"value": round(wd, 2), "at": round(worst[0], 2) if worst else None,
                     "limit": MAX_INTERNAL_SILENCE, "pass": wd <= MAX_INTERNAL_SILENCE}
    tail = 0.0
    for s, e in sil:
        if e is None or e >= adur - 0.05:
            tail = adur - s
    C["tail_silence"] = {"value": round(tail, 2), "limit": MAX_TAIL_SILENCE, "pass": tail <= MAX_TAIL_SILENCE}
    C["rec_limit"] = {"value": round(dur, 2), "limit": "< 180", "pass": dur < 180}

    res["pass"] = all(c["pass"] for c in C.values())
    for k, c in C.items():
        print(f"{'PASS' if c['pass'] else 'FAIL'}  {k:16s} value={c['value']}  limit={c['limit']}")
    print(f"duration={dur:.2f}s (reported only; length = whatever completes the topic)")
    if a.voice:
        print(f"audio checks on voice track: {aud}")
    print("RESULT:", "PASS" if res["pass"] else "FAIL")
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=2) + "\n")
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
