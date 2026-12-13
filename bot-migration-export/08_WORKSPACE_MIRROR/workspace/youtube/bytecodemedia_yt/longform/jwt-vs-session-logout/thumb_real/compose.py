from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
G='/usr/share/fonts/truetype/sand-box/google/'
ANTON=G+'Anton/Anton-Regular.ttf'
W,H=1280,720
def bg(f,dark=1.05,tint=(8,18,40)):
    im=Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Brightness(im).enhance(dark); return Image.blend(im,Image.new('RGB',(W,H),tint),0.2)
def text(im,s,xy,size,fill,stroke=10):
    f=ImageFont.truetype(ANTON,size,layout_engine=ImageFont.Layout.BASIC)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+8,xy[1]+10),s,font=f,fill=(0,0,0,200),stroke_width=stroke,stroke_fill=(0,0,0,200))
    sh=sh.filter(ImageFilter.GaussianBlur(8)); im.paste(sh,(0,0),sh)
    ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill='black')
def stamp(im,cx,cy,s='200 OK',size=120,ang=-14):
    f=ImageFont.truetype(ANTON,size); tw=f.getlength(s)
    L=Image.new('RGBA',(int(tw+80),int(size*1.6)),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((6,6,L.width-6,L.height-6),18,outline=(255,50,50,255),width=12,fill=(120,0,0,150))
    d.text((L.width/2,L.height/2),s,font=f,fill=(255,70,70,255),anchor='mm')
    L=L.rotate(ang,expand=True,resample=Image.BICUBIC); im.paste(L,(int(cx-L.width/2),int(cy-L.height/2)),L)
im=bg('thumb_real/bg_A_2.png'); text(im,'JWT',(60,40),230,(255,255,255),12); text(im,'LOGOUT BUG',(60,320),140,(255,80,80),11)
stamp(im,1060,590,size=100); im.save('thumb_A.png')
im=bg('thumb_real/bg_B_2.png'); text(im,'STILL',(60,40),230,(255,255,255),12); text(im,'LOGGED IN',(60,320),150,(255,80,80),11)
stamp(im,1080,590,size=100,ang=12); im.save('thumb_B.png')
ims=[Image.open(f'thumb_{k}.png') for k in 'AB']
pv=Image.new('RGB',(W*2+60,H+40),(30,30,30))
for i,x in enumerate(ims): pv.paste(x,(20+i*(W+20),20))
small=Image.new('RGB',(2*168*2+60,94*2+20),(250,250,250))
for i,x in enumerate(ims): small.paste(x.resize((336,188),Image.LANCZOS),(20+i*356,10))
pv.save('preview.png'); small.save('thumb_grid_check.png')
