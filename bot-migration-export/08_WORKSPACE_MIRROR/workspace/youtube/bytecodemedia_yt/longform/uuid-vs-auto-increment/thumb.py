from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1280,720; BG=(8,26,18); G=(16,185,129); R=(244,63,94); INK=(255,255,255); CARD=(14,40,28)
Gd="/usr/share/fonts/truetype/sand-box/google/"
def F(sz,w=900): f=ImageFont.truetype(Gd+"Inter/Inter-VariableFont_opsz,wght.ttf",sz); f.set_variation_by_axes([32,w]); return f
def M(sz): f=ImageFont.truetype(Gd+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",sz); f.set_variation_by_axes([800]); return f
im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
for x in range(20,W,40):
    for y in range(20,H,40): d.ellipse((x-2,y-2,x+2,y+2),fill=(20,52,36))
def glow(box,col,fill=CARD,r=26,w=6,ell=False):
    global im,d
    g=Image.new("RGB",(W,H)); gd=ImageDraw.Draw(g)
    (gd.ellipse if ell else (lambda b,**k: gd.rounded_rectangle(b,r,**k)))(box,outline=col,width=w+14)
    g=g.filter(ImageFilter.GaussianBlur(18)); im=ImageChops.add(im,Image.eval(g,lambda v:int(v*0.8))); d=ImageDraw.Draw(im)
    (d.ellipse if ell else (lambda b,**k: d.rounded_rectangle(b,r,**k)))(box,fill=fill,outline=col,width=w)
d.text((W//2,105),"YOUR IDs",font=F(140),fill=INK,anchor="mm")
d.text((W//2,240),"LEAK DATA?",font=F(140),fill=INK,anchor="mm")
bb=d.textbbox((W//2,240),"LEAK DATA?",font=F(140),anchor="mm"); w0=d.textlength("LEAK ",font=F(140))
d.text((bb[0],240),"LEAK",font=F(140),fill=R,anchor="lm")
# left INT card
glow((70,350,520,660),R)
for i,n in enumerate(["1","2","3"]):
    y=372+i*74; d.rounded_rectangle((105,y,485,y+60),14,fill=(40,24,30)); d.text((140,y+30),n,font=M(54),fill=R,anchor="lm"); d.text((230,y+30),"order",font=F(38,700),fill=(230,200,205),anchor="lm")
d.text((295,618),"INT",font=F(44),fill=R,anchor="mm")
# right UUID card
glow((760,350,1210,660),G)
for i,n in enumerate(["01a1abcb","01a1abcc","01a1abcd"]):
    y=372+i*74; d.rounded_rectangle((795,y,1175,y+60),14,fill=(14,60,40)); d.text((985,y+30),n+"…",font=M(44),fill=(167,243,208),anchor="mm")
d.text((985,618),"UUID v7",font=F(44),fill=G,anchor="mm")
d.line((520,505,620,505),fill=(56,189,148),width=6); d.line((660,505,760,505),fill=(56,189,148),width=6)
glow((560,445,720,565),(245,158,11),fill=(20,20,12),ell=True)
d.text((640,505),"VS",font=F(70),fill=INK,anchor="mm")
im.save("thumb.png"); im.resize((168,94),Image.LANCZOS).save("thumb_preview_168x94.png"); print("ok")
