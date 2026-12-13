import os, shutil, subprocess, hashlib, json, re, sys
Q='/workspace/youtube/bytecodemedia_yt/shorts_queue'
R='/workspace/instagram/reels'
JOBS=[('54-neon-languages-easiest-to-hardest','neon-languages-easiest-to-hardest','3376dabefade5f2bcf7b442f9ccd99ce3e45f883f50092309513e859925e042a'),
      ('55-neon-skills-hired-faster','neon-skills-hired-faster','f37b2d65623545d663a64125910a3b30134955c6d88f22b143207bbe699b46fe')]
def sh(cmd): return subprocess.run(cmd,shell=True,capture_output=True,text=True)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def ts(s):
    ms=int(round(s*1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
for folder,slug,want in JOBS:
    d=f'{Q}/{folder}'; src=f'{R}/{slug}'
    for sub in ('frames','evidence'): os.makedirs(f'{d}/{sub}',exist_ok=True)
    assert sha(f'{src}/out/reel.mp4')==want, 'source sha mismatch '+slug
    shutil.copyfile(f'{src}/out/reel.mp4',f'{d}/reel.mp4')
    shutil.copyfile(f'{src}/out/cover.png',f'{d}/cover.png')
    shutil.copyfile(f'{src}/out/APPROVE.json',f'{d}/REEL_APPROVE.json')
    got=sha(f'{d}/reel.mp4'); assert got==want, 'copy sha mismatch'
    cmp=sh(f'cmp {src}/out/reel.mp4 {d}/reel.mp4').returncode
    open(f'{d}/evidence/sha256.txt','w').write(f'{got}  {d}/reel.mp4\n(source {src}/out/reel.mp4 = {want}; cmp exit {cmp} = byte-identical)\n')
    mp4=f'{d}/reel.mp4'
    r=sh(f'ffprobe -v error -show_entries format=duration:stream=codec_name,codec_type,width,height,r_frame_rate,sample_rate,channels,pix_fmt,bit_rate -of json "{mp4}"')
    open(f'{d}/evidence/ffprobe.json','w').write(r.stdout)
    r=sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -filter_complex ebur128=peak=true -f null - 2>&1')
    open(f'{d}/evidence/loudness_ebur128.txt','w').write(r.stdout)
    r=sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -vf blackdetect=d=0.5:pix_th=0.10 -an -f null - 2>&1')
    bl=[l for l in r.stdout.splitlines() if 'black_start' in l]
    open(f'{d}/evidence/blackdetect.txt','w').write(('\n'.join(bl) if bl else 'no black segments >=0.5s (blackdetect d=0.5 pix_th=0.10)')+'\n')
    r=sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -vf freezedetect=n=0.003:d=2 -an -f null - 2>&1')
    fr=[l for l in r.stdout.splitlines() if 'freeze_' in l]
    open(f'{d}/evidence/freezedetect.txt','w').write(('\n'.join(fr) if fr else 'no freezes >=2s (freezedetect n=0.003 d=2)')+'\n')
    r=sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -vf "select=gt(scene\\,0.3),showinfo" -an -f null - 2>&1')
    cuts=re.findall(r'pts_time:([\d.]+)',r.stdout)
    open(f'{d}/evidence/scene_cuts.txt','w').write('scene changes (ffmpeg scene>0.3): '+' '.join(cuts)+'\n')
    for t in (0,1,2,3):
        sh(f'ffmpeg -y -v error -ss {t} -i "{mp4}" -frames:v 1 {d}/frames/f_{t}s.png')
    sh(f'ffmpeg -y -v error -sseof -0.1 -i "{mp4}" -update 1 -frames:v 1 {d}/frames/f_last.png')
    sh(f'ffmpeg -y -v error -i {d}/frames/f_0s.png -i {d}/frames/f_1s.png -i {d}/frames/f_3s.png -i {d}/frames/f_last.png -filter_complex "[0][1][2][3]hstack=4,scale=1440:-1" {d}/frames/sheet.png')
    for f in ('transcript.txt','scene_timeline.txt','sources.txt','code_run_output.txt','review_sheet.png'):
        shutil.copyfile(f'{src}/evidence/{f}',f'{d}/evidence/{f}')
    shutil.copyfile(f'{src}/out/hooks.txt',f'{d}/hooks.txt')
    # transcript + srt from scene timeline
    lines=[re.sub(r'^\[\w+\]\s*','',l) for l in open(f'{src}/evidence/transcript.txt').read().strip().splitlines()]
    tl=[re.match(r'(\w+): ([\d.]+)s - ([\d.]+)s',l).groups() for l in open(f'{src}/evidence/scene_timeline.txt').read().strip().splitlines()]
    assert len(lines)==len(tl)
    open(f'{d}/transcript.txt','w').write('\n'.join(lines)+'\n')
    srt=''.join(f'{i+1}\n{ts(float(a))} --> {ts(float(b))}\n{t}\n\n' for i,((_,a,b),t) in enumerate(zip(tl,lines)))
    open(f'{d}/captions.srt','w').write(srt.rstrip()+'\n')
    print(folder, got, 'cmp', cmp, 'cuts', cuts)
