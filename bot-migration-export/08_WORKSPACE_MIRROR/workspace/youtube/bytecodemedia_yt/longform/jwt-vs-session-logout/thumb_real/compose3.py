from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import hashlib
POP='/usr/share/fonts/truetype/sand-box/google/Poppins/Poppins-Black.ttf'
MON='/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def mon(sz):
    f=ImageFont.truetype(MON,sz); f.set_variation_by_name('ExtraBold'); return f
def pop(sz): return ImageFont.truetype(POP,sz)
W,H=1280,720
def bg(name,blur,dark):
    im=Image.open(f'thumb_real/{name}').convert('RGB').resize((W,H),Image.LANCZOS)
    im=im.filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(dark)
def txt(d,xy,s,f,fill,sw=10):
    d.text(xy,s,font=f,fill=fill,stroke_width=sw,stroke_fill=(0,0,0))
def glow(im,box,color,r=40,rad=30):
    g=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(g).rounded_rectangle(box,rad,fill=color+(200,))
    g=g.filter(ImageFilter.GaussianBlur(r));im.alpha_composite(g)
def stamp(im,center,angle,f,scale=1.0):
    t='200 OK';tw=int(f.getlength(t));fh=f.size
    s=Image.new('RGBA',(tw+80,fh+70),(0,0,0,0));d=ImageDraw.Draw(s)
    d.rounded_rectangle((6,6,s.width-6,s.height-6),18,outline=(235,30,40),width=12,fill=(255,255,255,235))
    d.text((40,18),t,font=f,fill=(225,20,30))
    s=s.rotate(angle,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',s.size,(0,0,0,0));sh.putalpha(s.split()[3].point(lambda a:a*0.6));sh=sh.filter(ImageFilter.GaussianBlur(10))
    x,y=center[0]-s.width//2,center[1]-s.height//2
    im.alpha_composite(sh,(x+8,y+10));im.alpha_composite(s,(x,y))
def card(size,fill,rad=28):
    c=Image.new('RGBA',size,(0,0,0,0));ImageDraw.Draw(c).rounded_rectangle((0,0,size[0]-1,size[1]-1),rad,fill=fill);return c
TOK=[('eyJhbGciOiJIUzI1NiJ9',(251,1,91)),('.eyJzdWIiOiI0MiJ9',(214,58,255)),('.SflKxwRJSMeKKF2QT4',(0,185,241))]

# F: laptop + terminal window with token
im=bg('bg_F_0.png',6,0.45).convert('RGBA')
im=Image.new('RGBA',(W,H),(0,0,0,255)); b=bg('bg_F_0.png',5,0.5).convert('RGBA'); im.alpha_composite(b,(0,0))
box=(630,150,1260,470); glow(im,box,(0,200,170))
c=card((630,320),(14,18,24,250)); d=ImageDraw.Draw(c)
d.rounded_rectangle((0,0,629,46),28,fill=(40,46,56));d.rectangle((0,24,629,46),fill=(40,46,56))
for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): d.ellipse((22+i*30,14,40+i*30,32),fill=col)
d.text((140,10),'Authorization: Bearer',font=ImageFont.truetype(MONO,22),fill=(170,180,190))
m=ImageFont.truetype(MONO,40)
for i,(s,col) in enumerate(TOK): d.text((30,80+i*62),s,font=m,fill=col)
im.alpha_composite(c,box[:2])
d=ImageDraw.Draw(im)
txt(d,(50,90),'JWT',pop(210),(255,255,255),12)
txt(d,(55,420),'LOGOUT',pop(120),(255,214,0),9);txt(d,(55,555),'FAILS',pop(120),(255,214,0),9)
stamp(im,(1000,460),-12,pop(110))
im.convert('RGB').save('thumb_F.png')

# G: glowing token card
im=bg('bg_G_0.png',14,0.4).convert('RGBA')
box=(600,140,1260,520); glow(im,box,(150,90,255),50)
c=card((660,380),(22,16,44,250)); d=ImageDraw.Draw(c)
d.rounded_rectangle((3,3,656,376),28,outline=(170,120,255),width=5)
d.text((36,26),'ACCESS TOKEN',font=mon(40),fill=(200,180,255))
m=ImageFont.truetype(MONO,40)
for i,(s,col) in enumerate(TOK): d.text((36,120+i*72),s,font=m,fill=col)
im.alpha_composite(c,box[:2])
d=ImageDraw.Draw(im)
txt(d,(50,70),'JWT',mon(210),(255,255,255),12)
txt(d,(55,400),'STILL',mon(125),(255,214,0),9);txt(d,(55,545),'LOGGED IN',mon(110),(255,214,0),9)
stamp(im,(1040,520),10,mon(110))
im.convert('RGB').save('thumb_G.png')

# H: ticket / badge labelled JWT
im=bg('bg_H_1.png',20,0.35).convert('RGBA')
x0,y0,tw,th=680,130,560,400
glow(im,(x0,y0,x0+tw,y0+th),(255,170,60),45)
c=card((tw,th),(250,246,236,255),24); d=ImageDraw.Draw(c)
d.rounded_rectangle((0,0,tw-1,110),24,fill=(255,150,30));d.rectangle((0,60,tw-1,110),fill=(255,150,30))
d.text((32,12),'JWT',font=pop(80),fill=(20,20,20))
d.text((240,36),'ACCESS PASS',font=mon(40),fill=(20,20,20))
d.text((32,140),'sub: user_42',font=ImageFont.truetype(MONO,36),fill=(40,40,40))
d.text((32,195),'exp: +15 min',font=ImageFont.truetype(MONO,36),fill=(40,40,40))
d.text((32,250),'status: logged out',font=ImageFont.truetype(MONO,36),fill=(200,30,30))
for i in range(0,th,30): d.ellipse((-12,i,12,i+18),fill=(0,0,0,0))
for k in range(26): d.rectangle((32+k*18,320,32+k*18+(6 if k%3 else 11),375),fill=(30,30,30))
c=c.rotate(-6,expand=True,resample=Image.BICUBIC)
im.alpha_composite(c,(x0-20,y0-20))
d=ImageDraw.Draw(im)
txt(d,(50,90),'JWT',pop(210),(255,255,255),12)
txt(d,(55,410),'LOGOUT',pop(120),(255,214,0),9);txt(d,(55,545),'BROKEN',pop(120),(255,214,0),9)
stamp(im,(960,560),-14,pop(110))
im.convert('RGB').save('thumb_H.png')

ims=[Image.open(f'thumb_{k}.png') for k in 'FGH']
pv=Image.new('RGB',(3*W+80,H+40+90+40),(30,30,30))
for i,t in enumerate(ims):
    pv.paste(t,(20+i*(W+20),20)); s=t.resize((160,90),Image.LANCZOS); pv.paste(s,(20+i*(W+20),H+40))
pv.save('preview_new.png')
