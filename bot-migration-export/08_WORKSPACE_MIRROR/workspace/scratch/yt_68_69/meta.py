import json, os, re
Q='/workspace/youtube/bytecodemedia_yt/shorts_queue'
FOLLOW='Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336'
SUB='Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1'
HT='#shorts #coding #programming #developer #softwareengineer #tech'
S={}
S['68-remotion-port-already-in-use']=dict(
 slug='remotion-port-already-in-use', n=68,
 source_published='IG 2026-11-05 10:00 PKT (ig_10:00), https://www.instagram.com/bytecodemedia/reel/DfWOwECBVmj/',
 title='Port Already in Use? Find What\'s Holding It in 1 Command',
 cands=[(90,"Port Already in Use? Find What's Holding It in 1 Command",'search phrase "port already in use" first, curiosity question, number; honest: one ss command finds the holder'),
        (87,"Address Already in Use? Don't Reboot, Run This",'exact error text + the on-screen hook line, but "Run This" is vaguer'),
        (85,'Port 80 Already in Use? One Linux Command Finds It','adds Linux keyword, but port 80 narrows it for people hitting 3000/8080'),
        (80,'ss -ltnp Explained: Who Is Holding Your Port?','command keyword, narrower audience')],
 tags=['port already in use','address already in use','eaddrinuse','linux port in use','find process using port','ss command linux','ss -ltnp','lsof port','kill process on port','systemctl stop','linux for beginners','devops','coding','programming','software engineer'],
 desc_body='''Port already in use? "Address already in use" (EADDRINUSE) means another program is already listening on that port. Don't reboot the server: one Linux command shows who is holding it.
sudo ss -ltnp 'sport = :80'
-l listening sockets, -t TCP, -n numeric ports, -p the process that owns the socket.
Why sudo? Without root, ss only shows processes you own. Other users' processes stay hidden.
Found apache2 on port 80? Stop it with sudo systemctl stop apache2, or run your app on another port (like 8080). No ss? sudo lsof -i :80 does the same job.
Source: https://man7.org/linux/man-pages/man8/ss.8.html''',
 question='Ever hit this? Yes or no? Comment one word.',
 pinned="Port already in use? sudo ss -ltnp 'sport = :80' (swap 80 for your port) shows which process holds it. Then stop that service or move your app to another port. Ever hit this? Yes or no? Comment one word. Linux folders explained: https://youtu.be/jYN2qNkGYO0",
 playlist='Linux & DevOps Basics',
 related='jYN2qNkGYO0', related_title='Linux Folders Finally Make Sense: What /etc, /bin, /home and /var Actually Hold',
 planned='2026-11-06 15:00 PKT', slot='15:00', duration=52.1,
 theme='terminal-green (light tinted green bg #CDEBC8, accents #166534 / #0E7490)',
)
S['69-remotion-ai-engineer-path-2026']=dict(
 slug='remotion-ai-engineer-path-2026', n=69,
 source_published='FB 2026-11-05 10:30 PKT (fb_10:30), https://www.facebook.com/reel/1631803812015486',
 title='AI Engineer in 2026? No PhD Needed, Just These 6 Skills',
 cands=[(90,'AI Engineer in 2026? No PhD Needed, Just These 6 Skills','"AI engineer" first, year + number, curiosity (myth busted); honest: the video gives 6 skills in order'),
        (88,'AI Engineer Roadmap 2026: 6 Skills, No PhD Needed','strong search phrase "ai engineer roadmap", slightly flatter'),
        (84,'How to Become an AI Engineer in 2026 (6 Steps)','exact search phrase, but opens on a bare "How to"'),
        (80,'Python, APIs, RAG, Evals: The AI Engineer Path','keyword list, weak curiosity')],
 tags=['ai engineer','ai engineer roadmap','how to become an ai engineer','ai engineer 2026','ai engineering','llm basics','rag','model apis','llm evals','python for ai','ai career','tech career','coding','programming','software engineer'],
 desc_body='''AI engineer in 2026? You don't need a maths PhD. The job is building products on top of AI models. Here is the AI engineer roadmap in 6 skills, in order:
1. Python: write and debug real scripts.
2. Model APIs: send a prompt, read the reply, handle errors and cost.
3. LLM basics: tokens, context windows, and why models make things up.
4. RAG: pull the right pieces of your own docs into the prompt.
5. Evals: test outputs on real examples, so you know a change actually helped.
6. Deploy: ship it behind an API, log every call, and watch speed and cost.''',
 question='Which step are you on? Comment the number.',
 pinned='No maths PhD needed. The path: 1 Python, 2 model APIs, 3 LLM basics, 4 RAG, 5 evals, 6 deploy. Which step are you on? Comment the number. How senior devs use AI day to day: https://youtu.be/t_uXaF6orNk',
 playlist='Coding Interview Prep',
 related='t_uXaF6orNk', related_title='How to Use AI as a Developer: 7 Senior Dev Rules',
 planned='2026-11-07 15:00 PKT', slot='15:00', duration=52.6,
 theme='career-moss (dark moss-green bg #123B10, accents #A3E635 / #7DD3FC)',
)
for folder,m in S.items():
    d=f'{Q}/{folder}'
    appr=json.load(open(f'{d}/REEL_APPROVE.json'))
    sha=open(f'{d}/evidence/sha256.txt').read().split()[0]
    desc=f"{m['desc_body']}\n\nWatch next: {m['related_title']}: https://youtu.be/{m['related']}\n\n{FOLLOW}\n{SUB}\n\n{HT}\n\n{m['question']}\n"
    assert '<' not in desc and '>' not in desc and '<' not in m['pinned'] and '>' not in m['pinned']
    assert len(m['title'])<=60, (m['title'],len(m['title']))
    tags=', '.join(m['tags']); assert 12<=len(m['tags'])<=15 and len(tags)<450 and all(len(t)<=30 for t in m['tags'])
    meta={"slug":m['slug'],"n":m['n'],"source_path":f"/workspace/instagram/reels/{m['slug']}/out","source_published":m['source_published'],
      "title":m['title'],"playlist":m['playlist'],"related_video":m['related'],"related_video_title":m['related_title'],
      "made_for_kids":False,"altered_content":"No","category":"Science & Technology","language":"English","resolution":"1080x1920","fps":60,
      "duration_s":m['duration'],"sha256":sha,"approved_reel":{"verdict":appr['verdict'],"score":appr['score'],"slot":appr['slot']},
      "thumbnail":"cover.png","hashtags":HT,"comment_question":m['question'],"planned_publish":m['planned'],
      "studio_dialog_time":f"picker (GMT+0500) Local Time, {m['slot']}; read zone label before saving",
      "status":"NOT UPLOADED","yt_metadata_review":"PENDING (tech expert)","theme":m['theme']}
    json.dump(meta,open(f'{d}/meta.json','w'),indent=2,ensure_ascii=False)
    open(f'{d}/title.txt','w').write(m['title']+'\n')
    open(f'{d}/title_candidates.txt','w').write(''.join(f'{s} | {t} | {w}\n' for s,t,w in m['cands']))
    open(f'{d}/tags.txt','w').write(tags+'\n')
    open(f'{d}/description.txt','w').write(desc)
    open(f'{d}/pinned_comment.txt','w').write(m['pinned']+'\n')
    print(folder, len(m['title']), len(m['tags']), len(tags), len(desc))
