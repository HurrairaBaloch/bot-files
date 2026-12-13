import sys, subprocess, numpy as np
f=sys.argv[1]; sr=22050
raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.float32)
hop=256; n=len(x)//hop
frames=x[:n*hop].reshape(n,hop)
# spectral flux
win=1024
S=[]
for i in range(0,len(x)-win,hop):
    S.append(np.abs(np.fft.rfft(x[i:i+win]*np.hanning(win)))[:200])
S=np.log1p(np.array(S)); fl=np.maximum(0,np.diff(S,axis=0)).sum(1)
fl=(fl-fl.mean())/fl.std(); fps=sr/hop
rms=np.sqrt((frames**2).mean(1)); 
for s in range(0,int(len(x)/sr),4): print(s, round(20*np.log10(rms[int(s*fps):int((s+4)*fps)].mean()+1e-9),1), end=" | ")
print()
ac=np.correlate(fl,fl,"full")[len(fl)-1:]
lags=np.arange(len(ac))/fps; bpm=60/lags[1:]
m=(bpm>70)&(bpm<180); i=np.argmax(ac[1:][m]); print("bpm",bpm[m][i])
