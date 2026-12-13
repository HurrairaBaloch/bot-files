from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
G="/usr/share/fonts/truetype/sand-box/google/"
def fnt(sz):
    f=ImageFont.truetype(G+"Antonio/Antonio-VariableFont_wght.ttf",sz); f.set_variation_by_name("Bold"); return f
W,H=1280,720
BG=(8,6,20);MAG=(255,61,165);LIME=(182,255,58);CYAN=(46,230,255);VIO=(160,120,255);WHITE=(255,255,255)
def bubble(gd,box,w=16):
    bx0,by0,bx1,by1=box; r=(by1-by0)//4.5
    gd.rounded_rectangle(box,int(r),outline=CYAN,width=w)
    tx=bx0+(bx1-bx0)*0.2
    gd.polygon([(tx,by1-w//2),(tx-30,by1+100),(tx+130,by1-w//2)],fill=(0,0,0))
    gd.line([(tx,by1-3),(tx-30,by1+100),(tx+130,by1-3)],fill=CYAN,width=w,joint="curve")
    cy=(by0+by1)/2; sp=(bx1-bx0)/4; rr=int((bx1-bx0)*0.075)
    for k,c in enumerate((MAG,LIME,CYAN)):
        cx=bx0+sp*(k+1); gd.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=c)
def make(top,mid,word,wcol,out,art="bubble"):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    for x in range(20,W,40):
        for y in range(20,H,40): d.point((x,y),fill=(30,26,52))
    glow=Image.new("RGB",(W,H),(0,0,0));gd=ImageDraw.Draw(glow)
    fA=fnt(230)
    if art=="bubble":
        bubble(gd,(600,95,1170,495))          # v2: ~1.5x area, pulled toward centre
    else:  # Enter key with a reply bubble popping out of it
        kx0,ky0,kx1,ky1=640,300,1060,560
        gd.rounded_rectangle((kx0,ky0,kx1,ky1),40,outline=LIME,width=14)
        gd.line([(960,360),(960,450),(760,450)],fill=LIME,width=18,joint="curve")
        gd.polygon([(720,450),(780,410),(780,490)],fill=LIME)
        bubble(gd,(820,40,1200,240),w=12)
    gd.text((60,20),top,font=fA,fill=MAG)
    gd.text((60,250),mid,font=fA,fill=LIME if art=="bubble" else CYAN)
    blur=glow.filter(ImageFilter.GaussianBlur(22))
    im=ImageChops.add(im,blur); im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(6)))
    im.paste(glow,(0,0),glow.convert("L").point(lambda v:255 if v>10 else 0))
    d=ImageDraw.Draw(im); fB=fnt(120); tw=d.textlength(word,font=fB)
    d.rounded_rectangle((60,565,60+tw+60,695),18,fill=wcol); d.text((90,560),word,font=fB,fill=BG)
    im.save(out); im.resize((168,94),Image.LANCZOS).save(out.replace("thumb_","mobile_").replace(".png","_168.png"))
    return im
A=make("NEXT","WORD","CHATGPT",WHITE,"thumbs/thumb_A_chatgpt.png")
make("NEXT","WORD","EXPLAINED",LIME,"thumbs/thumb_B_explained.png")
D=make("PRESS","ENTER","THEN WHAT?",WHITE,"thumbs/thumb_D_press_enter.png",art="enter")  # spare (was C in v2)
from thumb_map import make_map
C=make_map("thumbs/thumb_C_map.png")
from thumb_map import make_map_2row
C2=make_map_2row("thumbs/thumb_C2_map_phone.png")  # optional phone-first layout of C
def compare(pairs,out):
    cmp=Image.new("RGB",(1340,720),(20,18,36));cd=ImageDraw.Draw(cmp);fl=fnt(40)
    for k,(lab,im) in enumerate(pairs):
        x=20+k*660; cmp.paste(im.resize((640,360),Image.LANCZOS),(x,70)); cd.text((x,10),lab,font=fl,fill=WHITE)
        ph=im.resize((168,94),Image.LANCZOS).resize((336,188),Image.NEAREST); cmp.paste(ph,(x,500)); cd.text((x,450),"phone size (168 px, 2x zoom)",font=fnt(30),fill=(170,160,200))
        cmp.paste(im.resize((168,94),Image.LANCZOS),(x+360,500)); cd.text((x+360,610),"actual 168 px",font=fnt(26),fill=(170,160,200))
    cmp.save(out)
compare((("A  (picked)",A),("C  ecosystem map",C)),"thumbs/compare_A_vs_C.png")
compare((("C  map (1 row, as briefed)",C),("C2  map (phone-first, 2 rows)",C2)),"thumbs/compare_C_vs_C2.png")
