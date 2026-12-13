# render.py - Backend map. One growing 9-node neon map. PIL frames -> ffmpeg.
import json, math, re, subprocess, sys, os, difflib
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H,FPS=1920,1080,30
SC=json.load(open("scenes.json")); VM=json.load(open("audio/voice_meta.json")); RAW=json.load(open("audio/words.json"))["words"]
LEAD,TAIL,ENDHOLD=0.35,0.75,6.0
tl=[];t=0.0
for i,d in enumerate(VM["durations"]):
    lead=0.0 if i==0 else LEAD; tail=TAIL+(ENDHOLD if i==len(SC)-1 else 0)
    tl.append({"start":round(t,3),"v0":lead,"vdur":d,"dur":lead+d+tail}); t+=lead+d+tail
TOTAL=t
G="/usr/share/fonts/truetype/sand-box/google/"
_fc={}
def F(kind,sz):
    k=(kind,sz)
    if k in _fc: return _fc[k]
    if kind in("mx","mb"): f=ImageFont.truetype(G+"Montserrat/Montserrat-VariableFont_wght.ttf",sz); f.set_variation_by_axes([900 if kind=="mx" else 700])
    elif kind in("in","ib"): f=ImageFont.truetype(G+"Inter/Inter-VariableFont_opsz,wght.ttf",sz); f.set_variation_by_axes([min(32,max(14,sz)),500 if kind=="in" else 700])
    else: f=ImageFont.truetype(G+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",sz); f.set_variation_by_axes([400 if kind=="mono" else 700])
    _fc[k]=f; return f
BG=(0,0,0);PAN=(10,12,20);PAN2=(18,22,34);LINE=(45,52,70);TXT=(244,246,250);DIM=(140,150,170)
ORA=(249,115,22);CYA=(34,211,238);GRN=(34,197,94);RED=(239,68,68);YEL=(250,204,21);PNK=(236,72,153);PUR=(168,85,247)
def ease(x): x=max(0.0,min(1.0,x)); return 1-(1-x)**3
def ease2(x): x=max(0.0,min(1.0,x)); return x*x*(3-2*x)
def back(x):
    x=max(0.0,min(1.0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def mix(c1,c2,a): return tuple(int(c1[k]+(c2[k]-c1[k])*a) for k in range(3))
def dimc(c,a): return mix(BG,c,a)
def _n(w): return re.sub(r"[^\w']","",w).lower()
def C(i,word,nth=0):
    k=-1
    for w in RAW[i]:
        if _n(w["w"])==_n(word):
            k+=1
            if k==nth: return tl[i]["v0"]+w["s"]
    print("CUE MISS",i,word,file=sys.stderr); return tl[i]["v0"]
def gC(i,w,nth=0): return tl[i]["start"]+C(i,w,nth)
def pop(lt,t0,dur=0.4): return back((lt-t0)/dur)
def fade(lt,t0,dur=0.35): return ease((lt-t0)/dur)
def glow_box(im,box,col,r=18,width=3,fill=PAN,glow=0.5,blur=12):
    x0,y0,x1,y1=[int(v) for v in box]
    if x1-x0<4 or y1-y0<4: return
    if glow>0:
        pad=blur*2; g=Image.new("RGB",(x1-x0+2*pad,y1-y0+2*pad),(0,0,0)); gd=ImageDraw.Draw(g)
        gd.rounded_rectangle((pad,pad,pad+x1-x0,pad+y1-y0),r,outline=tuple(int(c*glow) for c in col),width=width+6)
        g=g.filter(ImageFilter.GaussianBlur(blur))
        bx=(x0-pad,y0-pad,x1+pad,y1+pad); base=im.crop(bx); im.paste(ImageChops.add(base,g),bx[:2])
    d=ImageDraw.Draw(im); d.rounded_rectangle((x0,y0,x1,y1),max(2,min(r,(x1-x0)//2,(y1-y0)//2)),fill=fill,outline=col,width=width)
def ctext(d,cx,y,s,f,fill): d.text((cx-f.getlength(s)/2,y),s,font=f,fill=fill)
def fit(kind,sz,s,maxw,minsz=12):
    while sz>minsz and F(kind,sz).getlength(s)>maxw: sz-=1
    return F(kind,sz)
def wrap(s,f,maxw):
    out=[];cur=""
    for w in s.split():
        if f.getlength((cur+" "+w).strip())>maxw and cur: out.append(cur);cur=w
        else: cur=(cur+" "+w).strip()
    return out+[cur]
def arrowhead(d,x0,y0,x1,y1,col,head=13):
    a=math.atan2(y1-y0,x1-x0)
    d.polygon([(x1,y1),(x1-head*math.cos(a-0.45),y1-head*math.sin(a-0.45)),(x1-head*math.cos(a+0.45),y1-head*math.sin(a+0.45))],fill=col)
# ---------- icons (own vector art) ----------
def icon(d,kind,cx,cy,s,col,lt=0.0):
    w=max(2,int(s/18))
    if kind=="client":
        d.rounded_rectangle((cx-s*0.45,cy-s*0.32,cx+s*0.3,cy+s*0.18),6,outline=col,width=w,fill=PAN)
        d.polygon([(cx-s*0.55,cy+s*0.26),(cx+s*0.4,cy+s*0.26),(cx+s*0.33,cy+s*0.18),(cx-s*0.48,cy+s*0.18)],fill=col)
        d.rounded_rectangle((cx+s*0.26,cy-s*0.12,cx+s*0.52,cy+s*0.34),5,outline=col,width=w,fill=PAN)
    elif kind=="dns":
        d.rounded_rectangle((cx-s*0.36,cy-s*0.4,cx+s*0.36,cy+s*0.4),6,outline=col,width=w,fill=PAN)
        d.line((cx-s*0.22,cy-s*0.4,cx-s*0.22,cy+s*0.4),fill=col,width=w)
        for k in range(3): d.line((cx-s*0.1,cy-s*0.2+k*s*0.17,cx+s*0.25,cy-s*0.2+k*s*0.17),fill=dimc(col,0.7),width=w)
    elif kind=="cdn":
        r=s*0.4; d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=col,width=w,fill=PAN)
        d.ellipse((cx-r*0.45,cy-r,cx+r*0.45,cy+r),outline=col,width=w); d.line((cx-r,cy,cx+r,cy),fill=col,width=w)
        d.line((cx-r*0.85,cy-r*0.5,cx+r*0.85,cy-r*0.5),fill=dimc(col,0.6),width=w);d.line((cx-r*0.85,cy+r*0.5,cx+r*0.85,cy+r*0.5),fill=dimc(col,0.6),width=w)
    elif kind=="lb":
        d.ellipse((cx-s*0.42,cy-s*0.1,cx-s*0.22,cy+s*0.1),fill=col)
        for dy in (-0.32,0,0.32):
            d.line((cx-s*0.22,cy,cx+s*0.25,cy+s*dy),fill=col,width=w); arrowhead(d,cx-s*0.22,cy,cx+s*0.25,cy+s*dy,col,s*0.12)
            d.rounded_rectangle((cx+s*0.3,cy+s*dy-s*0.09,cx+s*0.46,cy+s*dy+s*0.09),3,outline=col,width=w)
    elif kind=="api":
        f=F("monob",int(s*0.62)); ctext(d,cx,cy-s*0.42,"{ }",f,col)
    elif kind=="cache":
        p=[(0.08,-0.45),(-0.25,0.05),(-0.02,0.05),(-0.1,0.45),(0.25,-0.08),(0.02,-0.08)]
        d.polygon([(cx+a*s,cy+b*s) for a,b in p],fill=col)
    elif kind=="db":
        rx,ry=s*0.34,s*0.1
        for k in (0.28,0.0,-0.28):
            d.ellipse((cx-rx,cy+s*k-ry+s*0.04,cx+rx,cy+s*k+ry+s*0.04),fill=PAN,outline=col,width=w)
        d.line((cx-rx,cy-s*0.24,cx-rx,cy+s*0.32),fill=col,width=w);d.line((cx+rx,cy-s*0.24,cx+rx,cy+s*0.32),fill=col,width=w)
    elif kind=="queue":
        for k in range(4):
            x=cx-s*0.45+k*s*0.24; d.rounded_rectangle((x,cy-s*0.2,x+s*0.18,cy+s*0.24),3,outline=col,width=w,fill=PAN)
        d.line((cx-s*0.5,cy-s*0.28,cx+s*0.5,cy-s*0.28),fill=col,width=w)
    elif kind=="obj":
        d.polygon([(cx-s*0.36,cy-s*0.3),(cx+s*0.36,cy-s*0.3),(cx+s*0.28,cy+s*0.38),(cx-s*0.28,cy+s*0.38)],outline=col,fill=PAN,width=w)
        d.ellipse((cx-s*0.36,cy-s*0.4,cx+s*0.36,cy-s*0.2),outline=col,fill=PAN,width=w)
# ---------- map ----------
# kind, label, sub, color, (u,v), scene, plain line, analogy, (analogy cue), fact, (fact cue)
NODES=[
 ("client","CLIENT","browser / app",CYA,(0.07,0.5),1,"Sends the request. Holds none of the shop's data.","A customer at the counter",("customer",0),"Everything else = the kitchen",("Everything",0)),
 ("dns","DNS","name → address",YEL,(0.29,0.13),2,"Turns a name into an IP address.","The internet's phone book",("phone",0),"shop.com → 203.0.113.7 (example)",("Computers",0)),
 ("cdn","CDN","copies near users",GRN,(0.29,0.87),3,"Keeps copies of images, scripts and styles close to users.","Local shops stocking the bestseller",("like",0),"Karachi user → nearby server",("Karachi",0)),
 ("lb","LOAD BALANCER","spreads traffic",PNK,(0.47,0.5),4,"Spreads requests across app copies, skips dead servers.","A host seating guests",("Picture",0),"server down → traffic stops going there",("crashes,",0)),
 ("api","API SERVER","your code",ORA,(0.67,0.5),5,"Your code: who you are, validation, business rules.","The chef following the recipe",("chef",0),"Node · Django · Spring · Go",("Node,",0)),
 ("cache","CACHE","hot data in memory",RED,(0.92,0.13),6,"Keeps hot data in memory, far faster than disk.","Spices on the counter",("spices",0),"Hard part: knowing when it's stale",("hard",0)),
 ("db","DATABASE","source of truth",CYA,(0.92,0.5),7,"The source of truth. Transactions: all saved, or none.","The bank vault",("bank",0),"PostgreSQL · rows in tables",("relational",0)),
 ("queue","QUEUE + WORKERS","work in background",PUR,(0.67,0.87),8,"Slow jobs wait in line. Workers pick them up.","The ticket rail in a kitchen",("ticket",0),"RabbitMQ · Amazon SQS",("RabbitMQ",0)),
 ("obj","OBJECT STORAGE","files by key",GRN,(0.92,0.87),9,"Files stored and fetched by a key.","A warehouse with numbered shelves",("warehouse",0),"Amazon S3 · launched 2006",("launched",0)),
]
EDGES=[(0,1),(0,2),(0,3),(3,4),(4,5),(4,6),(4,7),(7,8),(2,8)]
TITLES=["ONE CLICK, EIGHT SYSTEMS","THE CLIENT","DNS","CDN","LOAD BALANCER","API SERVER","CACHE","DATABASE","QUEUE + WORKERS","OBJECT STORAGE","THE WHOLE MAP","WATCH NEXT"]
NODE_T=[tl[n[5]]["start"]+0.3 for n in NODES]
RIGHT=(800,215,1860,880); FULL=(130,200,1790,880)
def region(t):
    a=ease2((t-tl[10]["start"])/1.2) if t<tl[11]["start"] else 1.0
    return tuple(r+(f-r)*a for r,f in zip(RIGHT,FULL)),a
def npos(k,reg):
    x0,y0,x1,y1=reg; u,v=NODES[k][4]; return x0+u*(x1-x0),y0+v*(y1-y0)
def nsize(reg):
    sc=(reg[2]-reg[0])/1660; return 250*sc+ (1-sc)*40, 150*sc+(1-sc)*25
# highlight schedule in scene 10
REC=[("client",0),("DNS",0),("serves",0),("load",0),("API",0),("cache",0),("database.",0),("queue,",0),("object",0)]
def rec_t(k): return gC(10,*REC[k])
VERD=gC(10,"verdict:"); EVERY=gC(10,"Every")
def edge_pt(p,q,s):
    return p[0]+(q[0]-p[0])*s,p[1]+(q[1]-p[1])*s
def clip_to_box(p,q,bw,bh):
    # move start/end to box borders
    dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy) or 1
    def cut(hw,hh):
        tx=hw/abs(dx) if dx else 1e9; ty=hh/abs(dy) if dy else 1e9; return min(tx,ty)
    s0=cut(bw/2+6,bh/2+6); s1=1-s0
    return edge_pt(p,q,s0),edge_pt(p,q,s1)
def draw_map(im,t,active=None,dimmed=None,alpha_all=1.0,packets=True):
    reg,a=region(t); bw,bh=nsize(reg); d=ImageDraw.Draw(im)
    pos=[npos(k,reg) for k in range(9)]
    for (p,q) in EDGES:
        tp=max(NODE_T[p],NODE_T[q])
        g=ease((t-tp-0.25)/0.6)
        if g<=0: continue
        A,B=clip_to_box(pos[p],pos[q],bw,bh)
        hot=active in (p,q) or (active is None and dimmed is None)
        if dimmed is not None and (p in dimmed or q in dimmed): hot=False
        col=mix(LINE,NODES[q][3],0.75 if hot else 0.25); col=dimc(col,alpha_all)
        E=edge_pt(A,B,g); d.line((A[0],A[1],E[0],E[1]),fill=col,width=4)
        if g>0.98: arrowhead(d,A[0],A[1],B[0],B[1],col,14)
        if packets and hot and g>=1:
            for j in range(2):
                s=((t*0.7+j*0.5+p*0.13)%1.0); x,y=edge_pt(A,B,s)
                d.ellipse((x-6,y-6,x+6,y+6),fill=NODES[q][3])
    for k,n in enumerate(NODES):
        ap=back((t-NODE_T[k])/0.5)
        if ap<=0: continue
        cx,cy=pos[k]; col=n[3]
        on=(active==k); dm=dimmed is not None and k in dimmed
        c2=dimc(col,0.3) if dm else col; c2=dimc(c2,alpha_all)
        sw,sh=bw/2*min(ap,1.08),bh/2*min(ap,1.08)
        gl=(0.5+0.3*math.sin(t*3.5)) if on else (0.0 if dm else 0.22)
        glow_box(im,(cx-sw,cy-sh,cx+sw,cy+sh),c2,r=int(bh*0.16),width=4 if on else 3,fill=PAN,glow=gl*alpha_all,blur=12); d=ImageDraw.Draw(im)
        if ap<0.75: continue
        icon(d,n[0],cx,cy-bh*0.14,bh*0.48,c2,t)
        f=fit("mx",int(bh*0.17),n[1],bw-20); tc=dimc(TXT,(0.35 if dm else 1)*alpha_all)
        ctext(d,cx,cy+bh*0.17,n[1],f,tc)
    return d
# ---------- captions (display text mapped onto spoken timings) ----------
CAP=[]
for i,s in enumerate(SC):
    disp=s["text"].split(); sp=RAW[i]; a=[_n(w) for w in disp]; b=[_n(w["w"]) for w in sp]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False); tm=[None]*len(disp)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=="equal":
            for k in range(i2-i1): tm[i1+k]=(sp[j1+k]["s"],sp[j1+k]["e"])
        elif j2>j1:
            t0,t1=sp[j1]["s"],sp[j2-1]["e"]
            for k in range(i2-i1): tm[i1+k]=(t0+(t1-t0)*k/(i2-i1),t0+(t1-t0)*(k+1)/(i2-i1))
    for k in range(len(disp)):
        if tm[k] is None: p=tm[k-1][1] if k else 0; tm[k]=(p,p+0.1)
    ws=[{"w":w,"s":tl[i]["start"]+tl[i]["v0"]+x[0],"e":tl[i]["start"]+tl[i]["v0"]+x[1]} for w,x in zip(disp,tm)]
    # chunk: <=7 words, break after punctuation
    ch=[];cur=[]
    for w in ws:
        cur.append(w)
        if len(cur)>=7 or re.search(r"[.!?]$",w["w"]) or (re.search(r"[,:]$",w["w"]) and len(cur)>=3): ch.append(cur);cur=[]
    if cur: ch.append(cur)
    CAP+=ch
json.dump([{"s":c[0]["s"],"e":c[-1]["e"],"t":" ".join(w["w"] for w in c)} for c in CAP],open("caps.json","w"),indent=0)
def draw_caption(im,t):
    cur=None
    for c in CAP:
        if c[0]["s"]-0.05<=t<=c[-1]["e"]+0.25: cur=c
    if not cur: return
    d=ImageDraw.Draw(im); f=F("mb",44); s=" ".join(w["w"] for w in cur); x=W/2-f.getlength(s)/2; y=952
    d.rounded_rectangle((x-26,y-14,x+f.getlength(s)+26,y+64),18,fill=(6,8,14))
    for w in cur:
        col=YEL if w["s"]<=t<w["e"]+0.06 else TXT
        d.text((x,y),w["w"],font=f,fill=col); x+=f.getlength(w["w"]+" ")
def draw_title(im,i,t):
    d=ImageDraw.Draw(im); lt=t-tl[i]["start"]; a=1.0 if i==0 else fade(lt,0.0,0.4)
    num=f"{i:02d}"; glow_box(im,(60,48,150,128),dimc(ORA,a),r=16,width=3,fill=PAN2,glow=0.35*a,blur=8); d=ImageDraw.Draw(im)
    ctext(d,105,58,num,F("mx",46),dimc(ORA,a))
    ttl=TITLES[i]; f=F("mx",50); d.text((176,58),ttl,font=f,fill=dimc(TXT,a))
    d.rectangle((178,124,178+f.getlength(ttl)*(1 if i==0 else ease(lt/0.7)),130),fill=ORA)
    d.text((W-330,64),"bytecode media",font=F("monob",26),fill=(60,66,84))
def draw_panel(im,k,t):
    n=NODES[k]; i=n[5]; lt=t-tl[i]["start"]; d=ImageDraw.Draw(im); col=n[3]
    x0,y0=70,215
    a=pop(lt,0.15,0.5)
    if a>0:
        glow_box(im,(x0,y0,x0+180*min(a,1),y0+180*min(a,1)),col,r=28,width=4,fill=PAN,glow=0.45,blur=14); d=ImageDraw.Draw(im)
        if a>0.7: icon(d,n[0],x0+90,y0+90,120,col,t)
    f=fit("mx",64,n[1],460)
    d.text((x0+215,y0+30),n[1],font=f,fill=dimc(TXT,fade(lt,0.25)))
    d.text((x0+218,y0+118),n[2].upper(),font=F("monob",26),fill=dimc(col,fade(lt,0.4)))
    yy=y0+235; aw=fade(lt,0.6)
    if aw>0:
        d.text((x0,yy),"WHAT IT DOES",font=F("monob",24),fill=dimc(DIM,aw))
        for j,l in enumerate(wrap(n[6],F("ib",36),640)): d.text((x0,yy+40+j*48),l,font=F("ib",36),fill=dimc(TXT,aw))
    yy=y0+420; aa=fade(t,gC(i,*n[8])-0.1)
    if aa>0:
        d.text((x0,yy),"EVERYDAY ANALOGY",font=F("monob",24),fill=dimc(DIM,aa))
        f2=fit("mb",38,n[7],600); bx=(x0,yy+40,x0+f2.getlength(n[7])+50,yy+110)
        glow_box(im,bx,dimc(col,aa),r=34,width=3,fill=PAN2,glow=0.3*aa,blur=8); d=ImageDraw.Draw(im)
        d.text((x0+25,yy+52),n[7],font=f2,fill=dimc(TXT,aa))
    yy=y0+570; af=fade(t,gC(i,*n[10])-0.1)
    if af>0:
        f3=fit("mono",28,n[9],640); d.text((x0,yy),"› "+n[9],font=f3,fill=dimc(col,af))
def draw_hook(im,t):
    d=ImageDraw.Draw(im); lt=t
    # BUY button visible on frame 0
    press=C(0,"Buy,"); pr=1-0.12*math.exp(-max(0,lt-press)*8)*(lt>press)
    bx=(W/2-170*pr,330-60*pr,W/2+170*pr,330+60*pr)
    glow_box(im,bx,ORA,r=60,width=4,fill=ORA if lt>press else PAN2,glow=0.6,blur=16); d=ImageDraw.Draw(im)
    ctext(d,W/2,330-38,"BUY",F("mx",64),(10,10,14) if lt>press else ORA)
    t8=C(0,"eight"); two=C(0,"two."); fo=1-fade(lt,C(0,"build")-0.2,0.6)
    for k in range(8):
        n=NODES[k+1]; ap=pop(lt,t8-0.1+0.12*k,0.4)
        if ap<=0: continue
        cx=W/2+(k-3.5)*210; cy=640; known=k in (3,5)  # API server + database
        lit=lt>=two and known
        col=n[3] if lit else LINE; col=dimc(col,fo) if fo<1 else col
        sw,sh=90*min(ap,1),90*min(ap,1)
        glow_box(im,(cx-sw,cy-sh,cx+sw,cy+sh),col,r=20,width=3,fill=PAN,glow=(0.5 if lit else 0.1)*fo,blur=10); d=ImageDraw.Draw(im)
        if ap>0.7:
            if lit: icon(d,n[0],cx,cy-18,70,dimc(n[3],fo)); f=fit("mb",20,n[1],165); ctext(d,cx,cy+40,n[1],f,dimc(TXT,fo))
            else: ctext(d,cx,cy-40,"?",F("mx",72),dimc(DIM,fo*0.8))
        d.line((W/2,390,cx,cy-90),fill=dimc(LINE,fo*ap if ap<1 else fo),width=2)
    if lt>=t8: ctext(d,W/2,770,"8 SYSTEMS WAKE UP",F("mx",46),dimc(TXT,fade(lt,t8)*fo))
    if lt>=two: ctext(d,W/2,835,"most devs can name 2",F("ib",34),dimc(YEL,fade(lt,two)*fo))
# TEMPLATE (2026-10-29): end card starts at the last scene's start (keep last scene >= 20 s so the
# YouTube end-screen elements fit), and the WATCH NEXT box carries the target video's real thumbnail
# + a small "tap to watch" label instead of an empty frame. Set END_THUMB / END_LABEL per video.
END_THUMB=os.environ.get("END_THUMB","/workspace/youtube/bytecodemedia_yt/longform/cpu-gpu-tpu-npu/thumb_A.png")
END_LABEL="TAP TO WATCH"
_ET=None
def end_thumb():
    global _ET
    if _ET is None: _ET=Image.open(END_THUMB).convert("RGB").resize((740,416),Image.LANCZOS)
    return _ET
# TEMPLATE (2026-10-29b): SUBSCRIBE box carries the channel avatar (circle, centred at 40% of box height)
# + red SUBSCRIBE pill + bell, so it looks complete without YouTube's overlay. Set SUB_LOGO per channel.
SUB_LOGO=os.environ.get("SUB_LOGO","/workspace/youtube/bytecodemedia_yt/avatar_800.png")
SUB_BOX=(1020,300,1800,800)
_SL=None
def sub_logo(d=230):
    global _SL
    if _SL is None:
        lg=Image.open(SUB_LOGO).convert("RGB").resize((d,d),Image.LANCZOS)
        m=Image.new("L",(d*4,d*4),0); ImageDraw.Draw(m).ellipse((0,0,d*4-1,d*4-1),fill=255); _SL=(lg,m.resize((d,d),Image.LANCZOS))
    return _SL
def bell(d,cx,cy,s,col):
    d.pieslice((cx-s*0.42,cy-s*0.5,cx+s*0.42,cy+s*0.3),180,360,fill=col)
    d.rectangle((cx-s*0.42,cy-s*0.1,cx+s*0.42,cy+s*0.25),fill=col)
    d.polygon([(cx-s*0.42,cy+s*0.2),(cx+s*0.42,cy+s*0.2),(cx+s*0.55,cy+s*0.35),(cx-s*0.55,cy+s*0.35)],fill=col)
    d.ellipse((cx-s*0.13,cy+s*0.33,cx+s*0.13,cy+s*0.55),fill=col); d.ellipse((cx-s*0.08,cy-s*0.62,cx+s*0.08,cy-s*0.46),fill=col)
def draw_sub(im,a):
    x0,y0,x1,y1=SUB_BOX; cx=(x0+x1)//2; cy=int(y0+0.4*(y1-y0)); lg,m=sub_logo(); d0=lg.size[0]
    if a<1: lg=Image.blend(Image.new("RGB",lg.size,(4,5,9)),lg,a)
    d=ImageDraw.Draw(im); d.ellipse((cx-d0//2-6,cy-d0//2-6,cx+d0//2+6,cy+d0//2+6),fill=dimc(CYA,a))
    im.paste(lg,(cx-d0//2,cy-d0//2),m); d=ImageDraw.Draw(im)
    ctext(d,cx,cy+d0//2+18,"ByteCode Media",F("mb",34),dimc(TXT,a))
    f=F("mx",36); pw=f.getlength("SUBSCRIBE")+70; py=cy+d0//2+78; bx=cx-(pw+80)/2
    d.rounded_rectangle((bx,py,bx+pw,py+70),35,fill=dimc((230,33,23),a)); d.text((bx+35,py+14),"SUBSCRIBE",font=f,fill=dimc((255,255,255),a))
    bx2=bx+pw+20; d.ellipse((bx2,py,bx2+70,py+70),fill=dimc(PAN2,a),outline=dimc(TXT,a),width=3); bell(d,bx2+35,py+33,34,dimc(TXT,a))
def end_alpha(t): return fade(t-tl[-1]["start"],0.1,0.8)
def draw_end(im,t):
    a=end_alpha(t); d=ImageDraw.Draw(im)
    if a<=0: return
    for (x0,x1,lab,col) in ((120,900,"WATCH NEXT",ORA),(1020,1800,"SUBSCRIBE",CYA)):
        glow_box(im,(x0,300,x1,800),dimc(col,a),r=26,width=4,fill=(4,5,9),glow=0.45*a,blur=14); d=ImageDraw.Draw(im)
        ctext(d,(x0+x1)/2,230,lab,F("mx",48),dimc(TXT,a))
    th=end_thumb()
    if a<1: th=Image.blend(Image.new("RGB",th.size,(4,5,9)),th,a)
    im.paste(th,(140,320)); d=ImageDraw.Draw(im)
    f=F("monob",28); w=f.getlength("▶ "+END_LABEL)+40
    d.rounded_rectangle((510-w/2,748,510+w/2,790),20,fill=dimc(ORA,a)); ctext(d,510,752,"▶ "+END_LABEL,f,(8,8,12))
    draw_sub(im,a)
BASE=Image.new("RGB",(W,H),BG); bd=ImageDraw.Draw(BASE)
for x in range(0,W,48):
    for y in range(0,H,48): bd.point((x,y),fill=(26,28,38))
def frame(t,captions=True):
    im=BASE.copy(); i=max(j for j in range(len(tl)) if tl[j]["start"]<=t+1e-6)
    draw_title(im,i,t)
    if i==0: draw_hook(im,t)
    elif i<=9:
        k=i-1; draw_map(im,t,active=k)
        draw_panel(im,k,t)
    elif i==10:
        act=None
        for k in range(9):
            if t>=rec_t(k): act=k
        dimm=None
        if VERD<=t<EVERY: dimm=[0,1,2,3,5,7,8] ; dimm=[x for x in dimm if x not in (4,6)]; act=None
        if t>=EVERY: act=None
        if t>=rec_t(8)+2.2 and t<VERD: act=None
        draw_map(im,t,active=act,dimmed=dimm)
        if dimm:
            d=ImageDraw.Draw(im); ctext(d,W/2,890,"DAY ONE: API SERVER + DATABASE",F("mx",40),YEL)
    else:
        a=1-end_alpha(t)
        draw_map(im,t,alpha_all=max(0.25,a),packets=a>0.5)
        draw_end(im,t)
    if captions: draw_caption(im,t)
    return im
def job(rng):
    a,b=rng; out=[]
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",f"render/part_{a:06d}.mp4"],stdin=subprocess.PIPE)
    for fi in range(a,b): p.stdin.write(frame(fi/FPS).tobytes())
    p.stdin.close(); p.wait(); return a
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="stills":
        os.makedirs("frames",exist_ok=True)
        for s in sys.argv[2:]: frame(float(s)).save(f"frames/f_{float(s):06.1f}.png")
        sys.exit()
    os.makedirs("render",exist_ok=True); N=int(TOTAL*FPS); step=600
    rs=[(a,min(N,a+step)) for a in range(0,N,step)]
    with Pool(int(os.environ.get("NP","8"))) as P:
        for a in P.imap_unordered(job,rs): print("part",a,N,flush=True)
    open("render/list.txt","w").write("".join(f"file 'part_{a:06d}.mp4'\n" for a,_ in rs))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","render/list.txt","-c","copy","render/video_noaudio.mp4"],check=True)
    print("done",TOTAL)
