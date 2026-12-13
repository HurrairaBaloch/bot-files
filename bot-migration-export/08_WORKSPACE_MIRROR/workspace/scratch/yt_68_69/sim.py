import glob,os,json
from PIL import Image
import numpy as np
def dhash(p,n=16):
    im=Image.open(p).convert('L').resize((n+1,n),Image.LANCZOS); a=np.asarray(im,dtype=int)
    return (a[:,1:]>a[:,:-1]).flatten()
def fr(d,names):
    for f in names:
        if os.path.exists(f'{d}/{f}'): return f'{d}/{f}'
NEW=['68-remotion-port-already-in-use','69-remotion-ai-engineer-path-2026']
dirs=sorted(d for d in glob.glob('[0-9][0-9]-*') if 49<=int(d[:2])<=67)
for new in NEW:
    out=[f'# dHash 256-bit Hamming, #{new[:2]} vs recent (#49-#67 incl. #64 Qz4lGJZ0vIw and #65 Ke4oiNdXfew, + the other Nov 5 fb-in Short); <40 = near-duplicate']
    h0=dhash(f'{new}/frames/f_0s.png'); hl=dhash(f'{new}/frames/f_last.png')
    for d in dirs+[x for x in NEW if x!=new]:
        f0=fr(d,('frames/f_0s.png','frames/t0s.png')); fl=fr(d,('frames/f_last.png','frames/last.png'))
        a=int((h0!=dhash(f0)).sum()) if f0 else None; b=int((hl!=dhash(fl)).sum()) if fl else None
        out.append(f'{d} frame0 {a} | last {b}')
    open(f'{new}/evidence/similarity_framehash.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
# theme dE76
T=json.load(open('/workspace/instagram/pipeline/remotion/engine/src/themes.json'))
def lab(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    X=0.4124*c[0]+0.3576*c[1]+0.1805*c[2]; Y=0.2126*c[0]+0.7152*c[1]+0.0722*c[2]; Z=0.0193*c[0]+0.1192*c[1]+0.9505*c[2]
    f=lambda t: t**(1/3) if t>0.008856 else 7.787*t+16/116
    fx,fy,fz=f(X/0.95047),f(Y/1.0),f(Z/1.08883); return (116*fy-16,500*(fx-fy),200*(fy-fz))
dE=lambda a,b: round(sum((x-y)**2 for x,y in zip(lab(a),lab(b)))**0.5,1)
for me in ('terminal-green','career-moss'):
    for o in ('hardware-copper','web-coral','security-navy','code-graphite','terminal-green','career-moss'):
        if o==me: continue
        A=T[me];B=T[o]
        print(me,'vs',o,'bg',dE(A['bg'],B['bg']),'minacc',min(dE(x,y) for x in (A['accent'],A['accent2']) for y in (B['accent'],B['accent2'])))
