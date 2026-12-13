"""neon_motion cover: python3 cover.py OUT.png TOPIC SUB HOOK ACCENT ICON  (ICON: git|round|lines:TOP|BOTTOM)"""
import sys; sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
from neon import *
out,topic,sub,hook,acc,icon=sys.argv[1:7]; A=PAL[acc]
f=Image.new('RGBA',(W*S,H*S),(0,0,0,255))
paste(f,text_img(topic,'anton',fit_size(topic,'anton',980,260,120),A),W/2,330)
if sub: paste(f,text_img(sub,'mont',fit_size(sub,'mont',960,84,40),PAL['white']),W/2,560)
# icon tile (own drawing)
k=S; T=520; im=Image.new('RGBA',(T*k,T*k),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle((0,0,T*k-1,T*k-1),110*k,fill=(16,16,24,255),outline=A+(255,),width=14*k)
if icon=='git':
    pts={'A':(260,110),'B':(140,250),'C':(380,250),'M':(260,400)}
    for a,b,c in [('A','B',PAL['pink']),('A','C',PAL['cyan']),('B','M',PAL['violet']),('C','M',PAL['violet'])]:
        d.line([(pts[a][0]*k,pts[a][1]*k),(pts[b][0]*k,pts[b][1]*k)],fill=c+(255,),width=22*k)
    for n,c in [('A',PAL['grey']),('B',PAL['pink']),('C',PAL['cyan']),('M',PAL['violet'])]:
        x,y=pts[n]; d.ellipse(((x-55)*k,(y-55)*k,(x+55)*k,(y+55)*k),fill=c+(255,))
        fo=font('mont',60); tw,th,b=text_size(n,fo); d.text((x*k-tw/2-b[0],y*k-th/2-b[1]),n,font=fo,fill=(10,10,14,255))
else:
    lines=[('2.5',170,PAL['white']),('= 2',350,PAL['red'])] if icon=='round' else [(icon.split(':',1)[1].split('|')[0],170,PAL['white']),(icon.split(':',1)[1].split('|')[1],350,PAL['red'])]
    fo=font('anton',190 if icon=='round' else 130)
    for txt,y,c in lines:
        fo2=fo; sz=190 if icon=='round' else 130
        while text_size(txt,fo2)[0]>440*k and sz>60: sz-=6; fo2=font('anton',sz)  # 2026-10-25: fit long icon words inside the tile
        tw,th,b=text_size(txt,fo2); fo_use=fo2; d.text(((T*k-tw)/2-b[0],y*k-th/2-b[1]),txt,font=fo_use,fill=c+(255,))
paste(f,glowify(im,40,1.0),W/2,1010)
paste(f,text_img(hook,'anton',fit_size(hook,'anton',980,230,100),PAL['white']),W/2,1500)
finish(f).save(out); print('cover',out)
