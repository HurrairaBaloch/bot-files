"""Post-process a Remotion render for social upload: yuv420p (tv range) + two-pass loudnorm to -14 LUFS.

Usage: python finalize_video.py <raw.mp4> <final.mp4>
"""
import json
import re
import subprocess
import sys

src, dst = sys.argv[1], sys.argv[2]
# optional --tp=<dBTP> (default -1.5); use a lower target when the AAC encode overshoots the true-peak limit
TP = next((a.split("=", 1)[1] for a in sys.argv[3:] if a.startswith("--tp=")), "-1.5")
TARGET = f"I=-14:TP={TP}:LRA=11"

p1 = subprocess.run(
    ["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-af", f"loudnorm={TARGET}:print_format=json", "-vn", "-f", "null", "-"],
    capture_output=True, text=True, check=True,
)
m = json.loads(re.search(r"\{.*\}", p1.stderr, re.S).group(0))
af = (
    f"loudnorm={TARGET}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
    f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
)
subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", src,
     "-vf", "scale=in_range=pc:out_range=tv,format=yuv420p",
     "-c:v", "libx264", "-preset", "slow", "-crf", "16",
     "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
     "-af", af, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", dst],
    check=True,
)
print(f"measured {m['input_i']} LUFS -> normalised to -14 LUFS, wrote {dst}")
