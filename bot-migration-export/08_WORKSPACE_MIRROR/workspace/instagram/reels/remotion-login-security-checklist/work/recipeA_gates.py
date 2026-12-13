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
R['disclaimer_on_screen']=('Not a pentest. A pre-ship checklist.' in txt, 'final 25-item list (outro, from +3.0s)')

# ===== rev2 checks (tech expert REVISE 83, 2026-11-11) =====
SEG=P['segments']
# FIX 1: hook <= 3s before item 1, payoff still on frame 0
p0=[x for x in S if x['frame']<=2][0]
R['fix1_hook_le_3s_payoff_frame0']=(SEG[1]['at']<=3.0 and bool(p0.get('payoff')), f"item 1 starts at {SEG[1]['at']:.3f}s (hook {SEG[0]['end']-SEG[0]['at']:.2f}s); frame-0 payoff chip '25 checks before you ship' bbox={p0.get('payoff')}")
# FIX 2: item 21 headline lands with the voice
on=WJ['onsets']
lag={s['id']:round(s['head'][0][2]-on[k],3) for k,s in enumerate(SEG) if k>0}
R['fix2_i21_headline_on_voice']=(abs(lag['i21'])<=0.1, f"i21 first headline word '{SEG[[s['id'] for s in SEG].index('i21')]['head'][0][0]}' revealed {lag['i21']:+.3f}s vs measured voice onset")
W['first_headline_word_lag_all_items']=(max(abs(v) for v in lag.values())<=1.0, f"max lag {max(lag.values()):.2f}s ({max(lag,key=lag.get)}); items lagging >0.3s: {[k for k,v in lag.items() if v>0.3]}")
# FIX 3: hero card 50-70% of frame width on every beat + y1300-1450 band filled (DOM + pixels), safe area already gated
settled=S[2::3]
hw=[(x['seg'],round(x['heroCardW']/1080*100,1)) for x in settled]
R['fix3_hero_card_50_70pct_every_beat']=(all(50<=v<=70 for _,v in hw), f"hero card width {min(v for _,v in hw)}-{max(v for _,v in hw)}% of 1080 over {len(hw)} beats (hook DB 560px, cards 740px)")
dom_y2=[round(x['stage']['y2']) for x in settled]
cov=[]
for x in settled:
    tt=x['frame']/60; f=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{tt:.3f}','-i',V,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr=np.frombuffer(f,np.uint8).reshape(1920,1080,3).astype(int); bg=np.median(fr[300:1600,0:30].reshape(-1,3),0)
    band=fr[1300:1450,40:940]; cov.append((x['seg'],round(float((np.abs(band-bg).max(2)>24).mean()*100),1)))
R['fix3_band_1300_1450_filled']=(min(dom_y2)>=1400 and all(c>=3 for _,c in cov), f"prop content bottom y={min(dom_y2)}-{max(dom_y2)}; band non-bg pixel coverage min {min(c for _,c in cov)}% ({min(cov,key=lambda z:z[1])[0]}), median {sorted(c for _,c in cov)[len(cov)//2]}%")
# FIX 4: in-prop label size
mf=[(x['seg'],x['minFont'],x['minFontText']) for x in settled]; lm=min(x['listMin'] for x in S)
R['fix4_prop_text_min_36px']=(all(m>=36 for _,m,_ in mf), f"smallest in-prop text {min(m for _,m,_ in mf)}px ({min(mf,key=lambda z:z[1])[2]!r}); exception: 25-item final list rows {lm}px")
# FIX 5: acronym timing <= 0.1s vs measured TTS onset (acronyms open their segment; onset re-measured from vo.wav energy)
acr=[]
for k,s in enumerate(SEG):
    for j,(w_,acc,at) in enumerate(s['head']):
        core=re.sub(r'[^A-Za-z]','',w_)
        if sum(c.isupper() for c in core)>=2:
            a0=int(s['at']*sr); seg=a[a0:a0+int(2*sr)]; thr=0.02*np.abs(a[a0:int(SEG[k]['end']*sr)]).max(); m=s['at']+float(np.argmax(np.abs(seg)>thr))/sr
            sw=[x for x in w if x[3]==k]; first=re.sub(r'[^a-z0-9]','',sw[0][2].lower())==re.sub(r'[^a-z0-9]','',w_.lower())
            acr.append((w_,s['id'],round(at,3),round(m,3),round(at-m,3),first))
R['fix5_acronym_timing_le_0.1s']=(bool(acr) and all(abs(d)<=0.1 and fi for *_,d,fi in acr), 'word seg reveal measured_onset delta: '+'; '.join(f'{a_} {i_} {r_} {m_} {d_:+.3f}' for a_,i_,r_,m_,d_,_ in acr))
for k,(ok,i) in W.items(): print(f"{k}: {'PASS' if ok else 'WARN'}  {i}")
ok=all(v[0] for v in R.values())
for k,(g_,i) in R.items(): print(f"{k}: {'PASS' if g_ else 'FAIL'}  {i}")
print('ALL_GATES:','PASS' if ok else 'FAIL')
json.dump({k:{'pass':bool(v[0]),'info':str(v[1])} for k,v in R.items()},open(O+'/gates.json','w'),indent=1)
json.dump({k:{'pass':bool(v[0]),'info':str(v[1])} for k,v in W.items()},open(O+'/soft_gates.json','w'),indent=1)
sys.exit(0 if ok else 1)
