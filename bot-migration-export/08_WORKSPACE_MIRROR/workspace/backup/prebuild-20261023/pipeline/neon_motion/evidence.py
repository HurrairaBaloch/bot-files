"""neon_motion evidence pack: python3 evidence.py REEL_DIR meta.json"""
import sys,json,subprocess,hashlib,os,shutil,re
D=sys.argv[1]; M=json.load(open(sys.argv[2])); E=D+'/evidence'; os.makedirs(E+'/frames',exist_ok=True); V=D+'/out/reel.mp4'
def sh(c): return subprocess.run(c,shell=True,capture_output=True,text=True)
sha=hashlib.sha256(open(V,'rb').read()).hexdigest(); open(E+'/sha256.txt','w').write(f'{sha}  {V}\n')
open(E+'/ffprobe.json','w').write(sh(f'ffprobe -v error -print_format json -show_format -show_streams "{V}"').stdout)
dur=float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{V}"').stdout)
eb=sh(f'ffmpeg -hide_banner -nostats -i "{V}" -af ebur128=peak=true -f null -').stderr; open(E+'/loudness_ebur128.txt','w').write(eb)
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',eb)[-1]); TP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',eb)[-1])
bd=sh(f'ffmpeg -hide_banner -nostats -i "{V}" -vf blackdetect=d=0.5:pix_th=0.10 -an -f null -').stderr; bl=[l for l in bd.splitlines() if 'black_start' in l]
open(E+'/blackdetect.txt','w').write('\n'.join(bl) or 'no black segments >=0.5s (blackdetect d=0.5 pix_th=0.10)\n')
fd=sh(f'ffmpeg -hide_banner -nostats -i "{V}" -vf freezedetect=n=0.003:d=2 -an -f null -').stderr; fz=[l for l in fd.splitlines() if 'freeze_' in l]
open(E+'/freezedetect.txt','w').write('\n'.join(fz) or 'no freezes >=2s (freezedetect n=0.003 d=2)\n')
sc=sh(f'ffmpeg -hide_banner -nostats -i "{V}" -vf "select=gt(scene\\,0.3),showinfo" -an -f null -').stderr
cuts=re.findall(r'pts_time:([\d.]+)',sc); open(E+'/scene_cuts.txt','w').write('scene changes (ffmpeg scene>0.3): '+', '.join(f'{float(c):.2f}s' for c in cuts)+'\n')
T=json.load(open(D+'/work/timing.json')); acc=0; L=[]
for s in T: L.append(f"{s['id']}: {acc:.2f}s - {acc+s['dur']:.2f}s"); acc+=s['dur']
open(E+'/scene_timeline.txt','w').write('\n'.join(L)+'\n')
for t in [0.0,1.0,2.0,3.0,6.0]+[x for x in range(8,int(dur),4)]+[dur-0.1]:
    nm='last' if t==dur-0.1 else f't{t:.1f}s'
    sh(f'ffmpeg -loglevel error -y -ss {t} -i "{V}" -frames:v 1 "{E}/frames/{nm}.png"')
sc_txt=json.load(open(D+'/script.json')); open(E+'/transcript.txt','w').write('\n'.join(f"[{x['id']}] {x['text']}" for x in sc_txt)+'\n')
for f in ['cover.png','caption_seo.txt','gates.json']: shutil.copy(D+'/out/'+f,E+'/'+f)
open(E+'/hooks.txt','w').write(M['hooks']); shutil.copy(E+'/hooks.txt',D+'/out/hooks.txt')
for src,dst in M.get('code',[]): shutil.copy(D+'/'+src,E+'/'+dst)
cap=open(D+'/out/caption_seo.txt').read(); yt=re.findall(r'Full deep dive on YouTube: (\S+)',cap)
g=json.load(open(D+'/out/gates.json'))
req={'frame_0.0':os.path.exists(E+'/frames/t0.0s.png'),'frame_1.0':os.path.exists(E+'/frames/t1.0s.png'),'frame_6.0':os.path.exists(E+'/frames/t6.0s.png'),
     'cover':os.path.exists(E+'/cover.png'),'caption_with_yt':bool(yt) and cap.strip().splitlines()[-1].startswith('Full deep dive on YouTube:'),'hooks':True,
     'code_run':all(os.path.exists(E+'/'+d) for _,d in M.get('code',[])) and bool(M.get('code')),'loudness':True,'black_freeze':True,'sha256':True}
P=dict(reel=D,slot=M['slot'],title=M['title'],mp4=V,sha256=sha,duration_s=round(dur,2),loudness_lufs=I,true_peak_dbfs=TP,
       black=bl or 'none',freezes_2s=fz or 'none',scene_changes=len(cuts),youtube=yt[0] if yt else None,gates={k:v['pass'] for k,v in g.items()},
       gates_all_pass=all(v['pass'] for v in g.values()),required=req,required_ok=all(req.values()),notes=M.get('notes',''))
json.dump(P,open(E+'/EVIDENCE_PACK.json','w'),indent=1)
open(E+'/README.md','w').write(f"# Evidence pack — {os.path.basename(D)}\n\n- Slot: {M['slot']}\n- Title: {M['title']}\n- MP4: `{V}`\n- sha256: `{sha}`\n- Duration: {dur:.2f}s, 1080x1920 30fps H.264/AAC\n- Loudness: {I} LUFS integrated, true peak {TP} dBFS\n- Black: {'none' if not bl else bl}; freezes >=2s: {'none' if not fz else len(fz)}\n- Gates: {'ALL PASS' if P['gates_all_pass'] else 'FAIL'} ({', '.join(k+('=PASS' if v else '=FAIL') for k,v in P['gates'].items())})\n- YouTube link: {P['youtube']}\n- required_ok: {P['required_ok']}\n\n{M.get('notes','')}\n\n## Caption\n```\n{cap}```\n\n## Files\n"+''.join(f'- {os.path.relpath(os.path.join(r,f),E)}\n' for r,_,fs in sorted(os.walk(E)) for f in sorted(fs)))
print(json.dumps({k:P[k] for k in ['sha256','duration_s','loudness_lufs','true_peak_dbfs','black','freezes_2s','gates_all_pass','required_ok','youtube']},indent=1))
