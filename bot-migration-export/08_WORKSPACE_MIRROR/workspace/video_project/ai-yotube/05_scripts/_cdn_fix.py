"""cdn: (1) cut ALL lead silence so the hook voice starts at frame 0 (Nov 27 upgrade 1), shift every word/scene;
(2) snap whisper word edges out of real silences; (3) end the hook hold 0.2 s after the hook audio really ends
(silencedetect). Idempotent: always starts from the .orig mp3 / .orig.json."""
import json, re, subprocess, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "04_projects/remotion-studio"
p = R / "src/videos/cdn/data.json"
orig = ROOT / "07_assets/audio/cdn/cdn-vo.orig.mp3"
dst = R / "public/audio/cdn-vo.mp3"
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
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(orig), "-af", f"atrim=start={cut},asetpts=PTS-STARTPTS", "-c:a", "libmp3lame", "-q:a", "2", str(dst)], check=True)
sil = sil_of(dst)
ws = d["words"]
# number + unit/scale = ONE caption token (tech-expert nit): "12,000 km", "120 milliseconds", "3 round trips", "1 hour".
# The merged token pops when the UNIT starts being spoken, so the number never shows without its unit and no
# unspoken word is visible. Display/timing only; the audio is untouched.
UNITS = {"km", "milliseconds", "millisecond", "hour", "seconds", "second"}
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
        if base == "round" and i + 2 < len(ws) and ws[i + 2]["text"].lower().startswith("trip"):
            n2 = ws[i + 2]
            merged.append({**w, "text": f'{w["text"]} {nx["text"]} {n2["text"]}', "key": True, "start": nx["start"], "end": n2["end"], "numStart": w["start"]})
            i += 3; continue
    merged.append(w); i += 1
ws[:] = merged
d["words"] = ws
for w in ws:
    w["start"] = round(max(0.0, w["start"] - cut), 3); w["end"] = round(max(0.05, w["end"] - cut), 3)
    if "numStart" in w: w["numStart"] = round(max(0.0, w["numStart"] - cut), 3)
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
    s["end"] = sc[i + 1]["start"] if i + 1 < len(sc) else round(d["scenes"][-1]["end"] - cut, 3)
last_hook = [w for w in ws if w["scene"] == "hook"][-1]
hook_audio_end = next(a for a, b in sil if a > last_hook["start"])
hcut = round(hook_audio_end + 0.2, 3)
sc[0]["end"] = sc[1]["start"] = hcut
for s in sc:
    s["startFrame"], s["endFrame"] = int(round(s["start"] * FPS)), int(round(s["end"] * FPS))
d["durationInFrames"] = sc[-1]["endFrame"]
d["voiceDuration"] = round(d["voiceDuration"] - cut, 3)
p.write_text(json.dumps(d, indent=2))
hk = [w for w in ws if w["scene"] == "hook"]
print("cut lead", cut, "| hook words", [(w["text"], w["start"]) for w in hk])
print("hook audio ends", hook_audio_end, "hold ends", hcut, "frame", sc[0]["endFrame"], "| frames", d["durationInFrames"], d["durationInFrames"] / 30)
print("hook gaps", [(a, b) for a, b in sil if a < hook_audio_end])
