# Neon flow-map thumbnail (own drawing, no logos): whole URL journey in one picture.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math
G="/usr/share/fonts/truetype/sand-box/google/"
def ant(sz):
    f=ImageFont.truetype(G+"Antonio/Antonio-VariableFont_wght.ttf",sz); f.set_variation_by_name("Bold"); return f
W,H=1280,720
BG=(8,6,20);PAN=(16,13,34);MAG=(255,61,165);LIME=(182,255,58);CYAN=(46,230,255);VIO=(160,120,255);ORA=(255,160,60);WHITE=(255,255,255)
def ah(g,x,y,dx,dy,col,s=18):
    n=math.hypot(dx,dy);ux,uy=dx/n,dy/n
    g.polygon([(x,y),(x-ux*s-uy*s*0.6,y-uy*s+ux*s*0.6),(x-ux*s+uy*s*0.6,y-uy*s-ux*s*0.6)],fill=col)
def icon(g,k,cx,cy,c):
    if k==0: # browser window with address bar
        g.rounded_rectangle((cx-70,cy-44,cx+70,cy+44),10,outline=c,width=6);g.line((cx-70,cy-20,cx+70,cy-20),fill=c,width=5)
        g.rounded_rectangle((cx-40,cy-38,cx+60,cy-26),5,fill=c)
        for j in range(3): g.ellipse((cx-64+j*10,cy-36,cx-58+j*10,cy-30),fill=WHITE)
    elif k==1: # phonebook / lookup: magnifier
        g.ellipse((cx-42,cy-42,cx+22,cy+22),outline=c,width=7);g.line((cx+14,cy+14,cx+46,cy+46),fill=c,width=10)
    elif k==2: # handshake: two arrows
        g.line((cx-60,cy-16,cx+50,cy-16),fill=c,width=6);ah(g,cx+62,cy-16,1,0,c,18)
        g.line((cx+60,cy+16,cx-50,cy+16),fill=c,width=6);ah(g,cx-62,cy+16,-1,0,c,18)
    elif k==3: # padlock
        g.arc((cx-28,cy-56,cx+28,cy+4),180,360,fill=c,width=8);g.line((cx-28,cy-26,cx-28,cy-6),fill=c,width=8);g.line((cx+28,cy-26,cx+28,cy-6),fill=c,width=8)
        g.rounded_rectangle((cx-44,cy-8,cx+44,cy+48),10,outline=c,width=7);g.ellipse((cx-8,cy+10,cx+8,cy+26),fill=c)
    elif k==4: # server rack
        for j in range(3):
            y=cy-46+j*32;g.rounded_rectangle((cx-56,y,cx+56,y+26),6,outline=c,width=5);g.ellipse((cx+34,y+8,cx+44,y+18),fill=WHITE)
    elif k==5: # rendered page blocks
        g.rounded_rectangle((cx-62,cy-46,cx+62,cy+46),10,outline=c,width=6);g.rectangle((cx-46,cy-30,cx+46,cy-14),fill=c)
        g.rectangle((cx-46,cy-2,cx-6,cy+32),fill=MAG);g.rectangle((cx+6,cy-2,cx+46,cy+8),fill=CYAN);g.rectangle((cx+6,cy+20,cx+46,cy+30),fill=VIO)
def make(out):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    for x in range(20,W,40):
        for y in range(20,H,40): d.point((x,y),fill=(30,26,52))
    glow=Image.new("RGB",(W,H),(0,0,0));g=ImageDraw.Draw(glow);txt=Image.new("RGB",(W,H),(0,0,0));T=ImageDraw.Draw(txt)
    fb=ant(124);parts=[("URL ",CYAN),("TO ",WHITE),("PAGE",LIME)];tw=sum(fb.getlength(t) for t,_ in parts);x=(W-tw)/2
    for t,c in parts: T.text((x,-8),t,font=fb,fill=c);x+=fb.getlength(t)
    g.line((60,152,W-60,152),fill=MAG,width=4)
    nodes=[("BROWSER",CYAN),("DNS",MAG),("TCP",ORA),("TLS",VIO),("SERVER",LIME),("RENDER",CYAN)]
    NW,NH=360,232;gx=(W-120-3*NW)/2;X=[60,60+NW+gx,60+2*(NW+gx)]
    pos=[(X[0],176),(X[1],176),(X[2],176),(X[2],462),(X[1],462),(X[0],462)]
    for k,((n,c),(x,y)) in enumerate(zip(nodes,pos)):
        g.rounded_rectangle((x,y,x+NW,y+NH),28,outline=c,width=6);d.rounded_rectangle((x,y,x+NW,y+NH),28,fill=PAN)
        cx=x+NW/2;icon(g,k,cx,y+74,c)
        f=ant(80)
        while f.getlength(n)>NW-24: f=ant(f.size-2)
        T.text((cx-f.getlength(n)/2,y+NH-f.size-22),n,font=f,fill=WHITE)
        T.text((x+18,y+10),str(k+1),font=ant(36),fill=c)
    def arr(x0,y0,x1,y1,col=WHITE):
        g.line((x0,y0,x1-(8 if x1>x0 else -8 if x1<x0 else 0),y1-(8 if y1>y0 else 0)),fill=col,width=6);ah(g,x1,y1,x1-x0,y1-y0,col,16)
    yc=176+NH/2;arr(X[0]+NW+6,yc,X[1]-6,yc);arr(X[1]+NW+6,yc,X[2]-6,yc)
    arr(X[2]+NW/2,176+NH+6,X[2]+NW/2,462-6)
    yc2=462+NH/2;arr(X[2]-6,yc2,X[1]+NW+6,yc2);arr(X[1]-6,yc2,X[0]+NW+6,yc2)
    blur=glow.filter(ImageFilter.GaussianBlur(14));im=ImageChops.add(im,blur);im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(4)))
    im.paste(glow,(0,0),glow.convert("L").point(lambda v:255 if v>10 else 0))
    tb=txt.filter(ImageFilter.GaussianBlur(8)).point(lambda v:int(v*0.55));im=ImageChops.add(im,tb)
    im.paste(txt,(0,0),txt.convert("L").point(lambda v:255 if v>10 else 0))
    im.save(out);im.resize((168,94),Image.LANCZOS).save(out.replace(".png","_168.png"))
make("thumbs/thumb_D_map.png")
