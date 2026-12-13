import math
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
G="/usr/share/fonts/truetype/sand-box/google/"
def MX(sz,w=900):
    f=ImageFont.truetype(G+"Montserrat/Montserrat-VariableFont_wght.ttf",sz); f.set_variation_by_axes([w]); return f
ORA=(249,115,22);CYA=(34,211,238);TXT=(255,255,255);PAN=(10,14,22)
W,H=1280,720
def dim(c,a): return tuple(int(v*a) for v in c)
def glow(im,draw_fn,blur=18,strength=1.0):
    g=Image.new("RGB",im.size,(0,0,0)); draw_fn(ImageDraw.Draw(g)); g=g.filter(ImageFilter.GaussianBlur(blur))
    if strength!=1: g=Image.eval(g,lambda v:int(min(255,v*strength)))
    return ImageChops.add(im,g)
def chip(d,cx,cy,s,col,w=5,fill=PAN,pins=5):
    h=s/2; d.rounded_rectangle((cx-h,cy-h,cx+h,cy+h),int(s*0.12),fill=fill,outline=col,width=w); pl=s*0.13
    for k in range(pins):
        o=-h+s*(k+1)/(pins+1)
        for a,b,c,e in ((cx+o,cy-h-pl,cx+o,cy-h),(cx+o,cy+h,cx+o,cy+h+pl),(cx-h-pl,cy+o,cx-h,cy+o),(cx+h,cy+o,cx+h+pl,cy+o)): d.line((a,b,c,e),fill=col,width=w)
def grid(d,cx,cy,s,n,col,gap=0.28):
    h=s/2*0.74; cs=2*h/n
    for r in range(n):
        for c in range(n):
            x=cx-h+c*cs;y=cy-h+r*cs;g=cs*gap/2; d.rectangle((x+g,y+g,x+cs-g,y+cs-g),fill=col)
def brain(d,cx,cy,s,col,w=6):
    r=s*0.5
    d.ellipse((cx-r,cy-r*0.8,cx+r*0.08,cy+r*0.8),outline=col,width=w); d.ellipse((cx-r*0.08,cy-r*0.8,cx+r,cy+r*0.8),outline=col,width=w)
    d.line((cx,cy-r*0.75,cx,cy+r*0.75),fill=col,width=w)
    for sg in (-1,1):
        d.arc((cx+sg*r*0.15-(r*0.35 if sg<0 else 0)-r*0.1,cy-r*0.45,cx+sg*r*0.15+(r*0.35 if sg>0 else 0)+r*0.1,cy+r*0.05),200 if sg<0 else -20,340 if sg<0 else 160,fill=col,width=w)
        d.arc((cx+sg*r*0.2-r*0.3,cy,cx+sg*r*0.2+r*0.3,cy+r*0.5),180,360,fill=col,width=w)
def cloud(d,cx,cy,s,col):
    for (dx,dy,r) in ((-0.22,0.05,0.2),(0.0,-0.08,0.27),(0.24,0.05,0.2)): d.ellipse((cx+(dx-r)*s,cy+(dy-r)*s,cx+(dx+r)*s,cy+(dy+r)*s),fill=col)
    d.rounded_rectangle((cx-0.42*s,cy,cx+0.42*s,cy+0.25*s),int(0.12*s),fill=col)
def phone(d,cx,cy,s,col,w=6):
    d.rounded_rectangle((cx-s*0.28,cy-s*0.5,cx+s*0.28,cy+s*0.5),int(s*0.1),outline=col,width=w,fill=PAN)
    d.rounded_rectangle((cx-s*0.08,cy-s*0.44,cx+s*0.08,cy-s*0.40),3,fill=col)
