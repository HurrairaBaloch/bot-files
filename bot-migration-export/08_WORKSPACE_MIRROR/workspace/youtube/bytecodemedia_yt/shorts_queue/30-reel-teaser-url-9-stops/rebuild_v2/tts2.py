import json,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/workspace/ai_venvs/models/kokoro/kokoro-v1.0.onnx','/workspace/ai_venvs/models/kokoro/voices-v1.0.bin')
L=json.load(open('lines.json'));d=json.load(open('audio/durs.json'))
for i in (0,9):
    a,sr=k.create(L[i],voice='af_heart',speed=1.08,lang='en-us');sf.write(f'audio/s{i:02d}.wav',a,sr);d[i]=len(a)/sr
json.dump(d,open('audio/durs.json','w'));print(d,sum(d))
