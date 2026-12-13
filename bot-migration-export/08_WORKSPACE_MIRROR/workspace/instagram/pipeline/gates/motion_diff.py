"""soft_motion_set_differs_prev (Waqas via tech expert 2026-10-31 21:36 PKT). WARN-only.
usage: python3 motion_diff.py REEL_DIR [--date YYYY-MM-DD] [--props PATH]  -> one JSON line {pass, info, me, prev}
A Reel must not reuse the PREVIOUS Reel's motion set (sorted distinct motions[].type + 'slicezoom' if any `tr`), nor the same-day other slot's.
Reel order = same sources as theme_diff.py (calendar-v2-progress.json history/prebuilt + PUBLISHED.json)."""
import sys, os, json, re
ROOT = '/workspace/instagram'; D = os.path.abspath(sys.argv[1])
DATE = sys.argv[sys.argv.index('--date') + 1] if '--date' in sys.argv else None
PP = sys.argv[sys.argv.index('--props') + 1] if '--props' in sys.argv else D + '/work/props.json'
def mset(p):
    if not os.path.exists(p): return None
    s = json.load(open(p)); its = s.get('blocks', []) + s.get('motions', [])
    return sorted({m.get('type') for m in s.get('motions', [])} | ({'slicezoom'} if any(x.get('tr') for x in its) else set()))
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
items = sorted(seq.items()); mine = [k for k, v in items if os.path.abspath(v) == D]
cur = mine[-1] if mine else ((DATE or '9999-99-99'), '')
# previous Reel that HAS a motion set (older Reels predate the toolkit and are skipped) + same-day other slot
prev = next(((k, v) for k, v in reversed(items) if k < cur and os.path.abspath(v) != D and mset(v + '/work/props.json')), None)
same = [(k, v) for k, v in items if k[0] == cur[0] and k != cur and os.path.abspath(v) != D]
me = mset(PP) or []; bad = []; cmp = []
for k, v in ([prev] if prev else []) + [x for x in same if x != prev]:
    o = mset(v + '/work/props.json') or []; cmp.append({'key': list(k), 'dir': os.path.relpath(v, ROOT), 'motions': o})
    if me and o == me: bad.append(f"same motion set as {os.path.relpath(v, ROOT)} {o}")
print(json.dumps({'pass': bool(me) and not bad, 'me': me, 'prev': cmp, 'info': '; '.join(bad) or (f'motions={me} differ from {[c["dir"] for c in cmp] or "no earlier toolkit Reel"}' if me else 'no motions')}))
