from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC="/cursor/stores/user/grok-bot/agents/46c87d3d-7c7f-48f8-9db7-c46dad7cec43/assets/beb1540c6022b9c0a33212042e795e72b9eb186aeadb4fa872995b44bfbf309d.jpg"
im=Image.open(SRC).convert("RGB").resize((1280,720),Image.LANCZOS)
im.save("thumb_bg.jpg",quality=95)
d=ImageDraw.Draw(im)
A="/usr/share/fonts/truetype/sand-box/google/Anton/Anton-Regular.ttf"
def txt(xy,s,size,fill,stroke=10,sc=(0,0,0)):
    f=ImageFont.truetype(A,size); d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=sc)
# tag
f=ImageFont.truetype(A,64); tag="RATE LIMIT BUG"
bb=d.textbbox((0,0),tag,font=f); w=bb[2]-bb[0]
d.rounded_rectangle((44,40,44+w+48,40+100),18,fill=(229,56,59),outline=(0,0,0),width=6)
d.text((68,44),tag,font=f,fill="white")
txt((40,150),"200 IN",250,(229,56,59),12,(255,255,255))
txt((40,420),"2 SEC?!",250,(20,20,20),12,(255,255,255))
im.save("thumbnail.png")
im.resize((168,94),Image.LANCZOS).save("thumb_preview_168x94.png")
print(im.size)
