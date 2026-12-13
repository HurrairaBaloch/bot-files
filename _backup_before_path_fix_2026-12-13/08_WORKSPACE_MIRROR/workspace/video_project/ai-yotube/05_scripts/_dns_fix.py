"""dns-lookup: patch words whisper split/merged (walk .com?, recap root/.com/five/one) + end hook hold 0.2s after speech."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "04_projects/remotion-studio/src/videos/dns-lookup/data.json"
d = json.loads(p.read_text())
FPS = 30
sc = {s["id"]: s for s in d["scenes"]}
def put(scene, text, nth, a, b):
    hits = [w for w in d["words"] if w["scene"] == scene and w["text"].rstrip(".,?:") == text]
    w = hits[nth]; w["start"], w["end"] = round(a, 3), round(b, 3)
W = sc["walk"]["firstWord"]
put("walk", "knows", 0, W + 2.18, W + 2.40)
put("walk", ".com", 0, W + 2.40, W + 2.86)
R = sc["recap"]["firstWord"]
put("recap", "resolver", 0, R + 1.28, R + 1.76)
put("recap", "root", 0, R + 2.08, R + 2.44)
put("recap", ".com", 0, R + 2.76, R + 3.28)
put("recap", "Five", 0, R + 4.44, R + 4.66)
put("recap", "stops", 0, R + 4.66, R + 4.94)
put("recap", "one", 0, R + 5.28, R + 5.38)
# hook hold ends ~0.2 s after the last hook word
h, pr = d["scenes"][0], d["scenes"][1]
cut = round(h["lastWord"] + 0.2, 3)
h["end"] = pr["start"] = cut
h["endFrame"] = pr["startFrame"] = int(round(cut * FPS))
p.write_text(json.dumps(d, indent=2))
print("patched; hook ends", cut, "frame", h["endFrame"])
