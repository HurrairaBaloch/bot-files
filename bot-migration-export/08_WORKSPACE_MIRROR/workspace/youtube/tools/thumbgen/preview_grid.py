import sys
from PIL import Image, ImageDraw
*ins, out = sys.argv[1:]
ims=[Image.open(f).convert('RGB') for f in ins]; n=len(ims)
g=Image.new('RGB',(n*440+20, 420),'#181818'); d=ImageDraw.Draw(g)
d.text((20,4),"desktop 416x234",fill='#aaa'); d.text((20,272),"mobile 168x94 (real size)",fill='#aaa')
for i,im in enumerate(ims):
    g.paste(im.resize((416,234),Image.LANCZOS),(20+i*440,22)); g.paste(im.resize((168,94),Image.LANCZOS),(20+i*440,290))
g.save(out); print('wrote',out)
