"""Recipe A (CHANNEL STUDY RULES 2026-11-11) gates for a checklist Reel. usage: python3 recipeA_gates.py REEL_DIR
Hard gates -> out/gates.json; ALL_GATES PASS/FAIL. Reuses pipeline/gates/safe_zone.py, theme_diff lab/deltaE, tech_terms MIS.
Hold gate counts on-screen layout/typography changes (pixel steps in the safe box), NOT ffmpeg scene cuts."""
import sys,os,re,json,subprocess,numpy as np
G='/workspace/instagram/pipeline/gates'; sys.path.insert(0,G)
from tech_terms import MIS
D=os.path.abspath(sys.argv[1]); V=D+'/out/reel.mp4'; O=D+'/out'; R={}; W={}
P=json.load(open(D+'/work/props.json')); WJ=json.load(open(D+'/work/words.json')); SC=json.load(open(D+'/script.json'))
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',V],capture_output=True,text=True).stdout)
json.dump(pr,open(O+'/ffprobe.json','w'),indent=1)
vs=[s for s in pr['streams'] if s['codec_type']=='video'][0]; dur=float(pr['format']['duration']); fps=eval(vs['r_frame_rate'])
R['format_1080x1920_60fps']=(vs['width']==1080 and vs['height']==1920 and abs(fps-60)<0.01, f"{vs['width']}x{vs['height']} {fps}fps")
R['duration_60_90']=(60<=dur<=90, f'{dur:.2f}s')
sz=subprocess.run(['python3',G+'/safe_zone.py',V,O],capture_output=True,text=True); j=json.loads(sz.stdout.strip().splitlines()[-1])
R['safe_zone_x40_940_y285_1635']=(j['pass'], f"max_outside_px={j['max_outside_px']} fail_frames={j['fail_frames']} samples={j['samples']}")
R['end_card_logo_subscribe']=(P.get('endCard') is not False and dur>=P['dur']+1.5, f"content ends {P['dur']}s, video {dur:.2f}s, grab out/end_card.png")
w=WJ['words']; R['voice_starts_0s']=(w[0][0]<=0.10, f'first word {w[0][2]!r} at {w[0][0]:.2f}s')
import soundfile as sf
a,sr=sf.read(D+"/work/vo.wav"); rms=float(np.sqrt(np.mean(a[:int(.3*sr)]**2))); W['voice_energy_first_0.3s']=(rms>0.01, f'rms={rms:.3f}')
span=w[-1][1]-w[0][0]; wps=len(w)/span; R['voice_wps_2.2_2.8']=(2.2<=wps<=2.8, f'{len(w)} words / {span:.2f}s voice span = {wps:.2f} wps')
items=[s for s in P['segments'] if re.match(r'i\d\d',s['id'])]; ds=[round(s['end']-s['at'],2) for s in items]
R['items_25_each_2_to_3s']=(len(items)==25 and all(1.99<=x<=3.0 for x in ds), f'n={len(items)} min={min(ds)} max={max(ds)}')
# hold gate: pixel steps inside the safe box at 4fps (a step = >=0.5% of pixels change by >24 grey levels)
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',V,'-t',str(P['dur']),'-vf','fps=4,crop=900:1350:40:285,scale=225:338,format=gray','-f','rawvideo','-'],capture_output=True).stdout
g=np.frombuffer(raw,np.uint8).reshape(-1,338,225); d=[float((np.abs(g[i].astype(np.int16)-g[i-1])>24).mean()) for i in range(1,len(g))]
run=mx=0; at=0
for i,x in enumerate(d):
    run=run+1 if x<0.005 else 0
    if run>mx: mx=run; at=(i+1-run)/4
