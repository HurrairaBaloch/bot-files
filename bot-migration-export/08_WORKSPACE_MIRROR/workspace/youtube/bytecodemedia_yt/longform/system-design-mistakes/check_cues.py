import json
sc = json.load(open("script_scenes.json"))["scenes"]
W = json.load(open("audio/words.json"))["words"]
n = lambda x: "".join(ch for ch in x.lower() if ch.isalnum())
def found(ws, cue):
    toks = [n(x) for x in cue.split() if n(x)]
    return any(all(i + j < len(ws) and n(ws[i + j]["w"]).startswith(tk) for j, tk in enumerate(toks)) for i in range(len(ws)))
KEYS = {"cue", "until", "t0", "from", "stop", "burst", "cut", "sum_cue"}
bad = []
def walk(o, i, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in KEYS and isinstance(v, str) and not found(W[i], v): bad.append((i, path + "." + k, v))
            elif k in ("ramp", "cues") and isinstance(v, list):
                for x in v:
                    if isinstance(x, str) and not found(W[i], x): bad.append((i, path + "." + k, x))
            elif k == "seq":
                for x in v:
                    if not found(W[i], x[0]): bad.append((i, "seq", x[0]))
            elif k == "bars":
                for x in v:
                    if not found(W[i], x[3]): bad.append((i, "bars", x[3]))
            elif k == "items" and o.get("type") == "signals":
                for x in v:
                    if not found(W[i], x): bad.append((i, "signal", x))
            elif k == "steps" and isinstance(v, list):
                for x in v:
                    if not found(W[i], x[0]): bad.append((i, "steps", x[0]))
            else: walk(v, i, path + "." + k)
    elif isinstance(o, list):
        for x in o: walk(x, i, path)
for i, s in enumerate(sc): walk(s["ig"], i)
print("missing cues:", bad if bad else "none")
