import render as R
from PIL import Image, ImageDraw
W,H=1920,1080
def base(): 
    im=R.BASE.copy(); return im
# A: full map + label
R.FULL=(40,250,1880,1040)
im=base(); R.draw_map(im,R.tl[10]["start"]+40,active=None,packets=False)
A=im.resize((1280,720))
d=ImageDraw.Draw(A); s="WHERE YOUR CLICK GOES"; f=R.fit("mx",96,s,1220)
w=f.getlength(s); d.text((640-w/2,14),s,font=f,fill=R.TXT); d.rectangle((640-w/2,118,640+w/2,128),fill=R.ORA)
A.save("thumb_A.png")
import os,sys
if os.environ.get("ONLY_A"):
    t=Image.open("thumb_A.png").resize((168,94),Image.LANCZOS); t.save("thumb_A_preview_168x94.png"); sys.exit()
# B: contrast BUY -> 8 systems?
B=Image.new("RGB",(1280,720),(0,0,0)); im=base()
R.glow_box(im,(140,380,700,620),R.ORA,r=120,width=6,fill=R.ORA,glow=0.8,blur=24)
d=ImageDraw.Draw(im); R.ctext(d,420,425,"BUY",R.F("mx",150),(10,10,14))
d=ImageDraw.Draw(im)
for k in range(8):
    cx=1050+(k%4)*215; cy=330+(k//4)*240; d.line((700,500,cx-90,cy),fill=(60,66,84),width=4)
for k in range(8):
    n=R.NODES[k+1]; cx=1050+(k%4)*215; cy=330+(k//4)*240; on=k in (3,5)
    R.glow_box(im,(cx-90,cy-90,cx+90,cy+90),n[3] if on else (70,78,100),r=22,width=5,fill=R.PAN,glow=0.6 if on else 0.15,blur=12)
    d=ImageDraw.Draw(im)
    if on: R.icon(d,n[0],cx,cy,110,n[3])
    else: R.ctext(d,cx,cy-62,"?",R.F("mx",110),(150,160,185))
R.ctext(d,W/2,90,"1 CLICK = 8 SYSTEMS?",R.F("mx",130),R.TXT)
R.ctext(d,1365,850,"most devs know 2",R.F("mb",64),R.YEL)
im.resize((1280,720)).save("thumb_B.png")
for x in "AB":
    t=Image.open(f"thumb_{x}.png").resize((168,94)); t.save(f"thumb_{x}_preview_168x94.png")
