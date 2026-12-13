"""Default Reel gates. usage: python3 checks.py REEL_DIR
REEL_DIR needs out/reel.mp4, onscreen.json {frame0:[...], payoff:{t:sec,text:..}, all:[...]}, script.json, out/caption_seo.txt"""
import sys,re,json,subprocess,numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0]); from tech_terms import TECH,MIS
D=sys.argv[1]; V=D+'/out/reel.mp4'; M=json.load(open(D+'/onscreen.json')); R={}
def frames(vf): 
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',V,'-vf',vf+',format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,1920,1080)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V],capture_output=True,text=True).stdout)
R['duration_35_55']=(35<=dur<=55, f'{dur:.1f}s')
# lit(): theme-aware (2026-10-31 themes): old 'brighter than near-black' metric OR content that differs from the frame's own
# background (median of the margin outside SAFE) by >12 grey levels (cards count), so dark navy/graphite themes are not read as empty.
def lit(f):
    a=(f[400:1600]>40).mean(); bg=np.median(np.concatenate([f[300:1600,0:30].ravel(),f[300:1600,1050:1080].ravel()]))
    b=(np.abs(f[400:1600].astype(np.int16)-int(bg))>12).mean(); return max(a if bg<=40 else 0, b) if bg<=40 else a
f0=frames('select=eq(n\\,0)')[0]; lit0=lit(f0); t0=' '.join(M['frame0']).lower()
named=[v for k,v in TECH.items() if re.search(r'(?<![a-z])'+re.escape(k)+r'(?![a-z])',t0)]
broken=M.get('frame0_broken_output','')
R['first_frame_check']=(bool(named) and bool(broken) and lit0>=0.04, f'tech={named} broken_output={broken!r} lit={lit0*100:.1f}% (manifest+pixels; no OCR on box)')
txt=' '.join([json.dumps(M)]+[open(D+p).read() for p in ['/script.json','/out/caption_seo.txt']]).lower()
bad=[f'{k}->{v}' for k,v in MIS.items() if re.search(r'(?<![a-z])'+re.escape(k)+r'(?![a-z])',txt)]
R['tech_spelling']=(not bad, bad or 'clean')
# dark themes: a title + caption-only frame is ~0.8% content (thin text on a flat bg), so the empty floor is 0.6% there
fr=frames('fps=2'); p=[lit(f) for f in fr]; _dk=[np.median(f[300:1600,0:30])<=40 for f in fr]; e=[i/2 for i,x in enumerate(p) if x<(0.006 if _dk[i] else 0.02)]
R['empty_frame_check']=(not e, f'samples={len(p)} min_lit={min(p)*100:.2f}% empty_at={e}')
pt=M.get('payoff',{}).get('t',99); R['early_payoff_6s']=(pt<=6, f"payoff '{M.get('payoff',{}).get('text')}' at {pt}s")
# 48h review 2026-10-22: FB avg watch ~1.7s on every Reel, so the first spoken sentence must BE the problem, short.
_h=next((x.get('text','') for x in json.load(open(D+'/script.json')) if x.get('id')=='hook'),'')
_s1=re.split(r'(?<=[.?!])\s+',_h.strip())[0] if _h.strip() else ''
_w=len(re.findall(r"[A-Za-z0-9'()*]+",_s1)); _title=bool(re.search(r'explained(\s+in\s+plain\s+english)?[.!]?$|^every\s+\w+(\s+\w+)?\s+explained',_s1,re.I))
R['spoken_hook_problem_first']=(bool(_s1) and _w<=10 and not _title, f'first spoken sentence={_s1!r} words={_w} title_only={_title} (title goes on the tile; speak the broken result first, <=10 words)')
# Waqas 2026-10-30 14:21 PKT: safe area + end card gates (grabs saved to out/ for the review pack)
_sz=subprocess.run(['python3',__file__.rsplit('/',1)[0]+'/safe_zone.py',V,D+'/out'],capture_output=True,text=True); _j=json.loads((_sz.stdout.strip().splitlines() or ['{}'])[-1] or '{}')
R['safe_zone_4x5_icons']=(bool(_j.get('pass')), f"max_outside_px={_j.get('max_outside_px')} fail_frames={_j.get('fail_frames')} overlay={_j.get('overlay')}")
import os as _os; _pp=D+'/work/props.json'; _pr=json.load(open(_pp)) if _os.path.exists(_pp) else {}
R['end_card_logo_subscribe']=(bool(_pr) and _pr.get('endCard',True) is not False and dur>=_pr.get('dur',99)+1.5, f"props.dur={_pr.get('dur')} video={dur:.2f}s end_card_grab={_j.get('end_card')} (needs Remotion engine >=2026-10-30 safe build)")
# SOFT gates (Waqas via tech expert 2026-10-31 02:47 PKT presentation rules): WARN only, never block ALL_GATES. Reviewer checks them.
W={}
if _pr:
    _tc=[re.sub(r'[*]','',c[1]) for c in _pr.get('topCaptions',[])]; _wc=[len(c.split()) for c in _tc]
    W['soft_top_caption_4_7_words']=(bool(_tc) and all(4<=n<=7 for n in _wc), f'top captions word counts={_wc}' if _tc else 'no topCaptions in props (new Reels should use one 4-7 word top caption)')
    _cam=_pr.get('cam',[]); _moves=sum(1 for a,b in zip(_cam,_cam[1:]) if abs(a[1]-b[1])>1 or abs(a[2]-b[2])>1 or abs(a[3]-b[3])>1e-3)
    W['soft_no_camera_pan']=(bool(_pr.get('staticCam')) or _moves==0, f'staticCam={_pr.get("staticCam",False)} camera moves={_moves}')
    _ar=_pr.get('arrows',[]); _ats=sorted(a.get('at',0) for a in _ar); _flows=0; _last=-99
    for a in _ats:
        if a-_last>3: _flows+=1
        _last=a
    W['soft_arrow_flow_max_1']=(_flows<=1, f'arrows={len(_ar)} flows(clustered by >3s gap)={_flows}')
    _kinds=sorted({b.get('type') for b in _pr.get('blocks',[])})
    W['soft_patterns_2_4']=(2<=len(_kinds)+(1 if _ar else 0)<=4, f'pattern kinds={_kinds} + arrow_flow={bool(_ar)}')
    # Waqas via tech expert 2026-10-31 19:40 PKT: each topic a clearly different look vs previous 3 + same-day other slot
    _td=subprocess.run(['python3',__file__.rsplit('/',1)[0]+'/theme_diff.py',D]+(['--date',_pr['date']] if _pr.get('date') else []),capture_output=True,text=True)
    try: _tj=json.loads(_td.stdout.strip().splitlines()[-1]); json.dump(_tj,open(D+'/out/theme_diff.json','w'),indent=1)
    except Exception as _e: _tj={'pass':False,'info':f'theme_diff error {_e} {_td.stderr[-200:]}'}
    W['soft_theme_differs_prev3']=(bool(_tj.get('pass')), f"theme={(_tj.get('me') or {}).get('id')} {_tj.get('info')}")
    # Waqas via tech expert 2026-10-31 20:00 PKT: motion toolkit (engine/src/Motions.tsx) - 2-3 motions per Reel (slice/zoom `tr` counts as 'slicezoom')
    _mt=sorted({m.get('type') for m in _pr.get('motions',[])}|({'slicezoom'} if any(x.get('tr') for x in _pr.get('blocks',[])+_pr.get('motions',[])) else set()))
    W['soft_motions_2_3']=(2<=len(_mt)<=3, f'toolkit motions={_mt}')
    # Waqas via tech expert 2026-10-31 21:36 PKT: vary the motion set between videos (not the previous Reel's / same-day slot's set)
    _mdr=subprocess.run(['python3',__file__.rsplit('/',1)[0]+'/motion_diff.py',D]+(['--date',_pr['date']] if _pr.get('date') else []),capture_output=True,text=True)
    try: _mj=json.loads(_mdr.stdout.strip().splitlines()[-1])
    except Exception as _e: _mj={'pass':False,'info':f'motion_diff error {_e} {_mdr.stderr[-200:]}'}
    W['soft_motion_set_differs_prev']=(bool(_mj.get('pass')), _mj.get('info'))
    # dynamic top caption needs word timings (build.py words[]) so the caption reveals in sync with the voice
    W['soft_dynamic_top_caption']=(bool(_pr.get('topCaptions')) and len(_pr.get('words',[]))>0, f"topCaptions={len(_pr.get('topCaptions',[]))} word_timings={len(_pr.get('words',[]))}")
    # tech expert nit 2026-10-31: no visual hold > 3s (4fps mean abs frame diff)
    # 2026-11-01 REVISE: content area ONLY = item box y 515..1465 (top caption band 285..515 and bottom caption band 1465..1635 excluded),
    # so a change in the top/bottom captions alone no longer counts as a visual change
    _raw=subprocess.run(['ffmpeg','-loglevel','error','-i',V,'-t',str(_pr.get('dur',dur)),'-vf','fps=4,crop=900:950:40:515,scale=225:238,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    _g=np.frombuffer(_raw,np.uint8).reshape(-1,238,225) if _raw else None
    if _g is not None and len(_g)>1:
        # 2026-11-02 REVISE (tech expert, FB table 0:41-0:45 held ~4s but passed): the old test (mean abs diff < 0.15) let a faint
        # highlight fade (mean 0.47, max 29 grey levels, ~0% of pixels visibly changed) reset the static run. A step now counts as
        # visible change only if >=0.5% of content pixels change by >24 grey levels (a word/row/bar appearing, not a glow drifting).
        _d=[float((np.abs(_g[i].astype(np.int16)-_g[i-1])>24).mean()) for i in range(1,len(_g))]; _run=0; _mx=0; _at=0
        for i,x in enumerate(_d):
            _run=_run+1 if x<0.005 else 0
            if _run>_mx: _mx=_run; _at=(i+1-_run)/4
        W['soft_max_hold_3s']=(_mx/4<=3.0, f'longest static stretch={_mx/4:.2f}s from {_at:.2f}s')
for k,(g,i) in W.items(): print(f"{k}: {'PASS' if g else 'WARN'}  {i}")
try:
    _cb=json.loads(subprocess.run(['python3',__file__.rsplit('/',1)[0]+'/caption_bounds.py',D],capture_output=True,text=True).stdout.strip().splitlines()[-1])
    R['caption_box_in_safe']=(_cb['pass'], f"top caption min y={_cb['top_min_y']} (>=285), bottom caption box max y={_cb['bottom_max_y']} (<=1635) incl glow/scale, grab={_cb['grab']}")
except Exception as _e: R['caption_box_in_safe']=(False, f'caption_bounds error {_e}')
# 2026-11-03 tech expert REVISE: no greyed/dim preview of unspoken bottom-caption words
try:
    _cp=json.loads(subprocess.run(['python3',__file__.rsplit('/',1)[0]+'/caption_preview.py',D],capture_output=True,text=True).stdout.strip().splitlines()[-1])
    R['bottom_caption_no_unspoken_preview']=(_cp['pass'],_cp['info'])
except Exception as _e: R['bottom_caption_no_unspoken_preview']=(False, f'caption_preview error {_e}')
# Nov 7 CD revision: render-measured caption word/line/collision hard gate.
if _pr.get('captionLayoutGate'):
    _scan=subprocess.run(['node',__file__.rsplit('/',1)[0]+'/top_caption_scan.cjs',D],capture_output=True,text=True)
    _os.makedirs(D+'/out',exist_ok=True)
    open(D+'/out/caption_scan.log','w').write(_scan.stdout+'\n'+_scan.stderr)
    try:
        _sj=json.load(open(D+'/out/caption_scan.json')); _sr=_sj['captions']; _sp=sum(x['pass'] for x in _sr)
        R['top_caption_single_line_4_7_no_overlap']=(bool(_sj['pass']) and _scan.returncode==0, f"{_sp}/{len(_sr)} captions pass; opening rule={_sj.get('opening_title_rule')}; scan=out/caption_scan.json")
    except Exception as _e: R['top_caption_single_line_4_7_no_overlap']=(False, f'caption scan failed: {_e}; {_scan.stderr[-300:]}')
ok=all(v[0] for v in R.values())
for k,(g,i) in R.items(): print(f"{k}: {'PASS' if g else 'FAIL'}  {i}")
print('ALL_GATES:', 'PASS' if ok else 'FAIL'); json.dump({k:{'pass':bool(v[0]),'info':str(v[1])} for k,v in R.items()},open(D+'/out/gates.json','w'),indent=1)
if _pr: json.dump({k:{'pass':bool(v[0]),'info':str(v[1])} for k,v in W.items()},open(D+'/out/soft_gates.json','w'),indent=1)
sys.exit(0 if ok else 1)
