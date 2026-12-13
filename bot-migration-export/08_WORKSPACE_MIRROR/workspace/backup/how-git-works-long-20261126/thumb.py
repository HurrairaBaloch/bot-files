from PIL import Image, ImageDraw, ImageFont
SRC="/cursor/stores/user/grok-bot/agents/46c87d3d-7c7f-48f8-9db7-c46dad7cec43/assets/d22a6ac9075007e4e94617621067862eb4394f3dea870a9d7a39b3dfba46cf1e.jpg"
im=Image.open(SRC).convert("RGB").resize((1280,720),Image.LANCZOS)
im.save("thumb_bg.jpg",quality=95)
d=ImageDraw.Draw(im)
A="/usr/share/fonts/truetype/sand-box/google/Anton/Anton-Regular.ttf"
def txt(xy,s,size,fill,stroke=10,sc=(0,0,0)):
    f=ImageFont.truetype(A,size); d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=sc)
f=ImageFont.truetype(A,58); tag="HOW GIT WORKS"
bb=d.textbbox((0,0),tag,font=f); w=bb[2]-bb[0]
d.rounded_rectangle((40,36,40+w+44,36+92),16,fill=(13,148,136),outline=(0,0,0),width=6)
d.text((60,42),tag,font=f,fill="white")
txt((36,150),"41 BYTES",220,(13,148,136),14,(255,255,255))
txt((36,410),"BRANCH?!",200,(20,20,20),14,(255,255,255))
im.save("thumbnail.png")
im.resize((168,94),Image.LANCZOS).save("thumb_preview_168x94.png")
print(im.size)
