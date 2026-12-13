import glob,os,sys
from PIL import Image,ImageDraw,ImageFont
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",18) if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else ImageFont.load_default()
for d in sorted(glob.glob("frames/*")):
    b=os.path.basename(d); fs=sorted(glob.glob(d+"/f_*.jpg"))
    W,H=270,480; cols=10; rows=(len(fs)+cols-1)//cols
    im=Image.new("RGB",(cols*W,rows*(H+4)+40),"white"); dr=ImageDraw.Draw(im)
    dr.text((8,8),f"{b}  1 frame/s  ({len(fs)} frames)",fill="black",font=font)
    for i,f in enumerate(fs):
        t=Image.open(f).resize((W,H)); x=(i%cols)*W; y=40+(i//cols)*(H+4)
        im.paste(t,(x,y)); dr.rectangle([x,y,x+48,y+24],fill="black"); dr.text((x+4,y+2),f"{i}s",fill="yellow",font=font)
    im.save(f"sheets/{b}_sheet.jpg",quality=80); print(b,im.size)
