"""2026-10-24: append viral_ok (caption check) + qa_pass (loudness/TP/freeze/black) to out/gates.json. usage: gates_extra.py REEL_DIR"""
import sys,json,subprocess,re
r=sys.argv[1]; V=f'{r}/out/reel.mp4'; sys.path.insert(0,'/workspace/instagram/pipeline'); import viral_checks as v
def sh(c): return subprocess.run(c,shell=True,capture_output=True,text=True).stderr
eb=sh(f'ffmpeg -hide_banner -nostats -i {V} -af ebur128=peak=true -f null -'); I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',eb)[-1]); TP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',eb)[-1])
fz=sh(f'ffmpeg -hide_banner -nostats -i {V} -vf freezedetect=n=0.003:d=2 -an -f null -').count('freeze_start')
bl=sh(f'ffmpeg -hide_banner -nostats -i {V} -vf blackdetect=d=0.5:pix_th=0.10 -an -f null -').count('black_start')
ce=v.check_caption(open(f'{r}/out/caption_seo.txt').read()); g=json.load(open(f'{r}/out/gates.json'))
g['viral_ok']={'pass':not ce,'info':'viral_checks.check_caption: '+('clean (5 pool hashtags, 1 CTA, caps/hype ok)' if not ce else str(ce))}
g['qa_pass']={'pass':(-15<=I<=-13) and TP<=-1.0 and fz==0 and bl==0,'info':f'{I} LUFS, TP {TP} dBFS, freezes>=2s={fz}, black>=0.5s={bl}'}
json.dump(g,open(f'{r}/out/gates.json','w'),indent=1); ok=all(x['pass'] for x in g.values()); print(r,'ALL PASS' if ok else 'FAIL',g['qa_pass']['info']); sys.exit(0 if ok else 1)
