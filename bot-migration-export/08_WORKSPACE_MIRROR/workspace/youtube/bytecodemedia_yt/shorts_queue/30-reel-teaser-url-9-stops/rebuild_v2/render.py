import json,subprocess,math
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
segs=json.load(open('audio/segs.json')); lines=json.load(open('lines.json'))
T=segs[-1][1]+0.5
G='/usr/share/fonts/truetype/sand-box/google/'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
MONOB='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
ANTON=G+'Anton/Anton-Regular.ttf'; INTER=G+'Inter/Inter-VariableFont_opsz,wght.ttf'
def F(p,s):
    f=ImageFont.truetype(p,s)
    return f
FEAT=['-liga','-calt','-dlig']
try:
    ImageDraw.Draw(Image.new('RGB',(9,9))).text((0,0),'fi',font=F(MONO,10),features=FEAT); KW={'features':FEAT}
except Exception: KW={}
raw=open('curl_run.txt').read().split('\n')[0]
v={k:float(x) for k,x in (p.split('=') for p in raw.split()) if k in('dns','connect','tls','ttfb','total')}
ms={k:x*1000 for k,x in v.items()}
CMD="$ curl -so /dev/null -w \\\n  'dns=%{time_namelookup}\\n...' \\\n  https://example.com/"
OUT=[f"dns     {v['dns']:.6f}s",f"connect {v['connect']:.6f}s",f"tls     {v['tls']:.6f}s",f"ttfb    {v['ttfb']:.6f}s",f"total   {v['total']:.6f}s"]
STOPS=[("Parse URL","browser",None),("Cache check","browser",None),("DNS",f"{ms['dns']:.1f} ms",(0,ms['dns'])),
("TCP connect",f"{ms['connect']:.1f} ms",(ms['dns'],ms['connect'])),("TLS handshake",f"{ms['tls']:.1f} ms",(ms['connect'],ms['tls'])),
("HTTP request","sent",(ms['tls'],ms['tls']+0.4)),("First byte",f"{ms['ttfb']:.1f} ms",(ms['tls'],ms['ttfb'])),
("Download",f"{ms['total']:.1f} ms",(ms['ttfb'],ms['total'])),("Render","browser",None)]
# segment -> highlighted stops
HL={2:[0,1],3:[2],4:[3],5:[4],6:[5,6],7:[7,8]}
BG=(11,15,25); TERM=(18,22,34); ACC=(255,196,0); TXT=(230,235,245); DIM=(110,120,140); GRN=(80,220,140); RED=(255,90,90)
def seg_at(t):
    for i,(s,e) in enumerate(segs):
        if t<e+0.25: return i
    return len(segs)-1
