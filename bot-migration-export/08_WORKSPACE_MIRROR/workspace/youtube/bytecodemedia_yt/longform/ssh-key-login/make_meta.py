# captions.srt + transcript.txt + chapters.txt from timeline.json (display words, voice-aligned)
import json,re
tl=json.load(open('timeline.json')); sc=tl['scenes']
def ts(x): h=int(x//3600); m=int(x%3600//60); s=x%60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}".replace(',1000',',999')
def mmss(x): return f"{int(x)//60}:{int(x)%60:02d}"
cues=[]
for s in sc:
    ws=s['words']; cur=[]
    for i,w in enumerate(ws):
        cur.append(w); txt=' '.join(x['d'] for x in cur)
        end=re.search(r'[.?!,:]$',w['d']) and len(cur)>=3
        if end or len(txt)>38 or i==len(ws)-1:
            nxt=ws[i+1]['s'] if i+1<len(ws) else s['end']
            e=min(nxt, cur[-1]['s']+0.9) if i+1<len(ws) else min(s['end'], cur[-1]['s']+1.2)
            cues.append((cur[0]['s'],max(e,cur[0]['s']+0.6),txt)); cur=[]
with open('captions.srt','w') as f:
    for i,(a,b,t) in enumerate(cues,1): f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
with open('transcript.txt','w') as f:
    for s in sc: f.write(f"[{mmss(s['start'])}] "+' '.join(w['d'] for w in s['words'])+"\n\n")
CH=[('hook','Password myth struck: what SSH really sends'),('keygen','Key pair created: ssh-keygen -t ed25519'),('authkeys','authorized_keys: teach the server your key'),('challenge','Challenge and signed reply'),('session','Session keys: the key exchange before login'),('nothide','What SSH does not hide'),('agent','ssh-agent, passphrase and agent forwarding'),('recap','Recap table')]
st={s['id']:s['start'] for s in sc}
lines=[f"{mmss(0 if i==0 else int(st[k]))} {t}" for i,(k,t) in enumerate(CH)]
open('chapters.txt','w').write('\n'.join(lines)+'\n')
json.dump([[0 if i==0 else int(st[k]),t] for i,(k,t) in enumerate(CH)],open('chapters.json','w'))
print('\n'.join(lines)); print(len(cues),'cues; total',tl['total'],'endcard',tl['endcard'])
