"""zip-compression: patch words whisper heard as spelled-out numbers ('one gigabyte' vs '1 GB'), trailing-silence ends, + end hook hold 0.2s after speech."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "04_projects/remotion-studio/src/videos/zip-compression/data.json"
d = json.loads(p.read_text())
FPS = 30
sc = {s["id"]: s for s in d["scenes"]}
def put(scene, text, nth, a, b):
    hits = [w for w in d["words"] if w["scene"] == scene and w["text"].rstrip(".,?:") == text]
    w = hits[nth]; w["start"], w["end"] = round(a, 3), round(b, 3)
H = sc["hook"]["firstWord"]
put("hook", "1", 0, H + 0.74, H + 1.06); put("hook", "GB", 0, H + 1.06, H + 1.52)
put("hook", "1", 1, H + 1.94, H + 2.18); put("hook", "MB", 0, H + 2.18, H + 2.68)
sc["hook"]["lastWord"] = round(H + 2.68, 3)
W = sc["window"]["firstWord"]
put("window", "KB", 0, W + 3.78, W + 4.38)
P = sc["pointer"]["firstWord"]
put("pointer", "In", 0, P + 1.96, P + 2.03); put("pointer", "to", 0, P + 2.03, P + 2.1); put("pointer", "be", 0, P + 2.1, P + 2.36)
put("pointer", "be,", 0, P + 3.16, P + 3.36) if False else put("pointer", "be", 1, P + 3.16, P + 3.36)
U = sc["huffman"]["firstWord"]
put("huffman", "one", 0, U + 5.92, U + 6.07); put("huffman", "dot", 0, U + 6.07, U + 6.22)
T = sc["twist"]["firstWord"]
put("twist", "1", 0, T + 1.12, T + 1.32); put("twist", "GB", 0, T + 1.32, T + 1.76)
put("twist", "become", 0, T + 1.76, T + 2.08)
put("twist", "1", 1, T + 2.08, T + 2.32); put("twist", "MB", 0, T + 2.32, T + 2.8)
put("twist", "That", 0, T + 3.24, T + 3.38)
put("twist", "1", 2, T + 8.64, T + 8.94); put("twist", "2", 0, T + 11.9, T + 12.12)
# hook hold ends ~0.2 s after the last hook word
h, pr = d["scenes"][0], d["scenes"][1]
cut = round(h["lastWord"] + 0.2, 3)
h["end"] = pr["start"] = cut
h["endFrame"] = pr["startFrame"] = int(round(cut * FPS))
p.write_text(json.dumps(d, indent=2))
print("patched; hook ends", cut, "frame", h["endFrame"])
