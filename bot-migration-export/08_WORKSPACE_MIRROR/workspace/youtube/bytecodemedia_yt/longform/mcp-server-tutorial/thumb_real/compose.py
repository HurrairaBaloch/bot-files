from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
B=ImageFont.Layout.BASIC
POP='/usr/share/fonts/truetype/sand-box/google/Poppins/Poppins-Black.ttf'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
W,H=1280,720
pop=lambda s:ImageFont.truetype(POP,s,layout_engine=B); mono=lambda s:ImageFont.truetype(MONO,s,layout_engine=B)
def bg(n,blur,dark):
    im=Image.open(f'thumb_real/{n}').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(dark).convert('RGBA')
def txt(d,xy,s,f,fill,sw=10): d.text(xy,s,font=f,fill=fill,stroke_width=sw,stroke_fill=(0,0,0))
def glow(im,box,c,r=45):
    g=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(g).rounded_rectangle(box,30,fill=c+(190,));im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r)))
def term(im,box,lines,title):
    x0,y0,x1,y1=box;c=Image.new('RGBA',(x1-x0,y1-y0),(0,0,0,0));d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,x1-x0-1,y1-y0-1),24,fill=(14,18,24,250),outline=(70,80,95),width=3)
    for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): d.ellipse((22+i*30,18,40+i*30,36),fill=col)
    d.text((130,12),title,font=mono(24),fill=(160,170,180))
    for i,(s,col) in enumerate(lines): d.text((28,70+i*56),s,font=mono(36),fill=col)
    im.alpha_composite(c,(x0,y0))
AMB=(255,176,32);TEAL=(45,212,191);GRN=(110,231,140);WHT=(255,255,255)
# A: laptop scene, plain text
im=bg('bg_A_0.png',3,0.55); g=Image.new('RGBA',(W,H));gd=ImageDraw.Draw(g)
for x in range(720): gd.line((x,0,x,H),fill=(0,0,0,int(200*(1-x/720))))
im.alpha_composite(g);d=ImageDraw.Draw(im)
txt(d,(50,70),'BUILD AN',pop(120),WHT);txt(d,(50,215),'MCP',pop(230),AMB,12);txt(d,(50,470),'SERVER',pop(150),WHT)
im.convert('RGB').save('thumb_A.png')
# B: one terminal window, calm purple backdrop
im=bg('bg_B_0.png',16,0.42);glow(im,(640,170,1250,560),TEAL)
term(im,(640,170,1250,560),[("$ python client.py",TEAL),("tools:",(220,225,230)),(" search_notes",GRN),(" add_note",GRN),("200 rows? no: real",(0,0,0,0))][:4],"server.py")
d=ImageDraw.Draw(im)
txt(d,(45,60),'MCP',pop(230),AMB,12);txt(d,(50,330),'SERVER IN',pop(120),WHT);txt(d,(50,470),'PYTHON',pop(150),WHT)
im.convert('RGB').save('thumb_B.png')
# C: code card on concrete, version change
im=bg('bg_C_1.png',14,0.4);glow(im,(620,190,1250,540),AMB)
term(im,(620,190,1250,540),[("from mcp.server",(220,225,230)),("  .mcpserver import",(220,225,230)),("  MCPServer",AMB),("# was FastMCP",(140,150,160))],"mcp 2.3.0")
d=ImageDraw.Draw(im)
txt(d,(45,60),'MCP',pop(230),AMB,12);txt(d,(50,330),'SDK 2.x',pop(140),WHT);txt(d,(50,490),'CHANGED',pop(130),(255,95,95))
im.convert('RGB').save('thumb_C.png')
ims=[Image.open(f'thumb_{k}.png') for k in 'ABC']
pv=Image.new('RGB',(3*W+80,H+150),(30,30,30))
for i,t in enumerate(ims): pv.paste(t,(20+i*(W+20),20)); pv.paste(t.resize((168,94)),(20+i*(W+20),H+40))
pv.save('thumb_preview.png')
