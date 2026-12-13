import json, math, re, subprocess, sys, wave
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1920,1080,30
SC=json.load(open("script.json"))["scenes"]; VM=json.load(open("audio/voice_meta.json")); WD=[__import__("acr").merge(w) for w in json.load(open("audio/words.json"))["words"]]
LEAD,TAIL,ENDHOLD=0.3,0.8,3.0
tl=[];t=0.0
for i,d in enumerate(VM["durations"]):
    lead=0.0 if i==0 else LEAD; tail=TAIL+(ENDHOLD if i==len(SC)-1 else 0)
    tl.append({"start":t,"v0":lead,"vdur":d,"dur":lead+d+tail}); t+=lead+d+tail
TOTAL=t
BASIC=ImageFont.Layout.BASIC  # BASIC layout: no OpenType shaping -> no ligatures
FD="/usr/share/fonts/truetype/"
_fc={}
def F(kind,sz):
    k=(kind,sz)
    if k not in _fc:
        if kind=="mono": f=ImageFont.truetype(FD+"dejavu/DejaVuSansMono.ttf",sz,layout_engine=BASIC)
        elif kind=="monob": f=ImageFont.truetype(FD+"dejavu/DejaVuSansMono-Bold.ttf",sz,layout_engine=BASIC)
        elif kind=="pop": f=ImageFont.truetype(FD+"sand-box/google/Poppins/Poppins-Black.ttf",sz,layout_engine=BASIC)
        else:
            f=ImageFont.truetype(FD+"sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf",sz,layout_engine=BASIC)
            f.set_variation_by_name("ExtraBold" if kind=="mb" else "SemiBold")
        _fc[k]=f
    return _fc[k]
BG=(13,17,23);PAN=(22,27,34);PAN2=(30,36,46);LINE=(48,56,68);TXT=(230,237,243);DIM=(125,138,153)
AMB=(255,176,32);TEAL=(45,212,191);RED=(255,95,95);GRN=(110,231,140);BLU=(110,170,255);PUR=(200,150,255)
COL={"p":TEAL,"o":TXT,"g":GRN,"r":RED,"d":DIM}
ease=lambda x:1-(1-max(0,min(1,x)))**3
KW={"import","from","def","return","if","for","in","as","async","await","with","not","None","True","False"}
def code_tokens(line):
    if line.lstrip().startswith("#"): return [(line,DIM)]
    out=[];pos=0
    for m in re.finditer(r'("[^"]*"|\'[^\']*\'|#.*$|@[\w.]+(?:\(\))?|\b\w+\b)',line):
        if m.start()>pos: out.append((line[pos:m.start()],TXT))
        s=m.group(0)
        c=GRN if s[0] in "\"'" else DIM if s[0]=="#" else AMB if s[0]=="@" else PUR if s in KW else BLU if s in("str","int","dict","list") else TXT
        out.append((s,c));pos=m.end()
    out.append((line[pos:],TXT));return out
def bg(d):
    d.rectangle((0,0,W,H),fill=BG)
    for x in range(0,W,64): d.line((x,0,x,H),fill=(17,22,29))
    for y in range(0,H,64): d.line((0,y,W,y),fill=(17,22,29))
def topbar(d,active,title="MCP SERVER TUTORIAL"):
    d.rectangle((0,0,W,92),fill=(10,13,18)); d.line((0,92,W,92),fill=LINE,width=2)
    d.text((40,26),title,font=F("mb",34),fill=TXT)
    nodes=["CLIENT","stdio / JSON-RPC","SERVER","SQLite (demo)"];x=640
    for i,n in enumerate(nodes):
        f=F("ms",22);w=f.getlength(n)+36;on=(i==active)
        d.rounded_rectangle((x,24,x+w,68),12,fill=AMB if on else PAN2,outline=AMB if on else LINE,width=2)
        d.text((x+18,33),n,font=f,fill=(20,20,20) if on else DIM);x+=w
        if i<3: d.line((x+6,46,x+34,46),fill=DIM,width=3); d.polygon([(x+34,40),(x+44,46),(x+34,52)],fill=DIM); x+=50
    b="mcp 2.3.0";f=F("monob",28);bw=f.getlength(b)+40
    d.rounded_rectangle((W-40-bw,22,W-40,70),24,fill=TEAL);d.text((W-20-bw,29),b,font=f,fill=(8,20,20))
