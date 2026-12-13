# Content-area hold scan: crop y150-1050 (caption excluded), 240x112 gray @60fps.
# A frame is "same" as the span anchor if fewer than 0.3% of pixels differ by >12 levels (ignores the blinking cursor).
import subprocess,sys,numpy as np
src=sys.argv[1]; out=sys.argv[2] if len(sys.argv)>2 else None
W,H=240,112; fps=60
p=subprocess.Popen(["ffmpeg","-v","error","-i",src,"-vf","crop=1920:900:0:150,scale=240:112,format=gray","-f","rawvideo","-"],stdout=subprocess.PIPE)
n=W*H; anchor=None; a0=0; i=0; spans=[]
while True:
    b=p.stdout.read(n)
    if len(b)<n: break
    f=np.frombuffer(b,np.uint8).astype(np.int16)
    if anchor is None or (np.abs(f-anchor)>12).mean()>0.003:
        if anchor is not None: spans.append((a0/fps,i/fps))
        anchor=f; a0=i
    i+=1
spans.append((a0/fps,i/fps))
T=i/fps
def ts(x): return f"{int(x)//60}:{x%60:05.2f}"
L=[f"hold_scan: {src}","method: ffmpeg crop=1920:900:0:150 (y150-1050, caption excluded), scale 240x112 gray, 60fps; frame counts as changed when >0.3% of pixels differ by >12/255 from the span's first frame",f"frames {i}, duration {T:.2f}s","static spans > 2.0s:"]
long=[(a,b) for a,b in spans if b-a>2.0]
for a,b in long: L.append(f"  {ts(a)} - {ts(b)}  {b-a:.2f}s")
mx=max(spans,key=lambda x:x[1]-x[0])
L.append(f"count >2s: {len(long)}; count >3s: {sum(1 for a,b in spans if b-a>3.0)}")
L.append(f"MAX content hold: {mx[1]-mx[0]:.2f}s at {ts(mx[0])}")
txt="\n".join(L); print(txt)
if out: open(out,"w").write(txt+"\n")
