import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
b=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]
W,H=360,640; im=Image.new("RGB",(W*len(ts),H),"white");dr=ImageDraw.Draw(im)
for i,t in enumerate(ts):
    p=f"/tmp/_s{i}.png"; subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(t),"-i",f"{b}.mp4","-frames:v","1",p])
    im.paste(Image.open(p).resize((W,H)),(i*W,0)); dr.rectangle([i*W,0,i*W+80,28],fill="black"); dr.text((i*W+4,2),f"{t}s",fill="yellow",font=font)
os.makedirs("strips",exist_ok=True); n=sys.argv[2].replace('.','_'); im.save(f"strips/{b}_{n}.jpg",quality=85)
print(f"strips/{b}_{n}.jpg")
