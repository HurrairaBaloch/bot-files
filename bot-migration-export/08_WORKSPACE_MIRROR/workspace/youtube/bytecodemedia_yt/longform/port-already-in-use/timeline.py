import json,numpy as np,pipeline_audio as A
v=json.load(open("audio/voice.json")); SR=A.SR
LEAD,GAP=0.3,0.5
t=LEAD; parts=[np.zeros(int(LEAD*SR),np.float32)]; scenes=[]
for i,s in enumerate(v):
    x=A.read_wav("audio/"+s["file"])
    scenes.append({"id":s["id"],"start":round(t,3),"vdur":round(s["dur"],3),"words":[{"d":w["d"],"s":round(t+w["s"],3)} for w in s["words"]]})
    parts.append(x); t+=s["dur"]
    if i<len(v)-1: parts.append(np.zeros(int(GAP*SR),np.float32)); t+=GAP
out=scenes[-1]; ec=next(w["s"] for w in out["words"] if w["d"]=="If")-0.2
total=max(t+3.0, ec+20.5)
parts.append(np.zeros(int((total-t)*SR)+SR,np.float32))
A.write_wav("audio/vo_raw.wav",np.concatenate(parts))
for i,s in enumerate(scenes): s["end"]=scenes[i+1]["start"] if i+1<len(scenes) else total
json.dump({"fps":60,"total":round(total,3),"endcard":round(ec,3),"scenes":scenes},open("timeline.json","w"),indent=1)
print(total,ec)
