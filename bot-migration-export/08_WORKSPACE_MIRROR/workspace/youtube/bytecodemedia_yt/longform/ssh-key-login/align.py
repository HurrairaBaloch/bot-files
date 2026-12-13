# word-level alignment of DISPLAY tokens (whisper writes digits/acronyms like the script) via pipeline_audio.align_scene
import json
from pathlib import Path
import pipeline_audio as A
v=json.load(open("audio/voice.json"))
for sc in v:
    disp=" ".join(w["d"] for w in sc["words"])
    out=A.align_scene(Path("audio")/sc["file"],disp)
    for w,o in zip(sc["words"],out): w["s"]=o["s"]; w["e"]=o["e"]
    print(sc["id"],sum(1 for o in out if o.get("fallback")))
json.dump(v,open("audio/voice.json","w"),indent=1)
