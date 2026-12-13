import subprocess, numpy as np
f="../music/KevinMacLeod_The_Descent.mp3"; sr=22050; hop=128
raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.float32); win=1024
idx=range(0,len(x)-win,hop)
S=np.log1p(np.array([np.abs(np.fft.rfft(x[i:i+win]*np.hanning(win)))[:300] for i in idx]))
fl=np.concatenate([[0],np.maximum(0,np.diff(S,axis=0)).sum(1)]); fps=sr/hop
best=None
for bpm in np.arange(100,107,0.01):
    P=60/bpm; t=np.arange(len(fl))/fps
    ph=np.exp(2j*np.pi*t/P); c=np.abs((fl*ph).sum())
    if best is None or c>best[0]: best=(c,bpm,np.angle((fl*ph).sum()))
c,bpm,ang=best; P=60/bpm
t0=(-ang/(2*np.pi))*P % P
print("bpm",bpm,"first beat",t0)
# strongest beats in 56-90 window: onset strength at beat times
for k in range(int((56-t0)/P), int((90-t0)/P)):
    tb=t0+k*P; i=int(tb*fps); print(round(tb,3), round(fl[i-3:i+4].max(),1), end="; ")