def wrap(d,txt,font,maxw):
    out=[];cur=''
    for w in txt.split():
        tt=(cur+' '+w).strip()
        if d.textlength(tt,font=font)<=maxw: cur=tt
        else: out.append(cur);cur=w
    out.append(cur);return out
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
HOOK="THIS REQUEST TOOK 0.07 SECONDS."
def frame(t):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); i=seg_at(t)
    d.text((80,150),"@bytecodemedia",font=F(INTER,34),fill=DIM)
    if i==0 or i==9:
        # browser bar + hook
        y0=300
        d.rounded_rectangle((60,y0,1020,y0+110),28,fill=(32,36,48))
        d.ellipse((95,y0+35,135,y0+75),outline=GRN,width=4); d.text((160,y0+28),"https://example.com",font=F(INTER,46),fill=TXT,**KW)
        d.rectangle((60,y0+104,60+960*ease(t/2.5) if i==0 else 1020,y0+110),fill=ACC)
        d.text((W//2,y0+380),f"{v['total']:.3f} s",font=F(ANTON,230),fill=ACC,anchor='mm')
        d.text((W//2,y0+560),f"real curl run · total {v['total']:.3f}s",font=F(MONO,38),fill=DIM,anchor='mm',**KW)
        y=y0+700
        for ln in wrap(d,HOOK,F(ANTON,96),920):
            d.text((W//2,y),ln.upper(),font=F(ANTON,96),fill=TXT,anchor='mm'); y+=120
        if i==9:
            d.text((W//2,y+60),"Full 9 stops: Related video ↓",font=F(INTER,48),fill=GRN,anchor='mm')
    elif i==8:
        d.text((W//2,560),"WHICH STOP IS",font=F(ANTON,130),fill=TXT,anchor='mm')
        d.text((W//2,720),"SLOWEST ON YOUR SITE?",font=F(ANTON,110),fill=ACC,anchor='mm')
        d.text((W//2,900),"Comment it ↓",font=F(INTER,60),fill=GRN,anchor='mm')
        d.text((W//2,1080),f"example.com: TLS = {ms['tls']-ms['connect']:.0f} of {ms['total']:.0f} ms",font=F(MONO,40),fill=DIM,anchor='mm',**KW)
    else:
        # terminal
        d.rounded_rectangle((50,260,1030,760),24,fill=TERM)
        for k,c in enumerate([(255,95,86),(255,189,46),(39,201,63)]): d.ellipse((85+k*45,285,113+k*45,313),fill=c)
        fm=F(MONO,34); s0=segs[1][0]
        n=len(CMD) if i>1 else int(len(CMD)*ease((t-s0)/1.4))
        y=340
        for ln in CMD[:n].split('\n'): d.text((80,y),ln,font=fm,fill=GRN,**KW); y+=46
        if i>1 or t-s0>1.6:
            for k,o in enumerate(OUT):
                hlk={3:0,4:1,5:2,6:3,7:4}.get(i)
                d.text((80,y+10+k*46),o,font=fm,fill=ACC if hlk==k else TXT,**KW)
        if i>=2:
            # 9 stop list with waterfall
            y=820; fs=F(INTER,40); hl=HL.get(i,[])
            scale=360/ms['total']
            for k,(nm,val,rng) in enumerate(STOPS):
                on=k in hl; done=k<min(hl) if hl else True
                col=ACC if on else (TXT if done else DIM)
                if on: d.rounded_rectangle((50,y-8,1030,y+56),14,fill=(40,44,60))
                d.text((70,y),f"{k+1}",font=F(ANTON,44),fill=col)
                d.text((120,y+2),nm,font=fs,fill=col)
                if rng:
                    x1=430+rng[0]*scale; x2=max(x1+6,430+rng[1]*scale)
                    d.rectangle((x1,y+12,x2,y+38),fill=(ACC if on else (90,100,130)))
                d.text((1010,y+2),val,font=F(MONO,34),fill=col,anchor='ra',**KW)
                y+=72
        else:
            d.text((W//2,1000),"LIVE: timing example.com",font=F(ANTON,90),fill=TXT,anchor='mm')
    # caption
    cap=lines[i]; fc=F(INTER,46); y=1560
    for ln in wrap(d,cap,fc,900)[:3]:
        d.text((W//2,y),ln,font=fc,fill=(255,255,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0)); y+=58
    return im
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        for t in map(float,sys.argv[1:]): frame(t).save(f'prev_{t}.png')
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','audio/voice.wav',
      '-af','loudnorm=I=-14:TP=-1.5:LRA=7','-ar','48000','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','reel_raw.mp4'],stdin=subprocess.PIPE)
    for f in range(int(T*FPS)):
        t=f/FPS; im=frame(t); i=seg_at(t); s0=segs[i][0]-(0.15 if i==0 else 0.25)
        z=1+0.05*min(1,max(0,(t-s0)/max(0.5,segs[i][1]-s0)))
        if z>1.0005:
            w,h=int(W/z),int(H/z); x=(W-w)//2; y=(H-h)//2
            im=im.crop((x,y,x+w,y+h)).resize((W,H),Image.BICUBIC)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print('done',KW)
