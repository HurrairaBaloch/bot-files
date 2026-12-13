"""neon_motion component library (PIL). Pure black bg, glowing filled neon tiles, eased motion."""
import math, functools
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
S=2  # supersample factor; canvas is W*S x H*S, downscale with LANCZOS
F_MONT='/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'
F_MONO='/usr/share/fonts/truetype/sand-box/google/JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf'
F_ANTON='/usr/share/fonts/truetype/sand-box/google/Anton/Anton-Regular.ttf'
PAL=dict(cyan=(0,229,255),pink=(255,64,170),lime=(150,255,60),orange=(255,150,30),yellow=(255,220,0),
         red=(255,50,60),green=(40,255,130),white=(245,245,250),grey=(120,120,140),violet=(170,110,255))
@functools.lru_cache(None)
def font(kind,size,wght=900):
    p={'mont':F_MONT,'mono':F_MONO,'anton':F_ANTON}[kind]; f=ImageFont.truetype(p,size*S)
    if kind!='anton':
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f
def ease_back(x,s=1.7):
    x=max(0,min(1,x)); x-=1; return x*x*((s+1)*x+s)+1
def ease_out(x): x=max(0,min(1,x)); return 1-(1-x)**3
def glowify(img,radius=18,strength=1.0):
    radius*=S; pad=radius*3; big=Image.new('RGBA',(img.width+2*pad,img.height+2*pad),(0,0,0,0)); big.paste(img,(pad,pad),img)
    g=big.filter(ImageFilter.GaussianBlur(radius))
    if strength!=1: g.putalpha(g.getchannel('A').point(lambda a:min(255,int(a*strength))))
    return Image.alpha_composite(g,big)
def text_size(txt,f):
    b=f.getbbox(txt); return b[2]-b[0],b[3]-b[1],b
def tw1(txt,f): return text_size(txt,f)[0]/S
@functools.lru_cache(None)
def text_img(txt,kind,size,color,glow=True,wght=900):
    f=font(kind,size,wght); FE=['-liga','-calt','-dlig'] if kind=='mono' else None  # 2026-10-24: no code ligatures in mono
    b=f.getbbox(txt,features=FE); w,h=b[2]-b[0],b[3]-b[1]
    im=Image.new('RGBA',(w+8,h+8),(0,0,0,0)); ImageDraw.Draw(im).text((4-b[0],4-b[1]),txt,font=f,fill=color+(255,),features=FE)
    return glowify(im,10,0.9) if glow else im
