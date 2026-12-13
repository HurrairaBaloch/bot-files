import json,re,difflib,subprocess,numpy as np
from pathlib import Path
import pipeline_audio as A
from faster_whisper import WhisperModel
M=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8)
n=lambda w: re.sub(r"[^a-z0-9]","",w.lower())
meta=json.load(open("audio/sent_meta.json")); PAD=0.6; GAP=0.24
rep=[]
def tr(x,prompt=None):
    p=np.zeros(int(PAD*16000),np.float32)
    raw=subprocess.run(["ffmpeg","-v","error","-i","-","-f","f32le","-ac","1","-ar","16000","-"],input=open(x,"rb").read(),capture_output=True).stdout
    a=np.concatenate([p,np.frombuffer(raw,np.float32),p])
    segs,_=M.transcribe(a,word_timestamps=True,language='en',beam_size=5,condition_on_previous_text=False,initial_prompt=prompt,vad_filter=False)
    return [(w.word.strip(),w.start-PAD,w.end-PAD) for sg in segs for w in sg.words]
for m in meta:
    script=m["text"].split(); a=[n(w) for w in script]; best=None
    for pr in (None,m["text"]):
        ww=tr("audio/sent/"+m["file"],pr); b=[n(w[0]) for w in ww]
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False); r=sum(bl.size for bl in sm.get_matching_blocks())/len(a)
        if best is None or r>best[0]: best=(r,ww,sm)
        if r>=0.9: break
    r,ww,sm=best; d=m["dur"]; times=[None]*len(script)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=="equal":
            for k in range(i2-i1): times[i1+k]=(max(0,ww[j1+k][1]),min(d,ww[j1+k][2]))
    # interpolate gaps between anchors, weighted by word length
    k=0
    while k<len(script):
        if times[k] is None:
            e=k
            while e<len(script) and times[e] is None: e+=1
            t0=times[k-1][1] if k>0 else 0.0; t1=times[e][0] if e<len(script) else d
            wts=[len(script[q])+1 for q in range(k,e)]; tot=sum(wts); acc=0
            for q in range(k,e):
                s0=t0+(t1-t0)*acc/tot; acc+=wts[q-k]; times[q]=(s0,t0+(t1-t0)*acc/tot)
            k=e
        else: k+=1
    if r<0.9:
        wts=[len(w)+2 for w in script]; tot=sum(wts); acc=0; times=[]
        for q in wts: s0=d*acc/tot; acc+=q; times.append((s0,d*acc/tot))
    m["words"]=[{"w":w,"s":round(t[0],3),"e":round(t[1],3)} for w,t in zip(script,times)]
    rep.append(f"{m['scene']}.{m['j']} r={r:.2f} d={d:.1f} | {' '.join(w[0] for w in ww)}")
# assemble scenes
scenes={}
for m in meta: scenes.setdefault(m["scene"],[]).append(m)
files=[];durs=[];words=[]
for i in sorted(scenes):
    chunks=[];off=0.0;sw=[]
    for m in scenes[i]:
        x=A.read_wav(Path("audio/sent/"+m["file"]))
        sw+=[{"w":w["w"],"s":round(off+w["s"],3),"e":round(off+w["e"],3)} for w in m["words"]]
        chunks+=[x,np.zeros(int(GAP*A.SR),np.float32)]; off+=m["dur"]+GAP
    x=np.concatenate(chunks[:-1]); f=f"scene_{i:02d}.wav"; A.write_wav(Path("audio")/f,x)
    files.append(f); durs.append(len(x)/A.SR); words.append(sw)
json.dump({"voice":A.VOICE,"speed":0.98,"files":files,"durations":durs},open("audio/voice_meta.json","w"),indent=1)
json.dump({"words":words},open("audio/words.json","w"))
open("voice_report.txt","w").write("\n".join(rep)); print("total",sum(durs))