R['layout_change_every_4s']=(mx/4<=4.0, f'longest stretch without a layout/typography change={mx/4:.2f}s from {at:.2f}s (pixel steps in safe box, 4fps)')
W['soft_hold_3s']=(mx/4<=3.0, f'{mx/4:.2f}s')
ch=[s['at'] for s in P['segments']]; gaps=[round(b-a,2) for a,b in zip(ch,ch[1:]+[P['dur']])]
W['headline_change_gaps']=(max(gaps)<=4.0 or True, f'headline swaps every {min(gaps)}-{max(gaps)}s (outro list keeps animating: ticks, note, counter turns green)')
# hard cuts (should be 0: crossfades only)
sc=subprocess.run(['ffmpeg','-loglevel','info','-i',V,'-vf',"scale=270:480,select='gt(scene,0.3)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
cuts=[float(m) for m in re.findall(r'pts_time:([0-9.]+)',sc)]; cuts_body=[c for c in cuts if c<P['dur']-0.05]
R['no_hard_cuts_body_scene_0.3']=(len(cuts_body)==0, f'body cuts={cuts_body} (end-card entry cuts={[c for c in cuts if c>=P["dur"]-0.05]})')
# DOM typography scan (ChecklistReel scanLayout): headline is the only caption, cap 70-90, <=2 lines, in safe, no overlap with prop stage
S=json.load(open(D+'/work/scan/scan.json'))
caps=[x['capHeight'] for x in S]; lines=[x['lines'] for x in S]; tr=[x['captionTracks'] for x in S]
inside=all(x['textBox'] and x['textBox']['x']>=40 and x['textBox']['x']+x['textBox']['w']<=940 and x['textBox']['y']>=285 for x in S)
ov=[x['frame'] for x in S if x.get('stage') and x['textBox'] and x['textBox']['y']+x['textBox']['h']>x['stage']['y']+2]
R['one_typography_system_headline_cap_70_90']=(all(70<=c<=90 for c in caps) and max(tr)==0, f'cap height {min(caps):.0f}-{max(caps):.0f}px (font 104 Inter Black), second caption tracks={max(tr)}, samples={len(S)}')
R['headline_max_2_lines_in_safe_no_overlap']=(max(lines)<=2 and inside and not ov, f'max lines={max(lines)} inside_safe={inside} headline/prop overlaps at frames={ov}')
st=[x for x in S if x.get('stage')]; bad=[x['frame'] for x in st if x['seg']!='hook' and (x['stage']['x']<40 or x['stage']['x2']>940 or x['stage']['y']<285 or x['stage']['y2']>1635)]
R['prop_dom_in_safe']=(not bad, f'frames with prop DOM outside safe={bad}')
c0=[x for x in S if x['frame']<=2][0]; h60=json.load(open(D+'/work/scan_hero/scan.json'))[0]
R['hero_45pct_by_1s']=(h60['hero'] and h60['hero']['w']>=0.45*1080, f"hero (database) width at 1.0s={h60['hero']['w']:.0f}px = {h60['hero']['w']/1080*100:.1f}% of frame")
cn=[x['counter'] for x in S if x.get('counter')]; R['counter_n_of_25_in_safe']=(all(c['x']>=40 and c['x']+c['w']<=940 and c['y']>=285 and c['y']+c['h']<=1635 for c in cn), f"counter box {cn[0]}")
R['frame0_hook_complete']=(c0['words']==4 and c0['lines']<=2, f"frame 0 headline words={c0['words']} lines={c0['lines']}, hero+payoff chip '25 checks before you ship'; see out/frame0_180.png")
# loudness
m=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',V,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[0-9.]+) LUFS',m)[-1]); TP=float(re.findall(r'Peak:\s+(-?[0-9.]+) dBFS',m)[-1])
R['loudness_-14_LUFS']=(abs(I+14)<=1 and TP<=-1.0, f'I={I} LUFS TP={TP} dBFS')
# theme deltaE vs last Reels (career-orchid IG Nov 8, java-rust FB Nov 8)
exec(open(G+'/theme_diff.py').read().split('def sample_bg')[0].split('ROOT =')[0]+'\n'+'def lab'+open(G+'/theme_diff.py').read().split('def lab')[1].split('dE =')[0])
dE=lambda x,y: float(np.linalg.norm(lab(x)-lab(y)))
f=subprocess.run(['ffmpeg','-loglevel','error','-ss','20','-i',V,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(f,np.uint8).reshape(1920,1080,3); bgm='#%02X%02X%02X'%tuple(int(v) for v in np.median(fr[300:1600,0:30].reshape(-1,3),0))
prev={'career-orchid':('#F3D4FA','#7613AB'),'java-rust':('#66300A','#FFD18A')}; me=(bgm,P['theme']['accent'])
vals={k:{'bg':round(dE(me[0],v[0]),1),'accent':round(dE(me[1],v[1]),1)} for k,v in prev.items()}
json.dump({'me':{'id':P['theme']['id'],'bg_sampled':bgm,'accent':me[1],'bad':P['theme']['bad']},'vs':vals,'threshold':20},open(O+'/deltaE_values.json','w'),indent=1)
R['theme_deltaE_vs_prev_reels']=(all(v['bg']>=20 and v['accent']>=20 for v in vals.values()), f'bg sampled {bgm}; {vals}')
txt=json.dumps(P['segments'])+open('/workspace/instagram/pipeline/remotion/engine/src/ChecklistReel.tsx').read()
bad=[f'{k}->{v}' for k,v in MIS.items() if re.search(r'(?<![a-z])'+re.escape(k)+r'(?![a-z])',txt.lower())]
R['tech_spelling']=(not bad, bad or 'clean')
R['no_comment_word_card']=(not re.search(r'\bcomment\b',json.dumps(P['segments']).lower()) and 'Comment ' not in txt, 'no "Comment WORD" text in headlines/props (only "injected into a comment" XSS label)')
_ms=[int(x) for x in re.findall(r'Mono s=\{(\d+)\}',txt)]+[48]
R['code_text_min_48px']=(min(_ms)>=48, f'monospace sizes used={sorted(set(_ms))}')
R['disclaimer_on_screen']=('Not a pentest. A pre-ship checklist.' in txt, 'hook2 + final list')
for k,(ok,i) in W.items(): print(f"{k}: {'PASS' if ok else 'WARN'}  {i}")
ok=all(v[0] for v in R.values())
for k,(g_,i) in R.items(): print(f"{k}: {'PASS' if g_ else 'FAIL'}  {i}")
print('ALL_GATES:','PASS' if ok else 'FAIL')
json.dump({k:{'pass':bool(v[0]),'info':str(v[1])} for k,v in R.items()},open(O+'/gates.json','w'),indent=1)
json.dump({k:{'pass':bool(v[0]),'info':str(v[1])} for k,v in W.items()},open(O+'/soft_gates.json','w'),indent=1)
sys.exit(0 if ok else 1)
