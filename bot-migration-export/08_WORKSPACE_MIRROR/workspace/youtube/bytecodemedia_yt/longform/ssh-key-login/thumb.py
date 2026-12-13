# vs thumbnail: password (struck) vs key + signature. Security-cream palette (cream + navy, gold key, crimson wrong).
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1280,720; BG=(255,248,241); NAVY=(30,58,138); GOLD=(180,83,9); RED=(220,38,38); TEAL=(15,118,110); INK=(26,34,56); CARD=(255,255,255); OKC=(21,128,61)
Gd="/usr/share/fonts/truetype/sand-box/google/"
def F(sz,w=900): f=ImageFont.truetype(Gd+"Inter/Inter-VariableFont_opsz,wght.ttf",sz); f.set_variation_by_axes([32,w]); return f
def M(sz): f=ImageFont.truetype(Gd+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",sz); f.set_variation_by_axes([800]); return f
im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
for x in range(20,W,40):
    for y in range(20,H,40): d.ellipse((x-2,y-2,x+2,y+2),fill=(228,222,236))
def card(box,col,fill=CARD,r=28,w=7,ell=False):
    global im,d
    sh=Image.new("RGB",(W,H),(255,255,255)); sd=ImageDraw.Draw(sh)
    (sd.ellipse if ell else (lambda b,**k: sd.rounded_rectangle(b,r,**k)))((box[0]+6,box[1]+14,box[2]+6,box[3]+14),fill=(200,196,210))
    sh=sh.filter(ImageFilter.GaussianBlur(16)); im=ImageChops.multiply(im,sh); d=ImageDraw.Draw(im)
    (d.ellipse if ell else (lambda b,**k: d.rounded_rectangle(b,r,**k)))(box,fill=fill,outline=col,width=w)
d.text((W//2,92),"HOW SSH",font=F(128),fill=NAVY,anchor="mm")
d.text((W//2,212),"LOGS YOU IN",font=F(104),fill=INK,anchor="mm")
card((60,320,560,670),RED)
d.text((310,378),"WHAT YOU THINK",font=F(34),fill=RED,anchor="mm")
d.text((310,480),"password",font=M(70),fill=INK,anchor="mm")
d.rounded_rectangle((95,470,525,486),8,fill=RED)
d.text((310,590),"sent to server?",font=F(42,800),fill=RED,anchor="mm")
card((720,320,1220,670),NAVY)
d.text((970,378),"WHAT REALLY HAPPENS",font=F(34),fill=NAVY,anchor="mm")
# key icon
kx,ky=820,480; d.ellipse((kx-46,ky-46,kx+46,ky+46),outline=GOLD,width=16); d.rounded_rectangle((kx+40,ky-9,kx+170,ky+9),6,fill=GOLD); d.rectangle((kx+130,ky,kx+148,ky+38),fill=GOLD); d.rectangle((kx+158,ky,kx+170,ky+30),fill=GOLD)
d.text((1125,480),"KEY",font=F(64),fill=GOLD,anchor="mm")
d.text((970,590),"only a signature",font=F(42,800),fill=OKC,anchor="mm")
card((570,435,710,575),NAVY,fill=NAVY,ell=True)
d.text((640,505),"VS",font=F(60),fill=(255,255,255),anchor="mm")
im.save("thumb.png"); im.resize((168,94),Image.LANCZOS).save("thumb_preview_168x94.png"); print("ok")
