# per-sentence Kokoro synth. Template: reuses an existing sentence wav when its text is unchanged (cache in audio/sent_meta.json),
# so inserting a CTA line only synthesizes the new sentences.
import json,re,os,numpy as np
from pathlib import Path
import pipeline_audio as A
A.SPEED=0.86
sc=json.load(open("scenes.json")); ad=Path("audio/sent"); ad.mkdir(parents=True,exist_ok=True)
old={}
if os.path.exists("audio/sent_meta.json"):
    for m in json.load(open("audio/sent_meta.json")): old[(m["file"],m["text"])]=m
meta=[];new=0
for i,s in enumerate(sc):
    sents=re.split(r"(?<=[.!?])\s+",s["spoken"])
    for j,t in enumerate(sents):
        f=f"s{i:02d}_{j:02d}.wav"
        if (f,t) in old and (ad/f).exists(): meta.append({k:old[(f,t)][k] for k in("scene","j","text","file","dur")}); continue
        x=A.trim(A.synth_kokoro(t)); x=x/(np.abs(x).max() or 1)*0.89
        A.write_wav(ad/f,x); meta.append({"scene":i,"j":j,"text":t,"file":f,"dur":len(x)/A.SR}); new+=1
json.dump(meta,open("audio/sent_meta.json","w"),indent=1); print("ok new sentences:",new)
