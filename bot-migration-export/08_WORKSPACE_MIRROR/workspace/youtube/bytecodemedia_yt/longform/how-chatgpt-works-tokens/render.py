# render.py - How ChatGPT Works (neon violet/magenta/lime "growing spine" look). PIL frames -> ffmpeg.
import json, math, re, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import acr
W,H,FPS=1920,1080,30
SC=json.load(open("script.json"))["scenes"]; VM=json.load(open("audio/voice_meta.json"))
RAW=json.load(open("audio/words.json"))["words"]; WD=[acr.merge(w) for w in RAW]
LEAD,TAIL,ENDHOLD=0.35,0.75,8.0
tl=[];t=0.0
for i,d in enumerate(VM["durations"]):
    lead=0.0 if i==0 else LEAD; tail=TAIL+(ENDHOLD if i==len(SC)-1 else 0)
    tl.append({"start":t,"v0":lead,"vdur":d,"dur":lead+d+tail}); t+=lead+d+tail
TOTAL=t
G="/usr/share/fonts/truetype/sand-box/google/"
BASIC=ImageFont.Layout.BASIC
_fc={}
def F(kind,sz):
    k=(kind,sz)
    if k in _fc: return _fc[k]
    if kind in("sg","sgm"):
        f=ImageFont.truetype(G+"Space Grotesk/SpaceGrotesk-VariableFont_wght.ttf",sz,layout_engine=BASIC); f.set_variation_by_name("Bold" if kind=="sg" else "Medium")
    elif kind=="ant":
        f=ImageFont.truetype(G+"Antonio/Antonio-VariableFont_wght.ttf",sz,layout_engine=BASIC); f.set_variation_by_name("Bold")
    elif kind in("mono","monob"):
        f=ImageFont.truetype(G+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",sz,layout_engine=BASIC); f.set_variation_by_name("Bold" if kind=="monob" else "Regular")
    elif kind=="ur":
        f=ImageFont.truetype(G+"Noto Naskh Arabic/NotoNaskhArabic-VariableFont_wght.ttf",sz,layout_engine=ImageFont.Layout.RAQM); f.set_variation_by_name("Bold")
    _fc[k]=f; return f
BG=(8,6,20);DOT=(26,21,48);PAN=(17,13,38);PAN2=(27,21,58);LINE=(58,48,100);TXT=(242,240,252);DIM=(150,142,185)
MAG=(255,61,165);LIME=(182,255,58);CYAN=(46,230,255);VIO=(160,120,255);ORA=(255,160,60);RED=(255,80,90)
def ease(x): x=max(0.0,min(1.0,x)); return 1-(1-x)**3
def back(x):
    x=max(0.0,min(1.0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def dimc(c,a): return tuple(int(BG[k]+(c[k]-BG[k])*a) for k in range(3))
# ---------- word cues ----------
def _n(w): return re.sub(r"[^\w']","",w).lower()
def cue(i,word,nth=0,default=None):
    ws=RAW[i];k=-1
    for j,w in enumerate(ws):
        if w["w"]==word or _n(w["w"])==_n(word):
            k+=1
            if k==nth: return tl[i]["v0"]+w["s"]
    if default is None: print("CUE MISS",i,word,file=sys.stderr); return tl[i]["v0"]
    return default
CUES={}
def Cseq(i,words):
    out=[];prev=-1
    for wd in words:
        for j in range(8):
            t=C(i,wd,j) if any(_n(w["w"])==_n(wd) for w in RAW[i]) else C(i,wd)
            if t>prev: break
        out.append(t);prev=t
    return out
def C(i,word,nth=0):
    key=(i,word,nth)
    if key not in CUES: CUES[key]=cue(i,word,nth)
    return CUES[key]
def frac(i,f): return tl[i]["v0"]+tl[i]["vdur"]*f
# ---------- primitives ----------
def glow_box(im,box,col,r=18,width=4,fill=PAN,glow=0.6,blur=14):
    x0,y0,x1,y1=[int(v) for v in box]
    if glow>0:
        pad=blur*2; g=Image.new("RGB",(x1-x0+2*pad,y1-y0+2*pad),(0,0,0)); gd=ImageDraw.Draw(g)
        gd.rounded_rectangle((pad,pad,pad+x1-x0,pad+y1-y0),r,outline=tuple(int(c*glow) for c in col),width=width+6)
        g=g.filter(ImageFilter.GaussianBlur(blur))
        base=im.crop((x0-pad,y0-pad,x1+pad,y1+pad))
        from PIL import ImageChops
        im.paste(ImageChops.add(base,g),(x0-pad,y0-pad))
    d=ImageDraw.Draw(im); d.rounded_rectangle((x0,y0,x1,y1),r,fill=fill,outline=col,width=width)
def ctext(d,cx,y,s,f,fill):
    d.text((cx-f.getlength(s)/2,y),s,font=f,fill=fill)
def fit(kind,sz,s,maxw,minsz=16):
    while sz>minsz and F(kind,sz).getlength(s)>maxw: sz-=2
    return F(kind,sz)
def arrow(d,x0,y0,x1,y1,col,w=4,head=12):
    d.line((x0,y0,x1,y1),fill=col,width=w); a=math.atan2(y1-y0,x1-x0)
    d.polygon([(x1,y1),(x1-head*math.cos(a-0.45),y1-head*math.sin(a-0.45)),(x1-head*math.cos(a+0.45),y1-head*math.sin(a+0.45))],fill=col)
def pill(d,x,y,s,f,bg,fg,pad=18,h=None):
    w=f.getlength(s)+2*pad; hh=h or int(f.size*1.6)
    d.rounded_rectangle((x,y,x+w,y+hh),hh//2,fill=bg); d.text((x+pad,y+(hh-f.size)/2-f.size*0.12),s,font=f,fill=fg); return w
def tagr(d,s,col=LIME,fg=(10,10,20)):     # top-right of panel
    f=F("sg",24);w=f.getlength(s)+36; pill(d,PX1-w-16,PY0+16,s,f,col,fg)
def show(s): return "\u00b7"+s[1:] if s.startswith(" ") else s
# ---------- layout ----------
PX0,PX1,PY0,PY1=500,1885,150,930; PCX=(PX0+PX1)//2
NODES=[("PROMPT",CYAN),("TOKENS",MAG),("IDs",VIO),("EMBEDDINGS",VIO),("ATTENTION xN",LIME),("PROBABILITIES",ORA),("NEXT WORD",CYAN)]
SATS=[("CONTEXT",1,CYAN),("TEMPERATURE",6,ORA),("PRE-TRAIN",4,VIO),("RLHF",3,MAG),("GUESSES!",5,RED)]
ACTIVE={"prompt":0,"chips":1,"code":1,"ids":2,"emb":3,"bignum":3,"attn":4,"layers":4,"heads":4,"vocab":5,"bars":5,"loop":6,"loop2":6,
        "window":-2,"cards":-1,"train":4,"continuer":4,"stages":4,"rlhf":4,"nocheck":6,"exam":5}
def bg(im,d):
    d.rectangle((0,0,W,H),fill=BG)
    for y in range(24,H,48):
        for x in range(24,W,48): d.point((x,y),fill=DOT); d.point((x+1,y),fill=DOT)
def header(im,d,s,lt):
    sec=s["sec"];a=back(lt/0.4)
    bs=int(84*a)
    if bs>4:
        glow_box(im,(40+42-bs/2,30+42-bs/2,40+42+bs/2,30+42+bs/2),MAG,r=18,width=3,fill=(40,10,40),glow=0.7,blur=10)
        if a>0.6: ctext(d,82,44,sec,F("sg",44),TXT)
    t1,t2=s["title"];f=F("sg",56)
    if f.getlength(t1+t2)>1700: f=F("sg",48)
    x=150;slide=int(30*(1-ease(lt/0.4)))
    d.text((x+slide,36),t1,font=f,fill=TXT); x2=x+slide+f.getlength(t1)
    d.text((x2,36),t2,font=f,fill=LIME); u=ease((lt-0.25)/0.4)
    d.rectangle((x2,108,x2+f.getlength(t2)*u,114),fill=LIME)
def spine(im,d,s,lt,i):
    grow=s.get("grow",7);sats=s.get("sats",0);act=ACTIVE.get(s["kind"],-1)
    prev=SC[i-1].get("grow",0) if i>0 and SC[i-1]["kind"] not in("hook","map") else 0
    prevs=SC[i-1].get("sats",0) if i>0 and SC[i-1]["kind"] not in("hook","map") else 0
    x0,x1=34,300
    for k in range(grow):
        y=160+k*106;a=1.0 if k<prev else back((lt-0.2-0.25*(k-prev))/0.45)
        if a<=0: continue
        name,col=NODES[k];on=(k==act)
        pulse=0.55+0.35*math.sin(lt*4) if on else 0
        cx,cy=(x0+x1)/2,y+38;hw,hh=(x1-x0)/2*a,38*a
        glow_box(im,(cx-hw,cy-hh,cx+hw,cy+hh),col if (on or k>=prev) else dimc(col,0.75),r=16,width=3,fill=(40,22,70) if on else PAN,glow=pulse if on else 0,blur=12)
        if a>0.7:
            f=fit("sg",26,name,x1-x0-24); ctext(d,cx,cy-16,name,f,TXT if on else dimc(TXT,0.8))
        if k>0 and a>0.5: arrow(d,cx,y-30,cx,y-4,DIM,3,10)
    if grow>=7 and (prev>=7 or lt>2.2):
        a=1.0 if prev>=7 else ease((lt-2.2)/0.6)
        yb=160+6*106+38;yt=160+38;xl=20
        d.line((x0,yb,xl,yb),fill=dimc(CYAN,a),width=3);d.line((xl,yb,xl,yt),fill=dimc(CYAN,a),width=3);arrow(d,xl,yt,x0-2,yt,dimc(CYAN,a),3,10)
    for k in range(sats):
        name,node,col=SATS[k];y=160+node*106+14;a=1.0 if k<prevs else back((lt-0.3)/0.45)
        if a<=0: continue
        on=(k==sats-1 and k>=prevs) or (k==sats-1 and s["kind"] in ("window","bars","cards","train","continuer","stages","rlhf","nocheck","exam"))
        f=F("sg",19);w=f.getlength(name)+26
        xx=318;d.line((x1,y+24,xx,y+24),fill=dimc(col,0.8),width=2)
        glow_box(im,(xx,y,xx+w*a,y+48),col,r=24,width=2,fill=(30,16,50),glow=0.6 if on else 0,blur=8)
        if a>0.8: d.text((xx+13,y+11),name,font=f,fill=col)
def caption(d,i,lt):
    ws=WD[i];tt=lt-tl[i]["v0"]
    if tt<0 or not ws or tt>ws[-1]["e"]+0.5: return
    k=max([j for j,w in enumerate(ws) if w["s"]<=tt+0.05] or [0]);a=(k//7)*7;ch=ws[a:a+7]
    sline=" ".join(w["w"] for w in ch);f=F("sg",42)
    if f.getlength(sline)>1300: f=F("sg",36)
    tw=f.getlength(sline);cx=PCX if SC[i]["kind"] not in("hook","map","recap","end") else W//2
    d.rounded_rectangle((cx-tw/2-26,952,cx+tw/2+26,1024),18,fill=(0,0,0),outline=(40,32,70),width=2)
    x=cx-tw/2
    for j,w in enumerate(ch):
        d.text((x,960),w["w"],font=f,fill=LIME if a+j==k else TXT); x+=f.getlength(w["w"]+" ")
# ---------- chips ----------
def chip(im,d,x,y,text,tid,col,a=1.0,fs=40,urdu=False,small=False):
    if a<=0: return 0
    ft=F("ur",fs) if urdu else F("monob",fs); fi=F("mono",max(18,fs*55//100))
    tw=0 if small else ft.getlength(show(text)); iw=fi.getlength(str(tid)); w=max(tw,iw)+34; h=(fi.size+24) if small else fs+fi.size+44
    sc=back(a); cx,cy=x+w/2,y+h/2; ww,hh=w*sc/2,h*sc/2
    glow_box(im,(cx-ww,cy-hh,cx+ww,cy+hh),col,r=14,width=3,fill=PAN2,glow=0.5*(1-ease(a*1.0-0.0)) if a<1 else 0,blur=8)
    if a>0.6:
        if not small:
            if urdu: d.text((cx-tw/2,y+4),text,font=ft,fill=TXT)
            else: d.text((cx-tw/2,y+12),show(text),font=ft,fill=TXT)
            d.text((cx-iw/2,y+fs+26),str(tid),font=fi,fill=col)
        else: d.text((cx-iw/2,y+12),str(tid),font=fi,fill=col)
    return w
def chip_w(text,tid,fs=40,urdu=False,small=False):
    ft=F("ur",fs) if urdu else F("monob",fs); fi=F("mono",max(18,fs*55//100))
    return max(0 if small else ft.getlength(show(text)),fi.getlength(str(tid)))+34
PAL=[MAG,CYAN,LIME,VIO,ORA]
def chips_row(im,d,y,chips,lt,t0,step,fs=40,urdu=False,small=False,gap=14,x0=None,maxw=None):
    ws=[chip_w(c[0],c[1],fs,urdu,small) for c in chips]; tot=sum(ws)+gap*(len(ws)-1)
    maxw=maxw or (PX1-PX0-80)
    if tot>maxw and fs>20: return chips_row(im,d,y,chips,lt,t0,step,fs-4,urdu,small,gap,x0,maxw)
    x=x0 if x0 is not None else PCX-tot/2
    for k,(c,w) in enumerate(zip(chips,ws)):
        chip(im,d,x,y,c[0],c[1],PAL[k%5],(lt-t0-k*step)/0.35,fs,urdu,small); x+=w+gap
    return x
# ---------- scene renderers ----------
def r_hook(im,d,s,lt,i):
    f=F("ant",200);ctext(d,W/2,60,"HOW CHATGPT WORKS",f,TXT)
    # accent: WORKS in magenta (overdraw)
    full="HOW CHATGPT WORKS";pre="HOW CHATGPT ";x=W/2-f.getlength(full)/2+f.getlength(pre);d.text((x,60),"WORKS",font=f,fill=MAG)
    ctext(d,W/2,320,s["sub"],F("sg",54),CYAN)
    bx0,bx1,by=360,1560,430
    glow_box(im,(bx0,by,bx1,by+96),VIO,r=48,width=3,fill=PAN,glow=0.5,blur=12)
    d.text((bx0+44,by+24),"Write a birthday message for my mom",font=F("sgm",42),fill=TXT)
    pe=C(i,"Enter.");pr=1 if abs(lt-pe)<0.25 else 0
    kx=bx1-200;glow_box(im,(kx,by+14+pr*4,kx+176,by+82+pr*4),LIME if lt>=pe else DIM,r=16,width=3,fill=(30,40,10) if lt>=pe else PAN2,glow=0.8 if pr else 0,blur=10)
    ctext(d,kx+88,by+26+pr*4,"ENTER",F("sg",34),LIME if lt>=pe else DIM)
    ch=s["chips"];ws=[chip_w(c[0],c[1],46) for c in ch];tot=sum(ws)+16*6;x=W/2-tot/2
    for k,(c,w) in enumerate(zip(ch,ws)):
        t0=C(i,s["cues"][k],1 if k<7 else 0) if False else None
        x+=0
    # chips pop one per cue word (2nd occurrence region is not spoken; use spoken cues)
    cues=[1.0+0.95*k for k in range(7)]
    try:
        ts=C(i,"seven")
        cues=[0.55+(ts-0.55)*k/6.5 for k in range(7)]
    except Exception: pass
    x=W/2-tot/2
    for k,(c,w) in enumerate(zip(ch,ws)):
        chip(im,d,x,600,c[0],c[1],PAL[k%5],(lt-cues[k])/0.35,46); x+=w+16
    tc=C(i,"seven")
    if lt>tc:
        a=back((lt-tc)/0.4);f2=F("sg",int(52*max(0.3,a)));ctext(d,W/2,770,"7 TOKENS, NOT 6 WORDS"[:99] if False else "7 TOKENS",f2,MAG)
    tg=C(i,"guessing")
    if lt>tg:
        a=ease((lt-tg)/0.4);f3=F("sg",40);s2="NEXT WORD ?";w=f3.getlength(s2)+60
        glow_box(im,(W/2-w/2,860-int(20*(1-a)),W/2+w/2,930-int(20*(1-a))),LIME,r=35,width=3,fill=(25,35,10),glow=0.5+0.4*math.sin(lt*6),blur=10)
        ctext(d,W/2,868-int(20*(1-a)),s2,f3,LIME)
BIGPOS=[(110,210),(560,210),(1010,210),(1460,210),(1460,470),(1010,470),(560,470)]
def bigmap(im,d,lt,i,node_t,sat_t,s):
    NW,NH=350,120
    for k,(name,col) in enumerate(NODES):
        a=back((lt-node_t[k])/0.45)
        if a<=0: continue
        x,y=BIGPOS[k];cx,cy=x+NW/2,y+NH/2
        lit=lt>node_t[k]
        glow_box(im,(cx-NW/2*a,cy-NH/2*a,cx+NW/2*a,cy+NH/2*a),col,r=22,width=4,fill=PAN,glow=0.6 if lt-node_t[k]<1.2 else 0.25,blur=14)
        if a>0.7: f=fit("sg",40,name,NW-30);ctext(d,cx,cy-24,name,f,TXT)
        if k>0 and lt>node_t[k]+0.2:
            px,py=BIGPOS[k-1]
            if py==y: 
                if x>px: arrow(d,px+NW+6,cy,x-8,cy,DIM,4,14)
                else: arrow(d,px-6,cy,x+NW+8,cy,DIM,4,14)
            else: arrow(d,cx,py+NH+6,cx,y-8,DIM,4,14)
    if lt>node_t[6]+0.4:
        x,y=BIGPOS[6];a=ease((lt-node_t[6]-0.4)/0.5);col=dimc(CYAN,a)
        d.line((x,y+NH/2,60,y+NH/2),fill=col,width=4);d.line((60,y+NH/2,60,270),fill=col,width=4);arrow(d,60,270,104,270,col,4,14)
        if a>0.9: d.text((70,y+NH/2+14),"loop: add the word, run again",font=F("sgm",26),fill=CYAN)
    sx=110;sw=[F("sg",30).getlength(n)+60 for n,_,_ in SATS];gap=(1810-110-sum(sw))/4
    for k,(name,node,col) in enumerate(SATS):
        a=back((lt-sat_t[k])/0.45)
        if a>0:
            w=sw[k];glow_box(im,(sx+w/2-w/2*a,730,sx+w/2+w/2*a,800),col,r=35,width=3,fill=(30,16,50),glow=0.5 if lt-sat_t[k]<1.2 else 0.15,blur=10)
            if a>0.8: d.text((sx+30,745),name,font=F("sg",30),fill=col)
            nx,ny=BIGPOS[node]
            if a>0.9:
                for yy in range(int(ny+NH+4) if ny>300 else int(ny+NH+4),724,14):
                    if ny<300: break
                    d.line((nx+NW/2,yy,nx+NW/2,min(yy+7,724)),fill=dimc(col,0.6),width=2)
        sx+=sw[k]+gap
def r_map(im,d,s,lt,i):
    node_t=[0.0+0.8*k for k in range(7)];sat_t=[6.2+0.5*k for k in range(5)]
    bigmap(im,d,lt,i,node_t,sat_t,s)
    if lt>C(i,"toy."): tagr(d,"REAL RUNS + LABELLED TOYS  |  NO LIVE AI",ORA)
def r_recap(im,d,s,lt,i):
    ws=["Enter.","tokens.","Ds,","embeddings.","Attention","scores","loop"]
    node_t=Cseq(i,ws); node_t[6]=C(i,"loop")
    sat_t=[C(i,"window"),C(i,"temperature"),C(i,"Pre"),C(i,"Fine"),C(i,"predicts")]
    # v3: ghost skeleton of the whole map builds in 0.3-1.1 s, then each node lights up on its spoken cue
    NW,NH=350,120
    for k,(name,col) in enumerate(NODES):
        a=ease((lt-0.3-0.12*k)/0.3)
        if a<=0 or lt>node_t[k]+0.45: continue
        x,y=BIGPOS[k];cx,cy=x+NW/2,y+NH/2;gc=dimc(col,0.45*a)
        d.rounded_rectangle((cx-NW/2,cy-NH/2,cx+NW/2,cy+NH/2),22,outline=gc,width=3)
        ctext(d,cx,cy-24,name,fit("sg",40,name,NW-30),dimc(DIM,0.7*a))
        if k>0 and lt<=node_t[k]+0.2:
            px,py=BIGPOS[k-1];gl=dimc(DIM,0.4*a)
            if py==y:
                if x>px: arrow(d,px+NW+6,cy,x-8,cy,gl,3,12)
                else: arrow(d,px-6,cy,x+NW+8,cy,gl,3,12)
            else: arrow(d,cx,py+NH+6,cx,y-8,gl,3,12)
    bigmap(im,d,lt,i,node_t,sat_t,s)
def chatbox(im,d,y,text,col,label,lt,typed=1.0,fsz=40,w=None,x=None):
    f=F("sgm",fsz);x=x or PX0+60;w=w or (PX1-PX0-120)
    lines=wrap(text,f,w-60);h=len(lines)*int(fsz*1.35)+50
    glow_box(im,(x,y,x+w,y+h),col,r=26,width=3,fill=PAN,glow=0.3,blur=10)
    d.text((x+24,y-34),label,font=F("sg",24),fill=col)
    n=int(len(text)*typed);c=0
    for k,l in enumerate(lines):
        vis=l[:max(0,n-c)];c+=len(l)+1
        d.text((x+30,y+24+k*int(fsz*1.35)),vis,font=f,fill=TXT)
    return y+h
def wrap(text,f,maxw):
    out=[];cur=""
    for w in text.split(" "):
        t=(cur+" "+w).strip()
        if f.getlength(t)>maxw and cur: out.append(cur);cur=w
        else: cur=t
    out.append(cur);return out
REPLY="Happy birthday, Mom! Thank you for every early morning, every packed lunch and every hug when I needed it most. I love you more than words can say."
def r_prompt(im,d,s,lt,i):
    if not s["reply"]:
        yb=chatbox(im,d,230,"Write a birthday message for my mom",CYAN,"YOU",lt,1.0,46)
        te=C(i,"Enter,")
        if lt>te:
            a=ease((lt-te)/0.6);y=yb+40
            arrow(d,PCX,y,PCX,y+int(110*a),LIME,6,20);d.text((PCX+30,y+30),"+ the rest of the chat",font=F("sgm",32),fill=DIM)
            if a>0.9:
                glow_box(im,(PCX-230,y+130,PCX+230,y+230),LIME,r=24,width=4,fill=(20,30,10),glow=0.5,blur=12);ctext(d,PCX,y+152,"THE MODEL",F("sg",46),LIME)
        tn=C(i,"database")
        if lt>tn:
            a=back((lt-tn)/0.4);x=PCX-210;y=690
            glow_box(im,(x,y,x+420*a,y+160),RED,r=20,width=3,fill=(40,10,20),glow=0,blur=8)
            if a>0.8: d.text((x+28,y+20),"answer database",font=F("sg",40),fill=DIM);d.line((x+20,y+44,x+400,y+44),fill=RED,width=5);d.text((x+28,y+92),"does not exist",font=F("sg",40),fill=RED)
    else:
        chatbox(im,d,210,"Write a birthday message for my mom",CYAN,"YOU",lt,1.0,40)
        tr=frac(i,0.0);typed=max(0,min(1,(lt-tr)/max(1,tl[i]["vdur"]*0.75)))
        # stream in token-sized chunks
        n=int(len(REPLY)*typed);n=REPLY.rfind(" ",0,n+1) if n<len(REPLY) else n
        f=F("sgm",40);lines=wrap(REPLY,f,PX1-PX0-180);y=430
        glow_box(im,(PX0+60,y,PX1-60,y+len(lines)*54+60),MAG,r=26,width=3,fill=PAN,glow=0.3,blur=10)
        d.text((PX0+84,y-34),"REPLY",font=F("sg",24),fill=MAG)
        c=0
        for k,l in enumerate(lines):
            vis=l[:max(0,n-c)];c+=len(l)+1;d.text((PX0+90,y+28+k*54),vis,font=f,fill=TXT)
        tagr(d,"ILLUSTRATION, NOT REAL CHATGPT OUTPUT",ORA)
def r_chips(im,d,s,lt,i):
    tagr(d,s["tag"]);rows=s["rows"];n=len(rows)
    ystep=260 if n<=2 else 215;y=300 if n<=2 else 270
    if n==1: y=360
    for r in rows:
        t0=C(i,r["at"]) if r.get("at") else 0.3
        if s["sec"]=="02" and n==1: t0=0.6
        if lt<t0-0.3: y+=ystep;continue
        a=ease((lt-t0+0.3)/0.4)
        d.text((PX0+60,y-46),r["label"],font=F("sg",30),fill=dimc(DIM,a))
        step=0.08 if r.get("small") else (0.25 if n>1 else min(0.9,(C(i,"Write,")-0.6)/7 if C(i,"Write,")>1 else 0.5))
        if n==1:
            step=None
            ws=["Write,","a,","birthday,","message,","for,","my,","mom."]
            tt=Cseq(i,ws)
            fsz=58
            while sum(chip_w(c[0],c[1],fsz) for c in r["chips"])+96>PX1-PX0-80: fsz-=2
            xs=[chip_w(c[0],c[1],fsz) for c in r["chips"]];tot=sum(xs)+16*6;x=PCX-tot/2
            for k,(c,w) in enumerate(zip(r["chips"],xs)):
                aa=(lt-0.8-k*0.18)/0.35
                on=lt>=tt[k] and (k==6 or lt<tt[min(6,k+1)])
                chip(im,d,x,y,c[0],c[1],LIME if on else PAL[k%5],aa,fsz); x+=w+16
            tc=C(i,"seven")
            if lt>tc: a2=back((lt-tc)/0.4);f=F("sg",int(60*max(0.3,a2)));ctext(d,PCX,y+210,r["count"],f,MAG)
            d.text((PX0+60,y+330),"\u00b7 = a space glued to the front of the word",font=F("sgm",30),fill=DIM)
        else:
            fs=(46 if n<=2 else 40) if not r.get("small") else 26
            if r.get("small") and len(r["chips"])>8:
                h=(len(r["chips"])+1)//2
                chips_row(im,d,y-8,r["chips"][:h],lt,t0,step,52,False,True,x0=PX0+60,maxw=PX1-PX0-120)
                chips_row(im,d,y+64,r["chips"][h:],lt,t0+h*step,step,52,False,True,x0=PX0+60,maxw=PX1-PX0-120)
            else:
                xe=chips_row(im,d,y,r["chips"],lt,t0,step,fs,r.get("urdu",False),r.get("small",False),x0=PX0+60,maxw=PX1-PX0-120)
            if lt>t0+0.3:
                f=F("sg",40);cs=r["count"];d.text((PX1-60-f.getlength(cs),y-52),cs,font=f,fill=MAG if "16" in cs else LIME)
        y+=ystep
    if s.get("note") and lt>C(i,s["note_at"]):
        a=ease((lt-C(i,s["note_at"]))/0.4);f=F("sg",38);w=f.getlength(s["note"])+60;y=760
        glow_box(im,(PCX-w/2,y,PCX+w/2,y+80),ORA,r=40,width=3,fill=(40,24,10),glow=0.4,blur=10);ctext(d,PCX,y+16,s["note"],f,ORA)
def r_code(im,d,s,lt,i):
    tagr(d,"REAL SCRIPT + REAL OUTPUT  |  tiktoken 0.14.0")
    lines=open(s["code"]).read().rstrip("\n").split("\n");fz=24;fm=F("mono",fz);lh=33
    x0,y0,x1,y1=PX0+30,210,PX0+760,890
    glow_box(im,(x0,y0,x1,y1),VIO,r=18,width=2,fill=PAN,glow=0,blur=8);d.text((x0+24,y0+14),"tokens.py",font=F("monob",24),fill=VIO)
    y=y0+60
    for k,l in enumerate(lines):
        col=DIM if l.strip().startswith("#") else (LIME if '"' in l else TXT)
        if fm.getlength(l)>x1-x0-80: l=l[:int((x1-x0-80)/fm.getlength("a"))-1]+"…"
        d.text((x0+20,y),f"{k+1:>2}",font=fm,fill=(90,80,130));d.text((x0+64,y),l,font=fm,fill=col);y+=lh
    x0,x1=PX0+790,PX1-20
    glow_box(im,(x0,y0,x1,y1),LIME,r=18,width=2,fill=(10,12,8),glow=0,blur=8);d.text((x0+24,y0+14),"terminal",font=F("monob",24),fill=LIME)
    y=y0+70;ft=F("mono",22)
    for k,l in enumerate(s["term"]):
        if lt<0.4+k*0.45: break
        d.text((x0+20,y),l,font=ft,fill=CYAN if l.startswith("$") else (MAG if "16 tokens" in l else (LIME if l.startswith("==") else TXT)));y+=46
    tp=C(i,"prices")
    if lt>tp:
        a=back((lt-tp)/0.4);f=F("sg",40);t="limits + prices = tokens";w=f.getlength(t)+60
        glow_box(im,(x0+(x1-x0)/2-w/2*a,y1-120,x0+(x1-x0)/2+w/2*a,y1-40),MAG,r=40,width=3,fill=(40,10,30),glow=0.5,blur=10)
        if a>0.8: ctext(d,x0+(x1-x0)/2,y1-104,t,f,MAG)
def r_ids(im,d,s,lt,i):
    ch=s["chips"];ws=[F("monob",36).getlength(show(c[0]))+40 for c in ch];ws=[max(w,F("monob",32).getlength(str(c[1]))+40) for w,c in zip(ws,ch)]
    tot=sum(ws)+18*6;x=PCX-tot/2
    tb,tm=C(i,"birthday"),C(i,"mom")
    for k,(c,w) in enumerate(zip(ch,ws)):
        col=PAL[k%5];hl=(k==2 and lt>tb) or (k==6 and lt>tm)
        glow_box(im,(x,220,x+w,300),col,r=14,width=3,fill=PAN2,glow=0.6 if hl else 0,blur=8);ctext(d,x+w/2,236,show(c[0]),F("monob",34),TXT)
        a=ease((lt-0.6-k*0.25)/0.4)
        if a>0:
            arrow(d,x+w/2,306,x+w/2,306+int(70*a),DIM,3,12)
            if a>0.9: glow_box(im,(x,390,x+w,470),col,r=14,width=3 if not hl else 5,fill=(30,16,50),glow=0.6 if hl else 0,blur=8);ctext(d,x+w/2,408,str(c[1]),F("monob",32),col)
        x+=w+18
    tl_=C(i,"locker")
    if lt>tl_:
        a=back((lt-tl_)/0.45)
        for k,(n,cx) in enumerate([("30",PCX-260),("31",PCX+60)]):
            x=cx;y=560;glow_box(im,(x,y,x+200*a,y+260),VIO,r=12,width=4,fill=PAN,glow=0,blur=6)
            if a>0.8:
                for yy in range(y+30,y+120,22): d.line((x+60,yy,x+140,yy),fill=LINE,width=4)
                ctext(d,x+100,y+150,n,F("ant",80),TXT)
        if lt>C(i,"similar"):
            f=F("sg",44);ctext(d,PCX+40,850,"an ID is a label, not a meaning",f,ORA)
            ctext(d,PCX+0,640,"≠",F("sg",90),RED)
EMB=[("mom",[0.9,0.0,0.1]),("mother",[0.9,0.1,0.0]),("cake",[0.1,0.8,0.5]),("birthday",[0.2,0.3,0.9])]
def r_emb(im,d,s,lt,i):
    tt=C(i,"toy")
    if lt>tt: tagr(d,"TOY: 3 MADE-UP NUMBERS PER WORD  |  real run",ORA)
    # lookup table visual
    x0=PX0+60;y=220
    d.text((x0,y),"token ID",font=F("sg",28),fill=DIM);d.text((x0+260,y),"embedding  (family, food, event)",font=F("sg",28),fill=DIM)
    for k,(w,v) in enumerate(EMB):
        a=ease((lt-(tt+0.4+0.35*k if lt>tt else 99))/0.4) if k>0 else ease((lt-0.8)/0.4)
        yy=280+k*95
        if a<=0: continue
        glow_box(im,(x0,yy,x0+220,yy+72),PAL[k],r=14,width=3,fill=PAN2,glow=0,blur=6);ctext(d,x0+110,yy+14,w,F("monob",32),TXT)
        arrow(d,x0+232,yy+36,x0+290,yy+36,DIM,3,10)
        xx=x0+300
        for j,val in enumerate(v):
            glow_box(im,(xx,yy,xx+130,yy+72),[MAG,LIME,CYAN][j],r=12,width=2,fill=PAN,glow=0,blur=6);ctext(d,xx+65,yy+14,f"{val:.1f}",F("monob",34),TXT);xx+=145
    sims=[("mom ~ mother",0.99,LIME,"mother"),("mom ~ cake",0.16,MAG,"cake,"),("cake ~ birthday",0.77,CYAN,None)]
    yb=690
    for k,(lab,v,col,w) in enumerate(sims):
        t0=C(i,w) if w=="mother" else (C(i,w) if w else (C(i,"cake,")+1.5))
        if lt<t0: continue
        a=ease((lt-t0)/0.6);y=yb+k*76
        d.text((x0,y+6),lab,font=F("sg",32),fill=TXT);bx=x0+330;bw=780
        d.rounded_rectangle((bx,y+6,bx+bw,y+50),22,fill=PAN2);d.rounded_rectangle((bx,y+6,bx+max(44,bw*v*a),y+50),22,fill=col)
        d.text((bx+bw+20,y+4),f"{v:.2f}",font=F("monob",36),fill=col)
    if lt>tt: d.text((PX1-560,330),"real models: thousands",font=F("sg",30),fill=DIM);d.text((PX1-560,370),"of LEARNED numbers",font=F("sg",30),fill=DIM)
def r_bignum(im,d,s,lt,i):
    n=len(s["nums"]);cw=(PX1-PX0-120-(n-1)*40)/n
    for k,(num,lab,w) in enumerate(s["nums"]):
        t0=(C(i,w.split("#")[0],int(w.split("#")[1])) if "#" in w else C(i,w)) if w else 0.5
        a=back((lt-t0)/0.45)
        if a<=0: continue
        x=PX0+60+k*(cw+40);col=[LIME,MAG,CYAN][k];cx=x+cw/2
        glow_box(im,(cx-cw/2*a,300,cx+cw/2*a,700),col,r=26,width=4,fill=PAN,glow=0.5 if lt-t0<1 else 0.2,blur=14)
        if a>0.8:
            f=fit("ant",150,num,cw-40);ctext(d,cx,380,num,f,col);f2=fit("sg",36,lab,cw-30);ctext(d,cx,590,lab,f2,TXT)
    d.text((PX0+60,800),s["src"],font=fit("sgm",26,s["src"],PX1-PX0-120),fill=DIM)
def r_attn(im,d,s,lt,i):
    toks=[c[0] for c in SC[2+2]["rows"][0]["chips"]] if False else ["Write"," a"," birthday"," message"," for"," my"," mom"]
    fz=34;ws=[F("monob",fz).getlength(show(t))+36 for t in toks];tot=sum(ws)+20*6;x=PCX-tot/2;cs=[]
    for k,(t,w) in enumerate(zip(toks,ws)):
        cs.append(x+w/2);hl=s["weights"] and s["w"][k]>=0.25
        glow_box(im,(x,280,x+w,350),PAL[k%5],r=14,width=3 if not hl else 5,fill=PAN2,glow=0.6 if hl else 0,blur=8);ctext(d,x+w/2,292,show(t),F("monob",fz),TXT);x+=w+20
    nx,ny=PCX,740
    glow_box(im,(nx-150,ny-45,nx+150,ny+45),LIME,r=45,width=4,fill=(20,30,10),glow=0.4+0.3*math.sin(lt*5),blur=12);ctext(d,nx,ny-26,"NEXT  ?",F("sg",44),LIME)
    for k,cx in enumerate(cs):
        if s["weights"]: a=ease((lt-1.0-0.2*k)/0.5);wt=s["w"][k];wd=max(2,int(wt*40));col=dimc(CYAN,0.35+0.65*min(1,wt/0.3))
        else:
            a=ease((lt-C(i,"look")+0.2-0.15*k)/0.5) if lt>C(i,"look")-1 else 0;wd=3;col=dimc(CYAN,0.7)
        if a<=0: continue
        pts=[];
        for j in range(31):
            u=j/30*a;px=(1-u)**2*nx+2*(1-u)*u*(nx+(cx-nx)*0.2)+u*u*cx;py=(1-u)**2*(ny-45)+2*(1-u)*u*(ny-260)+u*u*356;pts.append((px,py))
        d.line(pts,fill=col,width=wd)
        if s["weights"] and a>0.95: ctext(d,cx,210,f"{s['w'][k]:.2f}",F("monob",34),LIME if s["w"][k]>=0.25 else DIM)
    if s["weights"]:
        tagr(d,"TOY: MADE-UP SCORES, softmax  |  real run",ORA)
        if lt>C(i,"one."): d.text((PX0+60,850),"weights add up to 1.00",font=F("sg",32),fill=DIM)
    else:
        tw=C(i,"warm,")
        if lt>tw:
            for k,(wd_,col) in enumerate([("warm",MAG),("short",CYAN),("personal",LIME)]):
                a=back((lt-tw-0.35*k)/0.4)
                if a>0: f=F("sg",int(40*max(0.3,a)));x=PX0+120+k*420;pill(d,x,440,wd_,f,(30,16,50),col)
def r_layers(im,d,s,lt,i):
    n=6;bw=760;bh=82;x0=PCX-bw/2-120
    for k in range(n):
        a=back((lt-0.5-0.6*k)/0.4)
        if a<=0: continue
        y=820-k*104;cx=x0+bw/2
        glow_box(im,(cx-bw/2*a,y,cx+bw/2*a,y+bh),VIO,r=16,width=3,fill=PAN,glow=0,blur=6)
        if a>0.8:
            d.rounded_rectangle((x0+20,y+14,x0+bw/2-10,y+bh-14),12,fill=(25,40,10),outline=LIME,width=2);ctext(d,x0+bw/4+5,y+22,"ATTENTION",F("sg",28),LIME)
            d.rounded_rectangle((x0+bw/2+10,y+14,x0+bw-20,y+bh-14),12,fill=(40,20,10),outline=ORA,width=2);ctext(d,x0+3*bw/4-5,y+22,"NEURAL NET",F("sg",28),ORA)
            d.text((x0-110,y+24),f"layer {k+1}" if k<4 else ("   ..." if k==4 else "layer 96"),font=F("sgm",26),fill=DIM)
    # tokens flowing up
    py=900-((lt*160)%640);d.ellipse((x0+bw+30-10,py-10,x0+bw+30+10,py+10),fill=CYAN)
    arrow(d,x0+bw+30,890,x0+bw+30,250,dimc(CYAN,0.5),3,14)
    t96=C(i,"ninety")
    if lt>t96:
        a=back((lt-t96)/0.45);f=F("ant",int(120*max(0.3,a)));d.text((PX1-330,300),"96",font=f,fill=LIME);d.text((PX1-330,450),"layers in GPT-3",font=F("sg",32),fill=TXT)
    if lt>C(i,"Attention",0): d.text((PX1-380,700),"Vaswani et al., 2017",font=F("sgm",28),fill=DIM);d.text((PX1-380,740),"Attention Is All You Need",font=F("sgm",28),fill=DIM)
import random
def r_heads(im,d,s,lt,i):
    n=4;cw=(PX1-PX0-120-3*30)/4
    for h in range(n):
        a=back((lt-0.5-0.5*h)/0.45)
        if a<=0: continue
        x=PX0+60+h*(cw+30);col=[LIME,CYAN,MAG,ORA][h];cx=x+cw/2
        glow_box(im,(cx-cw/2*a,250,cx+cw/2*a,700),col,r=22,width=3,fill=PAN,glow=0,blur=8)
        if a<0.8: continue
        ctext(d,cx,270,f"HEAD {h+1}",F("sg",34),col);rnd=random.Random(h*7+3)
        ys=[350+k*48 for k in range(7)]
        for k,y in enumerate(ys): d.ellipse((x+40-7,y-7,x+40+7,y+7),fill=TXT);d.ellipse((x+cw-40-7,y-7,x+cw-40+7,y+7),fill=TXT)
        for k in range(7):
            j=rnd.randrange(0,7);wv=rnd.random()
            d.line((x+48,ys[k],x+cw-48,ys[j]),fill=dimc(col,0.3+0.7*wv),width=1+int(4*wv))
    tn=C(i,"Nobody")
    if lt>tn:
        f=F("sg",40);t="patterns are learned in training, not programmed";ctext(d,PCX,760,t,f,ORA)
def r_vocab(im,d,s,lt,i):
    tagr(d,"ILLUSTRATION: NOT REAL MODEL SCORES",ORA)
    items=[(" Happy",0.42,"Happy"),(" Dear",0.31,"Dear"),(" To",0.12,None),(" Mom",0.08,None),(" ...",0.0,None),(" banana",0.0002,"Banana")]
    y=240
    for k,(w,v,cw) in enumerate(items):
        t0=0.5+0.3*k
        if lt<t0: y+=95;continue
        a=ease((lt-t0)/0.6);hot=cw and lt>C(i,cw)
        d.text((PX0+60,y+6),show(w),font=F("monob",40),fill=(LIME if hot else TXT) if w.strip()!="..." else DIM)
        if w.strip()!="...":
            bx=PX0+340;bw=900;d.rounded_rectangle((bx,y+10,bx+bw,y+56),22,fill=PAN2)
            if hot: d.rounded_rectangle((bx-6,y+4,bx+bw+6,y+62),26,outline=LIME,width=2)
            d.rounded_rectangle((bx,y+10,bx+max(14,bw*v*a/0.45),y+56),22,fill=[LIME,CYAN,VIO,MAG,DIM,RED][k])
            if w.strip()=="banana": d.text((bx+bw+24,y+10),"≈ 0%",font=F("monob",40),fill=RED if hot else DIM)
        y+=95
    if lt>C(i,"two"):
        f=F("sg",40);ctext(d,PCX,830,"one score for each of ~200,000 vocabulary pieces",f,MAG)
TRAIN="happy birthday mom ! love you so much .\nhappy birthday to the best mom ever !\nhappy birthday mom ! have a wonderful day .\nhappy birthday to you mom !\nwishing you a happy day mom .\nlove you mom ! have a great day ."
def r_bars(im,d,s,lt,i):
    tagr(d,"TOY MODEL (word counts), NOT A TRANSFORMER  |  real run",ORA)
    x0=PX0+40
    if s.get("show_train"):
        glow_box(im,(x0,220,x0+640,560),VIO,r=18,width=2,fill=PAN,glow=0,blur=6);d.text((x0+20,232),"training text (6 made-up lines)",font=F("sg",26),fill=VIO)
        for k,l in enumerate(TRAIN.split("\n")):
            d.text((x0+20,280+k*44),l,font=F("mono",24),fill=TXT if lt>0.5+0.3*k else dimc(TXT,0.2))
        bx=x0+700
    else: bx=x0+120
    sets=s["sets"];ts=Cseq(i,s["set_at"]);cur=0
    for k,t0 in enumerate(ts):
        if lt>=t0: cur=k
    show_t=ts[0]
    if lt<show_t-0.2 and s.get("show_train"): return
    prev=sets[cur-1] if cur>0 else [[w,0] for w,_ in sets[0]];a=ease((lt-ts[cur])/0.6)
    if cur==0 and lt<ts[0]: a=0 if not s.get("temps") else 1
    if s.get("temps") and cur==0: prev=sets[0];a=1
    d.text((bx,232),f"after '{s['after']}', next word:",font=F("sg",36),fill=TXT)
    lw=max(F("monob",46).getlength(w) for w,_ in sets[cur])+36;lw=max(lw,200)
    bwmax=(PX1-60)-bx-lw-150
    for k,(w,v) in enumerate(sets[cur]):
        pv=prev[k][1];val=pv+(v-pv)*a;y=320+k*110
        d.text((bx,y),w,font=F("monob",46),fill=TXT)
        d.rounded_rectangle((bx+lw,y+8,bx+lw+bwmax,y+62),27,fill=PAN2)
        d.rounded_rectangle((bx+lw,y+8,bx+lw+max(30,bwmax*val),y+62),27,fill=[LIME,CYAN,MAG][k])
        d.text((bx+lw+20+bwmax,y+6),f"{int(round(val*100))}%",font=F("monob",44),fill=TXT)
    if s.get("temps"):
        tt=s["temps"][cur];f=F("ant",90);col=[CYAN,ORA,MAG][cur] if len(s["temps"])>1 else CYAN
        x=bx;y=700;glow_box(im,(x,y,x+f.getlength(tt)+80,y+130),col,r=30,width=4,fill=PAN,glow=0.5,blur=12);d.text((x+40,y+8),tt,font=f,fill=col)
        d.text((x+f.getlength(tt)+120,y+40),"temperature",font=F("sg",40),fill=DIM)
def r_loop(im,d,s,lt,i):
    tagr(d,"TOY MODEL OUTPUT  |  real run, T = 1.0, seed 1",ORA)
    gen=s["gen"];ts=Cseq(i,s["gen_at"])
    # loop diagram
    cx,cy,r=PCX,560,190
    pts=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in [x/60*2*math.pi for x in range(61)]]
    d.line(pts,fill=dimc(VIO,0.6),width=4)
    n=sum(1 for t in ts if lt>=t)
    if n>0:
        ph=((lt-ts[n-1])/0.9)%1;ang=math.radians(-90+360*ph);d.ellipse((cx+r*math.cos(ang)-12,cy+r*math.sin(ang)-12,cx+r*math.cos(ang)+12,cy+r*math.sin(ang)+12),fill=LIME)
    labels=[("MODEL",-90,LIME),("PICK ONE",30,ORA),("ADD TO TEXT",150,CYAN)]
    for lab,ang,col in labels:
        x=cx+r*math.cos(math.radians(ang));y=cy+r*math.sin(math.radians(ang));f=F("sg",30);w=f.getlength(lab)+40
        glow_box(im,(x-w/2,y-32,x+w/2,y+32),col,r=30,width=3,fill=PAN,glow=0,blur=6);ctext(d,x,y-19,lab,f,col)
    if n>0: ctext(d,cx,cy-24,f"trip #{n}",F("ant",56),TXT)
    # text line
    ch=[[w,""] for w in gen[:n]];x=PX0+60;y=220
    d.text((x,y-4),"text:",font=F("sg",34),fill=DIM);x+=110
    for k,w in enumerate(gen[:n]):
        f=F("monob",40);ww=f.getlength(w)+30;a=back((lt-ts[k])/0.35)
        glow_box(im,(x,y-10,x+ww*max(0.2,a),y+56),LIME if k==n-1 else LINE,r=12,width=3,fill=PAN2,glow=0,blur=6)
        if a>0.7: d.text((x+15,y-2),w,font=f,fill=TXT)
        x+=ww+12
def r_loop2(im,d,s,lt,i):
    tagr(d,"ILLUSTRATION OF THE LOOP",ORA)
    words=REPLY.split(" ");vd=tl[i]["vdur"];n=min(len(words),int(max(0,lt-0.4)/ (vd*0.55) *len(words)))
    f=F("sgm",42);lines=wrap(" ".join(words[:max(1,n)]),f,PX1-PX0-180)
    glow_box(im,(PX0+60,220,PX1-60,560),MAG,r=26,width=3,fill=PAN,glow=0.2,blur=8)
    for k,l in enumerate(lines[:5]): d.text((PX0+90,250+k*58),l,font=f,fill=TXT)
    ctext(d,PCX,600,f"trip #{max(1,n)}  =  one full pass through the model",F("sg",40),LIME)
    te=C(i,"edit")
    if lt>te:
        a=back((lt-te)/0.4);f2=F("sg",38);t="picked tokens are locked in";w=f2.getlength(t)+90;x=PCX-w/2;y=700
        glow_box(im,(x,y,x+w*a,y+84),RED,r=42,width=3,fill=(40,10,20),glow=0.3,blur=8)
        if a>0.8:
            d.rounded_rectangle((x+24,y+38,x+54,y+64),5,fill=RED);d.arc((x+28,y+18,x+50,y+48),180,360,fill=RED,width=5);d.text((x+70,y+18),t,font=f2,fill=RED)
def r_window(im,d,s,lt,i):
    tagr(d,"ILLUSTRATION",ORA)
    cols={"I":VIO,"U":CYAN,"A":MAG}
    tape=[("I","rules"),("U","Mom's name: Amina"),("A","Got it!"),("U","ideas?"),("A","3 ideas"),("U","shorter"),("A","ok"),("U","add a poem"),("A","poem..."),("U","more emoji"),("A","sure"),("U","Write a birthday message for my mom")]
    f=F("monob",30);ws=[f.getlength(t)+40 for _,t in tape]
    ph=s["phase"];wx0,wx1=PX0+300,PX1-60;y=430
    if ph==0: tape=tape[:5];ws=ws[:5]
    shift=0
    if ph==1:
        tg=C(i,"go.");shift=max(0,min(1,(lt-tg)/(tl[i]["vdur"]*0.45)))*(sum(ws)+14*len(ws)-(wx1-wx0)+40)
    # chips inside the window, clipped to the window interior
    CX0,CX1=wx0+8,wx1-8
    lay=Image.new("RGB",(CX1-CX0,170),BG);ld=ImageDraw.Draw(lay)
    x=wx0+20-shift;dropped=[]
    for k,((r,t),w) in enumerate(zip(tape,ws)):
        a=ease((lt-0.4-0.3*k)/0.3) if ph==0 else 1
        if a>0:
            if x+w<CX0: dropped.append((k,t,CX0-(x+w)))
            elif x<CX1:
                ld.rounded_rectangle((x-CX0,y-382,x+w-CX0,y-382+76),12,fill=PAN2,outline=cols[r],width=3)
                ld.text((x+20-CX0,y-382+20),t,font=f,fill=TXT)
        x+=w+14
    im.paste(lay,(CX0,382));d=ImageDraw.Draw(im)
    # dropped pile: separate column left of the window, newest on top, no overlap
    if ph==1:
        fp=F("monob",22);px0,px1=PX0+30,wx0-40;yy=390
        for k,t,past in list(reversed(dropped))[:5]:
            tt=t
            while fp.getlength(tt)>px1-px0-30 and len(tt)>2: tt=tt[:-2]+"…" if not tt.endswith("…") else tt[:-3]+"…"
            a=ease(past/60.0)
            d.rounded_rectangle((px0,yy,px1,yy+48),10,fill=(18,15,34),outline=dimc((110,100,150),0.5+0.5*a),width=2)
            d.text((px0+14,yy+12),tt,font=fp,fill=(110,100,150))
            d.line((px0+8,yy+24,px1-8,yy+24),fill=dimc(RED,0.6),width=2)
            yy+=60
    d.rounded_rectangle((wx0,380,wx1,560),22,outline=LIME,width=5)
    d.text((wx0,322),"CONTEXT WINDOW = what the model sees this step",font=F("sg",32),fill=LIME)
    if ph==1: d.text((PX0+30,330),"dropped",font=F("sg",32),fill=DIM)
    yl=640
    if ph==0:
        for k,(r,lab) in enumerate([("U","your messages"),("A","its replies"),("I","hidden instructions")]):
            xx=PX0+160+k*400;d.rounded_rectangle((xx,yl,xx+30,yl+30),6,fill=cols[r]);d.text((xx+45,yl-4),lab,font=F("sgm",30),fill=TXT)
    if ph==1 and lt>C(i,"name"):
        ctext(d,PCX+120,800,"It never saw those tokens this time.",F("sg",44),ORA)
    if ph==0 and lt>C(i,"memory"):
        ctext(d,PCX,760,"no memory between steps: it rereads everything",F("sg",42),ORA)
def r_cards(im,d,s,lt,i):
    it=s["items"];n=len(it);cw=(PX1-PX0-120-(n-1)*40)/n
    for k,row in enumerate(it):
        t0=C(i,row[-1]);a=back((lt-t0)/0.45)
        if a<=0: continue
        x=PX0+60+k*(cw+40);cx=x+cw/2;col=[LIME,MAG,CYAN,ORA][k] if n>2 else [CYAN,MAG][k]
        glow_box(im,(cx-cw/2*a,280,cx+cw/2*a,760),col,r=26,width=4,fill=PAN,glow=0.4 if lt-t0<1 else 0.15,blur=12)
        if a>0.8:
            ctext(d,cx,340,row[0],fit("ant",110,row[0],cw-40),col);ctext(d,cx,540,row[1],fit("sg",44,row[1],cw-30),TXT)
            if len(row)>3: ctext(d,cx,620,row[2],fit("sgm",36,row[2],cw-30),DIM)
def r_train(im,d,s,lt,i):
    tagr(d,"ILLUSTRATION OF ONE TRAINING STEP",ORA)
    tg=C(i,"hide")
    d.text((PX0+60,240),"huge amount of text",font=F("sg",34),fill=DIM)
    for k in range(9):
        d.rounded_rectangle((PX0+60+k*28,300+k*6,PX0+300+k*28,330+k*6),6,fill=dimc(VIO,0.3+0.07*k))
    if lt>tg:
        a=ease((lt-tg)/0.5);y=470
        d.text((PX0+60,y),"Happy birthday to the best mom",font=F("monob",40),fill=TXT)
        x=PX0+60+F("monob",40).getlength("Happy birthday to the best mom ")
        glow_box(im,(x,y-8,x+190,y+56),LIME,r=12,width=3,fill=(20,30,10),glow=0.3+0.3*math.sin(lt*5),blur=8);ctext(d,x+95,y,"???",F("monob",40),LIME)
        tw=C(i,"wrong,")
        if lt>tw:
            d.text((PX0+60,580),"guess:",font=F("sg",34),fill=DIM);d.text((PX0+200,574),"cake",font=F("monob",40),fill=RED);d.text((PX0+340,580),"wrong",font=F("sg",34),fill=RED)
            d.text((PX0+60,640),"answer:",font=F("sg",34),fill=DIM);d.text((PX0+200,634),"ever",font=F("monob",40),fill=LIME)
        tn=C(i,"nudged")
        if lt>tn:
            for k in range(6):
                x=PX0+760+k*170;y=640;ang=(lt-tn)*2+k
                d.ellipse((x,y,x+110,y+110),outline=VIO,width=4);d.line((x+55,y+55,x+55+45*math.cos(ang),y+55+45*math.sin(ang)),fill=LIME,width=5)
            d.text((PX0+760,770),"every parameter: a tiny nudge",font=F("sg",32),fill=VIO)
    tb=C(i,"billions")
    if lt>tb: d.text((PX1-470,250),"x billions of times",font=F("ant",64),fill=MAG)
def r_continuer(im,d,s,lt,i):
    tagr(d,"ILLUSTRATION, NOT REAL OUTPUT",ORA)
    ta=C(i,"Ask")
    if lt>C(i,"grammar,"):
        for k,(w,col) in enumerate([("grammar",CYAN),("facts",LIME),("birthday messages",MAG)]):
            a=back((lt-C(i,"grammar,")-0.4*k)/0.4)
            if a>0: pill(d,PX0+80+k*380,240,w,F("sg",int(34*max(0.3,a))),(30,16,50),col)
        d.text((PX0+80,330),"no hand-written rules: they soak in from guessing",font=F("sg",32),fill=DIM)
    if lt>ta:
        y=chatbox(im,d,470,"What is a token?",CYAN,"PROMPT",lt,1.0,40,w=900)
        tq=C(i,"write")
        if lt>tq: chatbox(im,d,y+70,"What is a word? What is a sentence? What is a paragraph?",ORA,"PRE-TRAINED MODEL (just continues the text)",lt,min(1,(lt-tq)/2),40,w=1240)
STG=[("PRE-TRAINING","guess the next token","on huge amounts of text",VIO),("FINE-TUNING","example conversations","prompt + good reply",CYAN),("RLHF","people rank answers","reward model",MAG)]
def r_stages(im,d,s,lt,i):
    cw=(PX1-PX0-120-80)/3
    for k,(a1,b1,c1,col) in enumerate(STG):
        on=k<s["upto"];t0=0.3 if k==0 else C(i,"fine")
        if k==2: continue
        a=back((lt-t0)/0.45)
        if a<=0: continue
        x=PX0+60+k*(cw+40);cx=x+cw/2
        glow_box(im,(cx-cw/2*a,300,cx+cw/2*a,640),col,r=24,width=4,fill=PAN,glow=0.5 if k==1 else 0,blur=12)
        if a>0.8: ctext(d,cx,350,a1,fit("sg",46,a1,cw-30),col);ctext(d,cx,460,b1,fit("sgm",34,b1,cw-30),TXT);ctext(d,cx,520,c1,fit("sgm",30,c1,cw-30),DIM)
        if k>0 and a>0.8: arrow(d,x-36,470,x-6,470,DIM,4,12)
    x=PX0+60+2*(cw+40);d.rounded_rectangle((x,300,x+cw,640),24,outline=LINE,width=3);ctext(d,x+cw/2,450,"next...",F("sg",40),LINE)
    if lt>C(i,"supervised"): ctext(d,PCX,720,"= supervised fine-tuning (SFT)",F("sg",42),CYAN)
def r_rlhf(im,d,s,lt,i):
    d.text((PX0+60,880),"Source: Ouyang et al. 2022, Training language models to follow instructions (InstructGPT); OpenAI, Introducing ChatGPT (2022)",font=fit("sgm",24,"Source: Ouyang et al. 2022, Training language models to follow instructions (InstructGPT); OpenAI, Introducing ChatGPT (2022)",PX1-PX0-100),fill=DIM)
    tw=C(i,"several");tr=C(i,"rank");tm=C(i,"separate");tc=C(i,"chat",0)
    names=["A","B","C"];rank=[1,0,2]
    for k in range(3):
        a=back((lt-tw-0.3*k)/0.4)
        if a<=0: continue
        y=260+k*150;x=PX0+60
        if lt>tr+0.6: y=260+rank[k]*150
        glow_box(im,(x,y,x+340*a,y+110),[CYAN,LIME,MAG][k],r=18,width=3,fill=PAN,glow=0,blur=6)
        if a>0.8: d.text((x+24,y+30),f"answer {names[k]}",font=F("sg",38),fill=TXT)
        if lt>tr+0.6 and a>0.8: d.text((x+360,y+30),["#1","#2","#3"][rank[k]],font=F("ant",48),fill=LIME if rank[k]==0 else DIM)
    if lt>tr:
        d.text((PX0+60,215),"people rank them",font=F("sg",30),fill=ORA)
    if lt>tm:
        a=back((lt-tm)/0.4);x=PX0+540;y=380
        arrow(d,x-30,470,x+25,470,DIM,4,14)
        glow_box(im,(x+40,y,x+40+380*a,y+180),ORA,r=24,width=4,fill=PAN,glow=0.4,blur=10)
        if a>0.8: ctext(d,x+230,y+40,"REWARD",F("sg",44),ORA);ctext(d,x+230,y+100,"MODEL",F("sg",44),ORA)
    if lt>tc:
        a=back((lt-tc)/0.4);x=PX0+1020;y=380
        arrow(d,x-60,470,x,470,DIM,4,14)
        glow_box(im,(x+20,y,x+20+300*a,y+180),LIME,r=24,width=4,fill=PAN,glow=0.4,blur=10)
        if a>0.8: ctext(d,x+170,y+40,"CHAT",F("sg",44),LIME);ctext(d,x+170,y+100,"MODEL",F("sg",44),LIME)
        d.text((x-40,y+200),"trained for higher reward",font=F("sgm",28),fill=DIM)
def r_nocheck(im,d,s,lt,i):
    steps=[("MODEL",LIME),("PICK A LIKELY TOKEN",ORA),("SHOW IT",CYAN)];x=PX0+60;y=330
    for k,(lab,col) in enumerate(steps):
        f=F("sg",36);w=f.getlength(lab)+60;a=back((lt-0.4-0.4*k)/0.4)
        if a>0:
            glow_box(im,(x,y,x+w*a,y+100),col,r=24,width=4,fill=PAN,glow=0,blur=8)
            if a>0.8: d.text((x+30,y+28),lab,font=f,fill=col)
        x+=w+(150 if k==0 else 70)
        if k<2: arrow(d,x-60 if k>0 else x-140,y+50,x-10,y+50,DIM,4,14)
    tc=C(i,"checks")
    if lt>tc:
        a=ease((lt-tc)/0.4);bx=PX0+60+F("sg",36).getlength("MODEL")+60+20;by=520
        for xx in range(int(bx),int(bx+420),24): d.line((xx,by,xx+12,by),fill=RED,width=3);d.line((xx,by+120,xx+12,by+120),fill=RED,width=3)
        d.line((bx,by,bx,by+120),fill=RED,width=3);d.line((bx+420,by,bx+420,by+120),fill=RED,width=3)
        ctext(d,bx+210,by+20,"FACT CHECK",F("sg",40),RED);ctext(d,bx+210,by+70,"(no such step)",F("sgm",30),RED)
    tf=C(i,"fluent")
    if lt>tf: ctext(d,PCX,750,"rare or missing fact  →  fluent guess, same confident tone",F("sg",38),ORA)
def r_exam(im,d,s,lt,i):
    d.text((PX0+60,880),"Source: OpenAI, Why language models hallucinate (Sept 2025); Kalai et al., arXiv 2509.04664",font=F("sgm",26),fill=DIM)
    ts=C(i,"score");te=C(i,"example:")
    if lt>ts:
        a=ease((lt-ts)/0.4)
        for k,(lab,pt,col) in enumerate([("right answer","1 point",LIME),("I don't know","0 points",DIM),("wrong answer","0 points",RED)]):
            y=230+k*72;d.text((PX0+60,y),lab,font=F("sg",36),fill=col);d.text((PX0+420,y),pt,font=F("monob",36),fill=col)
    if lt>te:
        ctext(d,PCX,480,"\"When is this person's birthday?\"  (it doesn't know)",F("sg",38),TXT)
        cw=560
        for k,(lab,sub,score,col,cuew) in enumerate([("GUESS","\"September 10\"","1 in 365 chance of a point",ORA,"guess"),("HONEST","\"I don't know\"","guaranteed 0",CYAN,"Saying")]):
            t0=C(i,cuew);a=back((lt-t0)/0.4)
            if a<=0: continue
            x=PX0+120+k*(cw+120);cx=x+cw/2
            glow_box(im,(cx-cw/2*a,560,cx+cw/2*a,820),col,r=24,width=4,fill=PAN,glow=0.3,blur=10)
            if a>0.8: ctext(d,cx,580,lab,F("ant",70),col);ctext(d,cx,680,sub,F("monob",34),TXT);ctext(d,cx,750,score,F("sg",30),DIM)
        tw=C(i,"wins")
        if lt>tw: d.text((PX1-470,250),"guessing wins",font=F("ant",72),fill=ORA);d.text((PX1-470,350),"on the scoreboard",font=F("sg",36),fill=ORA)
def r_end(im,d,s,lt,i):
    ctext(d,W/2,90,"COUNT YOUR TOKENS",F("ant",150),TXT);ctext(d,W/2,290,"comment your language + the number",F("sg",48),LIME)
    for k,(lab,col) in enumerate([("WATCH NEXT",CYAN),("SUBSCRIBE",MAG)]):
        x=120+k*900;glow_box(im,(x,420,x+780,880),col,r=26,width=3,fill=PAN,glow=0.35+0.3*math.sin(lt*1.6+k*1.5),blur=16);d.text((x+30,440),lab,font=F("sg",40),fill=col)
    ctext(d,W/2,900,"@bytecodemedia",F("sgm",34),DIM)
    # gentle live element: typing bubble between the end-screen boxes
    bx=W/2;by=640;glow_box(im,(bx-50,by-34,bx+50,by+34),VIO,r=30,width=3,fill=PAN,glow=0.25,blur=8);d=ImageDraw.Draw(im)
    for k,col in enumerate((MAG,LIME,CYAN)):
        ph=(lt*2.2-k*0.33)%1.0;rr=7+5*max(0,math.sin(ph*math.pi))
        d.ellipse((bx-28+k*28-rr,by-rr,bx-28+k*28+rr,by+rr),fill=col)
R={"hook":r_hook,"map":r_map,"prompt":r_prompt,"chips":r_chips,"code":r_code,"ids":r_ids,"emb":r_emb,"bignum":r_bignum,"attn":r_attn,
   "layers":r_layers,"heads":r_heads,"vocab":r_vocab,"bars":r_bars,"loop":r_loop,"loop2":r_loop2,"window":r_window,"cards":r_cards,
   "train":r_train,"continuer":r_continuer,"stages":r_stages,"rlhf":r_rlhf,"nocheck":r_nocheck,"exam":r_exam,"recap":r_recap,"end":r_end}
XF=0.3
def frame(fi):
    t=fi/FPS;i=max(j for j,x in enumerate(tl) if x["start"]<=t+1e-9);lt=t-tl[i]["start"]
    im=scene_img(t,i,lt)
    if i>0 and SC[i].get("sec")!=SC[i-1].get("sec") and lt<XF:
        # 0.3 s crossfade at chapter transitions: previous scene keeps animating underneath
        prev=scene_img(t,i-1,t-tl[i-1]["start"]);im=Image.blend(prev,im,lt/XF)
    return im.tobytes()
def scene_img(t,i,lt):
    s=SC[i]
    im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im);bg(im,d);k=s["kind"]
    if k not in("hook","end"): header(im,d,s,lt)
    if k not in("hook","map","recap","end"):
        spine(im,d,s,lt,i)
    R[k](im,d,s,lt,i);d=ImageDraw.Draw(im)
    if not(k=="hook" and lt<1.0): caption(d,i,lt)
    if k!="hook": d.rectangle((0,H-7,int(W*t/TOTAL),H),fill=MAG)
    return im
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="still":
        import os; os.makedirs("frames",exist_ok=True)
        for a in sys.argv[2:]:
            tt=float(a); Image.frombytes("RGB",(W,H),frame(int(round(tt*FPS)))).save(f"frames/f_{tt:07.2f}.png")
        sys.exit()
    if len(sys.argv)>1 and sys.argv[1]=="timeline":
        json.dump({"total":TOTAL,"scenes":tl},open("timeline.json","w"),indent=1); print(TOTAL); sys.exit()
    json.dump({"total":TOTAL,"scenes":tl},open("timeline.json","w"),indent=1)
    import os; os.makedirs("render",exist_ok=True)
    N=int(math.ceil(TOTAL*FPS))
    ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","render/video_noaudio.mp4"],stdin=subprocess.PIPE)
    with Pool(7) as p:
        for j,b in enumerate(p.imap(frame,range(N),chunksize=30)):
            ff.stdin.write(b)
            if j%1800==0: print("frame",j,N,flush=True)
    ff.stdin.close();ff.wait();print("done",TOTAL)
