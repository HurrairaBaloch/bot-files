import json,re,os,shutil,sys
D=os.path.abspath(sys.argv[1]); slug=os.path.basename(D)
sc=json.load(open(D+'/script.json')); W=json.load(open(D+'/work/words.json'))
words,starts,vodur=W['words'],W['starts'],W['dur']
norm=lambda x:re.sub(r'[^a-z0-9]','',x.lower()); alias={'25':'twentyfive','dont':'dont'}
segs=[]
for i,s in enumerate(sc):
    sw=[w for w in words if w[3]==i]; ptr=0; head=[]
    acc=False
    for tok in s['head'].split():
        m=re.match(r'^(\*?)(.*?)(\*?)([:,?.!]*)$',tok); a0=bool(m.group(1)); a1=bool(m.group(3))
        if a0: acc=True
        disp=m.group(2)+m.group(4); isacc=acc
        if a1: acc=False
        n=alias.get(norm(disp),norm(disp)); t=None
        for k in range(ptr,len(sw)):
            if norm(sw[k][2])==n: t=sw[k][0]; ptr=k+1; break
        if t is None: raise SystemExit(f'headline word {disp!r} not spoken in seg {s["id"]}')
        head.append([disp,isacc,0.0 if i==0 else round(t,2)])
    end=starts[i+1] if i+1<len(starts) else round(vodur,2)
    segs.append({'id':s['id'],'at':starts[i],'end':end,'head':head,'prop':s['prop'],'text':s['text']})
theme={"id":"login-paper-redgreen","kind":"light","bg":"#F4F1EA","bgBase":"#F4F1EA","bgGrid":"transparent","card":"#FFFFFF","ink":"#14161B","sub":"#5B5F68","accent":"#0E9F6E","accent2":"#0E9F6E","bad":"#E5383B","line":"#D9D3C7","shadow":"0 14px 34px rgba(20,22,27,0.10), 0 2px 6px rgba(20,22,27,0.06)"}
dur=round(vodur+0.5,2)
props={'formatId':'recipeA-checklist','themeId':theme['id'],'theme':theme,'segments':segs,'words':words,'dur':dur,'audio':slug+'.wav','nItems':25,
 'note':'Not a pentest. A pre-ship checklist.','endCard':True,'date':'2026-11-11-test'}
json.dump(props,open(D+'/work/props.json','w'),indent=0)
shutil.copy(D+'/work/vo.wav',f'/workspace/instagram/pipeline/remotion/engine/public/{slug}.wav')
print('segments',len(segs),'dur',dur)
for s in segs: print(s['id'],s['at'],round(s['end']-s['at'],2),' '.join(h[0] for h in s['head']),[h[2] for h in s['head']])
