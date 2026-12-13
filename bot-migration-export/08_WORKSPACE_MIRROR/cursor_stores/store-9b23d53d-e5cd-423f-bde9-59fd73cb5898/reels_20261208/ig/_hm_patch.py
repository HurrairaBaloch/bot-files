"""hash-map: 'Four steps,' as ONE caption token so 'Four' never shows alone (nit). Pops when 'steps' starts. Run after _hm_fix.py."""
import json
p = "04_projects/remotion-studio/src/videos/hash-map/data.json"
d = json.load(open(p)); ws = d["words"]
for i, w in enumerate(ws):
    if w["scene"] == "recap" and w["text"] == "Four" and ws[i + 1]["text"].startswith("steps"):
        nx = ws.pop(i + 1); w["text"] = "Four " + nx["text"]; w["key"] = True; w["start"] = nx["start"]; w["end"] = nx["end"]; print("merged", w); break
json.dump(d, open(p, "w"), indent=2)
