import glob,os
from PIL import Image
import numpy as np
def dhash(p,n=16):
    im=Image.open(p).convert('L').resize((n+1,n),Image.LANCZOS); a=np.asarray(im,dtype=int)
    return (a[:,1:]>a[:,:-1]).flatten()
def frame0(d):
    for f in ('frames/f_0s.png','frames/t0s.png','frames/t0.0s.png'):
        if os.path.exists(f'{d}/{f}'): return f'{d}/{f}'
def last(d):
    for f in ('frames/f_last.png','frames/last.png'):
        if os.path.exists(f'{d}/{f}'): return f'{d}/{f}'
dirs=sorted([d for d in glob.glob('[0-9][0-9]-*') if d[:2].isdigit() and 39<=int(d[:2])<=51])
for new in ('52-neon-linux-folders-plain-english','53-neon-5-ways-devs-use-ai'):
    out=[f'# frame dHash (16x16=256 bits) Hamming distance, {new} vs recent Shorts folders #39-#51 (+ each other); 0 = identical, under ~40 = near-duplicate']
    h0=dhash(frame0(new)); hl=dhash(last(new))
    others=dirs+[x for x in ('52-neon-linux-folders-plain-english','53-neon-5-ways-devs-use-ai') if x!=new]
    for d in others:
        f0=frame0(d); fl=last(d)
        a=int((h0!=dhash(f0)).sum()) if f0 else None
        b=int((hl!=dhash(fl)).sum()) if fl else None
        out.append(f'{d}: frame0 {a} | last {b}')
    open(f'{new}/evidence/similarity_framehash.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
