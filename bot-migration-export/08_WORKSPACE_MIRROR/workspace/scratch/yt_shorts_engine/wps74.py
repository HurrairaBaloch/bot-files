import json,sys,numpy as np,soundfile as sf
D=sys.argv[1];a,sr=sf.read(D+'/work/vo.wav');h=int(.01*sr);n=len(a)//h
db=20*np.log10(np.array([np.sqrt(np.mean(a[i*h:(i+1)*h]**2)+1e-12) for i in range(n)]))
sil=db<-40;runs=[];i=0
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]:j+=1
        runs.append((i*0.01,(j-i)*0.01));i=j
    else:i+=1
W=json.load(open(D+'/work/words.json'));w=W['words'];span=w[-1][1]-w[0][0]
inner=[r for r in runs if r[0]>0.05 and r[0]+r[1]<len(a)/sr-0.05]
rep={'words':len(w),'first_word_s':w[0][0],'speech_span_s':round(span,2),'wps':round(len(w)/span,2),'silence_runs_over_0.35s':[(round(s,2),round(d,2)) for s,d in inner if d>0.35],'total_silence_s(>=0.1s runs,-40dBFS)':round(sum(d for s,d in inner if d>=0.1),2),'silence_pct_of_runtime':round(100*sum(d for s,d in inner if d>=0.1)/(len(a)/sr),1),'max_silence_s':round(max(d for s,d in inner),2)}
print(json.dumps(rep,indent=1))
