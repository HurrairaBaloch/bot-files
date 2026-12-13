"""Smooth-style Reel builder. usage: <kokoro venv python> build.py REEL_DIR [--tts]
REEL_DIR/script.json: [{id,text}]  REEL_DIR/spec_src.json: Spec with times as numbers or "@phrase[+/-off]" (first match after previous anchor not required).
Writes work/vo.wav (af_heart 0.85), work/words.json (script words with whisper times), work/props.json, engine/public/<slug>.wav"""
import json, sys, re, difflib, os, shutil, numpy as np, soundfile as sf
D = os.path.abspath(sys.argv[1]); slug = os.path.basename(D); os.makedirs(D + '/work', exist_ok=True)
ENG = "/workspace/scratch/revise72_73/engine"
sc = json.load(open(D + '/script.json'))
GAP, LEAD = 0.35, 0.15
if '--tts' in sys.argv or not os.path.exists(D + '/work/seg0.wav'):
    from kokoro_onnx import Kokoro
    M = '/workspace/ai_venvs/models/kokoro/'; k = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin')
    for i, s in enumerate(sc):
        a, sr = k.create(s.get('tts', s['text']), voice='af_heart', speed=0.85, lang='en-us'); sf.write(f'{D}/work/seg{i}.wav', a, sr)
segw = [sf.read(f'{D}/work/seg{i}.wav') for i in range(len(sc))]; sr = segw[0][1]
parts = [np.zeros(int(sr * LEAD))]
for a, _ in segw: parts += [a, np.zeros(int(sr * GAP))]
sf.write(D + '/work/vo.wav', np.concatenate(parts).astype(np.float32), sr)
# 2026-11-01: --keep-words reuses work/words.json (same seg wavs, no --tts) instead of re-running nondeterministic whisper
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
if '--keep-words' in sys.argv and os.path.exists(D + '/work/words.json') and '--tts' not in sys.argv:
    _wj = json.load(open(D + '/work/words.json')); words = _wj['words']; match = _wj['match']; toks = [w for s in sc for w in s['text'].split()]
    assert [w[2] for w in words] == toks, 'words.json does not match script'
else:
    from faster_whisper import WhisperModel
    wm = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=8)
    norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
    words = []; toks = []; off = LEAD; nm = 0
    for i, s in enumerate(sc):
        st = s['text'].split(); toks += st; L = len(segw[i][0]) / sr
        segs, _ = wm.transcribe(f'{D}/work/seg{i}.wav', word_timestamps=True, language='en', beam_size=5, condition_on_previous_text=False)
        heard = [(w.word.strip(), w.start, w.end) for g in segs for w in g.words]
        sm = difflib.SequenceMatcher(None, [norm(x) for x in st], [norm(h[0]) for h in heard], autojunk=False); tm = [None] * len(st)
        for b in sm.get_matching_blocks():
            for j in range(b.size): tm[b.a + j] = (heard[b.b + j][1], heard[b.b + j][2])
        nm += sum(x is not None for x in tm); print('seg', i, sum(x is not None for x in tm), '/', len(st), file=sys.stderr)
        if sum(x is not None for x in tm) < len(st) * 0.5:  # fallback: spread by chars
            tot = sum(len(w) + 1 for w in st); c = 0; tm = []
            for w in st: tm.append((L * c / tot, L * (c + len(w)) / tot)); c += len(w) + 1
        for j in range(len(st)):
            if tm[j] is None:
                p = next((tm[q] for q in range(j - 1, -1, -1) if tm[q]), (0, 0)); n = next((tm[q] for q in range(j + 1, len(st)) if tm[q]), (L, L))
                tm[j] = (p[1], max(p[1] + 0.05, n[0]))
        words += [[round(a + off, 2), round(b + off, 2), w] for w, (a, b) in zip(st, tm)]
        off += L + GAP
    match = nm / len(toks)
    json.dump({'words': words, 'match': match}, open(D + '/work/words.json', 'w'), indent=0)
