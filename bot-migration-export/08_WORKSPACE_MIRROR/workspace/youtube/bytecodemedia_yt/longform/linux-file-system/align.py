import json,re,difflib,numpy as np
from faster_whisper import WhisperModel
import pipeline_audio as A
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8)
EQ=[("nginx","enginex"),("etc","etc")]
def nz(s):
    s=s.lower()
    for a,b in EQ: s=s.replace(a,b)
    return re.sub(r"[^a-z0-9]","",s)
v=json.load(open("audio/voice.json"))
for sc in v:
    segs,_=m.transcribe("audio/"+sc["file"],word_timestamps=True,language="en",beam_size=5)
    ww=[(w.word,w.start,w.end) for s in segs for w in s.words]
    hc="";ht=[]
    for w,s,e in ww:
        c=nz(w); 
        for k,ch in enumerate(c): hc+=ch; ht.append(s+(e-s)*k/max(1,len(c)))
    toks=sc["spoken"].split(); sc_c="";own=[]
    for i,t in enumerate(toks):
        c=nz(t); sc_c+=c; own+= [i]*len(c)
    st=[None]*len(toks)
    sm=difflib.SequenceMatcher(None,sc_c,hc,autojunk=False)
    for a,b,n in sm.get_matching_blocks():
        for k in range(n):
            i=own[a+k]
            if st[i] is None: st[i]=ht[b+k]
    dur=sc["dur"]
    for i in range(len(st)):
        if st[i] is None: st[i]=st[i-1]+0.15 if i else 0
        if i and st[i]<st[i-1]: st[i]=st[i-1]
    ratio=sum(b.size for b in sm.get_matching_blocks())/len(sc_c)
    k=0
    for w in sc["words"]:
        n=len(spk_n) if False else None
    # recompute display mapping by counting spoken words per display token
    import voice_map
    k=0
    for w in sc["words"]:
        n=len(voice_map.spk(w["d"]).split()); w["s"]=round(st[k],3); k+=n
    for j,w in enumerate(sc["words"]): w["e"]=sc["words"][j+1]["s"] if j+1<len(sc["words"]) else dur
    print(sc["id"],round(ratio,2))
json.dump(v,open("audio/voice.json","w"),indent=1)