def thumb_A():
    im=Image.new("RGB",(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    f=MX(132); l1="WHICH CHIP"; d.text(((W-f.getlength(l1))/2,-6),l1,font=f,fill=TXT)
    s1="RUNS "; s2="AI?"; tw=f.getlength(s1+s2); x=(W-tw)/2
    d.text((x,128),s1,font=f,fill=TXT); d.text((x+f.getlength(s1),128),s2,font=f,fill=ORA)
    # map
    C=[(330,420),(950,420),(330,612),(950,612)]; O=(640,516)
    def lines(dd):
        for (x,y) in C: dd.line((x,y,O[0],O[1]),fill=CYA,width=5)
    im=glow(im,lines,8,0.9); d=ImageDraw.Draw(im); lines(d)
    tiles=[(C[0],CYA,0.65),(C[1],ORA,1.0),(C[2],CYA,0.9),(C[3],CYA,0.9)]
    S=[140,165,135,135]
    for k,((x,y),col,a) in enumerate(tiles):
        s=S[k]; c=dim(col,a)
        im=glow(im,lambda dd: dd.rounded_rectangle((x-s/2-6,y-s/2-6,x+s/2+6,y+s/2+6),26,outline=c,width=14),26 if k==1 else 16,1.6 if k==1 else 0.9); d=ImageDraw.Draw(im)
        if k==0: chip(d,x,y,s,c); brain(d,x,y,s*0.62,c,6)
        if k==1: chip(d,x,y,s,c,w=6); grid(d,x,y,s,12,c)
        if k==2: chip(d,x,y,s,c); grid(d,x,y,s,5,dim(c,0.6)); cloud(d,x+s*0.42,y-s*0.42,s*0.55,c)
        if k==3: phone(d,x,y,s*1.05,c); chip(d,x,y,s*0.38,c,w=4,pins=3); grid(d,x,y,s*0.38,3,c)
    r=58
    im=glow(im,lambda dd: dd.ellipse((O[0]-r,O[1]-r,O[0]+r,O[1]+r),fill=ORA),30,1.3); d=ImageDraw.Draw(im)
    d.ellipse((O[0]-r,O[1]-r,O[0]+r,O[1]+r),fill=(20,10,4),outline=ORA,width=6)
    fq=MX(84); d.text((O[0]-fq.getlength("?")/2,O[1]-58),"?",font=fq,fill=TXT)
    return im
def thumb_B():
    im=Image.new("RGB",(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    # split glow halves
    im=glow(im,lambda dd:(dd.ellipse((40,140,600,700),fill=dim(ORA,0.35)),dd.ellipse((680,140,1240,700),fill=dim(CYA,0.30))),90,1.0); d=ImageDraw.Draw(im)
    f=MX(200)
    for txt,cx,col in (("GPU",330,ORA),("TPU",950,CYA)):
        im=glow(im,lambda dd: dd.text((cx-f.getlength(txt)/2,20),txt,font=f,fill=col),18,1.2); d=ImageDraw.Draw(im)
        d.text((cx-f.getlength(txt)/2,20),txt,font=f,fill=col)
    fv=MX(110); d.text((640-fv.getlength("VS")/2,70),"VS",font=fv,fill=TXT)
    s=250
    im=glow(im,lambda dd: dd.rounded_rectangle((330-s/2,450-s/2,330+s/2,450+s/2),30,outline=ORA,width=16),24,1.4); d=ImageDraw.Draw(im)
    chip(d,330,450,s,ORA,w=7); grid(d,330,450,s,12,ORA)
    im=glow(im,lambda dd: dd.rounded_rectangle((950-s/2,450-s/2,950+s/2,450+s/2),30,outline=CYA,width=16),24,1.2); d=ImageDraw.Draw(im)
    chip(d,950,450,s,CYA,w=7); grid(d,950,450,s,6,dim(CYA,0.7)); cloud(d,950+s*0.45,450-s*0.45,s*0.55,CYA)
    d.line((640,240,640,640),fill=(60,60,70),width=4)
    return im
for name,fn in (("thumb_A",thumb_A),("thumb_B",thumb_B)):
    im=fn(); im.save(f"{name}.png")
    p=im.resize((168,94),Image.LANCZOS); p.save(f"{name}_preview_168x94.png"); p.resize((672,376),Image.NEAREST).save(f"thumbs/{name}_preview_168x94_x4.png")