dur = sf.info(D + '/work/vo.wav').duration
low = [norm(w) for w in toks]
def res(v):
    if not (isinstance(v, str) and v.startswith('@')): return v
    m = re.match(r'@(.+?)([+-][0-9.]+)?$', v); ph = [norm(x) for x in m.group(1).split()]; off = float(m.group(2) or 0)
    for i in range(len(low)):
        if low[i:i + len(ph)] == ph: return round(words[i][0] + off, 2)
    raise SystemExit('anchor not found: ' + v)
def walk(o):
    if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
    if isinstance(o, list): return [walk(v) for v in o]
    return res(o)
_src = json.load(open(D + '/spec_src.json'))
spec = walk(_src)
# 2026-10-31 motion toolkit: inner cue times given as "@phrase" anchors (swapAt/hlAt/startAt) are made relative to the item's `at`
# (the engine reads them relative). Numeric values are left as written (already relative). fix_blocks.py is no longer needed.
for _k in ('blocks', 'motions'):
    for _s, _b in zip(_src.get(_k, []), spec.get(_k, [])):
        for _f in ('swapAt', 'hlAt', 'startAt', 'popAt', 'deqAt', 'keyAt', 'revealAt', 'hiAt', 'labelAt', 'capAt', 'noteAt', 'subAt', 'sub2At', 'start', 'diagramAt', 'footerAt', 'strikePasswordAt'):  # 2026-11-07: + terminal/quiz format cues
            if isinstance(_s.get(_f), str) and _s[_f].startswith('@'): _b[_f] = round(_b[_f] - _b['at'], 2)
        for _rs, _rb in [(x, y) for _n in ('reqs', 'lines', 'labels', 'nodes', 'cols', 'bars', 'notes', 'options') for x, y in zip(_s.get(_n, []), _b.get(_n, []))]:  # cache reqs + drawgraph + termfull notes (2026-11-07)
            if isinstance(_rs, dict) and isinstance(_rs.get('at'), str) and _rs['at'].startswith('@'): _rb['at'] = round(_rb['at'] - _b['at'], 2)
# 2026-10-31 19:40 PKT topic theme library: spec_src "themeId": "<id>" (or "theme": "<id>") -> full theme from engine/src/themes.json
_tid = spec.get('themeId') or (spec['theme'] if isinstance(spec.get('theme'), str) else None)
if _tid:
    _lib = json.load(open(ENG + '/src/themes.json')); _t = dict(_lib[_tid]); _t.pop('cats', None); _t['id'] = _tid
    if isinstance(spec.get('theme'), dict): _t.update({k: v for k, v in spec['theme'].items() if k not in ('bg', 'bgBase')})
    spec['theme'] = _t; spec['themeId'] = _tid
if spec.get('formatId') == 'terminal': spec['theme'].update(bg='#091018', bgBase='#091018', ink='#E8EEF4', sub='#9DB3C0')
spec.update(words=words, dur=round(dur + 0.6, 2), audio=slug + '.wav')
json.dump(spec, open(D + '/work/props.json', 'w'))
# 2026-10-31 21:36 PKT (Waqas via tech expert): motion VARIETY - never reuse the previous Reel's motion set (soft, warns at build time)
import subprocess as _sp
_md = _sp.run(['python3', '/workspace/instagram/pipeline/gates/motion_diff.py', D] + (['--date', spec['date']] if spec.get('date') else []), capture_output=True, text=True)
try:
    _mj = json.loads(_md.stdout.strip().splitlines()[-1]); print(('MOTION_VARIETY: PASS ' if _mj['pass'] else 'MOTION_VARIETY: WARN ') + _mj['info'], file=sys.stderr)
except Exception as _e: print('MOTION_VARIETY: ERROR', _e, _md.stderr[-300:], file=sys.stderr)
shutil.copy(D + '/work/vo.wav', f'{ENG}/public/{slug}.wav')
print(json.dumps({'vo_dur': round(dur, 2), 'reel_dur': spec['dur'], 'words': len(toks), 'match': round(match, 3)}))
