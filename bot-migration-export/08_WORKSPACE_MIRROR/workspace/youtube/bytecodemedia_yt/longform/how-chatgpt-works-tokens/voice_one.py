# re-synthesise ONE scene in place (keeps every other scene's original audio untouched)
import json, sys, numpy as np
from pathlib import Path
import pipeline_audio as A
i=int(sys.argv[1]); sc=json.load(open("script.json"))["scenes"]; ad=Path("audio")
m=json.load(open(ad/"voice_meta.json")); t=A.spoken(sc[i]["narration"])
x=A.trim(A.synth_kokoro(t)); x=x/(np.abs(x).max() or 1)*0.89
A.write_wav(ad/m["files"][i],x); m["texts"][i]=t; m["durations"][i]=len(x)/A.SR
json.dump(m,open(ad/"voice_meta.json","w"),indent=1)
W=json.load(open(ad/"words.json")); W["words"][i]=A.align_scene(ad/m["files"][i],t); json.dump(W,open(ad/"words.json","w"))
print("scene",i,"dur",round(len(x)/A.SR,2))
