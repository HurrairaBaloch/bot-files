import json,re,numpy as np
from pathlib import Path
import pipeline_audio as A
sc=json.load(open("scenes.json")); ad=Path("audio"); i=6
sents=re.split(r"(?<=[.!?])\s+",sc[i]["spoken"])
gap=np.zeros(int(0.28*A.SR),np.float32); out=[]
for s in sents:
    x=A.trim(A.synth_kokoro(s)); out+= [x/(np.abs(x).max() or 1)*0.89, gap]
x=np.concatenate(out[:-1]); A.write_wav(ad/"scene_06.wav",x)
m=json.load(open(ad/"voice_meta.json")); m["durations"][i]=len(x)/A.SR; json.dump(m,open(ad/"voice_meta.json","w"),indent=1)
print(len(x)/A.SR)
