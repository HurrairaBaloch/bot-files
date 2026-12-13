import json,re,numpy as np
from pathlib import Path
import pipeline_audio as A
A.SPEED=0.98
sc=json.load(open("scenes.json")); ad=Path("audio/sent"); ad.mkdir(parents=True,exist_ok=True)
meta=[]
for i,s in enumerate(sc):
    sents=re.split(r"(?<=[.!?])\s+",s["spoken"])
    for j,t in enumerate(sents):
        x=A.trim(A.synth_kokoro(t)); x=x/(np.abs(x).max() or 1)*0.89
        f=f"s{i:02d}_{j:02d}.wav"; A.write_wav(ad/f,x); meta.append({"scene":i,"j":j,"text":t,"file":f,"dur":len(x)/A.SR})
json.dump(meta,open("audio/sent_meta.json","w"),indent=1); print("ok")
