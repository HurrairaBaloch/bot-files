"""password-hashing: snap whisper word edges out of real silences, fix interpolated words (hook/salt/repeat),
end the hook hold 0.2 s after the hook audio ends (3.149 s)."""
import json, re, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[1] / "04_projects/remotion-studio"
p = R / "src/videos/password-hashing/data.json"
d = json.loads(p.read_text())
FPS = 30
out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(R / "public/audio/password-hashing-vo.mp3"), "-af", "silencedetect=n=-35dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
sil = list(zip([float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)], [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]))
ws = d["words"]
for w in ws:
    for a, b in sil:
        if a + 0.03 < w["start"] < b: w["start"] = round(b, 3)
        if a < w["end"] < b - 0.03: w["end"] = round(a, 3)
    if w["end"] < w["start"] + 0.06: w["end"] = round(w["start"] + 0.06, 3)
def seq(scene, spans):
    sw = [w for w in ws if w["scene"] == scene]
    assert len(sw) == len(spans), (scene, len(sw), len(spans))
    for w, (a, b) in zip(sw, spans): w["start"], w["end"] = a, b
seq("hook", [(.59,.85),(.85,1.10),(1.10,1.33),(1.33,1.48),(1.48,2.05),(2.05,2.80),(2.80,3.149)])
seq("salt", [(14.06,14.40),(14.40,14.757),(15.18,15.32),(15.32,15.38),(15.38,15.67),(16.12,16.30),(16.30,16.36),(16.36,16.62),(16.62,16.97),(17.30,17.48),(17.48,17.66),(17.66,17.80),(17.80,18.05),(18.05,18.42),(18.65,18.78),(18.78,19.0),(19.0,19.2),(19.2,19.35),(19.35,19.80)])
seq("repeat", [(27.83,28.2),(28.2,28.62),(29.05,29.25),(29.25,29.35),(29.35,29.64),(30.07,30.2),(30.2,30.54),(30.99,31.95),(31.95,32.32),(32.77,32.9),(32.9,33.2),(33.2,33.45),(33.45,33.52),(33.52,33.86),(34.30,34.42),(34.42,34.48),(34.48,34.75),(34.75,35.1),(35.1,35.5),(35.5,35.6),(35.6,36.05),(36.05,36.3),(36.3,36.68)])
seq("recap", [(55.808,56.12),(56.385,56.482),(56.482,56.582),(56.582,56.94),(57.244,57.48),(57.48,57.594),(57.922,58.14),(58.14,58.315),(58.701,58.80),(58.80,59.0),(59.0,59.25),(59.25,59.806),(60.281,60.52),(60.52,60.777),(61.039,61.2),(61.2,61.45),(61.45,61.762)])
for i in range(1, len(ws)):
    if ws[i]["start"] < ws[i - 1]["start"]: ws[i]["start"] = ws[i - 1]["start"]
for s in d["scenes"]:
    sw = [w for w in ws if w["scene"] == s["id"]]
    s["firstWord"], s["lastWord"] = sw[0]["start"], sw[-1]["end"]
h, pr = d["scenes"][0], d["scenes"][1]
cut = round(3.149 + 0.2, 3)
h["end"] = pr["start"] = cut
h["endFrame"] = pr["startFrame"] = int(round(cut * FPS))
p.write_text(json.dumps(d, indent=2))
print("hook ends", cut, "frame", h["endFrame"])
