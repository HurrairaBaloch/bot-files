"""Every string cue in the ig specs must resolve to spoken words (words.json). Also flags proportional fallbacks."""
import json, re, sys
from pathlib import Path
S = json.load(open("script_scenes.json"))["scenes"]
wf = next(p for p in [Path("out/words.json"), Path("audio/words.json")] if p.exists())
W = json.load(open(wf))["words"]
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def cues(o, key=None):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("cue", "t0", "until", "next_cue") and isinstance(v, str): yield v
            elif k in ("ramp", "steps"):
                for x in (v if k == "ramp" else [s[0] for s in v]):
                    if isinstance(x, str): yield x
            else: yield from cues(v, k)
    elif isinstance(o, list):
        for v in o: yield from cues(v)
bad = 0
for i, s in enumerate(S):
    ws = [norm(w["w"]) for w in W[i]]
    if any(w.get("fallback") for w in W[i]): print(f"scene {i}: FALLBACK timing")
    for cu in cues(s["ig"]):
        toks = [norm(t) for t in cu.split()]
        ok = any(ws[j:j + len(toks)] == toks for j in range(len(ws)))
        if not ok: bad += 1; print(f"scene {i}: cue not found: {cu!r}")
print("bad cues:", bad)
