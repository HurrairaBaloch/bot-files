"""One-off (Nov 17 builds): hook hold ends 0.2 s after speech; CTA visual starts 0.5 s after its first word so the recap holds >= 1 s."""
import json, sys
from pathlib import Path
p = Path("/workspace/video_project/ai-yotube/04_projects/remotion-studio/src/videos") / sys.argv[1] / "data.json"
d = json.loads(p.read_text()); S = d["scenes"]
h = S[0]; nb = round(h["lastWord"] + 0.2, 3)
if nb < S[1]["start"]:
    h["end"] = S[1]["start"] = nb
cta = S[-1]; pre = S[-2]; nb = round(min(cta["firstWord"] + 0.5, cta["lastWord"] - 2), 3)
if nb > cta["start"]:
    pre["end"] = cta["start"] = nb
for s in S:
    s["startFrame"] = int(round(s["start"] * 30)); s["endFrame"] = int(round(s["end"] * 30))
p.write_text(json.dumps(d, indent=2))
for s in S: print(s["id"], s["start"], s["end"], s["startFrame"], s["endFrame"])
