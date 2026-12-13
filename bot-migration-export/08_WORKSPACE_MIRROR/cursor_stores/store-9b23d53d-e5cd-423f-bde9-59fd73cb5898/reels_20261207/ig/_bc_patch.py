"""browser-caching: keep 'max age is 3600 seconds.' in one caption phrase (no lone '3600 seconds' chunk crossing into the next sentence).
Extends the end of 'is' (highlight only; audio untouched) so the phrase splitter's 0.6 s gap rule doesn't fire."""
import json
p = "04_projects/remotion-studio/src/videos/browser-caching/data.json"
d = json.load(open(p)); ws = d["words"]
for i, w in enumerate(ws):
    if w["text"].startswith("3600") and ws[i - 1]["text"] == "is":
        ws[i - 1]["end"] = round(w["start"] - 0.3, 3); print("is.end ->", ws[i - 1]["end"])
json.dump(d, open(p, "w"), indent=2)
# 'Four steps,' as ONE caption token so 'Four' never shows alone (nit). Pops when 'steps' starts.
d = json.load(open(p)); ws = d["words"]
for i, w in enumerate(ws):
    if w["scene"] == "recap" and w["text"] == "Four" and ws[i + 1]["text"].startswith("steps"):
        nx = ws.pop(i + 1); w["text"] = "Four " + nx["text"]; w["key"] = True; w["start"] = round(w["start"] + 0.19, 3); w["end"] = nx["end"]; print("merged", w); break
json.dump(d, open(p, "w"), indent=2)
