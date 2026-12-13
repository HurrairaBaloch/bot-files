#!/usr/bin/env python3
"""Replace the JetBrains Mono '==' ligature in the demo code card (line 3, cells 21-22)
with two plain '=' glyphs copied from line 1 of the same card (ligatures OFF look).
Video re-encoded x264 CRF 18; audio stream copied from the loudnormed input."""
import subprocess, numpy as np, json, sys
from PIL import Image
SRC='backup/v1_loudnorm/reel_efa9a1d2.mp4'; OUT='reel.mp4'
W,H=1080,1920; FPS=30
ref=np.array(Image.open('frames/f_31s.png').convert('RGB')).astype(float)
X0,P=120,18            # cell origin / pitch (px)
LINE_DY=95             # line1 -> line3 vertical offset
# '=' glyph from line1 cell 9
gx0=X0+9*P; gx1=gx0+P
band1=ref[556:600, gx0:gx1]
bg1=ref[556:600, X0+8*P+4:X0+8*P+14].reshape(-1,3).mean(0)
txt=np.array([33,33,38.0])
alpha=np.clip(((bg1-band1)/(bg1-txt)).mean(2),0,1)          # (44,18)
rows=np.where(alpha.max(1)>0.08)[0]; r0,r1=rows.min()+556-2, rows.max()+556+3
alpha=alpha[r0-556:r1-556]                                   # glyph alpha in its cell
Y0,Y1=r0+LINE_DY, r1+LINE_DY                                 # rows to patch on line 3
LX0,LX1=X0+21*P, X0+23*P                                     # '==' cells
# ligature signature from ref frame
def ink(fr): return (fr[Y0:Y1, LX0+2:LX1-2].sum(2)<300)
sig=ink(ref)
t0,t1=int(28.0*FPS), int(33.9*FPS)
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-profile:v','high','-crf','18','-preset','slow','-pix_fmt','yuv420p',
     '-r',str(FPS),'-c:a','copy','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
log=[]; n=0; sz=W*H*3
while True:
    buf=dec.stdout.read(sz)
    if len(buf)<sz: break
    fr=np.frombuffer(buf,np.uint8).reshape(H,W,3).copy()
    if t0<=n<=t1:
        f=fr.astype(float); k=ink(f)
        match=(k&sig).sum()/max(1,(k|sig).sum())
        if match>0.6:
            for half,(cx,sx) in enumerate([(LX0,LX0-P//2),(LX0+P,LX1+P//2)]):
                bgcol=f[Y0:Y1, sx-2:sx+3].mean(1)               # per-row local background
                txtc=f[Y0:Y1, LX0:LX1].reshape(-1,3).min(0)*0+txt
                region=np.repeat(bgcol[:,None,:],P,1)
                a=alpha[:,:,None]
                f[Y0:Y1, cx:cx+P]=region*(1-a)+txt*a
            fr=np.clip(f,0,255).astype(np.uint8); log.append((n,round(n/FPS,3),round(float(match),3),'patched'))
        else:
            log.append((n,round(n/FPS,3),round(float(match),3),'skip'))
    enc.stdin.write(fr.tobytes()); n+=1
enc.stdin.close(); enc.wait(); dec.wait()
json.dump({'frames_total':n,'window':[t0,t1],'rows':[int(Y0),int(Y1)],'cols':[LX0,LX1],'log':log},open('overlay_v2/ligature_patch_log.json','w'),indent=0)
p=[l for l in log if l[3]=='patched']; s=[l for l in log if l[3]=='skip' and l[2]>0.05]
print('frames',n,'patched',len(p),'first',p[0] if p else None,'last',p[-1] if p else None,'partial-skips',s[:10])
