import os, shutil, subprocess, hashlib, json, re
Q='/workspace/youtube/bytecodemedia_yt/shorts_queue'
R='/workspace/instagram/reels'
JOBS=[('68-remotion-port-already-in-use','remotion-port-already-in-use','1f5a10866c50dfb8eff9df66cd844b58991089f01ceee08fd1b712d28b2a8e21'),
      ('69-remotion-ai-engineer-path-2026','remotion-ai-engineer-path-2026','cc3c1178ce782586865a4364557f91606d696e1a0c8c19599a8eb8672efb6358')]
def sh(cmd): return subprocess.run(cmd,shell=True,capture_output=True,text=True)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def ts(s):
    ms=int(round(s*1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
def chunks(words):
    out=[];cur=[]
    for i,(a,b,w) in enumerate(words):
        if cur and a-cur[-1][1]>0.35: out.append(cur);cur=[]
        cur.append((a,b,w))
        end=w[-1] in '.?!'
        if end or (w[-1] in ',:' and len(cur)>=3) or len(cur)>=6:
            out.append(cur);cur=[]
    if cur: out.append(cur)
    return out
for folder,slug,want in JOBS:
    d=f'{Q}/{folder}'; src=f'{R}/{slug}'
    for sub in ('frames','evidence'): os.makedirs(f'{d}/{sub}',exist_ok=True)
    s_src=sha(f'{src}/out/reel.mp4'); assert s_src==want, 'source sha mismatch '+slug
    appr=json.load(open(f'{src}/out/APPROVE.json')); pub=json.load(open(f'{src}/PUBLISHED.json'))
    assert appr['sha256']==want and pub['sha256']==want and appr['verdict']=='APPROVE'
    shutil.copyfile(f'{src}/out/reel.mp4',f'{d}/reel.mp4')
    shutil.copyfile(f'{src}/out/cover.png',f'{d}/cover.png')
    shutil.copyfile(f'{src}/out/APPROVE.json',f'{d}/REEL_APPROVE.json')
    for a,b in (('out/gates.json','gates.json'),('out/soft_gates.json','soft_gates.json'),('out/theme_diff.json','theme_diff.json'),('onscreen.json','onscreen.json'),('PUBLISHED.json','PUBLISHED.json'),('work/words.json','words.json')):
        shutil.copyfile(f'{src}/{a}',f'{d}/evidence/{b}')
    got=sha(f'{d}/reel.mp4'); assert got==want
    cmp=sh(f'cmp {src}/out/reel.mp4 {d}/reel.mp4').returncode
    cs=sha(f'{d}/cover.png'); css=sha(f'{src}/out/cover.png')
    allm = got==want==s_src==appr['sha256']==pub['sha256'] and cmp==0
    open(f'{d}/evidence/sha256.txt','w').write(f'{got}  {d}/reel.mp4\n(source {src}/out/reel.mp4 = {s_src}; out/APPROVE.json sha = {appr["sha256"]}; PUBLISHED.json sha = {pub["sha256"]}; brief sha = {want}; cmp exit {cmp} = byte-identical; all match = {allm})\ncover.png sha256 {cs} (source {css})\n')
    mp4=f'{d}/reel.mp4'
    open(f'{d}/evidence/ffprobe.json','w').write(sh(f'ffprobe -v error -show_format -show_streams -of json "{mp4}"').stdout)
    r=sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -filter_complex ebur128=peak=true -f null - 2>&1').stdout
    i=r.rfind('Summary:'); open(f'{d}/evidence/loudness_ebur128.txt','w').write(r[r.rfind('\n',0,i)+1:])
    r=sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -vf blackdetect=d=0.5:pix_th=0.10 -an -f null - 2>&1').stdout
    open(f'{d}/evidence/blackdetect.txt','w').write(''.join(l+'\n' for l in r.splitlines() if 'black_start' in l))
    r=sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -vf freezedetect=n=0.003:d=2 -an -f null - 2>&1').stdout
    open(f'{d}/evidence/freezedetect.txt','w').write(''.join(l+'\n' for l in r.splitlines() if 'freeze_' in l))
    r=sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -vf "select=gt(scene\\,0.3),showinfo" -an -f null - 2>&1').stdout
    cuts=re.findall(r'pts_time:([\d.]+)',r)
    open(f'{d}/evidence/scene_cuts.txt','w').write(''.join(c+'\n' for c in cuts))
    for t in (0,1,2,3):
        sh(f'ffmpeg -y -v error -ss {t} -i "{mp4}" -frames:v 1 {d}/frames/f_{t}s.png')
    sh(f'ffmpeg -y -v error -sseof -0.1 -i "{mp4}" -update 1 -frames:v 1 {d}/frames/f_last.png')
    sh(f'ffmpeg -y -v error -i {d}/frames/f_0s.png -i {d}/frames/f_1s.png -i {d}/frames/f_3s.png -i {d}/frames/f_last.png -filter_complex "[0][1][2][3]hstack=4,scale=1440:-1" {d}/frames/sheet.png')
    script=json.load(open(f'{src}/script.json'))
    tr='\n'.join(s['text'] for s in script)+'\n'
    open(f'{d}/transcript.txt','w').write(tr); open(f'{d}/evidence/transcript.txt','w').write(tr)
    words=json.load(open(f'{src}/work/words.json'))['words']
    srt=''.join(f'{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{" ".join(w for _,_,w in c)}\n\n' for i,c in enumerate(chunks(words)))
    open(f'{d}/captions.srt','w').write(srt)
    print(folder, got, 'cmp', cmp, 'allmatch', allm, 'cuts', cuts, 'srt', srt.count('-->'))