def caption(d,sc_i,lt):
    tlx=tl[sc_i];ws=WD[sc_i];tt=lt-tlx["v0"]
    if tt<0 or not ws: return
    k=max([j for j,w in enumerate(ws) if w["s"]<=tt+0.05] or [0]);a=(k//9)*9;ch=ws[a:a+9]
    if tt>ws[-1]["e"]+0.4: return
    s=" ".join(w["w"] for w in ch);f=F("mb",42);tw=f.getlength(s)
    if tw>W-200:
        f=F("mb",36);tw=f.getlength(s)
    d.rounded_rectangle(((W-tw)/2-24,950,(W+tw)/2+24,1022),16,fill=(0,0,0))
    x=(W-tw)/2
    for j,w in enumerate(ch):
        c=AMB if a+j==k else (255,255,255); d.text((x,958),w["w"],font=f,fill=c); x+=f.getlength(w["w"]+" ")
def panel(d,box,tab,color):
    x0,y0,x1,y1=box;d.rounded_rectangle(box,18,fill=PAN,outline=LINE,width=2)
    d.rounded_rectangle((x0,y0,x1,y0+52),18,fill=PAN2);d.rectangle((x0,y0+30,x1,y0+52),fill=PAN2)
    for i,c in enumerate([(255,95,86),(255,189,46),(39,201,63)]): d.ellipse((x0+20+i*28,y0+18,x0+36+i*28,y0+34),fill=c)
    d.text((x0+120,y0+12),tab,font=F("monob",24),fill=color)
def ide(d,s,lt,vd):
    c=s["code"];fz=max(18,min(27,int(930/(0.602*(max(len(l) for l in c["lines"])+4)))));fm=F("mono",fz);lh=int(fz*1.55)
    panel(d,(36,116,1036,912),"editor  -  "+c["file"],AMB)
    y=190
    for i,l in enumerate(c["lines"]):
        n=c["start"]+i
        if n in c["hl"]:
            a=ease((lt-0.2)/0.5); d.rectangle((40,y-4,40+int(992*a),y+lh-6),fill=(52,44,20)); d.rectangle((40,y-4,46,y+lh-6),fill=AMB)
        d.text((56,y),f"{n:>2}",font=fm,fill=(80,90,104));x=56+fm.getlength("00  ")
        for tok,col in code_tokens(l): d.text((x,y),tok,font=fm,fill=col); x+=fm.getlength(tok)
        y+=lh
        if y>880: break
    panel(d,(1060,116,1884,912),"bash  -  demo/  (.venv, mcp 2.3.0)",TEAL)
    ft=F("mono",24);L=s["term"];n=len(L);y=190
    for i,(k,txt) in enumerate(L):
        t0=(i/max(1,n))*min(vd*0.4,5.0)
        if lt<t0: break
        if k=="p": vis=txt[:int(len(txt)*min(1,(lt-t0)/0.5))]
        else: vis=txt
        d.text((1084,y),vis,font=ft,fill=COL[k]);y+=38
        if y>880: break
    if s.get("tag"):
        f=F("mb",34);tw=f.getlength(s["tag"]);a=ease((lt-0.3)/0.4)
        x=1036-tw-56; yy=840+int(30*(1-a))
        d.rounded_rectangle((x,yy,x+tw+40,yy+56),14,fill=AMB);d.text((x+20,yy+8),s["tag"],font=f,fill=(20,16,6))
def center(d,y,s,f,fill,stroke=0):
    tw=f.getlength(s);d.text(((W-tw)/2,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
def hook(d,s,lt):
    center(d,150,s["big"][0],F("pop",170),(255,255,255));center(d,345,s["big"][1],F("pop",170),AMB)
    f=F("mb",56);center(d,580,s["sub"].upper(),f,RED)
    b=s["badge"];fb=F("monob",40);bw=fb.getlength(b)+60
    d.rounded_rectangle(((W-bw)/2,690,(W+bw)/2,760),34,fill=TEAL);center(d,700,b,fb,(8,20,20))
    d.rounded_rectangle((260,800,1660,900),16,fill=PAN,outline=LINE,width=2)
    d.text((290,812),"$ python client.py   (real output)",font=F("mono",26),fill=TEAL)
    d.text((290,852),'search_notes -> {"id": 2, "title": "Redis eviction"}, ...',font=F("mono",26),fill=GRN)
def boxes(d,s,lt,vd):
    center(d,140,s["title"],F("mb",60),TXT);n=len(s["boxes"]);bw=360;gap=(W-80-n*bw)//(n-1);y0,y1=380,640
    for i,b in enumerate(s["boxes"]):
        a=ease((lt-s["cues"][i]*vd)/0.6)
        if a<=0: continue
        x=40+i*(bw+gap);c=[AMB,BLU,TEAL,GRN][i]
        d.rounded_rectangle((x,y0+int(40*(1-a)),x+bw,y1),24,fill=PAN,outline=c,width=5)
        for j,ln in enumerate(b.split("\n")):
            f=F("mb",40) if j==0 else F("mono",28);tw=f.getlength(ln);d.text((x+(bw-tw)/2,y0+80+j*70),ln,font=f,fill=c if j==0 else TXT)
        if i>0:
            ax=x-gap+10;d.line((ax,510,x-14,510),fill=DIM,width=5);d.polygon([(x-14,498),(x-2,510),(x-14,522)],fill=DIM)
def cards(d,s,lt,vd):
    center(d,140,s["title"],F("mb",60),TXT);n=len(s["items"]);cw=560;gap=(W-80-n*cw)//max(1,n-1)
    for i,(a1,b1,c1) in enumerate(s["items"]):
        a=ease((lt-(0.08+0.27*i)*vd)/0.5)
        if a<=0: continue
        x=40+i*(cw+gap);y=300+int(50*(1-a));col=[AMB,TEAL,GRN][i]
        d.rounded_rectangle((x,y,x+cw,y+520),26,fill=PAN,outline=col,width=4)
        f=F("pop",64);tw=f.getlength(a1)
        if tw>cw-40: f=F("pop",52);tw=f.getlength(a1)
        d.text((x+(cw-tw)/2,y+60),a1,font=f,fill=col)
        f2=F("mb",36);tw=f2.getlength(b1);d.text((x+(cw-tw)/2,y+220),b1,font=f2,fill=TXT)
        f3=F("mono",30);tw=f3.getlength(c1);d.text((x+(cw-tw)/2,y+330),c1,font=f3,fill=DIM)
def wire(d,s,lt,vd):
    center(d,130,s["title"],F("mb",56),TXT)
    d.text((80,230),"client  ->  server",font=F("monob",30),fill=BLU)
    d.rounded_rectangle((70,280,1850,400),18,fill=PAN,outline=BLU,width=3)
    f=F("mono",30);d.text((100,322),s["req"],font=f,fill=TXT)
    d.text((80,450),"server  ->  client   (result)",font=F("monob",30),fill=TEAL)
    a=ease((lt-0.25*vd)/0.4)
    if a>0:
        d.rounded_rectangle((70,500,1850,500+90*len(s["resp"])+40),18,fill=PAN,outline=TEAL,width=3)
        for i,r in enumerate(s["resp"]):
            if lt>(0.25+0.18*i)*vd: d.text((100,540+i*90),r,font=F("mono",32),fill=GRN)
    d.text((80,880),"captured from: python server.py, raw stdin (evidence/raw_jsonrpc.txt)",font=F("ms",26),fill=DIM)
def table(d,s,lt,vd):
    center(d,130,s["title"],F("mb",56),TXT)
    d.text((80,240),"SDK 1.x (breaks)",font=F("mb",36),fill=RED);d.text((990,240),"SDK 2.x (mcp 2.3.0)",font=F("mb",36),fill=GRN)
    for i,(a1,b1) in enumerate(s["rows"]):
        if lt<(0.1+0.2*i)*vd: break
        y=310+i*150;d.rounded_rectangle((70,y,930,y+120),16,fill=PAN,outline=RED,width=2);d.rounded_rectangle((980,y,1850,y+120),16,fill=PAN,outline=GRN,width=2)
        for x,t,c in((90,a1,RED),(1000,b1,GRN)):
            f=F("mono",28)
            if f.getlength(t)>820: f=F("mono",24)
            d.text((x,y+42),t,font=f,fill=c)
def end(d,s,lt,vd):
    center(d,150,s["big"][0],F("pop",150),(255,255,255));center(d,320,s["big"][1],F("pop",150),AMB)
    center(d,530,s["sub"].upper(),F("mb",44),TEAL)
    d.rounded_rectangle((60,640,900,900),20,outline=DIM,width=3);d.text((90,660),"WATCH NEXT",font=F("mb",36),fill=DIM)
    d.rounded_rectangle((1020,640,1860,900),20,outline=DIM,width=3);d.text((1050,660),"SUBSCRIBE",font=F("mb",36),fill=DIM)
def frame(fi):
    t=fi/FPS;i=max(j for j,x in enumerate(tl) if x["start"]<=t+1e-9);s=SC[i];x=tl[i];lt=t-x["start"];vd=x["vdur"]
    im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im);bg(d)
    k=s["kind"]
    if k!="hook": topbar(d,s.get("arch",-1) if k=="ide" else -1)
    {"hook":lambda:hook(d,s,lt),"ide":lambda:ide(d,s,lt,vd),"arch":lambda:boxes(d,s,lt,vd),"cards":lambda:cards(d,s,lt,vd),
     "wire":lambda:wire(d,s,lt,vd),"table":lambda:table(d,s,lt,vd),"end":lambda:end(d,s,lt,vd)}[k]()
    if not(k=="hook" and lt<1.0): caption(d,i,lt)
    if k!="hook":
        p=t/TOTAL;d.rectangle((0,H-8,int(W*p),H),fill=AMB)
    return im.tobytes()
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="still":
        for tt in map(float,sys.argv[2:]): Image.frombytes("RGB",(W,H),frame(int(round(tt*FPS)))).save(f"frames/f_{tt:06.2f}.png")
        sys.exit()
    json.dump({"total":TOTAL,"scenes":tl},open("timeline.json","w"),indent=1)
    N=int(math.ceil(TOTAL*FPS))
    ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","render/video_noaudio.mp4"],stdin=subprocess.PIPE)
    with Pool(8) as p:
        for j,b in enumerate(p.imap(frame,range(N),chunksize=30)):
            ff.stdin.write(b)
            if j%1500==0: print("frame",j,N,flush=True)
    ff.stdin.close();ff.wait();print("done",TOTAL)
