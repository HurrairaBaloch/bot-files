# Thumbnail B (Test & Compare): simplified 3-tile map, one accent colour (lime), hook text. Own drawing, no logos, no faces.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math
G="/usr/share/fonts/truetype/sand-box/google/"
def ant(sz):
    f=ImageFont.truetype(G+"Antonio/Antonio-VariableFont_wght.ttf",sz); f.set_variation_by_name("Bold"); return f
W,H=1280,720
BG=(8,6,20);PAN=(16,13,34);ACC=(182,255,58);WHITE=(255,255,255)
def arrowhead(g,x,y,dx,dy,col,s=30):
    n=math.hypot(dx,dy);ux,uy=dx/n,dy/n
    g.polygon([(x,y),(x-ux*s-uy*s*0.7,y-uy*s+ux*s*0.7),(x-ux*s+uy*s*0.7,y-uy*s-ux*s*0.7)],fill=col)
def make(out):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    for x in range(20,W,40):
        for y in range(20,H,40): d.point((x,y),fill=(30,26,52))
    glow=Image.new("RGB",(W,H),(0,0,0));g=ImageDraw.Draw(glow)
    txt=Image.new("RGB",(W,H),(0,0,0));T=ImageDraw.Draw(txt)
    # hook
    fb=ant(136);parts=[("WHAT ",WHITE),("REALLY",ACC),(" HAPPENS?",WHITE)]
    tw=sum(fb.getlength(t) for t,_ in parts);x=(W-tw)/2
    for t,c in parts: T.text((x,-6),t,font=fb,fill=c);x+=fb.getlength(t)
    # tiles
    # widths sized so all three labels share ONE font size (NEXT WORD is longest)
    NWS=[280,330,450];NH,y0=400,205;gap=(W-60-sum(NWS))/2;X=[30,30+NWS[0]+gap,30+NWS[0]+NWS[1]+2*gap]
    names=["YOU","TOKENS","NEXT WORD"];LF=ant(104)
    for k,(n,x,NW) in enumerate(zip(names,X,NWS)):
        g.rounded_rectangle((x,y0,x+NW,y0+NH),34,outline=ACC,width=9);d.rounded_rectangle((x,y0,x+NW,y0+NH),34,fill=PAN)
        cx,cy=x+NW/2,y0+130
        if k==0:
            g.ellipse((cx-38,cy-74,cx+38,cy+2),outline=ACC,width=11);g.arc((cx-72,cy+12,cx+72,cy+140),200,340,fill=ACC,width=11)
        elif k==1:
            for j in range(3):
                bx=cx-111+j*78;g.rounded_rectangle((bx,cy-42,bx+66,cy+42),12,outline=ACC,width=9)
        else:
            g.rounded_rectangle((cx-100,cy-62,cx+100,cy+48),30,outline=ACC,width=10)
            g.polygon([(cx-58,cy+44),(cx-78,cy+84),(cx-20,cy+44)],fill=ACC)
            for j in range(3): px=cx-52+j*52;g.ellipse((px-15,cy-22,px+15,cy+8),fill=WHITE)
        f=LF
        T.text((cx-f.getlength(n)/2,y0+NH-f.size-44),n,font=f,fill=WHITE)
        if k<2:
            a0,a1=x+NW+10,X[k+1]-10;yy=y0+NH/2
            g.line((a0,yy,a1-20,yy),fill=ACC,width=10);arrowhead(g,a1,yy,1,0,ACC)
    blur=glow.filter(ImageFilter.GaussianBlur(16));im=ImageChops.add(im,blur);im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(5)))
    im.paste(glow,(0,0),glow.convert("L").point(lambda v:255 if v>10 else 0))
    tb=txt.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*0.5));im=ImageChops.add(im,tb)
    im.paste(txt,(0,0),txt.convert("L").point(lambda v:255 if v>10 else 0))
    im.save(out,optimize=True)
    im.resize((168,94),Image.LANCZOS).save(out.replace(".png","_preview_168x94.png"))
    im.resize((320,180),Image.LANCZOS).save(out.replace(".png","_preview_320x180.png"))
    # 4x upscale of the small previews for easier eyeballing
    for s in ("168x94","320x180"):
        p=Image.open(out.replace(".png",f"_preview_{s}.png"));p.resize((p.width*4,p.height*4),Image.NEAREST).save(out.replace(".png",f"_preview_{s}_x4.png"))
if __name__=="__main__": make("thumb_B.png")