@functools.lru_cache(None)
def tile(w,h,color,label,size=90,filled=True,kind='mont',sub=None,r=None):
    r=(r or min(w,h)//5)*S; w*=S; h*=S; im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    if filled: d.rounded_rectangle((0,0,w-1,h-1),r,fill=color+(255,))
    else: d.rounded_rectangle((3,3,w-4,h-4),r,outline=color+(255,),width=8*S,fill=(12,12,16,255))
    tc=(10,10,14) if filled else color
    while size>20 and text_size(label,font(kind,size))[0]>w-44*S: size-=2
    f=font(kind,size); tw,th,b=text_size(label,f); ty=(h-th)//2-(28*S if sub else 0)
    d.text(((w-tw)//2-b[0],ty-b[1]),label,font=f,fill=tc+(255,))
    if sub:
        f2=font('mont',max(30,size//3),800); sw,sh,b2=text_size(sub,f2)
        d.text(((w-sw)//2-b2[0],ty+th+18*S-b2[1]),sub,font=f2,fill=tc+(230,))
    return glowify(im,24,0.85)
def fit_size(txt,kind,maxw,start,minimum=40):
    s=start
    while s>minimum and tw1(txt,font(kind,s))>maxw: s-=2
    return s
def _safe(frame,img,x,y):
    x0,y0=max(0,x),max(0,y); x1,y1=min(W*S,x+img.width),min(H*S,y+img.height)
    if x1<=x0 or y1<=y0: return
    frame.alpha_composite(img.crop((x0-x,y0-y,x1-x,y1-y)),(x0,y0))
def paste(frame,img,cx,cy,scale=1.0,alpha=1.0,dx=0,dy=0):
    if alpha<=0.01 or scale<=0.01: return
    if abs(scale-1)>0.005: img=img.resize((max(1,int(img.width*scale)),max(1,int(img.height*scale))),Image.BILINEAR)
    if alpha<0.999: img=img.copy(); img.putalpha(img.getchannel('A').point(lambda a:int(a*alpha)))
    _safe(frame,img,int((cx+dx)*S-img.width/2),int((cy+dy)*S-img.height/2))
def pop(frame,img,cx,cy,t,t0,dur=0.45,fade=1.0,start=0.0):
    if t<t0: return
    p=(t-t0)/dur; sc=start+(1-start)*ease_back(p); a=min(1,p*3) if start==0 else 1
    paste(frame,img,cx,cy,sc,a*fade)
def slide(frame,img,cx,cy,t,t0,dur=0.5,fromx=0,fromy=140,fade=1.0):
    if t<t0: return
    p=ease_out((t-t0)/dur); paste(frame,img,cx,cy,1,min(1,p*1.5)*fade,dx=fromx*(1-p),dy=fromy*(1-p))
def shake(t,t0,t1,amp=22):
    return amp*math.sin((t-t0)*45)*(1-(t-t0)/(t1-t0)) if t0<=t<=t1 else 0
def draw_line(frame,pts,t,t0,dur,color,width=10):
    if t<t0: return
    pts=[(a*S,b*S) for a,b in pts]; width*=S
    p=ease_out((t-t0)/dur); L=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; tot=sum(L)*p; seg=[pts[0]]
    for i,l in enumerate(L):
        if tot>=l: seg.append(pts[i+1]); tot-=l
        else: a,b=pts[i],pts[i+1]; seg.append((a[0]+(b[0]-a[0])*tot/l,a[1]+(b[1]-a[1])*tot/l)); break
    xs=[q[0] for q in seg]; ys=[q[1] for q in seg]; pad=60; x0,y0=int(min(xs))-pad,int(min(ys))-pad
    lay=Image.new('RGBA',(int(max(xs))-x0+pad,int(max(ys))-y0+pad),(0,0,0,0))
    ImageDraw.Draw(lay).line([(q[0]-x0,q[1]-y0) for q in seg],fill=color+(255,),width=width,joint='curve')
    _safe(frame,Image.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)),lay),x0,y0)
@functools.lru_cache(None)
def terminal_card(w,h,color,title='console'):
    k=S; im=Image.new('RGBA',(w*k,h*k),(0,0,0,0)); d=ImageDraw.Draw(im); w*=k; h*=k
    d.rounded_rectangle((4*k,4*k,w-5*k,h-5*k),36*k,fill=(14,14,20,255),outline=color+(255,),width=6*k)
    d.rounded_rectangle((4*k,4*k,w-5*k,96*k),36*k,fill=(28,28,38,255)); d.rectangle((4*k,60*k,w-5*k,96*k),fill=(28,28,38,255))
    for i,c in enumerate([PAL['red'],PAL['yellow'],PAL['green']]): d.ellipse(((40+i*60)*k,32*k,(76+i*60)*k,68*k),fill=c+(255,))
    d.text((240*k,30*k),title,font=font('mono',34,600),fill=(160,160,180,255))
    return glowify(im,22,0.8)
def type_text(frame,txt,x,y,t,t0,cps,kind,size,color,cursor=True,wght=800):
    if t<t0: return 0
    n=min(len(txt),int((t-t0)*cps)); s=txt[:n]
    if s: frame.alpha_composite(text_img(s,kind,size,color,False,wght),(int(x*S),int(y*S)))
    if cursor and n<len(txt) and int(t*4)%2==0:
        cw=font(kind,size,wght).getlength(s)/S if s else 0
        ImageDraw.Draw(frame).rectangle(((x+cw+6)*S,(y+6)*S,(x+cw+26)*S,(y+size+6)*S),fill=color+(255,))
    return n
NO_CAPTION=[False]
def caption(frame,words,hi,color,t,t0=0):
    """top caption, word index hi coloured. Skipped on outgoing-scene tails (no heading crossfade overlap)."""
    if NO_CAPTION[0]: return
    sz=fit_size(' '.join(words),'mont',960,74,40); f=font('mont',sz,900); sp=f.getlength(' ')
    tot=sum(f.getlength(w) for w in words)+sp*(len(words)-1); p=ease_back((t-t0)/0.4) if t>=t0 else 0
    lay=Image.new('RGBA',(W*S,200*S),(0,0,0,0)); d=ImageDraw.Draw(lay); x=(W*S-tot)/2
    for i,w in enumerate(words): d.text((x,40*S),w,font=f,fill=(color if i==hi else PAL['white'])+(255,)); x+=f.getlength(w)+sp
    paste(frame,glowify(lay,8,0.6),W/2,300,0.9+0.1*p,1)

@functools.lru_cache(None)
def chat_bubble(txt,color,right=False,size=46):
    f=font('mont',size,800); tw,th,b=text_size(txt,f); w,h=tw+60*S,th+44*S
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),28*S,fill=color+(255,))
    d.text((30*S-b[0],22*S-b[1]),txt,font=f,fill=(10,10,14,255)); return glowify(im,12,0.7)
def chip(n,color,size=110): return tile(size,size,color,str(n),int(size*0.55),r=size//2)
def finish(frame): return frame.convert('RGB').resize((W,H),Image.LANCZOS)
