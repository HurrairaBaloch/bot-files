from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1280,720; BG=(15,20,16); G=(34,197,94); A=(245,158,11); INK=(236,243,236); CARD=(22,30,24)
Gd="/usr/share/fonts/truetype/sand-box/google/"
def F(sz,w=900): f=ImageFont.truetype(Gd+"Inter/Inter-VariableFont_opsz,wght.ttf",sz); f.set_variation_by_axes([32,w]); return f
def M(sz): f=ImageFont.truetype(Gd+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",sz); f.set_variation_by_axes([800]); return f
im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
for x in range(0,W,40): d.line((x,0,x,H),fill=(22,32,24))
for y in range(0,H,40): d.line((0,y,W,y),fill=(22,32,24))
def glowbox(box,col,fill=CARD,r=22,w=5):
    g=Image.new("RGB",(W,H)); gd=ImageDraw.Draw(g); gd.rounded_rectangle(box,r,outline=col,width=w+10); g=g.filter(ImageFilter.GaussianBlur(16))
    global im,d; im=ImageChops.add(im,Image.eval(g,lambda v:int(v*0.7))); d=ImageDraw.Draw(im); d.rounded_rectangle(box,r,fill=fill,outline=col,width=w)
d.text((60,70),"LINUX",font=F(150),fill=INK); d.text((60,225),"FOLDERS",font=F(150),fill=INK)
d.text((64,400),"FINALLY",font=F(92),fill=G); d.text((64,500),"MAKE SENSE",font=F(92),fill=G)
# tree
rx,ry=1000,95; glowbox((rx-70,ry-55,rx+70,ry+55),G); d.text((rx,ry),"/",font=M(80),fill=G,anchor="mm")
d.line((rx,ry+55,rx,ry+85),fill=(62,85,70),width=5); d.line((790,ry+85,rx,ry+85),fill=(62,85,70),width=5); d.line((790,ry+85,790,230+3*118+46),fill=(62,85,70),width=5)
for i in range(4): d.line((790,230+i*118+46,820,230+i*118+46),fill=(62,85,70),width=5)
items=[("/etc",A),("/bin",G),("/home",G),("/var",A)]
for i,(n,c) in enumerate(items):
    y=230+i*118; x0,x1=820,1220
    glowbox((x0,y,x1,y+92),c); d.text(((x0+x1)//2,y+46),n,font=M(60),fill=INK,anchor="mm")
im.save("thumb.png"); im.resize((168,94),Image.LANCZOS).save("thumb_preview_168x94.png"); print("ok")
