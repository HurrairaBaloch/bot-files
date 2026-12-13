# shorten internal silences (>0.28s at -40 dBFS, 20ms frames) to 0.22s inside each Kokoro segment
import json,sys,glob,numpy as np,soundfile as sf
D=sys.argv[1]
for f in sorted(glob.glob(D+'/work/seg??.wav')):
    a,sr=sf.read(f);h=int(.02*sr);n=len(a)//h
    rms=np.array([np.sqrt(np.mean(a[i*h:(i+1)*h]**2)+1e-12) for i in range(n)]);sil=20*np.log10(rms)<-40
    out=[];i=0;cut=0
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]:j+=1
            L=(j-i)*h
            keep=L if L<=int(.16*sr) else int(.13*sr)
            out.append(a[i*h:i*h+keep//2]);out.append(a[j*h-(keep-keep//2):j*h]);cut+=L-keep;i=j
        else:out.append(a[i*h:(i+1)*h]);i+=1
    out.append(a[n*h:]);b=np.concatenate(out);sf.write(f,b,sr);print(f[-9:],round(len(a)/sr,2),'->',round(len(b)/sr,2))
