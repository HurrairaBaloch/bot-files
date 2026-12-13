# Thumbnail C: "the whole machine in one picture" ecosystem map. Own drawing, no logos.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math
G="/usr/share/fonts/truetype/sand-box/google/"
def ant(sz):
    f=ImageFont.truetype(G+"Antonio/Antonio-VariableFont_wght.ttf",sz); f.set_variation_by_name("Bold"); return f
def mono(sz):
    f=ImageFont.truetype(G+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",sz); f.set_variation_by_name("Bold"); return f
W,H=1280,720
BG=(8,6,20);PAN=(16,13,34);MAG=(255,61,165);LIME=(182,255,58);CYAN=(46,230,255);VIO=(160,120,255);ORA=(255,160,60);WHITE=(255,255,255);DIM=(150,140,190)
TOK=[("Write",10930),("\u00b7a",261),("\u00b7birthday",17715),("\u00b7message",3176),("\u00b7for",395),("\u00b7my",922),("\u00b7mom",3317)]  # real tiktoken o200k_base output shown in the video
def arrowhead(g,x,y,dx,dy,col,s=18):
    n=math.hypot(dx,dy);ux,uy=dx/n,dy/n
    g.polygon([(x,y),(x-ux*s-uy*s*0.6,y-uy*s+ux*s*0.6),(x-ux*s+uy*s*0.6,y-uy*s-ux*s*0.6)],fill=col)
def icon(g,k,cx,cy,col):
    if k==0:   # person + small bubble
        g.ellipse((cx-22,cy-44,cx+22,cy),outline=col,width=7);g.arc((cx-42,cy+6,cx+42,cy+80),200,340,fill=col,width=7)
    elif k==1: # token tiles
        for j,c in enumerate((MAG,CYAN,LIME)): x=cx-66+j*46;g.rounded_rectangle((x,cy-26,x+38,cy+26),8,outline=c,width=6)
    elif k==2: # vector grid
        for r in range(3):
            for c in range(4): rr=5+((r*3+c*5)%4)*3;x=cx-48+c*32;y=cy-32+r*32;g.ellipse((x-rr,y-rr,x+rr,y+rr),fill=[MAG,LIME,CYAN,VIO][(r+c)%4])
    elif k==3: # attention: layers with crossing links
        L=[(cx-50,cy-36+j*36) for j in range(3)];R=[(cx+50,cy-36+j*36) for j in range(3)]
        for a in L:
            for b in R: g.line((a,b),fill=col,width=3)
        for p in L+R: g.ellipse((p[0]-9,p[1]-9,p[0]+9,p[1]+9),fill=WHITE)
    elif k==4: # probability bars
        for j,(w,c) in enumerate(((110,LIME),(70,CYAN),(34,VIO))): y=cy-38+j*30;g.rounded_rectangle((cx-58,y,cx-58+w,y+20),9,fill=c)
    elif k==5: # reply bubble with dots
        g.rounded_rectangle((cx-62,cy-40,cx+62,cy+30),22,outline=col,width=6);g.polygon([(cx-36,cy+28),(cx-48,cy+52),(cx-12,cy+28)],fill=col)
        for j,c in enumerate((MAG,LIME,CYAN)): x=cx-34+j*34;g.ellipse((x-10,cy-15,x+10,cy+5),fill=c)
def make_map(out):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    for x in range(20,W,40):
        for y in range(20,H,40): d.point((x,y),fill=(30,26,52))
    glow=Image.new("RGB",(W,H),(0,0,0));g=ImageDraw.Draw(glow)
    txt=Image.new("RGB",(W,H),(0,0,0));T=ImageDraw.Draw(txt)
    # banner
    fb=ant(132);parts=[("HOW ",WHITE),("CHATGPT",LIME),(" WORKS",WHITE)];tw=sum(fb.getlength(t) for t,_ in parts);x=(W-tw)/2
    for t,c in parts: T.text((x,-6),t,font=fb,fill=c);x+=fb.getlength(t)
    g.line((60,168,W-60,168),fill=MAG,width=4)
    # nodes
    nodes=[("YOU",CYAN),("TOKENS",MAG),("EMBEDDINGS",VIO),("ATTENTION",ORA),("PROBABILITIES",LIME),("NEXT WORD",CYAN)]
    fl=ant(40);x0=26;gap=30;y0,y1=212,442
    ws=[max(150,fl.getlength(n)+28) for n,_ in nodes];sc=(W-2*x0-gap*5)/sum(ws);ws=[w*sc for w in ws]
    xs=[];x=x0
    for w in ws: xs.append(x);x+=w+gap
    for k,((n,c),x,w) in enumerate(zip(nodes,xs,ws)):
        g.rounded_rectangle((x,y0,x+w,y1),26,outline=c,width=6);d.rounded_rectangle((x,y0,x+w,y1),26,fill=PAN)
        icon(g,k,x+w/2,y0+90,c)
        f=fl
        while f.getlength(n)>w-16: f=ant(f.size-2)
        T.text((x+w/2-f.getlength(n)/2,y1-66),n,font=f,fill=WHITE)
        if k<5:
            ax0,ax1=x+w+4,xs[k+1]-4;yy=(y0+y1)/2;g.line((ax0,yy,ax1-8,yy),fill=WHITE,width=5);arrowhead(g,ax1,yy,1,0,WHITE,14)
        if k==3: T.text((x+w-50,y0+10),"xN",font=ant(30),fill=ORA)
    # real token tiles strip, linked to TOKENS
    ft=mono(26);fi=mono(17);tx=x0;ty=498;tws=[max(ft.getlength(t),fi.getlength(str(i)))+22 for t,i in TOK];tot=sum(tws)+10*6;tx=(W-tot)/2
    tcx=xs[1]+ws[1]/2
    for yy in range(y1+6,ty-6,14): g.line((tcx,yy,tcx,min(yy+7,ty-6)),fill=MAG,width=3)
    for j,((t,i),w) in enumerate(zip(TOK,tws)):
        c=[MAG,CYAN,LIME,VIO,ORA][j%5];g.rounded_rectangle((tx,ty,tx+w,ty+70),10,outline=c,width=4);d.rounded_rectangle((tx,ty,tx+w,ty+70),10,fill=PAN)
        T.text((tx+11,ty+6),t,font=ft,fill=WHITE);T.text((tx+11,ty+42),str(i),font=fi,fill=c);tx+=w+10
    # loop arrow back from NEXT WORD to YOU (along the bottom)
    lx1=xs[5]+ws[5]/2;lx0=xs[0]+ws[0]/2;ly=640
    fL=ant(44);lab="LOOP: ADD THE WORD, GO AGAIN";lw=fL.getlength(lab)
    g.line((lx1,y1+4,lx1,ly),fill=LIME,width=6);g.line((lx1,ly,W/2+lw/2+20,ly),fill=LIME,width=6);g.line((W/2-lw/2-20,ly,lx0,ly),fill=LIME,width=6);g.line((lx0,ly,lx0,y1+24),fill=LIME,width=6);arrowhead(g,lx0,y1+6,0,-1,LIME,20)
    T.text((W/2-lw/2,ly-32),lab,font=fL,fill=LIME)
    blur=glow.filter(ImageFilter.GaussianBlur(14))
    im=ImageChops.add(im,blur);im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(4)))
    im.paste(glow,(0,0),glow.convert("L").point(lambda v:255 if v>10 else 0))
    tb=txt.filter(ImageFilter.GaussianBlur(8)).point(lambda v:int(v*0.55));im=ImageChops.add(im,tb)
    im.paste(txt,(0,0),txt.convert("L").point(lambda v:255 if v>10 else 0))
    im.save(out);im.resize((168,94),Image.LANCZOS).save(out.replace("thumb_","mobile_").replace(".png","_168.png"))
    return im
