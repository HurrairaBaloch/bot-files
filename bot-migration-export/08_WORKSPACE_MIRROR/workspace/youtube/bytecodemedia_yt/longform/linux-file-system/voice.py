import json,re,sys,numpy as np
from pathlib import Path
import pipeline_audio as A
A.SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
PR={"etc":"E T C","usr":"user","sbin":"S bin","tmp":"temp","nginx":"engine X","sda":"S D A","proc":"proc","dev":"dev","var":"var","bin":"bin","bash":"bash","log":"log","home":"home","root":"root","null":"null","status":"status"}
WORD={"nginx":"engine X","ls":"L S","journalctl":"journal C T L","usr":"user","sites-available":"sites available","nginx.conf":"engine X dot conf","SSH":"S S H","systemd":"system D","cat":"cat","ss":"S S","-ltnp":"dash L T N P","sudo":"sue doo","cd":"C D"}
def part(p):
    if p in PR: return PR[p]
    if "." in p: a,b=p.split(".",1); return f"{part(a)} dot {b}"
    return p
def spk(tok):
    m=re.match(r"^([^\w/]*)(.*?)([^\w]*)$",tok); pre,core,post=m.groups()
    if core.startswith("/"):
        s=" ".join("slash "+part(x) if x else "slash" for x in core[1:].split("/"))
    elif core in WORD: s=WORD[core]
    else: s=core
    return s+post
sc=json.load(open("script.json")); ad=Path("audio"); ad.mkdir(exist_ok=True)
out=[]
for i,s in enumerate(sc):
    toks=s["n"].split(); sp=[spk(t) for t in toks]; text=" ".join(sp)
    x=A.trim(A.synth_kokoro(text)); x=x/(np.abs(x).max() or 1)*0.89
    f=ad/f"scene_{i:02d}.wav"; A.write_wav(f,x)
    words=A.align_scene(f,text)
    # map display tokens -> first spoken word
    k=0; disp=[]
    for t,sw in zip(toks,sp):
        n=len(sw.split()); disp.append({"d":t,"s":words[k]["s"],"e":words[k+n-1]["e"]}); k+=n
    out.append({"id":s["id"],"file":f.name,"dur":len(x)/A.SR,"spoken":text,"words":disp})
    print(i,round(len(x)/A.SR,2),flush=True)
json.dump(out,open("audio/voice.json","w"),indent=1)
