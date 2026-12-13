"""Safe-zone gate (Waqas 2026-10-30 14:21 PKT). usage: python3 safe_zone.py VIDEO.mp4 [OUT_DIR]
Samples frames (fps=2 + last 3s at 4fps), estimates the background colour per frame, and FAILS if any non-background
content sits outside the safe box (4:5 feed crop y 285..1635, x 40..940 = clear of IG right action icons).
Writes OUT_DIR/safe_zone_overlay.png (worst frame, or final-map frame if clean, with the box + red violations)
and OUT_DIR/end_card.png (frame 1.1s before the end: red SUBSCRIBE + logo). Prints JSON; exit 0 pass / 1 fail."""
import sys, os, json, subprocess, numpy as np
from PIL import Image, ImageDraw
X0, Y0, X1, Y1 = 40, 285, 940, 1635; THR = 48; MAXPX = 400  # >400 strong-diff px outside box = fail
V = sys.argv[1]; O = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(V)); os.makedirs(O, exist_ok=True)
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V],capture_output=True,text=True).stdout)
def grab(ts):
    raw = subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{ts:.3f}','-i',V,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920,1080,3) if len(raw) == 1920*1080*3 else None
ts = sorted(set([round(x*0.5,2) for x in range(int(dur*2))] + [round(dur-3+x*0.25,2) for x in range(12)]))
outmask = np.ones((1920,1080), bool); outmask[Y0:Y1, X0:X1] = False
worst = (0, None, None, None); res = []
for t in ts:
    f = grab(t)
    if f is None: continue
    edge = np.concatenate([f[:40].reshape(-1,3), f[-40:].reshape(-1,3), f[:, -30:].reshape(-1,3)])
    bg = np.median(edge, 0)
    bad = (np.abs(f.astype(int) - bg).max(2) > THR) & outmask
    n = int(bad.sum()); res.append((t, n))
    if n > worst[0] or worst[1] is None: worst = (n, t, f, bad)
fails = [(t, n) for t, n in res if n > MAXPX]
n, t, f, bad = worst
if not fails:  # show the final zoom-out map (just before the end card) when clean
    t = max(0, dur - 2.4); f = grab(t); bad = np.zeros((1920,1080), bool)
im = Image.fromarray(f.copy()); a = np.array(im); a[bad] = [255, 0, 0]; im = Image.fromarray(a)
sh = Image.new('RGBA', im.size, (0,0,0,0)); d = ImageDraw.Draw(sh)
for r in [(0,0,1080,Y0),(0,Y1,1080,1920),(0,Y0,X0,Y1),(X1,Y0,1080,Y1)]: d.rectangle(r, fill=(255,0,0,55))
im = Image.alpha_composite(im.convert('RGBA'), sh); d = ImageDraw.Draw(im)
d.rectangle((X0,Y0,X1-1,Y1-1), outline=(0,200,0,255), width=6)
d.text((X0+10, Y0-40), f'SAFE 4:5 + icons  t={t:.2f}s  outside_px={int(bad.sum())}  {"PASS" if not fails else "FAIL"}', fill=(0,0,0,255))
im.convert('RGB').save(O + '/safe_zone_overlay.png')
ec = grab(max(0, dur - 1.1)); Image.fromarray(ec).save(O + '/end_card.png')
out = {'pass': not fails, 'samples': len(res), 'fail_frames': fails[:15], 'max_outside_px': max(x for _, x in res), 'overlay': O + '/safe_zone_overlay.png', 'end_card': O + '/end_card.png'}
print(json.dumps(out)); sys.exit(0 if out['pass'] else 1)
