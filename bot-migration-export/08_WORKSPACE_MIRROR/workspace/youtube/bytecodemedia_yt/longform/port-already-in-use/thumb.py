from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1280,720; BG=(14,23,38); A=(245,165,36); CY=(56,189,248); R=(244,63,94); INK=(255,255,255); CARD=(22,35,58)
Gd="/usr/share/fonts/truetype/sand-box/google/"
def F(sz,w=900): f=ImageFont.truetype(Gd+"Inter/Inter-VariableFont_opsz,wght.ttf",sz); f.set_variation_by_axes([32,w]); return f
def M(sz): f=ImageFont.truetype(Gd+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",sz); f.set_variation_by_axes([800]); return f
im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
for x in range(20,W,40):
    for y in range(20,H,40): d.ellipse((x-2,y-2,x+2,y+2),fill=(30,44,68))
def glow(box,col,fill=CARD,r=26,w=6,ell=False):
    global im,d
    g=Image.new("RGB",(W,H)); gd=ImageDraw.Draw(g)
    (gd.ellipse if ell else (lambda b,**k: gd.rounded_rectangle(b,r,**k)))(box,outline=col,width=w+14)
    g=g.filter(ImageFilter.GaussianBlur(18)); im=ImageChops.add(im,Image.eval(g,lambda v:int(v*0.8))); d=ImageDraw.Draw(im)
    (d.ellipse if ell else (lambda b,**k: d.rounded_rectangle(b,r,**k)))(box,fill=fill,outline=col,width=w)
d.text((W//2,100),"PORT 3000",font=F(140),fill=A,anchor="mm")
d.text((W//2,235),"ALREADY IN USE?",font=F(104),fill=INK,anchor="mm")
# left: old server owns the port
glow((70,340,520,660),A)
d.text((295,400),"OLD SERVER",font=F(40),fill=A,anchor="mm")
d.text((295,490),"node",font=M(76),fill=INK,anchor="mm")
d.text((295,580),"PID 4812",font=M(52),fill=A,anchor="mm")
# right: new process blocked
glow((760,340,1210,660),CY)
d.text((985,400),"YOU",font=F(40),fill=CY,anchor="mm")
d.text((985,490),"npm run dev",font=M(56),fill=INK,anchor="mm")
d.rounded_rectangle((815,545,1155,615),14,fill=(60,20,34)); d.text((985,580),"EADDRINUSE",font=M(44),fill=R,anchor="mm")
d.line((520,500,620,500),fill=A,width=6); d.line((660,500,760,500),fill=CY,width=6)
glow((560,440,720,560),R,fill=(30,14,20),ell=True)
d.text((640,500),"VS",font=F(66),fill=INK,anchor="mm")
im.save("thumb.png"); im.resize((168,94),Image.LANCZOS).save("thumb_preview_168x94.png"); print("ok")
