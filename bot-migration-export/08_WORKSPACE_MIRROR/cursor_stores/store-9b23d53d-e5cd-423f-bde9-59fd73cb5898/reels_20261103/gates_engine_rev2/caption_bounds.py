"""2026-11-01 18:51 PKT (tech expert REVISE): measure the REAL caption boxes in the rendered mp4 (pixels, so glow + scale-up
NOTE: rows need >150 differing px (background dot grid ignored).
+ slide are included). Top caption band = y 150..515, bottom caption band = y 1465..1920 (content cards live in 515..1465).
A pixel counts as caption if it differs from the frame's background colour by > THR (glow included). Pass: top >= 285, bottom <= 1635.
Writes out/caption_bounds.json and out/caption_box_grab.png (safe box green, measured caption boxes magenta, worst frame)."""
import sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw
D = sys.argv[1]; V = D + '/out/reel.mp4'; P = json.load(open(D + '/work/props.json')); dur = P.get('dur'); THR = 14; FPS = 10
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', V, '-t', str(dur), '-vf', f'fps={FPS},format=rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
worst = {'top': (9999, 0, None), 'bot': (0, 0, None)}; tops = []; bots = []
for i, f in enumerate(F):
    # 2026-11-02 PKT: per-row background from the side margins (x 0..30, 1050..1080; never caption) so vertical GRADIENT themes
    # (ai-purple) are not read as caption pixels; flat themes give the same result as the old single bottom-band median.
    bg = np.median(np.concatenate([f[:, 0:30], f[:, 1050:1080]], axis=1), axis=1)[:, None, :]
    d = np.abs(f.astype(np.int16) - bg).max(axis=2) > THR
    tb = d[150:515, 40:1040]; bb = d[1465:1920, 0:1080]
    ty = np.where(tb.sum(axis=1) > 150)[0]; by = np.where(bb.sum(axis=1) > 150)[0]
    if len(ty):
        y = 150 + ty[0]; xs = np.where(tb[ty[0]:ty[-1] + 1].sum(axis=0) > 3)[0]; tops.append(y)
        if y < worst['top'][0]: worst['top'] = (y, i, (40 + xs[0], y, 40 + xs[-1], 150 + ty[-1]))
    if len(by):
        y = 1465 + by[-1]; xs = np.where(bb[by[0]:by[-1] + 1].sum(axis=0) > 3)[0]; bots.append(y)
        if y > worst['bot'][0]: worst['bot'] = (y, i, (xs[0], 1465 + by[0], xs[-1], y))
top = worst['top'][0]; bot = worst['bot'][0]; ok = top >= 285 and bot <= 1635
fi = worst['bot'][1]; im = Image.fromarray(F[fi].copy()); dr = ImageDraw.Draw(im)
dr.rectangle((40, 285, 940, 1635), outline=(0, 255, 0), width=5)
for k in ('top', 'bot'):
    if worst[k][2]: dr.rectangle(tuple(int(v) for v in worst[k][2]), outline=(255, 0, 255), width=4)
dr.text((50, 1645), f'caption box bottom max y={bot} (limit 1635) | top caption min y={top} (limit 285) | frame t={fi / FPS:.1f}s', fill=(255, 255, 255))
im.save(D + '/out/caption_box_grab.png')
r = {'pass': bool(ok), 'top_min_y': int(top), 'bottom_max_y': int(bot), 'worst_bottom_t': fi / FPS, 'worst_top_t': worst['top'][1] / FPS, 'frames': len(F), 'thr': THR, 'grab': D + '/out/caption_box_grab.png'}
json.dump(r, open(D + '/out/caption_bounds.json', 'w'), indent=1); print(json.dumps(r))
