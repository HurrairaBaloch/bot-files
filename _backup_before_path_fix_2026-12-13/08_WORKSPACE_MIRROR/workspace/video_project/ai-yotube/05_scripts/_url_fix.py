"""url-shortener: snap whisper word edges out of real silences (whisper starts phrases ~0.1-0.2 s early),
then end the hook hold 0.2 s after the last hook word is actually spoken."""
import json, re, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[1] / "04_projects/remotion-studio"
p = R / "src/videos/url-shortener/data.json"
d = json.loads(p.read_text())
FPS = 30
out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(R / "public/audio/url-shortener-vo.mp3"), "-af", "silencedetect=n=-35dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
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
# manual: whisper merged the 63.57-64.04 pause into "Four"; hook audio really ends at 4.09 s
def put(scene, text, nth, a, b):
    hits = [w for w in d["words"] if w["scene"] == scene and w["text"].rstrip(".,?:") == text]
    w = hits[nth]; w["start"], w["end"] = round(a, 3), round(b, 3)
put("recap", "redirect", 0, 63.03, 63.57)
put("recap", "Four", 0, 64.04, 64.3)
put("recap", "steps", 0, 64.3, 64.55)
h["lastWord"] = 4.09
cut = round(h["lastWord"] + 0.2, 3)
h["end"] = pr["start"] = cut
h["endFrame"] = pr["startFrame"] = int(round(cut * FPS))
p.write_text(json.dumps(d, indent=2))
print("manual fixes; hook ends", cut, "frame", h["endFrame"])
