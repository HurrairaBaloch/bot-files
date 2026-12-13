# Renders the full EP-001 VO + dialogue with Kokoro (scratch track for timing). Output: audio/vo/EP001_VO_full_scratch.wav
import re, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
M="/workspace/ai_venvs/models/kokoro/"; k=Kokoro(M+"kokoro-v1.0.onnx", M+"voices-v1.0.bin")
V={"VO":("bm_lewis",0.88,"en-gb"),"MARA":("af_heart",0.95,"en-us"),"TOBI":("af_sky",1.05,"en-us"),"BRANNOCH":("am_onyx",0.85,"en-us")}
txt=open("script.md").read().split("## Clean narration")[1].split("---")[0]
lines=[l[2:].strip() for l in txt.splitlines() if l.startswith("> ") and ":" in l]
out=[]; sr=24000; n=0
for l in lines:
    who,t=l.split(":",1); who=who.strip().replace("*",""); t=t.strip()
    if who not in V: continue
    v,sp,lang=V[who]; s,sr=k.create(t,voice=v,speed=sp,lang=lang)
    out += [s, np.zeros(int(sr*(0.7 if who=="VO" else 0.45)))]; n+=1
a=np.concatenate(out); sf.write("audio/vo/EP001_VO_full_scratch.wav",a,sr); print("lines",n,"duration_s",round(len(a)/sr,1))
