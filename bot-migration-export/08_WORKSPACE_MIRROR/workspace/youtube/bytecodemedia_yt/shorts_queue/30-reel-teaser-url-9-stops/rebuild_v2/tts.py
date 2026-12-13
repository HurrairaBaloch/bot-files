import json,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('/workspace/ai_venvs/models/kokoro/kokoro-v1.0.onnx','/workspace/ai_venvs/models/kokoro/voices-v1.0.bin')
L=json.load(open('lines.json'));out=[]
for i,t in enumerate(L):
    a,sr=k.create(t,voice='af_heart',speed=1.08,lang='en-us')
    sf.write(f'audio/s{i:02d}.wav',a,sr);out.append(len(a)/sr)
json.dump(out,open('audio/durs.json','w'));print(out,sum(out))
