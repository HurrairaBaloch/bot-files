"""2026-11-03 (tech expert REVISE): bottom word captions must NOT show unspoken words (no greyed preview).
usage: python3 caption_preview.py REEL_DIR [VIDEO]  -> prints JSON {pass, info}; exit 1 on FAIL.
For every caption chunk (same chunking as Reel.tsx) with >=2 words, compares the inked width of the caption row
just after the first word is spoken (before word 2) with the width once the whole chunk is spoken. If unspoken
words render (opacity>0), the early row is already ~full width -> FAIL."""
import sys, json, re, subprocess, numpy as np
D = sys.argv[1]; V = sys.argv[2] if len(sys.argv) > 2 else D + '/out/reel.mp4'
P = json.load(open(D + '/work/props.json')); W = P['words']; dur = P['dur']
ch = []; cur = []
for i, w in enumerate(W):
    cur.append(i)
    nxt = W[i + 1][2] if i + 1 < len(W) else ''
    if len(cur) >= 4 or (re.search(r'[.,?!]$', w[2]) and not (re.match(r'^\d+,$', w[2]) and re.match(r'^\d', nxt))): ch.append(cur); cur = []
if cur: ch.append(cur)
def frame(t):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{t:.3f}', '-i', V, '-frames:v', '1', '-vf', 'format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080).astype(np.int16)
def width(f):
    band = f[1440:1600, 40:1040]; bg = np.median(np.concatenate([f[1440:1600, 0:30], f[1440:1600, 1050:1080]], 1), 1)[:, None]
    cols = np.where((np.abs(band - bg) > 30).sum(0) > 3)[0]
    return 0 if len(cols) == 0 else int(cols[-1] - cols[0])
bad = []; n = 0
for gi, g in enumerate(ch):
    if len(g) < 2 or W[g[-1]][1] > dur: continue
    t1 = W[g[0]][0] + 0.22; t2 = W[g[1]][0]
    if t2 - t1 < 0.06: t1 = (W[g[0]][0] + t2) / 2
    if t1 >= t2 - 0.03: continue
    te = min(W[g[-1]][0] + 0.3, (W[ch[gi + 1][0]][0] - 0.12) if gi + 1 < len(ch) else 1e9)
    a, b = width(frame(t1)), width(frame(te)); n += 1
    if b > 0 and a > 0.8 * b: bad.append(f'{W[g[0]][0]:.2f}s "{" ".join(W[i][2] for i in g)}" early={a}px full={b}px')
ok = not bad and n > 0
print(json.dumps({'pass': ok, 'info': f'chunks={n} preview_fail={len(bad)} ' + '; '.join(bad[:6])}))
sys.exit(0 if ok else 1)
