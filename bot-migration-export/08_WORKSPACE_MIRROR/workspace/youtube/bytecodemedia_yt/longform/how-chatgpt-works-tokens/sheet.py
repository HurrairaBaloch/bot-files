import sys,glob
from PIL import Image,ImageDraw
fs=sys.argv[2:];out=sys.argv[1];c=3;w=640;h=360
r=(len(fs)+c-1)//c;S=Image.new("RGB",(c*w,r*(h+30)),(0,0,0));d=ImageDraw.Draw(S)
for k,f in enumerate(fs):
    S.paste(Image.open(f).resize((w,h)),((k%c)*w,(k//c)*(h+30)+30));d.text(((k%c)*w+8,(k//c)*(h+30)+8),f.split('/')[-1],fill=(255,255,0))
S.save(out)
