# Recipe A builder: kokoro af_heart 0.85 per segment, voice from 0.00s, segment-based scene timeline, whisper word times.
import json,sys,re,difflib,os,numpy as np,soundfile as sf
D=os.path.abspath(sys.argv[1]); sc=json.load(open(D+'/script.json'))
GAP=float(os.environ.get('GAP','0.22')); MINITEM=float(os.environ.get('MINITEM','2.05'))
if '--tts' in sys.argv or not os.path.exists(D+'/work/seg0.wav'):
    from kokoro_onnx import Kokoro
    M='/workspace/ai_venvs/models/kokoro/'; k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin')
    for i,s in enumerate(sc):
        a,sr=k.create(s.get('tts',s['text']),voice='af_heart',speed=0.85,lang='en-us')
        # trim leading/trailing silence
        thr=0.01*np.abs(a).max(); nz=np.where(np.abs(a)>thr)[0]; a=a[max(0,nz[0]-int(sr*0.01)):nz[-1]+int(sr*0.05)]
        sf.write(f'{D}/work/seg{i}.wav',a,sr)
segs=[sf.read(f'{D}/work/seg{i}.wav') for i in range(len(sc))]; sr=segs[0][1]
parts=[]; starts=[]; t=0.0
for i,((a,_),s) in enumerate(zip(segs,sc)):
    L=len(a)/sr; starts.append(round(t,3)); slot=L+GAP
    if s['id'].startswith('i'): slot=max(slot,MINITEM)
    if s['id']=='hook': slot=L+float(os.environ.get('HOOKGAP','0.05'))
    pad=int(round(slot*sr))-len(a); parts+=[a,np.zeros(pad)]; t+=int(round(slot*sr))/sr
vo=np.concatenate(parts).astype(np.float32); sf.write(D+'/work/vo.wav',vo,sr)
dur=len(vo)/sr
from faster_whisper import WhisperModel
wm=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8)
norm=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
words=[];nm=0;ntok=0;onsets=[]
for i,s in enumerate(sc):
    st=s['text'].split(); ntok+=len(st); L=len(segs[i][0])/sr
    g,_=wm.transcribe(f'{D}/work/seg{i}.wav',word_timestamps=True,language='en',beam_size=5,condition_on_previous_text=False)
    heard=[(w.word.strip(),w.start,w.end) for x in g for w in x.words]
    sm=difflib.SequenceMatcher(None,[norm(x) for x in st],[norm(h[0]) for h in heard],autojunk=False); tm=[None]*len(st)
    for b in sm.get_matching_blocks():
        for j in range(b.size): tm[b.a+j]=(heard[b.b+j][1],heard[b.b+j][2])
    nm+=sum(x is not None for x in tm)
    # fill unmatched by char-proportional interpolation between neighbours
    for j in range(len(st)):
        if tm[j] is None:
            p=next(((q,tm[q]) for q in range(j-1,-1,-1) if tm[q]),(-1,(0,0))); n=next(((q,tm[q]) for q in range(j+1,len(st)) if tm[q]),(len(st),(L,L)))
            span=(n[1][0]-p[1][1]); k=(j-p[0])/(n[0]-p[0]); a0=p[1][1]+span*(k-1/(n[0]-p[0])) if p[0]>=0 else span*j/max(1,n[0]); a0=max(p[1][1],a0)
            tm[j]=(round(a0,2),round(a0+0.2,2))
    a_=segs[i][0]; thr=0.02*np.abs(a_).max(); on=float(np.argmax(np.abs(a_)>thr))/sr  # measured TTS onset of the segment
    tm[0]=(round(on,3),max(tm[0][1],on+0.1))  # segment-first word: exact (measured) onset instead of whisper
    onsets.append(round(starts[i]+on,3))
    words+=[[round(a+starts[i],2),round(b+starts[i],2),w,i] for w,(a,b) in zip(st,tm)]
    print('seg',i,s['id'],f'{L:.2f}s',sum(x is not None for x in tm),'/',len(st),file=sys.stderr)
json.dump({'words':words,'onsets':onsets,'starts':starts,'dur':dur,'match':nm/ntok},open(D+'/work/words.json','w'))
sp=[w for w in words]; voiced=sum(len(a)/sr for a,_ in segs)
print(json.dumps({'vo_dur':round(dur,2),'words':ntok,'wps_total':round(ntok/dur,2),'wps_voiced':round(ntok/voiced,2),'match':round(nm/ntok,3),'item_slots':[round(starts[i+1]-starts[i],2) for i in range(len(starts)-1)]}))