if __name__=="__main__": make_map("thumbs/thumb_C_map.png")

def make_map_2row(out):
    """Phone-first variant: same pipeline as a snake (like the video's recap map) so labels can be ~2x bigger."""
    im=Image.new("RGB",(W,H),BG)
    d=ImageDraw.Draw(im)
    for x in range(20,W,40):
        for y in range(20,H,40): d.point((x,y),fill=(30,26,52))
    glow=Image.new("RGB",(W,H),(0,0,0));g=ImageDraw.Draw(glow);txt=Image.new("RGB",(W,H),(0,0,0));T=ImageDraw.Draw(txt)
    fb=ant(120);parts=[("HOW ",WHITE),("CHATGPT",LIME),(" WORKS",WHITE)];tw=sum(fb.getlength(t) for t,_ in parts);x=(W-tw)/2
    for t,c in parts: T.text((x,-8),t,font=fb,fill=c);x+=fb.getlength(t)
    g.line((60,152,W-60,152),fill=MAG,width=4)
    nodes=[("YOU",CYAN),("TOKENS",MAG),("EMBEDDINGS",VIO),("ATTENTION",ORA),("PROBABILITIES",LIME),("NEXT WORD",CYAN)]
    NW,NH=360,232;gx=(W-120-3*NW)/2;X=[60,60+NW+gx,60+2*(NW+gx)]
    pos=[(X[0],176),(X[1],176),(X[2],176),(X[2],462),(X[1],462),(X[0],462)]
    for k,((n,c),(x,y)) in enumerate(zip(nodes,pos)):
        g.rounded_rectangle((x,y,x+NW,y+NH),28,outline=c,width=6);d.rounded_rectangle((x,y,x+NW,y+NH),28,fill=PAN)
        cx=x+NW/2
        if k==1:
            ft=mono(26);fi=mono(17);tt=TOK[:3];ws_=[ft.getlength(t)+22 for t,_ in tt];tx=cx-(sum(ws_)+16)/2
            for j,((t,i),w) in enumerate(zip(tt,ws_)):
                cc=[MAG,CYAN,LIME][j];g.rounded_rectangle((tx,y+28,tx+w,y+100),10,outline=cc,width=4);T.text((tx+11,y+34),t,font=ft,fill=WHITE);T.text((tx+11,y+72),str(i),font=fi,fill=cc);tx+=w+8
        else: icon(g,k,cx,y+74,c)
        f=ant(76)
        while f.getlength(n)>NW-24: f=ant(f.size-2)
        T.text((cx-f.getlength(n)/2,y+NH-f.size-22),n,font=f,fill=WHITE)
        if k==3: T.text((x+NW-58,y+12),"xN",font=ant(34),fill=ORA)
    def arr(x0,y0,x1,y1,col=WHITE):
        g.line((x0,y0,x1-(8 if x1>x0 else -8 if x1<x0 else 0),y1-(8 if y1>y0 else 0)),fill=col,width=6);arrowhead(g,x1,y1,x1-x0,y1-y0,col,16)
    yc=176+NH/2;arr(X[0]+NW+6,yc,X[1]-6,yc);arr(X[1]+NW+6,yc,X[2]-6,yc)
    arr(X[2]+NW/2,176+NH+6,X[2]+NW/2,462-6)
    yc2=462+NH/2;arr(X[2]-6,yc2,X[1]+NW+6,yc2);arr(X[1]-6,yc2,X[0]+NW+6,yc2)
    # loop: NEXT WORD back up to YOU, with label
    lx=X[0]+NW/2;arr(lx,462-6,lx,176+NH+6,LIME)
    fL=ant(34);T.text((lx+16,176+NH+4),"LOOP",font=fL,fill=LIME)
    blur=glow.filter(ImageFilter.GaussianBlur(14));im=ImageChops.add(im,blur);im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(4)))
    im.paste(glow,(0,0),glow.convert("L").point(lambda v:255 if v>10 else 0))
    tb=txt.filter(ImageFilter.GaussianBlur(8)).point(lambda v:int(v*0.55));im=ImageChops.add(im,tb)
    im.paste(txt,(0,0),txt.convert("L").point(lambda v:255 if v>10 else 0))
    im.save(out);im.resize((168,94),Image.LANCZOS).save(out.replace("thumb_","mobile_").replace(".png","_168.png"));return im
if __name__=="__main__": make_map_2row("thumbs/thumb_C2_map_phone.png")
