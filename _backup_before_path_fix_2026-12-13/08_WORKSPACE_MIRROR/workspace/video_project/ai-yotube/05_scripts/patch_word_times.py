"""Patch individual word timings in src/videos/<id>/data.json where whisper heard a number differently
(e.g. 'Seventy' vs '70', '4-bit' vs 'for bit'). Usage: patch_word_times.py <id> scene:word:nth:start:end ..."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
vid = sys.argv[1]
p = ROOT / "04_projects/remotion-studio/src/videos" / vid / "data.json"
d = json.loads(p.read_text())
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
for arg in sys.argv[2:]:
    sc, w, nth, a, b = arg.split(":")
    hits = [x for x in d["words"] if x["scene"] == sc and n(x["text"]) == n(w)]
    hit = hits[int(nth)]
    print(f"{sc}/{hit['text']}: {hit['start']}-{hit['end']} -> {a}-{b}")
    hit["start"], hit["end"] = float(a), float(b)
p.write_text(json.dumps(d, indent=2))
