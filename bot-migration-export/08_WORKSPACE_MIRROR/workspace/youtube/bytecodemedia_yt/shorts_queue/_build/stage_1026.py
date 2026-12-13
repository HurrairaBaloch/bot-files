import json,os,shutil,subprocess,hashlib,re
Q='/workspace/youtube/bytecodemedia_yt/shorts_queue'
R='/workspace/instagram/reels'
FOLLOW="Follow ByteCode Media:\nInstagram: https://www.instagram.com/bytecodemedia/\nFacebook: https://www.facebook.com/profile.php?id=61594163806336\nSubscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1\n\n#shorts #coding #programming #developer #softwareengineer #tech\n\n"
items=[
 dict(n=47,slug='neon-git-vs-github',slot='2026-10-28 11:00 PKT',
  src_pub='FB 2026-10-25 10:30:03 PKT https://www.facebook.com/reel/1867790124380384',
  approve_slot='fb_10:30 2026-10-25 (re-review after fix)',
  title='Git vs GitHub: Why Your First git push Fails',
  alts=['Git vs GitHub Explained: Why git push Fails (Beginner Fix)','git push Not Working? Git vs GitHub in Plain English','src refspec main does not match any: Git vs GitHub Fix','Git and GitHub Are Not the Same Thing (First Push Fix)'],
  desc=("Git vs GitHub explained for beginners: why your first git push fails.\nGit is the tool on your computer that saves your code history. GitHub is a website that hosts a copy of your repo. Until you add a remote, git push has nowhere to go. A plain git init can also still name your branch master, so pushing main fails with: src refspec main does not match any.\n"
        "Fix, in GitHub's own order:\ngit remote add origin https://github.com/you/app.git\ngit branch -M main\ngit push -u origin main\n\n"
        "Full video: How to Use AI as a Developer, 7 Senior Dev Rules: https://youtu.be/t_uXaF6orNk\n\n"),
  q='Which did you learn first? One word in the comments: GIT or GITHUB.',
  tags=['git vs github','git and github','git vs github explained','git push','git push not working','git push error','src refspec main does not match any','git remote add origin','git tutorial for beginners','github tutorial','learn git','version control','git basics','programming','software engineer'],
  related='t_uXaF6orNk',playlist='Explained in Plain English',kind='X vs Y'),
 dict(n=48,slug='neon-java-char-plus-char',slot='2026-10-28 15:00 PKT',
  src_pub='IG 2026-10-26 10:00 PKT slot (fb-in publish due today; confirm live before upload)',
  approve_slot='ig_10:00 2026-10-26',
  title="Why Java Prints 195 for 'a' + 'b' (char vs String)",
  alts=["Java 'a' + 'b' = 195? char vs String Explained","Java char Is Secretly a Number ('a' + 'b' = 195)","Java Interview Trick: What Does 'a' + 'b' Print?","Java char vs String: The 195 Bug Explained"],
  desc=("Why does Java print 195 when you add 'a' + 'b'?\nSingle quotes make a char, and a char is really a number under the hood. 'a' is 97 and 'b' is 98, so + does maths and you get 195. Java reads left to right, so 'a' + 'b' + \"c\" prints 195c.\n"
        "Fix: start with a String.\nSystem.out.println(\"\" + 'a' + 'b'); // ab\nOr just use \"ab\" in double quotes.\n\n"
        "Full video: 5 Bugs AI Coding Agents Ship to Production: https://youtu.be/NS1a8GLcyao\n\n"),
  q="Your turn: what does 'x' + 'y' print in Java? Comment the number.",
  tags=['java char','java char vs string','java char to int','java string concatenation','java char addition','java ascii value','java tricky questions','java interview questions','java programming','learn java','java for beginners','java tutorial','coding interview','programming','software engineer'],
  related='NS1a8GLcyao',playlist='Interview Questions',kind='code gotcha'),
]
def run(c): return subprocess.run(c,shell=True,capture_output=True,text=True)
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h:02d}:{m:02d}:{int(s):02d},{int((s-int(s))*1000):03d}"
out=[]
for it in items:
    src=f"{R}/{it['slug']}"; d=f"{Q}/{it['n']}-{it['slug']}"; os.makedirs(d+'/frames',exist_ok=True); os.makedirs(d+'/evidence',exist_ok=True)
    ap=json.load(open(src+'/out/APPROVE.json'))
    shutil.copy2(src+'/out/reel.mp4',d+'/reel.mp4'); shutil.copy2(src+'/out/cover.png',d+'/cover.png')
    sha=hashlib.sha256(open(d+'/reel.mp4','rb').read()).hexdigest()
    assert sha==ap['sha256'], (it['slug'],sha,ap['sha256'])
    open(d+'/evidence/sha256.txt','w').write(f"{sha}  reel.mp4\n")
    v=d+'/reel.mp4'
    fp=json.loads(run(f"ffprobe -v error -show_format -show_streams -of json '{v}'").stdout); json.dump(fp,open(d+'/evidence/ffprobe.json','w'),indent=1)
    dur=float(fp['format']['duration']); vs=[s for s in fp['streams'] if s['codec_type']=='video'][0]; au=[s for s in fp['streams'] if s['codec_type']=='audio']
    eb=run(f"ffmpeg -nostats -i '{v}' -filter_complex ebur128=peak=true -f null - 2>&1").stdout; open(d+'/evidence/loudness_ebur128.txt','w').write(eb)
    summ=eb[eb.rfind('Summary:'):]
    I=re.search(r'I:\s+(-?[\d.]+) LUFS',summ).group(1); LRA=re.search(r'LRA:\s+([\d.]+) LU',summ).group(1); TP=re.search(r'Peak:\s+(-?[\d.]+) dBFS',summ).group(1)
    bd=run(f"ffmpeg -nostats -i '{v}' -vf blackdetect=d=0.3:pix_th=0.10 -an -f null - 2>&1").stdout; bl=[l for l in bd.splitlines() if 'black_start' in l]; open(d+'/evidence/blackdetect.txt','w').write('\n'.join(bl) or 'none')
    fz=run(f"ffmpeg -nostats -i '{v}' -vf freezedetect=n=0.003:d=2 -map 0:v -f null - 2>&1").stdout; fl=[l for l in fz.splitlines() if 'freeze_' in l]; open(d+'/evidence/freezedetect.txt','w').write('\n'.join(fl) or 'none')
    sc=run(f"ffmpeg -nostats -i '{v}' -vf \"select='gt(scene,0.25)',showinfo\" -an -f null - 2>&1").stdout; cuts=re.findall(r'pts_time:([\d.]+)',sc); open(d+'/evidence/scene_cuts.txt','w').write('\n'.join(cuts) or 'none')
    for t in [0,1,2,3]:
        run(f"ffmpeg -y -v error -ss {t} -i '{v}' -frames:v 1 '{d}/frames/f_{t}s.png'")
    run(f"ffmpeg -y -v error -sseof -0.1 -i '{v}' -frames:v 1 '{d}/frames/f_last.png'")
    run(f"ffmpeg -y -v error -i '{d}/frames/f_0s.png' -i '{d}/frames/f_1s.png' -i '{d}/frames/f_3s.png' -i '{d}/frames/f_last.png' -filter_complex '[0][1][2][3]hstack=4,scale=1440:-1' '{d}/frames/sheet.png'")
    script=json.load(open(src+'/script.json')); timing=json.load(open(src+'/work/timing.json'))
    tm={x['id']:x['dur'] for x in timing}; tot=sum(tm.values()); k=dur/tot if tot>dur else 1.0
    lines=[];srt=[];t=0.0
    for i,s in enumerate(script,1):
        dd=tm.get(s['id'],3)*k; lines.append(s['text']); srt.append(f"{i}\n{ts(t)} --> {ts(min(t+dd,dur))}\n{s['text']}\n"); t+=dd
    open(d+'/transcript.txt','w').write('\n'.join(lines)+'\n'); open(d+'/captions.srt','w').write('\n'.join(srt))
    desc=it['desc']+FOLLOW+it['q']+'\n'
    assert '<' not in desc and '>' not in desc
    open(d+'/description.txt','w').write(desc); open(d+'/title.txt','w').write(it['title']+'\n'); open(d+'/title_candidates.txt','w').write('\n'.join([it['title']]+it['alts'])+'\n')
    open(d+'/tags.txt','w').write(', '.join(it['tags'])+'\n'); open(d+'/pinned_comment.txt','w').write(it['q']+'\n')
    meta=dict(slug=it['slug'],n=it['n'],source_path=src+'/out',source_published=it['src_pub'],title=it['title'],alt_titles=it['alts'],description=desc,pinned_comment=it['q'],tags=it['tags'],playlist=it['playlist'],related_video=it['related'],made_for_kids=False,altered_content='No',category='Science & Technology',language='English',duration_s=round(dur,2),resolution=f"{vs['width']}x{vs['height']}",sha256=sha,approved_reel=dict(verdict=ap['verdict'],score=ap['score'],approved_sha=ap['sha256'],slot=it['approve_slot']),thumbnail='cover.png',hashtags='#shorts #coding #programming #developer #softwareengineer #tech',planned_publish=it['slot'],staged_at='2026-10-26T09:15:00',draft_source='ByteCode YouTube SEO pack 2026-10-26 (awaiting tech expert APPROVE)',vidiq='not checked this run (no browser step); verify title/tags on vidIQ search results page before upload')
    json.dump(meta,open(d+'/meta.json','w'),indent=1)
    it.update(d=d,sha=sha,dur=dur,I=I,TP=TP,LRA=LRA,bl=bl,fl=fl,cuts=cuts,vs=vs,au=au,lines=lines,ap=ap,desc=desc)
    out.append(it)
json.dump([{k:v for k,v in o.items() if k not in('vs','au')} for o in out],open(Q+'/_build/stage_1026.json','w'),indent=1,default=str)
for o in out: print(o['n'],o['slug'],o['sha'],round(o['dur'],2),o['I'],o['TP'],o['LRA'],'black',len(o['bl']),'freeze',len(o['fl']),'cuts',len(o['cuts']),o['vs']['width'],o['vs']['height'],o['vs']['codec_name'],o['vs'].get('r_frame_rate'),[a['codec_name'] for a in o['au']])
