import json,sys,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
M='/workspace/ai_venvs/models/kokoro/'
k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin'); d=sys.argv[1]; sc=json.load(open(d+'/script.json')); out=[]
for s in sc:
    a,sr=k.create(s.get('tts',s['text']),voice='af_heart',speed=0.85,lang='en-us'); a=np.concatenate([a,np.zeros(int(sr*0.35),dtype=a.dtype)])
    sf.write(f"{d}/work/{s['id']}.wav",a,sr); out.append({'id':s['id'],'dur':len(a)/sr,'words':len(s['text'].split())})
json.dump(out,open(d+'/work/timing.json','w'),indent=1); print(out,sum(o['dur'] for o in out))
