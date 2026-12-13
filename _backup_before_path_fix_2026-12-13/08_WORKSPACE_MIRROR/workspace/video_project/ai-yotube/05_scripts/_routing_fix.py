"""packet-routing: snap whisper word edges out of real silences (whisper starts phrases ~0.1-0.2 s early),
then end the hook hold 0.2 s after the hook audio really ends (from silencedetect)."""
import json, re, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[1] / "04_projects/remotion-studio"
p = R / "src/videos/packet-routing/data.json"
d = json.loads(p.read_text())
FPS = 30
out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(R / "public/audio/packet-routing-vo.mp3"), "-af", "silencedetect=n=-35dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
sil = list(zip([float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)], [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]))
ws = d["words"]
for w in ws:
    for a, b in sil:
        if a + 0.03 < w["start"] < b: w["start"] = round(b, 3)
        if a < w["end"] < b - 0.03: w["end"] = round(a, 3)
    if w["end"] < w["start"] + 0.06: w["end"] = round(w["start"] + 0.06, 3)
for i in range(1, len(ws)):
    if ws[i]["start"] < ws[i - 1]["start"]: ws[i]["start"] = ws[i - 1]["start"]
for s in d["scenes"]:
    sw = [w for w in ws if w["scene"] == s["id"]]
    s["firstWord"], s["lastWord"] = sw[0]["start"], sw[-1]["end"]
hook_audio_end = next(a for a, b in sil if a > 2.0)
h, pr = d["scenes"][0], d["scenes"][1]
cut = round(hook_audio_end + 0.2, 3)
h["end"] = pr["start"] = cut
h["endFrame"] = pr["startFrame"] = int(round(cut * FPS))
p.write_text(json.dumps(d, indent=2))
print("hook audio ends", hook_audio_end, "hold ends", cut, "frame", h["endFrame"])
