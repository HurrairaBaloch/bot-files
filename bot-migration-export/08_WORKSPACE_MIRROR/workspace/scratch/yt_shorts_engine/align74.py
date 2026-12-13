import json,sys,re,difflib,numpy as np,soundfile as sf
D=sys.argv[1];GAP=0.04
sc=json.load(open(D+'/script.json'))
segs=[sf.read(f'{D}/work/seg{i:02d}.wav') for i in range(len(sc))];sr=segs[0][1]
parts=[];starts=[];off=0
for a,_ in segs:
    starts.append(round(off,3));parts+=[a,np.zeros(int(sr*GAP))];off+=len(a)/sr+GAP
vo=np.concatenate(parts).astype(np.float32);sf.write(D+'/work/vo.wav',vo,sr)
from faster_whisper import WhisperModel
wm=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8)
norm=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
words=[];nm=0;nt=0;beats=[]
for i,s in enumerate(sc):
    st=s['text'].split();L=len(segs[i][0])/sr;nt+=len(st)
    g,_=wm.transcribe(f'{D}/work/seg{i:02d}.wav',word_timestamps=True,language='en',beam_size=5,condition_on_previous_text=False)
    heard=[(w.word.strip(),w.start,w.end) for x in g for w in x.words]
    sm=difflib.SequenceMatcher(None,[norm(x) for x in st],[norm(h[0]) for h in heard],autojunk=False);tm=[None]*len(st)
    for b in sm.get_matching_blocks():
        for j in range(b.size):tm[b.a+j]=(heard[b.b+j][1],heard[b.b+j][2])
    nm+=sum(x is not None for x in tm)
    # fill unmatched runs by char-proportional interpolation between neighbouring anchors
    j=0
    while j<len(st):
        if tm[j] is None:
            k=j
            while k<len(st) and tm[k] is None:k+=1
            a0=tm[j-1][1] if j>0 else 0.0; a1=tm[k][0] if k<len(st) else L-0.05
            tot=sum(len(st[q])+1 for q in range(j,k));c=0
            for q in range(j,k):
                s0=a0+(a1-a0)*c/tot;c+=len(st[q])+1;tm[q]=(s0,a0+(a1-a0)*c/tot)
            j=k
        else:j+=1
    tm=[(min(a,L),min(b,L)) for a,b in tm]
    ws=[[round(a+starts[i],3),round(b+starts[i],3),w] for w,(a,b) in zip(st,tm)]
    words+=ws
    beats.append({'id':s['id'],'layout':s['layout'],'t':starts[i],'end':round(starts[i]+L+GAP,3),'text':s['text'],'w':[[round(a-starts[i],3),round(b-starts[i],3),w] for a,b,w in ws]})
beats[0]['t']=0.0
dur=len(vo)/sr
json.dump({'words':words,'match':nm/nt,'beats':beats,'dur':dur},open(D+'/work/words.json','w'),indent=0)
# pacing
sp0=words[0][0];sp1=words[-1][1];gaps=[(words[k+1][0]-words[k][1],words[k][1]) for k in range(len(words)-1)]
big=[(round(g,2),round(t,2)) for g,t in gaps if g>0.35]
print('match',round(nm/nt,3),'dur',round(dur,2),'span',round(sp1-sp0,2),'wps',round(len(words)/(sp1-sp0),2),'first',sp0,'gaps>0.35',big,'gap_total',round(sum(g for g,_ in gaps if g>0.15),2))
for b in beats:print(b['id'],b['t'],round(b['end']-b['t'],2))
