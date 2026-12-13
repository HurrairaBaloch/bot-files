# Per-sentence Kokoro af_heart synthesis + per-sentence faster-whisper word alignment (short clips align reliably).
import json,re,sys,numpy as np
from pathlib import Path
import pipeline_audio as A
from voice_map import spk
BASE=float(sys.argv[1]) if len(sys.argv)>1 else 0.89  # hook 0.95 so 'Wrong.' lands before 0:08
GAP=0.16
sc=json.load(open("script.json")); ad=Path("audio"); ad.mkdir(exist_ok=True)
out=[]; fb=0
for i,s in enumerate(sc):
    A.SPEED=0.95 if s['id']=='hook' else BASE
    sents=re.split(r'(?<=[.?!])\s+',s["n"].strip())
    parts=[]; words=[]; t=0.0
    for j,se in enumerate(sents):
        toks=se.split(); sp=[spk(x) for x in toks]; text=" ".join(sp)
        x=A.trim(A.synth_kokoro(text)); x=x/(np.abs(x).max() or 1)*0.89
        tmp=ad/f"tmp_{i:02d}_{j:02d}.wav"; A.write_wav(tmp,x)
        al=A.align_scene(tmp,text); fb+=sum(1 for o in al if o.get("fallback"))
        k=0
        for tk,sw in zip(toks,sp):
            n=len(sw.split()); words.append({"d":tk,"s":round(t+al[k]["s"],3),"e":round(t+al[k+n-1]["e"],3)}); k+=n
        parts.append(x); t+=len(x)/A.SR
        if j<len(sents)-1: parts.append(np.zeros(int(GAP*A.SR),np.float32)); t+=GAP
        tmp.unlink()
    y=np.concatenate(parts); f=ad/f"scene_{i:02d}.wav"; A.write_wav(f,y)
    out.append({"id":s["id"],"file":f.name,"dur":len(y)/A.SR,"words":words})
    print(i,s["id"],round(len(y)/A.SR,2),len(sents),flush=True)
print("fallback words:",fb)
json.dump(out,open("audio/voice.json","w"),indent=1)
