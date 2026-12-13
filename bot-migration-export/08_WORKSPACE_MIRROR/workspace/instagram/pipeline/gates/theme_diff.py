"""soft_theme_differs_prev3 (Waqas via tech expert 2026-10-31 19:40 PKT). WARN-only soft gate.
usage: python3 theme_diff.py REEL_DIR [--date YYYY-MM-DD]  -> prints one JSON line {pass, info, ...}
Compares this Reel's theme (props.theme id/colours + mean bg sampled from the mp4 margin outside the SAFE box)
against the previous 3 published/prebuilt Reels (calendar-v2-progress.json history, PUBLISHED.json) and the
same-day other-slot Reel. Fails (warn) if same theme id, or bg / accent deltaE76 < 20."""
import sys, os, json, re, subprocess, numpy as np
ROOT = '/workspace/instagram'; TH = 20.0
D = os.path.abspath(sys.argv[1]); DATE = sys.argv[sys.argv.index('--date') + 1] if '--date' in sys.argv else None
def lab(h):
    h = h.lstrip('#'); c = np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    xyz = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]) @ c / np.array([0.95047, 1, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])
dE = lambda a, b: float(np.linalg.norm(lab(a) - lab(b)))
def sample_bg(mp4):
    if not os.path.exists(mp4): return None
    out = []
    for t in (1.0, 6.0, 15.0):
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(t), '-i', mp4, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        if len(raw) != 1080 * 1920 * 3: continue
        f = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
        out.append(np.median(np.concatenate([f[300:1600, 0:30].reshape(-1, 3), f[300:1600, 1050:1080].reshape(-1, 3)]), 0))
    if not out: return None
    m = np.median(out, 0); return '#%02X%02X%02X' % tuple(int(x) for x in m)
def info(d):
    p = os.path.join(d, 'work/props.json'); th = json.load(open(p)).get('theme', {}) if os.path.exists(p) else {}
    if isinstance(th, str): th = {'id': th}
    bgs = sample_bg(os.path.join(d, 'out/reel.mp4'))
    base = th.get('bgBase') or (th.get('bg') if str(th.get('bg', '')).startswith('#') else None) or bgs
    return {'dir': os.path.relpath(d, ROOT), 'id': th.get('id'), 'bg': base, 'bg_sampled': bgs, 'accent': th.get('accent'), 'accent2': th.get('accent2')}
# ordered list of (date, slot, reel_dir) from calendar history + PUBLISHED.json
seq = {}
_c = json.load(open(ROOT + '/calendar-v2-progress.json')); cal = {**(_c.get('history') or {}), **(_c.get('prebuilt') or {})}
for dt, e in (cal.items() if isinstance(cal, dict) else []):
    if not isinstance(e, dict): continue
    for key in ('review_pack', 'cover', 'approve', 'caption'):
        for slot, path in (e.get(key) or {}).items() if isinstance(e.get(key), dict) else []:
            m = re.match(r'(reels/[^/]+)', str(path))
            if m: seq.setdefault((dt, slot), ROOT + '/' + m.group(1))
for r in json.load(open(ROOT + '/PUBLISHED.json')).get('records', []):
    if r.get('slug') and os.path.isdir(f"{ROOT}/reels/{r['slug']}"): seq.setdefault((r['date'], r.get('slot', '')), f"{ROOT}/reels/{r['slug']}")
items = sorted(seq.items())
mine = [k for k, v in items if os.path.abspath(v) == D]
cur = mine[-1] if mine else ((DATE or '9999-99-99'), '')
before = [(k, v) for k, v in items if k < cur and os.path.abspath(v) != D]
prev = []
for k, v in reversed(before):
    if v not in [x[1] for x in prev]: prev.append((k, v))
    if len(prev) == 3: break
same = [(k, v) for k, v in items if k[0] == cur[0] and k != cur and os.path.abspath(v) != D]
me = info(D); res = []; bad = []
for k, v in prev + [x for x in same if x not in prev]:
    o = info(v); why = []
    if me['id'] and o['id'] and me['id'] == o['id']: why.append('same theme id')
    if me['bg'] and o['bg']:
        d = dE(me['bg'], o['bg']); why += [f'bg dE={d:.1f}<{TH}'] if d < TH else []
    else: d = None
    da = min([dE(a, b) for a in (me['accent'], me['accent2']) for b in (o['accent'], o['accent2']) if a and b] or [999])
    if me['accent'] and o['accent'] and dE(me['accent'], o['accent']) < TH: why.append(f'accent dE={dE(me["accent"], o["accent"]):.1f}<{TH}')
    res.append({'when': f'{k[0]} {k[1]}', 'other': o['dir'], 'other_id': o['id'], 'bg_dE': None if d is None else round(d, 1), 'min_accent_dE': round(da, 1), 'same_day': k[0] == cur[0], 'issues': why})
    if why: bad.append(f"{o['dir']}: {', '.join(why)}")
print(json.dumps({'pass': not bad and bool(res), 'me': me, 'compared': res, 'info': ('; '.join(bad) if bad else f'differs from {len(res)} Reels (dE>={TH})') if res else 'no previous Reels found'}))
