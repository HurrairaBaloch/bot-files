from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
G='/usr/share/fonts/truetype/sand-box/google/'
ANTON=G+'Anton/Anton-Regular.ttf'; MONO=G+'JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf'
import glob
MONO=glob.glob(G+'JetBrains Mono/JetBrainsMono-[VR]*.ttf')[0]
W,H=1280,720
def bg(f,dark=0.55,blur=0,tint=None):
    im=Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS)
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
    im=ImageEnhance.Brightness(im).enhance(dark)
    if tint: im=Image.blend(im,Image.new('RGB',(W,H),tint),0.25)
    return im
def text(im,s,xy,size,fill,stroke=10,anchor='la',font=ANTON):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(font,size)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+8,xy[1]+10),s,font=f,fill=(0,0,0,200),anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0,200))
    im.paste(sh.filter(ImageFilter.GaussianBlur(8)),(0,0),sh.filter(ImageFilter.GaussianBlur(8)))
    d.text(xy,s,font=f,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill='black')
def card(im,box,lines,border,r=22):
    x0,y0,x1,y1=box
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0+10,y0+14,x1+10,y1+14),r,fill=(0,0,0,190))
    sh=sh.filter(ImageFilter.GaussianBlur(14)); im.paste(sh,(0,0),sh)
    d=ImageDraw.Draw(im); d.rounded_rectangle(box,r,fill=(14,16,22),outline=border,width=6)
    for (s,sz,col,dy) in lines:
        d.text((x0+34,y0+dy),s,font=ImageFont.truetype(MONO,sz),fill=col)
# C
im=bg('thumb_real/bg_C_1.png',0.8,0,(90,0,0))
text(im,'SQL INDEX',(60,40),230,'white',12)
text(im,'slow query fixed',(68,310),74,(120,255,140),7)
card(im,(560,430,1240,690),[('SELECT * FROM users',40,(200,210,230),30),("WHERE email = '...';",40,(200,210,230),82),('SLOW: 228 ms',84,(255,60,60),140)],(255,60,60))
im.save('thumb_C.png')
# D
im=bg('thumb_real/bg_D_0.png',0.7,0,(150,0,0))
text(im,'SLOW',(W//2,40),260,(255,230,0),14,'ma')
text(im,'QUERY?',(W//2,300),260,'white',14,'ma')
card(im,(330,600,950,700),[('CREATE INDEX ...;',52,(120,255,140),18)],(120,255,140),18)
im.save('thumb_D.png')
# E
im=bg('thumb_real/bg_E_0.png',0.6,0,(0,30,90))
text(im,'DATABASE',(W//2,20),190,'white',12,'ma')
text(im,'INDEX',(W//2,215),230,(255,220,0),14,'ma')
card(im,(800,470,1240,690),[('INDEX',34,(255,220,0),20),('email ..... p.412',34,(230,230,230),70),('name ...... p.88',34,(230,230,230),118),('id ........ p.1',34,(230,230,230),166)],(255,220,0))
im.save('thumb_E.png')
ims=[Image.open(f'thumb_{k}.png') for k in 'CDE']
pv=Image.new('RGB',(W*3+80,H+40),(30,30,30))
for i,x in enumerate(ims): pv.paste(x,(20+i*(W+20),20))
pv.save('preview.png')
gr=Image.new('RGB',(3*168+40,94*2+30),(250,250,250))
for i,x in enumerate(ims):
    gr.paste(x.resize((168,94),Image.LANCZOS),(10+i*178,10))
    gr.paste(x.resize((168,94),Image.LANCZOS),(10+i*178,114))
gr=gr.resize((gr.width*2,gr.height*2),Image.NEAREST); gr.save('thumb_grid_check_CDE.png')
