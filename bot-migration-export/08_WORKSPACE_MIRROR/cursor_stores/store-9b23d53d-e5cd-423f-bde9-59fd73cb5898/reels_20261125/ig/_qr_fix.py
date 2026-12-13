"""qr-code: snap whisper word edges out of real silences (whisper starts phrases ~0.1-0.2 s early),
then end the hook hold 0.2 s after the last hook word is actually spoken."""
import json, re, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[1] / "04_projects/remotion-studio"
p = R / "src/videos/qr-code/data.json"
d = json.loads(p.read_text())
FPS = 30
out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(R / "public/audio/qr-code-vo.mp3"), "-af", "silencedetect=n=-35dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
sil = list(zip(st, en))
n = 0
for w in d["words"]:
    for a, b in sil:
        if a + 0.03 < w["start"] < b:
            w["start"] = round(b, 3); n += 1
        if a < w["end"] < b - 0.03:
            w["end"] = round(a, 3); n += 1
    if w["end"] < w["start"] + 0.06:
        w["end"] = round(w["start"] + 0.06, 3)
# keep order monotone
ws = d["words"]
for i in range(1, len(ws)):
    if ws[i]["start"] < ws[i - 1]["start"]:
        ws[i]["start"] = ws[i - 1]["start"]
for s in d["scenes"]:
    sw = [w for w in ws if w["scene"] == s["id"]]
    s["firstWord"], s["lastWord"] = sw[0]["start"], sw[-1]["end"]
h, pr = d["scenes"][0], d["scenes"][1]
cut = round(h["lastWord"] + 0.2, 3)
h["end"] = pr["start"] = cut
h["endFrame"] = pr["startFrame"] = int(round(cut * FPS))
p.write_text(json.dumps(d, indent=2))
print("snapped", n, "edges; hook lastWord", h["lastWord"], "ends", cut, "frame", h["endFrame"])
# manual: whisper split/merged pauses around "30 percent", "M", "fix"/"Four"; hook audio really ends at 3.727 s
def put(scene, text, nth, a, b):
    hits = [w for w in d["words"] if w["scene"] == scene and w["text"].rstrip(".,?:") == text]
    w = hits[nth]; w["start"], w["end"] = round(a, 3), round(b, 3)
put("hook", "30%", 0, 0.91, 1.42)
put("hook", "scans", 0, 3.15, 3.727)
put("twist", "7%", 0, 42.63, 43.39)
put("twist", "M", 0, 43.85, 44.13)
put("twist", "H", 0, 47.51, 47.84)
put("recap", "fix", 0, 65.25, 65.73)
put("recap", "Four", 0, 66.21, 66.36)
put("recap", "steps", 0, 66.36, 66.55)
h["lastWord"] = 3.727
cut = round(h["lastWord"] + 0.2, 3)
h["end"] = pr["start"] = cut
h["endFrame"] = pr["startFrame"] = int(round(cut * FPS))
p.write_text(json.dumps(d, indent=2))
print("manual fixes; hook ends", cut, "frame", h["endFrame"])
