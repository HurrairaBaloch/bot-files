import json,re
tl=json.load(open('timeline.json'));W=json.load(open('audio/words.json'))['words']
def ts(t):
    ms=int(round(t*1000));return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
M=[(["J","W","Ts"],"JWTs"),(["J","W","T"],"JWT"),(["J","T","I"],"jti"),(["X","S","S"],"XSS"),(["I","D"],"ID"),(["four","oh","one"],"401"),(["two","hundred","OK"],"200 OK"),(["two","hundred"],"200")]
def merge(ws):
    o=[];i=0
    while i<len(ws):
        for pat,rep in M:
            n=len(pat);seg=[w['w'].strip() for w in ws[i:i+n]]
            if len(seg)==n and all(re.sub(r"[^\w]","",a).lower()==p.lower() for a,p in zip(seg,pat)):
                tail=re.sub(r"^[\w']+","",seg[-1]); o.append({'w':rep+tail,'s':ws[i]['s'],'e':ws[i+n-1]['e']});i+=n;break
        else:
            o.append(ws[i]);i+=1
    return o
cues=[];tr=[]
for sc,ws in zip(tl['scenes'],W):
    b=sc['start']+sc['v0'];ws=merge(ws)
    for i in range(0,len(ws),8):
        ch=ws[i:i+8];cues.append([b+ch[0]['s'],b+ch[-1]['e']+0.1,' '.join(w['w'] for w in ch)])
    tr.append(f"[{ts(b)[3:8]}] "+' '.join(w['w'] for w in ws))
for i in range(len(cues)-1): cues[i][1]=min(cues[i][1],cues[i+1][0]-0.01)
open('captions.srt','w').write('\n'.join(f"{n+1}\n{ts(a)} --> {ts(e)}\n{t}\n" for n,(a,e,t) in enumerate(cues)))
open('transcript_timestamped.txt','w').write('\n'.join(tr)+'\n')
open('transcript.txt','w').write(' '.join(re.sub(r'^\[[\d:]+\] ','',x) for x in tr)+'\n')
