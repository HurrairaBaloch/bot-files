#!/usr/bin/env python3
"""Loudness-normalise out/reel.mp4 -> reel.mp4 (-15 LUFS, -1.5 dBTP), copy cover, contact sheet, meta.json."""
import hashlib, json, re, shutil, subprocess, datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
src, dst = HERE / "out" / "reel.mp4", HERE / "reel.mp4"

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

# pass 1
r = run(["ffmpeg", "-hide_banner", "-i", str(src), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"])
m = json.loads(re.findall(r"\{[^{}]*\}", r.stderr, re.S)[-1])
af = (f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
r = run(["ffmpeg", "-y", "-hide_banner", "-i", str(src), "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac",
         "-b:a", "192k", "-movflags", "+faststart", str(dst)])
assert r.returncode == 0, r.stderr[-2000:]
r = run(["ffmpeg", "-hide_banner", "-i", str(dst), "-af", "ebur128=peak=true", "-f", "null", "-"])
summ = r.stderr[r.stderr.rfind("Summary:"):]
lufs = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summ).group(1))
tp = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ).group(1))
pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(dst)]).stdout)
v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
a = [s for s in pr["streams"] if s["codec_type"] == "audio"][0]
dur = round(float(pr["format"]["duration"]), 2)
probe = {"w": v["width"], "h": v["height"], "fps": v["r_frame_rate"], "vcodec": v["codec_name"], "pix": v["pix_fmt"],
         "acodec": a["codec_name"], "ar": a["sample_rate"], "duration_s": dur, "lufs": lufs, "true_peak_dbfs": tp}
print(probe)
shutil.copy(HERE / "out" / "cover.png", HERE / "cover.png")

# contact sheet: 10 frames
times = [0.2, 3.9, 9.0, 13.0, 18.6, 23.6, 29.0, 31.6, 36.8, round(dur - 0.6, 2)]
tiles = []
for t in times:
    p = Path(f"/tmp/cs_{t:.2f}.png")
    run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(dst), "-frames:v", "1", str(p)])
    tiles.append((t, Image.open(p).convert("RGB").resize((432, 768))))
cols, rows = 5, 2
sheet = Image.new("RGB", (cols * 432 + (cols + 1) * 12, rows * (768 + 44) + 12), (40, 40, 46))
d = ImageDraw.Draw(sheet)
try:
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
except Exception:
    f = ImageFont.load_default()
for i, (t, im) in enumerate(tiles):
    x, y = 12 + (i % cols) * 444, 12 + (i // cols) * 812
    sheet.paste(im, (x, y + 36))
    d.text((x, y), f"t={t:.1f}s", fill=(255, 255, 255), font=f)
sheet.save(HERE / "contact_sheet.png")

meta = {
    "slug": "cors-postman-vs-browser",
    "source_path": str(HERE),
    "title": "Works in Postman, Blocked in the Browser? CORS in 4 Steps #shorts",
    "description": ("Why your API works in Postman but the browser throws a CORS error: frontend on :3000 calling an API on :8000 is a different origin.\n"
                    "A JSON POST triggers an OPTIONS preflight, the server answers with Access-Control-Allow-* headers, and the browser checks them before sending the real request.\n"
                    "Interview tip: CORS is not a firewall. A simple GET still reaches your server; the browser just hides the response.\n"
                    "Follow @bytecodemedia for daily backend & AI explainers\n"
                    "#shorts #programming #cors #webdev #backend"),
    "tags": ["cors", "cors error", "cors preflight", "options request", "access-control-allow-origin",
             "works in postman not in browser", "same origin policy", "rest api", "backend development",
             "web development", "coding interview", "programming", "programming shorts", "bytecode media"],
    "playlist": "System Design & Backend, Explained",
    "category": "Science & Technology",
    "made_for_kids": False,
    "language": "English",
    "duration_s": dur,
    "resolution": f"{v['width']}x{v['height']}",
    "aspect_ratio": "9:16",
    "has_audio": True,
    "sha256": hashlib.sha256(dst.read_bytes()).hexdigest(),
    "thumbnail": "cover.png",
    "problems": [],
    "blocked": False,
    "warnings": [],
    "draft_source": "hand-written",
    "staged_at": datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
}
assert len(meta["title"]) <= 100 and meta["title"].endswith(" #shorts")
assert 10 <= len(meta["tags"]) <= 15
(HERE / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")
(HERE / "qa_probe.json").write_text(json.dumps(probe, indent=1) + "\n")
print(json.dumps(meta, indent=1))
