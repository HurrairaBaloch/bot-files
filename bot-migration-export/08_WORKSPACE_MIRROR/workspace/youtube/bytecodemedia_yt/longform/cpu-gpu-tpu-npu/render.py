# render.py - CPU vs GPU vs TPU vs NPU. Growing 2x2 chip map, dark neon orange/cyan. PIL frames -> ffmpeg.
import json, math, re, subprocess, sys, os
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
    elif kind in("mono","monob"): f=ImageFont.truetype(G+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",sz); f.set_variation_by_axes([400 if kind=="mono" else 700])
    _fc[k]=f; return f
BG=(0,0,0);DOT=(20,22,30);PAN=(10,12,20);PAN2=(18,22,34);LINE=(45,52,70);TXT=(244,246,250);DIM=(140,150,170)
ORA=(249,115,22);CYA=(34,211,238);GRN=(34,197,94);RED=(239,68,68);YEL=(250,204,21)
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
def pop(lt,t0,dur=0.4): return back((lt-t0)/dur)
def fade(lt,t0,dur=0.35): return ease((lt-t0)/dur)
# ---------- primitives ----------
def glow_box(im,box,col,r=18,width=3,fill=PAN,glow=0.5,blur=12):
    x0,y0,x1,y1=[int(v) for v in box]
    if x1-x0<4 or y1-y0<4: return
    if glow>0:
        pad=blur*2; g=Image.new("RGB",(x1-x0+2*pad,y1-y0+2*pad),(0,0,0)); gd=ImageDraw.Draw(g)
        gd.rounded_rectangle((pad,pad,pad+x1-x0,pad+y1-y0),r,outline=tuple(int(c*glow) for c in col),width=width+6)
        g=g.filter(ImageFilter.GaussianBlur(blur))
        bx=(x0-pad,y0-pad,x1+pad,y1+pad); base=im.crop(bx); im.paste(ImageChops.add(base,g),bx[:2])
    d=ImageDraw.Draw(im); d.rounded_rectangle((x0,y0,x1,y1),min(r,(x1-x0)//2,(y1-y0)//2),fill=fill,outline=col,width=width)
def ctext(d,cx,y,s,f,fill): d.text((cx-f.getlength(s)/2,y),s,font=f,fill=fill)
def fit(kind,sz,s,maxw,minsz=14):
    while sz>minsz and F(kind,sz).getlength(s)>maxw: sz-=2
    return F(kind,sz)
def arrow(d,x0,y0,x1,y1,col,w=4,head=14):
    d.line((x0,y0,x1,y1),fill=col,width=w); a=math.atan2(y1-y0,x1-x0)
    d.polygon([(x1,y1),(x1-head*math.cos(a-0.45),y1-head*math.sin(a-0.45)),(x1-head*math.cos(a+0.45),y1-head*math.sin(a+0.45))],fill=col)
def pill(im,x,y,s,f,col,a=1.0,solid=False,anchor="l"):
    if a<=0.02: return 0
    pad=20; w=f.getlength(s)+2*pad; hh=int(f.size*1.75)
    if anchor=="c": x=x-w/2
    cx,cy=x+w/2,y+hh/2; sw,sh=w/2*a,hh/2*a
    glow_box(im,(cx-sw,cy-sh,cx+sw,cy+sh),col,r=hh//2,width=3,fill=col if solid else PAN2,glow=0.35,blur=8)
    if a>0.75:
        d=ImageDraw.Draw(im); d.text((x+pad,y+(hh-f.size)/2-f.size*0.18),s,font=f,fill=(8,8,12) if solid else TXT)
    return w
def chip_glyph(d,cx,cy,s,col,fill=PAN2,pins=5,w=3):
    h=s/2; d.rounded_rectangle((cx-h,cy-h,cx+h,cy+h),int(s*0.1),fill=fill,outline=col,width=w)
    pl=s*0.12
    for k in range(pins):
        o=-h+s*(k+1)/(pins+1)
        d.line((cx+o,cy-h-pl,cx+o,cy-h),fill=col,width=w); d.line((cx+o,cy+h,cx+o,cy+h+pl),fill=col,width=w)
        d.line((cx-h-pl,cy+o,cx-h,cy+o),fill=col,width=w); d.line((cx+h,cy+o,cx+h+pl,cy+o),fill=col,width=w)
def cores(d,cx,cy,s,n,col,lit=1.0,gap=0.18,t=0.0,pulse=False):
    h=s/2*0.78; cs=2*h/n
    for r in range(n):
        for c in range(n):
            x=cx-h+c*cs; y=cy-h+r*cs; g=cs*gap/2
            on=lit>=(r*n+c+1)/(n*n)
            if pulse and on: k=0.55+0.45*math.sin(t*5-(r+c)*0.5); cc=mix(dimc(col,0.35),col,k)
            else: cc=col if on else dimc(col,0.18)
            d.rectangle((x+g,y+g,x+cs-g,y+cs-g),fill=cc)
def laptop(d,cx,cy,s,col,w=4):
    d.rounded_rectangle((cx-s*0.5,cy-s*0.36,cx+s*0.5,cy+s*0.24),10,outline=col,width=w,fill=PAN)
    d.polygon([(cx-s*0.62,cy+s*0.30),(cx+s*0.62,cy+s*0.30),(cx+s*0.54,cy+s*0.24),(cx-s*0.54,cy+s*0.24)],fill=col)
def phone(d,cx,cy,s,col,w=4):
    d.rounded_rectangle((cx-s*0.27,cy-s*0.48,cx+s*0.27,cy+s*0.48),int(s*0.09),outline=col,width=w,fill=PAN)
    d.rounded_rectangle((cx-s*0.08,cy-s*0.43,cx+s*0.08,cy-s*0.39),3,fill=col)
def server(d,cx,cy,s,col,w=4):
    for k in range(3):
        y=cy-s*0.45+k*s*0.32; d.rounded_rectangle((cx-s*0.42,y,cx+s*0.42,y+s*0.26),8,outline=col,width=w,fill=PAN)
        d.ellipse((cx+s*0.26,y+s*0.10,cx+s*0.32,y+s*0.16),fill=GRN); d.line((cx-s*0.3,y+s*0.13,cx+s*0.05,y+s*0.13),fill=dimc(col,0.6),width=w)
def cloud(d,cx,cy,s,col,fill=PAN):
    for (dx,dy,r) in ((-0.22,0.05,0.2),(0.0,-0.08,0.27),(0.24,0.05,0.2)):
        d.ellipse((cx+(dx-r)*s,cy+(dy-r)*s,cx+(dx+r)*s,cy+(dy+r)*s),fill=col)
    d.rounded_rectangle((cx-0.42*s,cy+0.0*s,cx+0.42*s,cy+0.25*s),int(0.12*s),fill=col)
def battery(d,x,y,w,h,col,lvl=1.0):
    d.rounded_rectangle((x,y,x+w,y+h),8,outline=col,width=4); d.rectangle((x+w,y+h*0.3,x+w+10,y+h*0.7),fill=col)
    d.rectangle((x+8,y+8,x+8+(w-16)*lvl,y+h-8),fill=col)
# ---------- layout ----------
SLOT_HOOK=[(540,350,940,610),(980,350,1380,610),(540,650,940,910),(980,650,1380,910)]
SLOT_GRID=[(70,160,500,460),(530,160,960,460),(70,490,500,790),(530,490,960,790)]
PX0,PY0,PX1,PY1=1000,160,1860,790
CHIPS=[("CPU","central processing unit",CYA),("GPU","graphics processing unit",ORA),("TPU","tensor processing unit",CYA),("NPU","neural processing unit",ORA)]
HOMES=["EVERYTHING","TRAINING AI","THE CLOUD","YOUR DEVICE"]
MARK=[0.07,0.36,0.74,0.93]
SLX0,SLX1,SLY=330,1590,880
def fill_time(k):   # scene-relative cue in its own scene
    return {0:(2,"CPU,"),1:(3,"GPU,"),2:(4,"TPU,"),3:(5,"NPU,")}[k]
def gtime(i,w,nth=0): return tl[i]["start"]+C(i,w,nth)
FILLT=[gtime(*fill_time(k)) for k in range(4)]
def slot_rect(t):
    a=ease2((t-tl[1]["start"])/0.9)
    return [tuple(h+(g-h)*a for h,g in zip(SLOT_HOOK[k],SLOT_GRID[k])) for k in range(4)]
def draw_slots(im,d,t,i,lt,hl=None):
    rs=slot_rect(t)
    for k,(x0,y0,x1,y1) in enumerate(rs):
        name,sub,col=CHIPS[k]; ft=FILLT[k]; filled=t>=ft
        if i==0:
            ht=C(0,["CPU,","GPU,","TPU,","NPU."][k]) if k!=1 else (C(0,"CPU,")+C(0,"TPU,"))/2
            ap=pop(lt,C(0,"same")+0.12*k,0.45)
            if ap<=0: continue
            cx,cy=(x0+x1)/2,(y0+y1)/2; sw,sh=(x1-x0)/2*ap,(y1-y0)/2*ap
            d.rounded_rectangle((cx-sw,cy-sh,cx+sw,cy+sh),20,outline=LINE,width=3,fill=PAN)
            al=pop(lt,ht-0.1,0.4)
            if al>0:
                f=F("mx",int(84*min(al,1.15))); ctext(d,cx,cy-100,name,f,col)
                if al>0.8: ctext(d,cx,cy-2,sub,F("in",26),DIM)
            ah=fade(lt,C(0,"exactly")+0.25*k)
            if ah>0: pill(im,cx,y1-58,"→ "+HOMES[k],F("ib",22),dimc(col,ah),a=ah,anchor="c"); d=ImageDraw.Draw(im)
            continue
        on=(hl==k)
        if not filled:
            d.rounded_rectangle((x0,y0,x1,y1),20,outline=LINE,width=3,fill=PAN)
            ctext(d,(x0+x1)/2,(y0+y1)/2-40,name,F("mx",72),dimc(col,0.28)); continue
        a=pop(t,ft-0.1,0.5)
        cx,cy=(x0+x1)/2,(y0+y1)/2; sw,sh=(x1-x0)/2*min(1,a),(y1-y0)/2*min(1,a)
        pulse=0.45+0.3*math.sin(lt*3.2) if on else (0.18 if hl is None else 0.0)
        glow_box(im,(cx-sw,cy-sh,cx+sw,cy+sh),col if (on or hl is None) else dimc(col,0.6),r=22,width=4 if on else 3,fill=PAN,glow=pulse,blur=14); d=ImageDraw.Draw(im)
        if a<0.7: continue
        tc=TXT if (on or hl is None) else dimc(TXT,0.65)
        d.text((x0+28,y0+22),name,font=F("mx",76),fill=col if (on or hl is None) else dimc(col,0.7))
        s1,s2=sub.split(" ",1)
        d.text((x0+30,y0+112),s1,font=F("in",24),fill=dimc(tc,0.7)); d.text((x0+30,y0+142),s2,font=F("in",24),fill=dimc(tc,0.7))
        gx,gy,gs=x1-110,y0+150,140
        if k==0:
            chip_glyph(d,gx,gy-10,gs,col); cores(d,gx,gy-10,gs,4,col,lit=1.0,gap=0.25)
        elif k==1:
            chip_glyph(d,gx,gy-10,gs,col); cores(d,gx,gy-10,gs,14,col,lit=1.0,gap=0.3,t=lt,pulse=on)
        elif k==2:
            chip_glyph(d,gx,gy-10,gs,col); cores(d,gx,gy-10,gs,8,col,gap=0.12)
            if t<gtime(6,"specialist,"): cloud(d,x0+90,y1-70,95,col)
        else:
            phone(d,gx,gy-5,190,col); chip_glyph(d,gx,gy-5,62,col,pins=3,w=2); cores(d,gx,gy-5,62,3,col)
        ht=gtime(6,["manager","workhorse","specialist,","helper"][k])
        if t>=ht:
            pill(im,x0+26,y1-70,"→ "+HOMES[k],F("ib",24),col,a=pop(t,ht),solid=True); d=ImageDraw.Draw(im)
        else:
            lab=["16 big, smart cores","thousands of simple cores","rented in the cloud","tiny, low-power"][k]
            d.text((x0+30 if k!=2 else x0+150,y1-62),lab,font=F("ib",24),fill=dimc(tc,0.85))
    return d
def draw_slider(im,d,t,i,lt):
    a=fade(t,tl[1]["start"]+C(1,"trade-off"),0.6)
    if a<=0: return d
    xe=SLX0+(SLX1-SLX0)*a
    d.line((SLX0,SLY,xe,SLY),fill=LINE,width=6)
    for k in range(int((xe-SLX0)/6)):
        x=SLX0+k*6; d.line((x,SLY-3,x+6,SLY+3),fill=mix(CYA,ORA,(x-SLX0)/(SLX1-SLX0)))
    d.rectangle((SLX0,SLY-3,xe,SLY+3),fill=None)
    for x in range(int(SLX0),int(xe),4): d.line((x,SLY-3,x,SLY+3),fill=mix(CYA,ORA,(x-SLX0)/(SLX1-SLX0)))
    fa=fade(t,tl[1]["start"]+C(1,"flexible"),0.4)
    if fa>0: d.text((SLX0-260,SLY-22),"FLEXIBLE",font=F("mx",36),fill=dimc(CYA,fa))
    fb=fade(t,tl[1]["start"]+C(1,"fast."),0.4)
    if fb>0: d.text((SLX1+26,SLY-22),"SPECIALISED",font=F("mx",36),fill=dimc(ORA,fb))
    # waiting marker
    wt=tl[1]["start"]+C(1,"watch")
    if t>wt and t<FILLT[0]+0.2:
        u=(math.sin((t-wt)*1.3)+1)/2; x=SLX0+(SLX1-SLX0)*(0.1+0.8*u)
        d.polygon([(x-14,SLY-40),(x+14,SLY-40),(x,SLY-14)],outline=TXT,fill=PAN2); ctext(d,x,SLY-86,"?",F("mx",40),TXT)
    for k in range(4):
        mt=gtime(*{0:(2,"brain"),1:(3,"thousands"),2:(4,"watt."),3:(5,"battery.")}[k])
        ap=pop(t,mt,0.45)
        if ap<=0: continue
        name,_,col=CHIPS[k]; x=SLX0+(SLX1-SLX0)*MARK[k]*min(1,ap)+(0 if ap>=1 else 0)
        x=SLX0+(SLX1-SLX0)*MARK[k]
        sz=1.0 if k!=3 else 0.85
        if i==6 and gtime(6,"Flexible",1)-0.2<t<gtime(6,"None"):
            gl=0.5+0.5*math.sin((t-gtime(6,"Flexible",1))*6-k); d.ellipse((x-22,SLY-22,x+22,SLY+22),outline=dimc(col,gl),width=3)
        d.polygon([(x-14,SLY-18),(x+14,SLY-18),(x,SLY+2)],fill=col)
        f=F("mx",int(30*sz)); w=f.getlength(name)+28; h=46*sz
        y=SLY-30-h- (8*(1-min(1,ap)))
        d.rounded_rectangle((x-w/2*min(ap,1.1),y,x+w/2*min(ap,1.1),y+h),12,fill=col)
        if ap>0.8: ctext(d,x,y+h/2-f.size*0.62,name,f,(8,8,12))
    return d
# ---------- header + captions ----------
HDR={1:("00","The one idea: ","flexible vs fast"),2:("01","CPU: ","the general-purpose brain"),3:("02","GPU: ","thousands of simple cores"),
     4:("03","TPU: ","Google's matrix machine"),5:("04","NPU: ","AI inside your devices"),6:("05","The whole ","map"),7:("06","What it means for ","developers")}
def header(im,d,i,lt):
    sec,t1,t2=HDR[i]; a=back(lt/0.4); bs=int(76*a)
    if bs>4:
        glow_box(im,(70+38-bs/2,28+38-bs/2,70+38+bs/2,28+38+bs/2),ORA,r=16,width=3,fill=(40,18,4),glow=0.6,blur=10); d=ImageDraw.Draw(im)
        if a>0.6: ctext(d,108,40,sec,F("mx",38),TXT)
    f=F("mx",50); x=180+int(30*(1-ease(lt/0.4)))
    d.text((x,36),t1,font=f,fill=TXT); x2=x+f.getlength(t1); d.text((x2,36),t2,font=f,fill=ORA)
    u=ease((lt-0.25)/0.4); d.rectangle((x2,104,x2+f.getlength(t2)*u,110),fill=ORA)
    return d
DISP=[("ninety-nine fifty X","9950X"),("Ryzen 9 9950X","Ryzen 9 9950X"),("sixteen thousand, eight hundred and ninety-six","16,896"),("sixty-five thousand, five hundred and thirty-six","65,536"),
      ("Copilot Plus PC","Copilot+ PC"),("iPhone ten","iPhone X"),("data center","data-center"),("if statement","if-statement")]
def disp_words(ws):
    out=[];k=0
    while k<len(ws):
        for sp,dw in DISP:
            p=sp.split(); seg=[_n(w["w"]) for w in ws[k:k+len(p)]]
            if len(p)>1 and seg==[_n(x) for x in p]:
                tail=re.sub(r"^.*?([,.!?:;]*)$",r"\1",ws[k+len(p)-1]["w"]); out.append({"w":dw+tail,"s":ws[k]["s"],"e":ws[k+len(p)-1]["e"]}); k+=len(p); break
        else: out.append(ws[k]); k+=1
    return out
DW=[disp_words(w) for w in RAW]
# drop duplicated "9" before 9950X in captions ("Ryzen 9 9950X" is correct; keep)
CHUNKS=[]
for i,ws in enumerate(DW):
    ch=[];cur=[]
    for w in ws:
        cur.append(w)
        if len(cur)>=8 or w["w"][-1] in ".?!" or (w["w"][-1]=="," and len(cur)>=5): ch.append(cur);cur=[]
    if cur: ch.append(cur)
    CHUNKS.append(ch)
def caption(im,d,i,lt):
    vt=lt-tl[i]["v0"]; cur=None
    for ch in CHUNKS[i]:
        if ch[0]["s"]-0.05<=vt<=ch[-1]["e"]+0.35: cur=ch
    if cur is None: return d
    f=F("ib",40); txt=" ".join(w["w"] for w in cur); tw=f.getlength(txt)
    if tw>1720: f=F("ib",34); tw=f.getlength(txt)
    x=(W-tw)/2; y=975
    d.rounded_rectangle((x-22,y-10,x+tw+22,y+56),14,fill=(0,0,0))
    for w in cur:
        s=w["w"]; on=w["s"]-0.03<=vt<w["e"]+0.08
        d.text((x,y),s,font=f,fill=ORA if on else TXT); x+=f.getlength(s+" ")
    return d
# ---------- panel ----------
def panel(im,d,lt,col=LINE):
    glow_box(im,(PX0,PY0,PX1,PY1),col,r=24,width=2,fill=(6,8,14),glow=0.0); return ImageDraw.Draw(im)
def r_hook(im,d,t,i,lt):
    f=F("mx",54); ctext(d,W/2,36,"4 CHIPS.  ONE JOB:  ",f,TXT) if False else None
    s1="FOUR CHIPS, ONE JOB: ";s2="MATH"; tw=f.getlength(s1+s2); x=(W-tw)/2
    d.text((x,30),s1,font=f,fill=TXT); d.text((x+f.getlength(s1),30),s2,font=f,fill=ORA)
    devs=[(laptop,"YOUR LAPTOP",C(0,"laptop,")),(phone,"YOUR PHONE",C(0,"phone")),(server,"AI SERVERS",C(0,"servers"))]
    for k,(fn,lab,ct) in enumerate(devs):
        cx=560+k*400; cy=200; a=1.0 if k==0 else pop(lt,max(0.0,ct-0.15) if k else 0,0.4)
        if lt<0.5 and k>0: a=max(a,0)
        if k==0: a=1.0
        a=1.0
        if a<=0: continue
        fn(d,cx,cy,int(140*min(a,1.1)),[CYA,ORA,CYA][k]); 
        if a>0.8: ctext(d,cx,cy+95,lab,F("ib",24),DIM)
        # math pulses flowing down
        sp=C(0,"same")
        for q in range(4):
            ph=((lt*0.9+q/4+k*0.13)%1.0)
            if lt>sp+0.3: 
                tgt=SLOT_HOOK[(k+q)%4]; tx,ty=(tgt[0]+tgt[2])/2,tgt[1]
            else: tx,ty=cx,cy+330
            x=cx+(tx-cx)*ph; y=cy+125+(ty-cy-125)*ph
            sym=["2×3","x·w","Σ","+"][(q+k)%4]
            ff=F("monob",26); d.text((x-ff.getlength(sym)/2,y),sym,font=ff,fill=dimc([CYA,ORA,CYA][k],1-ph*0.6))
    return d
def r_idea(im,d,t,i,lt):
    d=panel(im,d,lt)
    a=pop(lt,C(1,"Every"))
    if a>0: ctext(d,(PX0+PX1)/2,PY0+40,"Every chip is a trade-off",fit("mb",44,"Every chip is a trade-off",780),dimc(TXT,min(1,a)))
    for k,(lab,sub,col,w) in enumerate([("FLEXIBLE","can run any code",CYA,"flexible"),("FAST","at one specific job",ORA,"fast.")]):
        ap=pop(lt,C(1,w))
        if ap<=0: continue
        x0=PX0+50+k*400; cx=x0+170; cy=PY0+250
        glow_box(im,(cx-170*ap,cy-110*ap,cx+170*ap,cy+110*ap),col,r=22,width=3,fill=PAN2,glow=0.3); d=ImageDraw.Draw(im)
        if ap>0.8: ctext(d,cx,cy-60,lab,F("mx",54),col); ctext(d,cx,cy+20,sub,F("in",28),TXT)
    ap=pop(lt,C(1,"anything"))
    if ap>0:
        y=PY0+420; s="Can do anything  =  never the fastest"
        ctext(d,(PX0+PX1)/2,y,s,fit("ib",34,s,780),dimc(TXT,min(1,ap)))
        if lt>C(1,"specific"): ctext(d,(PX0+PX1)/2,y+60,"at one specific thing",F("ib",34),ORA)
    if lt>C(1,"watch"): ctext(d,(PX0+PX1)/2,PY1-70,"Watch where each chip lands ↓",F("in",30),DIM)
    return d
def r_cpu(im,d,t,i,lt):
    d=panel(im,d,lt,CYA); cx=(PX0+PX1)/2
    a=pop(lt,C(2,"general-purpose"))
    if a>0: ctext(d,cx,PY0+28,"Runs everything on your computer",fit("mb",36,"Runs everything on your computer",780),dimc(TXT,min(1,a)))
    items=[("Operating system","operating"),("Browser","browser,"),("Code editor","editor"),("Program logic","logic")]
    for k,(s,w) in enumerate(items):
        ap=pop(lt,C(2,w)); 
        if ap>0: pill(im,PX0+40+(k%2)*410,PY0+90+(k//2)*70,s,F("ib",26),CYA,a=ap); d=ImageDraw.Draw(im)
    # cores + spec
    ap=pop(lt,C(2,"small"))
    if ap>0:
        gx,gy=PX0+150,PY0+340; chip_glyph(d,gx,gy,int(170*min(ap,1)),CYA); cores(d,gx,gy,int(170*min(ap,1)),4,CYA,lit=fade(lt,C(2,"sixteen."),0.8) if lt>C(2,"sixteen.") else 0.0)
    sp=fade(lt,C(2,"AMD's"))
    if sp>0:
        d.text((PX0+290,PY0+260),"16 cores",font=F("mx",64),fill=dimc(CYA,sp)); d.text((PX0+292,PY0+345),"AMD Ryzen 9 9950X (desktop)",font=F("in",28),fill=dimc(TXT,sp))
    # branch flowchart
    bt=C(2,"decisions")
    if lt>bt-0.2:
        ox,oy=PX0+60,PY0+450; a1=pop(lt,bt)
        d=ImageDraw.Draw(im); glow_box(im,(ox,oy,ox+180,oy+60),CYA,r=12,width=2,fill=PAN2,glow=0); d=ImageDraw.Draw(im); ctext(d,ox+90,oy+12,"if x > 0",F("monob",26),TXT)
        if lt>C(2,"statement,"):
            arrow(d,ox+180,oy+30,ox+260,oy-5,GRN,3,12); arrow(d,ox+180,oy+30,ox+260,oy+75,RED,3,12)
            d.text((ox+272,oy-25),"then …",font=F("mono",26),fill=GRN); d.text((ox+272,oy+55),"else …",font=F("mono",26),fill=RED)
        if lt>C(2,"guess"): pill(im,ox+420,oy+5,"guesses the next branch",F("ib",24),YEL,a=pop(lt,C(2,"guess"))); d=ImageDraw.Draw(im)
    nt=C(2,"not")
    if lt>C(2,"complicated") and lt<nt:
        n=min(5,int((lt-C(2,"complicated"))*3)+1)
        for k in range(n): x=PX0+60+k*150; glow_box(im,(x,PY1-90,x+120,PY1-35),CYA,r=10,width=2,fill=PAN2,glow=0); d=ImageDraw.Draw(im); ctext(d,x+60,PY1-82,f"task {k+1}",F("in",24),TXT); arrow(d,x+122,PY1-62,x+146,PY1-62,DIM,2,8) if k<n-1 else None
    if lt>=nt:
        ap=pop(lt,nt)
        pill(im,PX0+40,PY1-95,"NOT built for:  same simple math × millions, at once",F("ib",24),RED,a=ap); d=ImageDraw.Draw(im)
    return d
def r_gpu(im,d,t,i,lt):
    d=panel(im,d,lt,ORA); cx=(PX0+PX1)/2
    # pixel grid -> number matrix
    pt=C(3,"pixels"); mt=C(3,"matrices."); gx0,gy0=PX0+40,PY0+40; n=12; cs=26
    if lt>pt-0.2:
        for r in range(n):
            for c in range(n):
                on=fade(lt,pt+(r+c)*0.04,0.2)
                if on<=0: continue
                x=gx0+c*cs; y=gy0+r*cs
                if lt<mt:
                    hue=((r*7+c*3)%10)/10; col=mix(mix(CYA,ORA,hue),(255,255,255),0.15*math.sin(lt*3+r))
                    d.rectangle((x+1,y+1,x+cs-2,y+cs-2),fill=dimc(col,on))
                else:
                    m=fade(lt,mt,0.6); v=str((r*3+c*5)%10)
                    d.rectangle((x+1,y+1,x+cs-2,y+cs-2),fill=dimc(PAN2,1),outline=dimc(ORA,0.4+0.6*m))
                    ctext(d,x+cs/2,y+1,v,F("mono",18),dimc(TXT,m))
        lab="pixels" if lt<mt else "matrix of numbers"
        ctext(d,gx0+n*cs/2,gy0+n*cs+10,lab,F("ib",26),ORA if lt>=mt else TXT)
        if lt>C(3,"same",0) and lt<mt: ctext(d,gx0+n*cs/2,gy0+n*cs+46,"same small calculation each",F("in",22),DIM)
    # dense cores + counter
    ct=C(3,"thousands"); kt=C(3,"sixteen")
    if lt>ct-0.2:
        ap=pop(lt,ct); bx=PX0+560; by=PY0+190
        chip_glyph(d,bx,by,int(220*min(ap,1)),ORA); cores(d,bx,by,int(220*min(ap,1)),20,ORA,lit=1.0,gap=0.3,t=lt,pulse=True)
        if lt>kt-0.3:
            u=ease((lt-kt+0.3)/1.8); v=int(16896*u)
            ctext(d,bx,by+150,f"{v:,}",F("mx",64),ORA)
            ctext(d,bx,by+232,"cores · NVIDIA H100 SXM",F("ib",26),TXT)
            if lt>C(3,"architecture"): ctext(d,bx,by+270,"source: NVIDIA Hopper architecture",F("in",20),DIM)
    if lt>C(3,"video") :
        ap=pop(lt,C(3,"video")); pill(im,PX0+40,PY1-160,"made for video games",F("ib",26),CYA,a=ap); d=ImageDraw.Draw(im)
        if lt>C(3,"engine"): arrow(d,PX0+340,PY1-135,PX0+420,PY1-135,TXT,4,14); pill(im,PX0+430,PY1-160,"engine of the AI boom",F("ib",26),ORA,a=pop(lt,C(3,"engine")),solid=True); d=ImageDraw.Draw(im)
    if lt>C(3,"compute"):
        ap=pop(lt,C(3,"compute")); pill(im,cx,PY1-85,"\"compute for AI\"  usually means  GPUs",F("ib",26),ORA,a=ap,anchor="c"); d=ImageDraw.Draw(im)
    return d
def r_tpu(im,d,t,i,lt):
    d=panel(im,d,lt,CYA); cx=(PX0+PX1)/2
    if lt<C(4,"What"):
        ap=pop(lt,C(4,"extra"))
        if ap>0:
            ctext(d,cx,PY0+60,"A GPU still carries extras",F("mb",40),TXT)
            for k,s in enumerate(["graphics features","general computing","matrix math"]):
                pill(im,PX0+80+k*260 if k<2 else PX0+80+k*255,PY0+160,s,F("ib",24),ORA if k==2 else DIM,a=pop(lt,C(4,["graphics","general","extra"][k]) if k<2 else C(4,"extra"))); d=ImageDraw.Draw(im)
        if lt>C(4,"Google"): ctext(d,cx,PY0+300,"Google's question:",F("ib",30),DIM)
        return d
    if lt<C(4,"At"):
        ap=pop(lt,C(4,"only"))
        if ap>0: ctext(d,cx,PY0+40,"What if a chip did ONLY",F("mb",40),TXT); ctext(d,cx,PY0+96,"neural-network math?",F("mb",40),CYA)
        tt=C(4,"Tensor")
        if lt>tt:
            ctext(d,cx-160,PY0+210,"TENSOR =",F("mx",44),CYA); ctext(d,cx-160,PY0+270,"a grid of numbers",F("in",26),TXT)
            for r in range(3):
                for c in range(3):
                    x=cx+90+c*70; y=PY0+190+r*70; d.rounded_rectangle((x,y,x+60,y+60),8,outline=CYA,width=2,fill=PAN2); ctext(d,x+30,y+12,str((r*4+c*7)%9+1),F("monob",30),TXT)
        if lt>C(4,"2015."): pill(im,cx,PY1-120,"In Google's data centers since 2015",F("ib",28),CYA,a=pop(lt,C(4,"2015.")),anchor="c"); d=ImageDraw.Draw(im)
        return d
    # systolic array
    st=C(4,"At"); n=16; cs=22; gx0,gy0=PX0+50,PY0+60
    for r in range(n):
        for c in range(n):
            on=fade(lt,st+(r+c)*0.03,0.2)
            if on<=0: continue
            x=gx0+c*cs;y=gy0+r*cs
            w=(lt*1.6-(r+c)*0.12)%1.0; hot=max(0,1-abs(w-0.5)*6) if lt>C(4,"flow") else 0
            d.rectangle((x+1,y+1,x+cs-3,y+cs-3),fill=mix(dimc(CYA,0.25*on),CYA,hot*on))
    ctext(d,gx0+n*cs/2,gy0+n*cs+12,"(simplified view)",F("in",20),DIM)
    if lt>C(4,"sixty-five"):
        ap=fade(lt,C(4,"sixty-five"))
        d.text((PX0+450,PY0+70),"65,536",font=F("mx",72),fill=dimc(CYA,ap)); d.text((PX0+452,PY0+160),"small multipliers",font=F("ib",28),fill=dimc(TXT,ap))
        d.text((PX0+452,PY0+200),"256 × 256 grid · first TPU",font=F("in",24),fill=dimc(DIM,ap))
    if lt>C(4,"water"): d.text((PX0+452,PY0+260),"numbers flow through",font=F("in",26),fill=TXT); d.text((PX0+452,PY0+292),"like water in pipes",font=F("in",26),fill=TXT)
    if lt>C(4,"Fewer"): pill(im,PX0+450,PY0+350,"more math per watt",F("ib",26),GRN,a=pop(lt,C(4,"more"))); d=ImageDraw.Draw(im)
    if lt>C(4,"rent"):
        ap=pop(lt,C(4,"rent")); cloud(d,PX0+110,PY1-90,int(110*min(ap,1)),CYA); pill(im,PX0+190,PY1-120,"rent it on Google Cloud",F("ib",26),CYA,a=ap); d=ImageDraw.Draw(im)
    if lt>C(4,"Gemini"): ctext(d,PX0+600,PY1-60,"Google trains Gemini on TPUs",F("in",22),DIM)
    return d
def r_npu(im,d,t,i,lt):
    d=panel(im,d,lt,ORA); cx=(PX0+PX1)/2
    # one die with CPU GPU NPU
    dt=C(5,"engine"); dx,dy=PX0+60,PY0+50
    if lt>dt-0.2:
        ap=pop(lt,dt); w=420*min(ap,1); 
        glow_box(im,(dx,dy,dx+w,dy+260),LINE,r=18,width=3,fill=PAN2,glow=0); d=ImageDraw.Draw(im)
        if ap>0.8:
            d.text((dx+16,dy+10),"one chip",font=F("in",22),fill=DIM)
            for k,(s,col,bx,by,bw,bh,cw) in enumerate([("CPU",CYA,20,50,170,90,"CPU"),("GPU",ORA,210,50,190,90,"GPU,"),("NPU",ORA,20,160,380,80,"engine")]):
                if lt>C(5,cw)-0.1:
                    on=(s=="NPU"); d.rounded_rectangle((dx+bx,dy+by,dx+bx+bw,dy+by+bh),12,outline=col,width=4 if on else 2,fill=(40,20,6) if on else PAN)
                    ctext(d,dx+bx+bw/2,dy+by+bh/2-22,s,F("mx",36),col)
    if lt>C(5,"phone")-0.2:
        ap=pop(lt,C(5,"phone")); phone(d,PX0+620,PY0+180,int(260*min(ap,1)),ORA)
        if ap>0.8: chip_glyph(d,PX0+620,PY0+180,60,ORA,pins=3,w=2); cores(d,PX0+620,PY0+180,60,3,ORA)
    if lt>C(5,"2017"): pill(im,PX0+60,PY0+340,"2017 · iPhone X · Neural Engine",F("ib",26),CYA,a=pop(lt,C(5,"2017"))); d=ImageDraw.Draw(im)
    if lt>C(5,"40"):
        ap=pop(lt,C(5,"40")); pill(im,PX0+60,PY0+410,"40+ TOPS",F("mx",30),ORA,a=ap,solid=True); d=ImageDraw.Draw(im)
        if ap>0.8: d.text((PX0+270,PY0+412),"Copilot+ PC minimum",font=F("ib",26),fill=TXT); d.text((PX0+270,PY0+446),"TOPS = trillion operations per second",font=F("in",20),fill=DIM)
    if lt>C(5,"battery."):
        ap=pop(lt,C(5,"battery.")); battery(d,PX1-230,PY0+380,int(150*min(ap,1)),70,GRN,1.0)
        if ap>0.8: ctext(d,PX1-155,PY0+460,"low power",F("ib",22),GRN)
    fx=PX0+60
    for k,(s,w) in enumerate([("Face unlock","Face"),("Background blur","blurred"),("Live captions","live")]):
        if lt>C(5,w): fx+=pill(im,fx,PY1-150,s,F("ib",24),ORA,a=pop(lt,C(5,w)))+16; d=ImageDraw.Draw(im)
    if lt>C(5,"without"): pill(im,cx,PY1-80,"your data stays on your device",F("ib",26),GRN,a=pop(lt,C(5,"without")),anchor="c"); d=ImageDraw.Draw(im)
    return d
def r_map(im,d,t,i,lt):
    one=C(6,"In",1)
    if lt<one+0.3:
        a0=1-fade(lt,one-0.1,0.4)
        d=panel(im,d,lt,dimc(LINE,a0))
        hx,hy=(PX0+PX1)/2,(PY0+PY1)/2-20
        cues=["manager","workhorse","specialist,","helper"]
        pos=[(PX0+230,PY0+95),(PX1-230,PY0+95),(PX0+230,PY1-135),(PX1-230,PY1-135)]
        for k in range(4):
            ct=C(6,cues[k]); ap=pop(lt,ct)
            if ap<=0: continue
            name,_,col=CHIPS[k]; nx,ny=pos[k]; col2=dimc(col,a0)
            u=ease((lt-ct)/0.5); ex=nx+(hx-nx)*u; ey=ny+(hy-ny)*u
            d.line((nx,ny,ex,ey),fill=col2,width=4)
            if u>=1:
                for q in range(3):
                    ph=(lt*0.6+q/3+k*0.1)%1.0; qx=nx+(hx-nx)*ph; qy=ny+(hy-ny)*ph; d.ellipse((qx-6,qy-6,qx+6,qy+6),fill=dimc(TXT,a0))
            sw,sh=190*min(ap,1),62*min(ap,1)
            glow_box(im,(nx-sw,ny-sh,nx+sw,ny+sh),col2,r=18,width=3,fill=PAN2,glow=0.35*a0); d=ImageDraw.Draw(im)
            if ap>0.85:
                ctext(d,nx,ny-50,name,F("mx",44),col2); ctext(d,nx,ny+4,["runs everything","graphics + AI training","neural-net math, cloud","low-power, on device"][k],F("ib",24),dimc(TXT,a0))
        ha=pop(lt,C(6,"map"))
        if ha>0:
            glow_box(im,(hx-110*min(ha,1),hy-55*min(ha,1),hx+110*min(ha,1),hy+55*min(ha,1)),dimc(TXT,a0),r=28,width=3,fill=PAN2,glow=0.3*a0); d=ImageDraw.Draw(im)
            if ha>0.8: ctext(d,hx,hy-34,"MATH",F("mx",54),dimc(TXT,a0))
        if lt>C(6,"None"): pill(im,hx,hy+70,"none replaces the rest",F("ib",24),dimc(GRN,a0),a=pop(lt,C(6,"None"))*a0,anchor="c"); d=ImageDraw.Draw(im)
        return d
    d=panel(im,d,lt,LINE)
    ap=pop(lt,one+0.2,0.6); lx,ly=(PX0+PX1)/2,PY0+330
    if ap>0: laptop(d,lx,ly,int(640*min(ap,1)),TXT,4)
    if ap>0.8:
        ctext(d,lx,PY0+40,"Many new laptops: one single chip",F("mb",36),TXT)
        for k,(s_,col,cw) in enumerate([("CPU",CYA,"CPU"),("GPU",ORA,"GPU"),("NPU",ORA,"NPU")]):
            ct=C(6,cw,1); a=pop(lt,ct)
            if a<=0: continue
            bx=lx-250+k*170; d.rounded_rectangle((bx,ly-150,bx+150,ly-150+120*min(a,1)),14,outline=col,width=4,fill=PAN2)
            if a>0.8: ctext(d,bx+75,ly-115,s_,F("mx",40),col)
        if lt>C(6,"single"): d.rounded_rectangle((lx-268,ly-168,lx+268,ly-12),18,outline=GRN,width=3); ctext(d,lx,ly+150,"CPU + GPU + NPU on one die",F("ib",28),GRN)
    return d
def r_dev(im,d,t,i,lt):
    et=C(7,"And")-0.2
    if lt<et+0.4:
        d=panel(im,d,lt,CYA); a0=1-fade(lt,et,0.4)
        cx=PX0+40; cy=PY0+60
        code=[("x = torch.rand(1000, 1000)","# lives on the CPU",CYA,"Your"),("model = model.to(\"cuda\")","# move to the GPU",ORA,"PyTorch"),("x = x.to(\"cuda\")","# heavy math on GPU",ORA,"heavy")]
        glow_box(im,(cx,cy,PX1-40,cy+300),LINE,r=16,width=2,fill=(12,14,22),glow=0); d=ImageDraw.Draw(im)
        d.text((cx+20,cy+14),"python",font=F("mono",22),fill=DIM)
        for k,(c1,c2,col,w) in enumerate(code):
            if lt>C(7,w):
                d.text((cx+24,cy+70+k*72),c1,font=F("monob",30),fill=dimc(TXT,a0)); d.text((cx+24,cy+108+k*72),c2,font=F("mono",22),fill=dimc(col,a0))
        if lt>C(7,"move"):
            u=ease((lt-C(7,"move"))/0.7); sx,sy=285,160; ex,ey=745,160
            pts=[(sx+(ex-sx)*q/40, sy-38*math.sin(math.pi*q/40)) for q in range(41)]
            m=max(2,int(41*u)); d.line(pts[:m],fill=dimc(ORA,a0),width=6,joint="curve")
            if u>=1:
                arrow(d,pts[-3][0],pts[-3][1],ex,ey+4,dimc(ORA,a0),6,18)
                for q in range(4):
                    ph=(lt*0.8+q/4)%1.0; px,py=pts[int(ph*40)]; d.ellipse((px-7,py-7,px+7,py+7),fill=dimc(TXT,a0))
        return d
    return d
def r_end(im,d,t,i,lt):
    et=C(7,"And")-0.2; a=fade(lt,et,0.5)
    im2=Image.new("RGB",(W,H),BG); d2=ImageDraw.Draw(im2); bgd(d2)
    ctext(d2,W/2,60,"WHICH CHIP CLICKED FOR YOU?",F("mx",76),TXT)
    xs=W/2-3*150
    for k,(name,_,col) in enumerate(CHIPS):
        pill(im2,xs+k*300,180,f"{name} → {HOMES[k].lower()}",F("ib",24),col,a=1.0,anchor="c")
    d2=ImageDraw.Draw(im2)
    for k,(lab,col) in enumerate([("WATCH NEXT",CYA),("SUBSCRIBE",ORA)]):
        x=120+k*900; glow_box(im2,(x,300,x+780,800),col,r=26,width=3,fill=PAN,glow=0.35+0.25*math.sin(lt*1.6+k*1.5),blur=16); d2=ImageDraw.Draw(im2)
        d2.text((x+30,318),lab,font=F("mb",38),fill=col)
    ctext(d2,W/2,830,"Tell me in the comments: GPU, TPU or NPU?",F("ib",36),ORA)
    ctext(d2,W/2,895,"@bytecodemedia",F("in",30),DIM)
    return Image.blend(im,im2,a) if a<1 else im2
R={1:r_idea,2:r_cpu,3:r_gpu,4:r_tpu,5:r_npu,6:r_map,7:r_dev}
def bgd(d):
    d.rectangle((0,0,W,H),fill=BG)
    for y in range(24,H,48):
        for x in range(24,W,48): d.point((x,y),fill=DOT); d.point((x+1,y),fill=DOT)
HL={1:None,2:0,3:1,4:2,5:3,6:None,7:None}
def scene_img(t,i,lt):
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im); bgd(d)
    if i==0:
        d=draw_slots(im,d,t,i,lt); d=r_hook(im,d,t,i,lt)
    else:
        d=header(im,d,i,lt); d=draw_slots(im,d,t,i,lt,HL[i]); d=draw_slider(im,d,t,i,lt); d=R[i](im,d,t,i,lt)
    if i==7 and lt>C(7,"And")-0.2: im=r_end(im,d,t,i,lt); d=ImageDraw.Draw(im)
    d=caption(im,d,i,lt)
    d.rectangle((0,H-6,int(W*t/TOTAL),H),fill=ORA)
    return im
XF=0.3
def frame(fi):
    t=fi/FPS; i=max(j for j,x in enumerate(tl) if x["start"]<=t+1e-9); lt=t-tl[i]["start"]
    im=scene_img(t,i,lt)
    if i>0 and lt<XF:
        prev=scene_img(t,i-1,t-tl[i-1]["start"]); im=Image.blend(prev,im,lt/XF)
    return im.tobytes()
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="still":
        os.makedirs("frames",exist_ok=True)
        for a in sys.argv[2:]:
            tt=float(a); Image.frombytes("RGB",(W,H),frame(int(round(tt*FPS)))).save(f"frames/f_{tt:07.2f}.png")
        sys.exit()
    json.dump({"total":TOTAL,"scenes":tl},open("timeline.json","w"),indent=1)
    if len(sys.argv)>1 and sys.argv[1]=="timeline": print(TOTAL); sys.exit()
    os.makedirs("render",exist_ok=True); N=int(math.ceil(TOTAL*FPS))
    ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","render/video_noaudio.mp4"],stdin=subprocess.PIPE)
    with Pool(8) as p:
        for j,b in enumerate(p.imap(frame,range(N),chunksize=30)):
            ff.stdin.write(b)
            if j%1800==0: print("frame",j,N,flush=True)
    ff.stdin.close(); ff.wait(); print("done",TOTAL)
