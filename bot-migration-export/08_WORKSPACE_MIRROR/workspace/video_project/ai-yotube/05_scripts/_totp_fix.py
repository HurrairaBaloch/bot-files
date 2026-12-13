"""totp-codes: (1) cut ALL lead silence so the hook voice starts at frame 0 (Nov 27 upgrade 1), shift every word/scene;
(2) snap whisper word edges out of real silences; (3) end the hook hold 0.2 s after the hook audio really ends
(silencedetect). Idempotent: always starts from the .orig mp3 / .orig.json."""
import json, re, subprocess, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "04_projects/remotion-studio"
p = R / "src/videos/totp-codes/data.json"
orig = ROOT / "07_assets/audio/totp-codes/totp-codes-vo.orig.mp3"
dst = R / "public/audio/totp-codes-vo.mp3"
orig.parent.mkdir(parents=True, exist_ok=True)
if not orig.exists(): shutil.copy(dst, orig)
bak = p.with_suffix(".orig.json")
if not bak.exists(): shutil.copy(p, bak)
d = json.loads(bak.read_text())
FPS = 30
def sil_of(f):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", "silencedetect=n=-35dB:d=0.08", "-f", "null", "-"], capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r"silence_start: (-?[0-9.]+)", out)], [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]))
s0 = sil_of(orig)
onset = s0[0][1] if s0[0][0] <= 0.001 else 0.0
cut = max(0.0, round(onset - 0.01, 3))
ws = d["words"]
# hook: also squeeze the pause after "asked" (and any other hook pause) down to 0.04 s (Nov 27 upgrade 1).
hook_ws = [w for w in ws if w["scene"] == "hook"]
hook_end_o = hook_ws[-1]["end"]
removed = [(0.0, cut)]
for a, b in s0:
    if a > cut + 0.05 and b < hook_end_o - 0.05 and b - a > 0.09:
        removed.append((round(a + 0.02, 3), round(b - 0.02, 3)))
keep, prev = [], 0.0
for a, b in removed:
    if a > prev: keep.append((prev, a))
    prev = b
keep.append((prev, None))
parts = "".join(f"[0:a]atrim=start={a}" + (f":end={b}" if b else "") + f",asetpts=PTS-STARTPTS[k{i}];" for i, (a, b) in enumerate(keep))
fc = parts + "".join(f"[k{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(orig), "-filter_complex", fc, "-map", "[o]", "-c:a", "libmp3lame", "-q:a", "2", str(dst)], check=True)
def tmap(t):
    sh = 0.0
    for a, b in removed:
        if t >= b: sh += b - a
        elif t > a: sh += t - a
    return t - sh
total_removed = sum(b - a for a, b in removed)
print("removed", removed)
sil = sil_of(dst)
# number + unit/scale = ONE caption token (tech-expert nit): "12,000 km", "120 milliseconds", "3 round trips", "1 hour".
# The merged token pops when the UNIT starts being spoken, so the number never shows without its unit and no
# unspoken word is visible. Display/timing only; the audio is untouched.
UNITS = {"million", "seconds", "second", "digits", "code", "codes"}
merged = []
i = 0
while i < len(ws):
    w = ws[i]
    if any(ch.isdigit() for ch in w["text"]) and i + 1 < len(ws) and ws[i + 1]["scene"] == w["scene"]:
        nx = ws[i + 1]
        base = nx["text"].lower().rstrip(".,?!")
        if base in UNITS:
            merged.append({**w, "text": w["text"] + " " + nx["text"], "key": True, "start": nx["start"], "end": nx["end"], "numStart": w["start"]})
            i += 2; continue
        if False and w["text"] == "304" and base == "not" and i + 2 < len(ws) and ws[i + 2]["text"].lower().startswith("modified"):
            n2 = ws[i + 2]
            merged.append({**w, "text": f'{w["text"]} {nx["text"]} {n2["text"]}', "key": True, "start": w["start"], "end": n2["end"]})
            i += 3; continue
        if base == "round" and i + 2 < len(ws) and ws[i + 2]["text"].lower().startswith("trip"):
            n2 = ws[i + 2]
            merged.append({**w, "text": f'{w["text"]} {nx["text"]} {n2["text"]}', "key": True, "start": nx["start"], "end": n2["end"], "numStart": w["start"]})
            i += 3; continue
    if w["text"].lower() == "bucket" and i + 1 < len(ws) and ws[i + 1]["scene"] == w["scene"] and ws[i + 1]["text"][0].isdigit():
        nx = ws[i + 1]
        merged.append({**w, "text": w["text"] + " " + nx["text"], "key": w.get("key", False) or nx.get("key", False), "start": nx["start"], "end": nx["end"], "numStart": w["start"]})
        i += 2; continue
    merged.append(w); i += 1
ws[:] = merged
d["words"] = ws
for w in ws:
    w["start"] = round(max(0.0, tmap(w["start"])), 3); w["end"] = round(max(0.05, tmap(w["end"])), 3)
    if "numStart" in w: w["numStart"] = round(max(0.0, tmap(w["numStart"])), 3)
ws[0]["start"] = 0.0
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
sc = d["scenes"]
for i, s in enumerate(sc):
    s["start"] = 0.0 if i == 0 else round(max(s["firstWord"] - 0.18, sc[i - 1]["lastWord"] + 0.02), 3)
for i, s in enumerate(sc):
    s["end"] = sc[i + 1]["start"] if i + 1 < len(sc) else round(tmap(d["scenes"][-1]["end"]), 3)
last_hook = [w for w in ws if w["scene"] == "hook"][-1]
hook_audio_end = next(a for a, b in sil if a > last_hook["start"])
hcut = round(hook_audio_end + 0.2, 3)
sc[0]["end"] = sc[1]["start"] = hcut
for s in sc:
    s["startFrame"], s["endFrame"] = int(round(s["start"] * FPS)), int(round(s["end"] * FPS))
d["durationInFrames"] = sc[-1]["endFrame"]
d["voiceDuration"] = round(d["voiceDuration"] - total_removed, 3)
p.write_text(json.dumps(d, indent=2))
hk = [w for w in ws if w["scene"] == "hook"]
print("cut lead", cut, "| hook words", [(w["text"], w["start"]) for w in hk])
print("hook audio ends", hook_audio_end, "hold ends", hcut, "frame", sc[0]["endFrame"], "| frames", d["durationInFrames"], d["durationInFrames"] / 30)
print("hook gaps", [(a, b) for a, b in sil if a < hook_audio_end])
# hold the final CTA frame ~1.5 s longer (nit): extend the last scene by 45 frames.
d = json.loads(p.read_text())
d["scenes"][-1]["endFrame"] += 45; d["scenes"][-1]["end"] = round(d["scenes"][-1]["endFrame"] / FPS, 3)
d["durationInFrames"] = d["scenes"][-1]["endFrame"]
p.write_text(json.dumps(d, indent=2))
print("final frames", d["durationInFrames"], d["durationInFrames"] / FPS)
# 'Four steps,' as ONE caption token (from _hm_patch.py)
d = json.loads(p.read_text()); ws = d["words"]
for i, w in enumerate(ws):
    if w["scene"] == "recap" and w["text"] == "Four" and ws[i + 1]["text"].startswith("steps"):
        nx = ws.pop(i + 1); w["text"] = "Four " + nx["text"]; w["key"] = True; w["start"] = nx["start"]; w["end"] = nx["end"]; print("merged", w["text"]); break
p.write_text(json.dumps(d, indent=2))
