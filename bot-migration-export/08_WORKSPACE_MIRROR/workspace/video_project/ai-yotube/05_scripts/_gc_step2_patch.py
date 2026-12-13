"""garbage-collection: whisper mis-aligned step2 in the full pass (clusters of equal timestamps).
Re-transcribed the step2 slice of the FIXED vo mp3 (31.8-44.2 s) and wrote these frame timings (30 fps). Run after _gc_fix.py."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "04_projects/remotion-studio/src/videos/garbage-collection/data.json"
T = [(965,974),(985,993),(1012,1013),(1013,1022),(1022,1031),(1031,1039),(1039,1042),(1042,1049),(1066,1073),(1073,1077),(1077,1083),(1083,1088),(1088,1096),(1096,1101),(1101,1107),(1107,1114),(1114,1123),(1132,1138),(1138,1146),(1146,1159),(1178,1182),(1182,1190),(1190,1199),(1199,1211),(1220,1224),(1224,1227),(1227,1235),(1244,1248),(1248,1255),(1255,1261),(1261,1271),(1271,1277),(1277,1286),(1286,1291),(1291,1300)]
d = json.loads(p.read_text())
ws = [w for w in d["words"] if w["scene"] == "step2"]
assert len(ws) == len(T) + 1, (len(ws), len(T))
for w, (a, b) in zip(ws[1:], T):
    w["start"], w["end"] = round(a / 30, 3), round(b / 30, 3)
ws[0]["start"], ws[0]["end"] = round(960 / 30, 3), round(965 / 30, 3)
p.write_text(json.dumps(d, indent=2))
print("step2 patched", [(w["text"], round(w["start"] * 30)) for w in ws][:6])
