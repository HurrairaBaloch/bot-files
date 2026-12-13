from PIL import Image, ImageDraw, ImageFont
import numpy as np
D='overlay_v3/'
src=Image.open('frames/f_01s.png') if False else None
f1=Image.open(D+'t7.5.png').convert('RGB')
# sample blue from original hook
import subprocess
X0,Y0,X1,Y1=120,690,960,925
bg=f1.crop((X0,Y0,X1,Y1))
patch=Image.new('RGBA',(1080,1920),(0,0,0,0))
from PIL import ImageFilter
o=np.array(Image.open(D+'t0_orig.png').convert('RGB')).astype(int)
m=((o[:,:,2]-o[:,:,0])>60).astype(np.uint8)*255
m[:Y0]=0;m[Y1:]=0;m[:,:X0]=0;m[:,X1:]=0
mk=Image.fromarray(m).filter(ImageFilter.MaxFilter(7))
full=Image.new('RGB',(1080,1920));full.paste(bg,(X0,Y0))
patch.paste(full,(0,0),mk)
d=ImageDraw.Draw(patch)
lines=["YOUR == CHECK IS","SILENTLY BREAKING","YOUR JAVA CODE"]
fp='/usr/share/fonts/truetype/sand-box/google/Permanent Marker/PermanentMarker-Regular.ttf'
import glob; fp=glob.glob('/usr/share/fonts/**/PermanentMarker*.ttf',recursive=True)[0]
blue=(29,78,216)
s=100
while True:
    f=ImageFont.truetype(fp,s)
    w=max(d.textlength(l,font=f) for l in lines)
    if w<=740 and s*3.0<=212: break
    s-=2
lh=int(s*0.98); ty=Y0+(Y1-Y0-lh*3)//2-int(s*0.12)
for i,l in enumerate(lines):
    w=int(d.textlength(l,font=f))+8
    li=Image.new('RGBA',(w,lh+30),(0,0,0,0)); ImageDraw.Draw(li).text((4,0),l,font=f,fill=blue)
    li=li.resize((752,lh+30),Image.LANCZOS)
    patch.alpha_composite(li,(164,ty+i*lh))
patch.save(D+'hook_patch.png'); print('hook font',s)
# flash card from repainted code card frame 32.8s
card=Image.open(D+'t32.8.png').convert('RGB').crop((80,480,946,800))
fl=Image.new('RGBA',(1080,1920),(0,0,0,0))
fl.paste(card,(107,960))
dd=ImageDraw.Draw(fl)
dd.rectangle((103,956,977,1284),outline=(220,38,38),width=6)
fl.save(D+'flash.png')
cov=Image.open('backup/v1_41a93e70/cover.png').convert('RGBA'); cov.alpha_composite(patch); cov.convert('RGB').save('cover.png')
# loop card (49.63 s -> end): eraser at once, new text revealed left-to-right like the original draw-in
import os
os.makedirs(D+'loop_seq',exist_ok=True)
er=Image.new('RGBA',(1080,1920),(0,0,0,0)); er.paste(full,(0,0),mk)
txt=Image.new('RGBA',(1080,1920),(0,0,0,0))
for i,l in enumerate(lines):
    w=int(d.textlength(l,font=f))+8
    li=Image.new('RGBA',(w,lh+30),(0,0,0,0)); ImageDraw.Draw(li).text((4,0),l,font=f,fill=blue)
    txt.alpha_composite(li.resize((752,lh+30),Image.LANCZOS),(164,ty+i*lh))
for k in range(60):
    fr=er.copy(); x=int(164+752*min(1,(k+1)/15))
    c=txt.crop((0,0,x,1920)); fr.alpha_composite(c,(0,0)); fr.save(D+'loop_seq/l_%03d.png'%k)
