# v2 code card + hook line overlays (PIL, BASIC layout => no ligatures)
from PIL import Image, ImageDraw, ImageFont
import os
O=os.path.dirname(os.path.abspath(__file__))
MONO="/usr/share/fonts/truetype/sand-box/google/JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"
def mono(sz):
    f=ImageFont.truetype(MONO,sz,layout_engine=ImageFont.Layout.BASIC)
    try: f.set_variation_by_axes([500])
    except Exception: f.set_variation_by_name("Medium")
    return f
HAND=ImageFont.truetype("/usr/share/fonts/truetype/sand-box/google/Kalam/Kalam-Bold.ttf",50,layout_engine=ImageFont.Layout.BASIC)
F=mono(36); FL=ImageFont.truetype("/usr/share/fonts/truetype/sand-box/google/Kalam/Kalam-Bold.ttf",40,layout_engine=ImageFont.Layout.BASIC)
INK=(30,30,34); RED=(214,40,40); GRN=(30,140,60)
X0,Y0,X1,Y1=36,470,1030,960
def card(state):
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle([X0+10,Y0+10,X1+10,Y1+10],fill=(220,218,208,255))
    d.rectangle([X0,Y0,X1,Y1],fill=(255,254,246,255),outline=(205,203,185,255),width=2)
    d.rectangle([470,Y0-22,550,Y0+18],fill=(253,224,71,255))
    q=[("SELECT * FROM users","WHERE email = NULL;  -- 0 rows"),("SELECT * FROM users","WHERE email IS NULL;  -- 2 rows")]
    ys=[Y0+70,Y0+290]
    for i,(a,b) in enumerate(q):
        y=ys[i]; on=(i==0 and state>=1) or (i==1 and state>=2)
        if on:
            col=(252,165,165,255) if i==0 else (187,247,208,255)
            d.rectangle([X0+14,y-14,X1-14,y+112],fill=col)
            c=RED if i==0 else GRN
            d.rectangle([X0+14,y-14,X0+24,y+112],fill=c)
            lab="WRONG" if i==0 else "RIGHT"
            d.text((X1-170,y-62),lab,font=FL,fill=c)
            # mark
            mx,my=X1-75,y+50
            if i==0:
                d.line([mx-28,my-28,mx+28,my+28],fill=RED,width=10); d.line([mx-28,my+28,mx+28,my-28],fill=RED,width=10)
            else:
                d.line([mx-30,my,mx-8,my+26,mx+32,my-30],fill=GRN,width=11,joint="curve")
        d.text((X0+40,y),a,font=F,fill=INK)
        d.text((X0+40,y+52),b,font=F,fill=INK)
    im.save(f"{O}/card_s{state}.png")
for s in range(3): card(s)
# hook line (top, above "Interview Question #7")
im=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
for k,t in enumerate(["Your WHERE clause","silently returns nothing"]):
    w=d.textlength(t,font=HAND); x=(1080-w)/2; y=330+k*68
    if k==1: d.rectangle([x-8,y+14,x+w+8,y+66],fill=(253,224,71,255))
    d.text((x,y),t,font=HAND,fill=INK)
im.save(f"{O}/hook_line.png")
