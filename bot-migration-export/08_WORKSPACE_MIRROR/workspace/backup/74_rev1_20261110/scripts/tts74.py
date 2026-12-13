import json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
D=sys.argv[1];speed=float(sys.argv[2])
M='/workspace/ai_venvs/models/kokoro/';k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin')
sc=json.load(open(D+'/script.json'));tot=0;nw=0
for i,s in enumerate(sc):
    a,sr=k.create(s.get('tts',s['text']),voice='af_heart',speed=speed,lang='en-us')
    # trim lead/trail silence
    e=np.abs(a)>0.01;idx=np.where(e)[0];a=a[max(0,idx[0]-int(.02*sr)):idx[-1]+int(.04*sr)]
    sf.write(f'{D}/work/seg{i:02d}.wav',a,sr);L=len(a)/sr;tot+=L;nw+=len(s['text'].split())
    print(i,round(L,2),len(s['text'].split()),round(len(s['text'].split())/L,2))
print('total',round(tot,2),'words',nw,'wps',round(nw/tot,2))
