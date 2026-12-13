from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1280,720
M="/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf"
def font(sz,w=900):
    f=ImageFont.truetype(M,sz); f.set_variation_by_axes([w]); return f
bg=Image.new("RGB",(W,H),"#07070A")
# radial glow
glow=Image.new("RGB",(W,H),"#000"); g=ImageDraw.Draw(glow)
g.ellipse((140,120,1140,760),fill="#15141F"); glow=glow.filter(ImageFilter.GaussianBlur(160))
bg=Image.blend(bg,glow,0.9)
GREEN="#4ADE80"; PURP="#A774FF"; CY="#2DE2E6"
layer=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(layer)
def ctext(cx,y,s,f,fill):
    bb=d.textbbox((0,0),s,font=f); d.text((cx-(bb[2]-bb[0])/2-bb[0],y),s,font=f,fill=fill)
def glowtext(cx,y,s,f,fill):
    gl=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(gl)
    bb=gd.textbbox((0,0),s,font=f); gd.text((cx-(bb[2]-bb[0])/2-bb[0],y),s,font=f,fill=fill)
    return gl
def fit(sv,maxw):
    sz=110
    while True:
        f=font(sz); bb=d.textbbox((0,0),sv,font=f)
        if bb[2]-bb[0]<=maxw: return f
        sz-=2
fa=fit("CONCURRENCY",560); fb=fit("PARALLELISM",560); f1=fa if fa.size<fb.size else fb
tops=[glowtext(330,58,"CONCURRENCY",f1,GREEN),glowtext(950,58,"PARALLELISM",f1,PURP)]
out=bg.convert("RGBA")
for t in tops:
    out=Image.alpha_composite(out,Image.eval(t.filter(ImageFilter.GaussianBlur(14)),lambda v:int(v*0.6)))
    out=Image.alpha_composite(out,t)
d=ImageDraw.Draw(out)
# cards
def card(x0,col):
    d.rounded_rectangle((x0,170,x0+540,520),radius=26,fill="#0E1118",outline="#2A3142",width=3)
    d.rounded_rectangle((x0+30,190,x0+80,200),radius=5,fill=col)
    d.rectangle((x0+40,514,x0+500,520),fill=col)
card(60,GREEN); card(680,PURP)
def chip(cx,cy,s,col):
    for p in (0.25,0.5,0.75):
        for (a,b,c,e) in [(cx-s/2+p*s-5,cy-s/2-16,cx-s/2+p*s+5,cy-s/2),(cx-s/2+p*s-5,cy+s/2,cx-s/2+p*s+5,cy+s/2+16),(cx-s/2-16,cy-s/2+p*s-5,cx-s/2,cy-s/2+p*s+5),(cx+s/2,cy-s/2+p*s-5,cx+s/2+16,cy-s/2+p*s+5)]:
            d.rounded_rectangle((a,b,c,e),radius=2,fill=col)
    d.rounded_rectangle((cx-s/2,cy-s/2,cx+s/2,cy+s/2),radius=14,fill="#141925",outline=col,width=4)
    d.rounded_rectangle((cx-s*0.28,cy-s*0.28,cx+s*0.28,cy+s*0.28),radius=8,fill=col)
# left: 1 chip + interleaved bar
chip(330,290,110,GREEN)
cols=[CY,GREEN,PURP]
x=100
for i in range(9):
    w=52; d.rounded_rectangle((x,400,x+w-6,450),radius=8,fill=cols[i%3]); x+=w
# right: 3 chips + 3 full bars
for i,c in enumerate(cols):
    chip(800+i*150,280,80,PURP)
for i,c in enumerate(cols):
    d.rounded_rectangle((720,350+i*36,1180,376+i*36),radius=8,fill=c)
# VS badge
d.ellipse((580,290,700,410),fill="#07070A",outline="#2A3142",width=3)
ctext(640,318,"VS",font(54),"white")
ctext(330,478,"1 CORE, SWITCHING",font(26),"#9AA3B5")
ctext(950,478,"MANY CORES, TOGETHER",font(26),"#9AA3B5")
# footer
ctext(640,575,"WHAT'S THE REAL DIFFERENCE?",font(60),"white")
d.rounded_rectangle((120,672,1160,678),radius=3,fill=GREEN)
d.rounded_rectangle((640,672,1160,678),radius=3,fill=PURP)
out.convert("RGB").save("thumbnail.png",optimize=True)
out.convert("RGB").resize((168,94),Image.LANCZOS).save("thumb_preview_168x94.png")
