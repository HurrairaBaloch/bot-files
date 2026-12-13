import json,difflib,re
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8)
sc=json.load(open("scenes.json")); vm=json.load(open("audio/voice_meta.json"))
n=lambda w: re.sub(r"[^a-z0-9]","",w.lower())
allw=[]
for i,s in enumerate(sc):
    segs,_=m.transcribe("audio/"+vm["files"][i],word_timestamps=True,language='en',beam_size=5,condition_on_previous_text=False)
    ww=[(w.word.strip(),w.start,w.end) for sg in segs for w in sg.words]
    script=s["spoken"].split(); a=[n(w) for w in script]; b=[n(w[0]) for w in ww]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False); times=[None]*len(script)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=="equal":
            for k in range(i2-i1): times[i1+k]=(ww[j1+k][1],ww[j1+k][2])
        elif tag=="replace":
            t0,t1=ww[j1][1],ww[j2-1][2]
            for k in range(i2-i1): times[i1+k]=(t0+(t1-t0)*k/(i2-i1),t0+(t1-t0)*(k+1)/(i2-i1))
    for k in range(len(script)):
        if times[k] is None:
            p=next((times[j][1] for j in range(k-1,-1,-1) if times[j]),0.0); times[k]=(p,p+0.1)
    ratio=sum(bl.size for bl in sm.get_matching_blocks())/len(a)
    print(i,round(ratio,2)," ".join(w[0] for w in ww)[:2000])
    allw.append([{"w":w,"s":round(t[0],3),"e":round(t[1],3)} for w,t in zip(script,times)])
json.dump({"words":allw},open("audio/words.json","w"))
