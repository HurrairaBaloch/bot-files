import json,numpy as np
from pathlib import Path
import pipeline_audio as A
sc=json.load(open("scenes.json")); ad=Path("audio")
files=[];durs=[];words=[]
for i,s in enumerate(sc):
    t=s["spoken"]; x=A.trim(A.synth_kokoro(t)); x=x/(np.abs(x).max() or 1)*0.89
    f=f"scene_{i:02d}.wav"; A.write_wav(ad/f,x); files.append(f); durs.append(len(x)/A.SR)
    words.append(A.align_scene(ad/f,t)); print(i,round(durs[-1],2),flush=True)
json.dump({"voice":A.VOICE,"speed":A.SPEED,"files":files,"durations":durs,"texts":[s["spoken"] for s in sc]},open(ad/"voice_meta.json","w"),indent=1)
json.dump({"words":words},open(ad/"words.json","w"))
print("total",sum(durs))
