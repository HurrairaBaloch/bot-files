import json,re,difflib,numpy as np
from pathlib import Path
import pipeline_audio as A
A.SPEED=0.98
from faster_whisper import WhisperModel
M=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8)
n=lambda w: re.sub(r"[^a-z0-9]","",w.lower())
sc=json.load(open("scenes.json")); ad=Path("audio"); ad.mkdir(exist_ok=True)
GAP=0.24
files=[];durs=[];words=[];report=[]
for i,s in enumerate(sc):
    sents=re.split(r"(?<=[.!?])\s+",s["spoken"]); chunks=[];off=0.0;sw=[]
    for j,t in enumerate(sents):
        x=A.trim(A.synth_kokoro(t)); x=x/(np.abs(x).max() or 1)*0.89
        A.write_wav(ad/"tmp.wav",x)
        segs,_=M.transcribe(str(ad/"tmp.wav"),word_timestamps=True,language='en',beam_size=5,condition_on_previous_text=False)
        ww=[(w.word.strip(),w.start,w.end) for sg in segs for w in sg.words]
        script=t.split(); a=[n(w) for w in script]; b=[n(w[0]) for w in ww]
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False); ratio=sum(bl.size for bl in sm.get_matching_blocks())/len(a)
        d=len(x)/A.SR; times=[None]*len(script)
        for tag,i1,i2,j1,j2 in sm.get_opcodes():
            if tag=="equal":
                for k in range(i2-i1): times[i1+k]=(ww[j1+k][1],ww[j1+k][2])
            elif tag=="replace":
                t0,t1=ww[j1][1],ww[j2-1][2]
                for k in range(i2-i1): times[i1+k]=(t0+(t1-t0)*k/(i2-i1),t0+(t1-t0)*(k+1)/(i2-i1))
        if ratio<0.6: times=[(d*k/len(script),d*(k+1)/len(script)) for k in range(len(script))]
        for k in range(len(script)):
            if times[k] is None:
                p=next((times[q][1] for q in range(k-1,-1,-1) if times[q]),0.0); times[k]=(p,p+0.1)
        sw+=[{"w":w,"s":round(off+tt[0],3),"e":round(off+tt[1],3)} for w,tt in zip(script,times)]
        report.append(f"{i}.{j} r={ratio:.2f} d={d:.1f} | {' '.join(w[0] for w in ww)}")
        chunks+=[x,np.zeros(int(GAP*A.SR),np.float32)]; off+=d+GAP
    x=np.concatenate(chunks[:-1]); f=f"scene_{i:02d}.wav"; A.write_wav(ad/f,x)
    files.append(f); durs.append(len(x)/A.SR); words.append(sw); print(i,round(durs[-1],2),flush=True)
json.dump({"voice":A.VOICE,"speed":A.SPEED,"files":files,"durations":durs,"texts":[s["spoken"] for s in sc]},open(ad/"voice_meta.json","w"),indent=1)
json.dump({"words":words},open(ad/"words.json","w"))
open("voice_report.txt","w").write("\n".join(report))
print("total",sum(durs), "wpm", 714/sum(durs)*60)
