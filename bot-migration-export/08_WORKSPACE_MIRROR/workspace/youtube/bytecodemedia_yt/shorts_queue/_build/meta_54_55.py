import json, re, os
Q='/workspace/youtube/bytecodemedia_yt/shorts_queue'
SUB='https://www.youtube.com/@bytecodemedia?sub_confirmation=1'
FOLLOW='Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336'
HT='#shorts #coding #programming #developer #softwareengineer #tech'
S=[]
# ---------- #54
S.append(dict(
 folder='54-neon-languages-easiest-to-hardest', slug='neon-languages-easiest-to-hardest', n=54,
 source_published='IG 2026-10-29 10:00 PKT (fb-in slot ig_10:00), https://www.instagram.com/bytecodemedia/reel/DfENMALhMKA/',
 sha='3376dabefade5f2bcf7b442f9ccd99ce3e45f883f50092309513e859925e042a',
 reel_score=87, reel_slot='2026-10-29 ig_10:00', reel_slot_key='ig_2026-10-29_10:00',
 title='Programming Languages Ranked: Which to Learn First?',
 cands=[
  (90,'Programming Languages Ranked: Which to Learn First?','search keyword first (programming languages ranked), broad curiosity question, matches the on-screen hook PICKED THE WRONG FIRST LANGUAGE? and the verdict'),
  (86,'8 Programming Languages Ranked From Easiest to Hardest','keyword + number, matches the 8 languages, EASY to HARD tile; less curiosity'),
  (82,'Picked the Wrong First Language? Easiest to Hardest','spoken/on-screen hook as title, keyword later'),
  (74,'Why C Crashes With No Line Number (and Python Does Not)','concrete hook, too narrow (gotcha-style)')],
 desc='''Programming languages ranked by how hard they are for a beginner, and which one to learn first.
Your first C program crashed with no explanation? Run it: gcc first.c and ./a.out prints Segmentation fault, with no line number. The same kind of bug in Python names the exact line: AttributeError, line 2. That crash was never your fault.
Think of it like driving: automatic first, manual next, race car last.
The ladder, ranked by learning difficulty (not a popularity list):
1. Easiest: Python and JavaScript. No compile step, a garbage collector frees memory.
2. Next: TypeScript, Go, Java. A compiler checks your types before anything runs.
3. Harder: C and C++. You allocate and free memory yourself.
4. Hardest: Rust. The borrow checker blocks code until ownership is right (error E0382: borrow of moved value).
Verdict: start with Python, where errors name the line. Fix it, run it, climb the ladder later.

Watch next: JavaScript sort() Puts 10 Before 2. Python Doesn't. Here's Why.: https://youtube.com/shorts/5jl9tOtbHZU

{FOLLOW}
Subscribe: {SUB}

{HT}

What was your first language? Comment one word.''',
 pinned='Picked the wrong first language? Comment the one you started with, one word: Python, JavaScript, Java, C, C++ or Rust. Bonus: did your first crash tell you the line number?',
 tags=['programming languages ranked','easiest programming language','which programming language to learn first','best programming language for beginners','hardest programming language','learn to code','coding for beginners','python for beginners','javascript','c programming','rust programming','segmentation fault','programming language comparison','software engineer'],
 playlist='ByteCode Shorts: Coding Tips & Gotchas',
 playlist_note='playlists.md says this playlist covers language tips across JavaScript, TypeScript, Python, Java and Go, which is the closest match for a language ranking. There is no languages, career or "Explained in Plain English" playlist (#49 note). If it is not in the Studio dropdown, leave none, as #47 and #49 did',
 related='5jl9tOtbHZU', related_title="JavaScript sort() Puts 10 Before 2. Python Doesn't. Here's Why.",
 related_reason="Public Short (#43, scheduled 2026-10-26 11:00 PKT; public, title confirmed by YouTube oEmbed 2026-10-29). It is the only ByteCode video that compares two programming languages head to head, and the two it compares (JavaScript and Python) are the bottom rung of this ladder. A viewer choosing a first language gets a concrete JS-vs-Python difference next. The channel has no languages long video. Runner-ups: 58znTaYTDqE CPU vs GPU vs TPU vs NPU: Finally Know What Each Chip Does (public long video, the link fb-in used in the IG caption; tech expert called it a weak match because it is about hardware, not languages) and BA7OF6SRzf0 round(2.5) (Python-only gotcha, and gotchas are paused).",
 slot='2026-10-30 15:00 PKT', studio='Oct 30, 2026 03:00 (GMT-0700 Local Time, 24h)',
 vidiq_kw=['programming languages ranked','easiest programming language','which programming language to learn first','best programming language for beginners','hardest programming language'],
 cta_spoken='No spoken question. The spoken close is the verdict: "Verdict: start with Python. That crash was never your fault." The only question in the video is the on-screen hook PICKED THE WRONG FIRST LANGUAGE? (0-3.7s). The pinned comment and description line ask about that first language, the same as the IG caption question "What was your first language? Comment one word"',
 sim_text='Recent Shorts #46-#53: #46 .env, #47 Git vs GitHub, #48/#49 private (pulled), #50 AWS vs Azure, #51 CI/CD, #52 Linux folders, #53 5 ways devs use AI (Oct 30 11:00). None is a language ranking or Top-N language overview. Closest older Shorts are single-language gotchas (#40 Python round, #43 JS vs Python sort), which are a different format. This one is a Top-N/ladder format with a violet lead palette and a verdict end card, not a 1/2-vote end card. Frame dHash (evidence/similarity_framehash.txt): frame0 77-92 bits and last frame 68-93 bits vs #46-#53 and #55, all far above the ~40 near-duplicate line. Not a duplicate.',
 frames_text='''- 0s: '8 languages, EASY to HARD' title; big 'PICKED THE WRONG FIRST LANGUAGE?'; bash window '$ gcc first.c && ./a.out' then red 'Segmentation fault'; red 'CRASH. NO LINE NUMBER.' tile; green 'Python: error names line 2'; 'ranked by learning difficulty'. Topic and payoff are visible at 0s.
- 1s: same composition held (hook line playing)
- 2s: same composition held
- 3s: same plus a yellow 'objective reasons only' chip (hook ends 3.70s)
- last: 'My VERDICT', 'START WITH PYTHON', 'that crash was never your fault', red Segmentation fault window, 'climb the ladder later', 'send this to a friend picking a first language\'''',
 facts='see evidence/sources.txt and evidence/code_run_output.txt (real gcc 14.2.0 Segmentation fault exit 139, Python 3.13.5 AttributeError at line 2, rustc 1.85.1 error[E0382])',
 gates='duration 49.7s, first frame, spelling, empty frame, early payoff 1.5s, spoken hook (8 words), viral_ok, qa_pass',
 extra_qc=['tech expert Reel note: "confirm the Python tile line number (line 2 vs 3) matches across frames." The 0-3s frames show "Python: error names line 2" and the sandbox traceback says line 2, so it matches. Already approved, as-is repost.','The video asks no spoken comment question (it ends on a verdict). The pinned comment builds on the on-screen hook question and the IG caption question instead of quoting a spoken CTA.','fb-in linked 58znTaYTDqE in the IG caption. The YT Related video is 5jl9tOtbHZU on purpose, because it is the closer topic match.'],
))
# ---------- #55
S.append(dict(
 folder='55-neon-skills-hired-faster', slug='neon-skills-hired-faster', n=55,
 source_published='FB 2026-10-29 10:30 PKT (fb-in slot fb_10:30), https://www.facebook.com/reel/1811570400082940',
 sha='f37b2d65623545d663a64125910a3b30134955c6d88f22b143207bbe699b46fe',
 reel_score=86, reel_slot='2026-10-29 fb_10:30', reel_slot_key='fb_2026-10-29_10:30',
 title='6 Developer Skills That Get You Hired Faster (In Order)',
 cands=[
  (89,'6 Developer Skills That Get You Hired Faster (In Order)','number + broad career keyword (developer skills, get hired), curiosity about which skills and in what order; matches the on-screen Skills that get you HIRED and 6 skills, in order'),
  (85,'100 Applications, 0 Replies? Skills That Get Devs Hired','pain hook from frame 0 as title, keyword later'),
  (81,'Skills That Get Developers Hired: Is Your Project Live?','keyword first plus the localhost angle; a weaker list promise'),
  (72,'Why Recruiters Cannot Open Your localhost Link','concrete hook, too narrow')],
 desc='''The developer skills that actually get you hired faster: is your project live, or localhost-only?
100 applications and 0 replies? First check that anyone can open your work. localhost means this machine, so on a recruiter's laptop curl http://localhost:3000 just says: Failed to connect. Nothing loads.
Think of hiring as a chef trial: they taste the dish, not your recipe list.
The 6 skills to show, in order:
1. Git: small, clean commits with clear messages
2. SQL: write a JOIN from memory
3. One cloud, not three: AWS, Azure or Google Cloud, learned properly
4. Debugging: read the error, find the exact line, prove the fix
5. Testing: a test that fails before your fix and passes after
6. Shipping: a deployed project with a live link
The fix: deploy once, check the link, put it on the first line of your resume.
Verdict: one live project beats a hundred more applications.

Watch next: AWS vs Azure: Which Cloud Should You Learn First?: https://youtube.com/shorts/UbE_WJOCx2Y

{FOLLOW}
Subscribe: {SUB}

{HT}

Which skill are you missing? Comment one word.''',
 pinned='100 applications, 0 replies? Which of the 6 skills are you missing: Git, SQL, cloud, debugging, testing or shipping? Comment one word. Bonus: is your project live, or still localhost-only?',
 tags=['skills to get a developer job','developer skills','how to get hired as a developer','software engineer skills','skills for software developers','how to get a job in tech','junior developer','developer portfolio','coding career','git','sql','debugging','deploy your project','software engineer'],
 playlist='Coding Interview Prep',
 playlist_note='hiring and career topic, and the closest of the 5 playlists in playlists.md. "Interview Questions" (used by #48) is the series playlist for interview-gotcha Shorts, so it is not used here. If Coding Interview Prep is not in the Studio dropdown, leave none, as #47 did',
 related='UbE_WJOCx2Y', related_title='AWS vs Azure: Which Cloud Should You Learn First?',
 related_reason='Public Short (#50, scheduled 2026-10-28 15:00 PKT; public, title confirmed by YouTube oEmbed 2026-10-29). It is the same career/what-to-learn question and covers skill 3 in this Short ("one cloud, not three") in depth. Runner-ups: NlDQ3zAqyzw Git vs GitHub: Why Your First git push Fails (public, skill 1), 0YzZpwNnViw System Design Interview: 5 Mistakes That Fail You (public long video, the link fb-in used in the FB caption; it is about interviews, not the skills list), t_uXaF6orNk How to Use AI as a Developer. No skills or career long video exists.',
 slot='2026-10-31 11:00 PKT', studio='Oct 30, 2026 23:00 (GMT-0700 Local Time, 24h)',
 vidiq_kw=['skills to get a developer job','developer skills','how to get hired as a developer','software engineer skills','how to get a job in tech'],
 cta_spoken='No spoken question. The spoken close is the verdict: "Verdict: one live project beats a hundred more applications." The only question in the video is the on-screen hook 100 APPLICATIONS, 0 REPLIES? (0-5.8s). The pinned comment opens with that question and then asks which skill is missing, the same as the FB caption question "Which skill are you missing? Comment one word"',
 sim_text='Recent Shorts #46-#53: #46 .env, #47 Git vs GitHub, #48/#49 private (pulled), #50 AWS vs Azure, #51 CI/CD, #52 Linux folders, #53 5 ways devs use AI. This is the first career/skills-for-hiring Short. #50 (which cloud to learn) and #53 (a 5-ways list) are related formats but different topics; #53 uses a 1/2-vote end card and this one uses a verdict end card. Cyan lead palette with a resume-card mock window. Frame dHash (evidence/similarity_framehash.txt): frame0 78-97 bits and last frame 70-91 bits vs #46-#54, all far above the ~40 near-duplicate line. Not a duplicate. #54 (Oct 30 15:00) uses the same "My VERDICT" end-card template (last-frame distance 70 bits), with different wording and colours.',
 frames_text='''- 0s: 'Skills that get you HIRED' title; big '100 APPLICATIONS, 0 REPLIES?'; resume.pdf window 'Skills: HTML, CSS, JavaScript' / red 'Project link: localhost:3000'; red 'NO ONE CAN OPEN IT' tile; green 'Git + SQL + a live link'; '6 skills, in order'. Topic and payoff are visible at 0s.
- 1s: same composition held (hook line playing)
- 2s: same composition held
- 3s: same plus a cyan 'Git, SQL, cloud, debug, test, ship' chip (hook ends 5.81s)
- last: 'My VERDICT', '1 LIVE PROJECT', 'beats 100 more applications', inbox window '100 sent, 0 replies', 'ship it, then apply', 'send this to a friend who is job hunting\'''',
 facts='see evidence/sources.txt and evidence/code_run_output.txt (real curl 8.14.1: curl: (7) Failed to connect to localhost port 3000)',
 gates='duration 44.7s, first frame, spelling, empty frame, early payoff 1.5s, spoken hook (4 words), viral_ok, qa_pass',
 extra_qc=['tech expert Reel note: "checklist reads 2/6 while only Git is shown (~16s). Not blocking." This is carried over as-is because it is a metadata-only repost.','The video asks no spoken comment question (it ends on a verdict). The pinned comment opens with the on-screen hook question.','Back-to-back verdict end cards: #54 (Oct 30 15:00) and #55 (Oct 31 11:00) both end on "My VERDICT" (same template, different text and colour). This is minor.','fb-in linked 0YzZpwNnViw in the FB caption. The YT Related video is UbE_WJOCx2Y on purpose, because it is the closer skills/career match.'],
))
PL=re.compile(r'[<>]')
for s in S:
    d=f"{Q}/{s['folder']}"
    desc=s['desc'].format(FOLLOW=FOLLOW,SUB=SUB,HT=HT)+'\n'
    assert not PL.search(desc), 'angle bracket in desc'
    assert not PL.search(s['title']) and not PL.search(s['pinned'])
    assert 12<=len(s['tags'])<=15
    tags_str=', '.join(s['tags']); assert len(tags_str)<=500
    open(f'{d}/title.txt','w').write(s['title']+'\n')
    open(f'{d}/title_candidates.txt','w').write('\n'.join(f'{a} | {b} | {c}' for a,b,c in s['cands'])+'\n')
    open(f'{d}/tags.txt','w').write(tags_str+'\n')
    open(f'{d}/description.txt','w').write(desc)
    open(f'{d}/pinned_comment.txt','w').write(s['pinned']+'\n')
    vid='not checked this run (no browser; vidIQ checks happen from search results pages only). No prior keyword scores for these keywords in keywords.txt or upload_log.md; check before upload'
    meta=dict(slug=s['slug'],n=s['n'],source_path=f"/workspace/instagram/reels/{s['slug']}/out",source_published=s['source_published'],
      title=s['title'],alt_titles=[c[1] for c in s['cands'][1:]],description=desc,pinned_comment=s['pinned'],tags=s['tags'],
      playlist=s['playlist'],related_video=s['related'],related_video_title=s['related_title'],related_reason=s['related_reason'],
      made_for_kids=False,altered_content='No',category='Science & Technology',language='English',
      duration_s=None,resolution='1080x1920',sha256=s['sha'],
      approved_reel=dict(verdict='APPROVE',score=s['reel_score'],approved_sha=s['sha'],slot=s['reel_slot_key']),
      thumbnail='cover.png',hashtags=HT,planned_publish=s['slot'],studio_dialog_time=s['studio'],
      replaces_slot_of=None,staged_at=None,staged_mp4=None,store_copy=None,
      vidiq_keywords_to_check=s['vidiq_kw'],vidiq=vid,
      draft_source='ByteCode YouTube SEO pack 2026-10-29 (as-is repost of tech expert-approved fb-in Reel; metadata only)')
    import subprocess
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{d}/reel.mp4'],capture_output=True,text=True).stdout)
    meta['duration_s']=round(dur,2)
    json.dump(meta,open(f'{d}/meta.json','w'),indent=1,ensure_ascii=False)
    appr=dict(verdict='APPROVE',score=s['reel_score'],sha256=s['sha'],reviewer='tech expert (Reel approval carried over; as-is repost, sha match)',
      slot=f"yt_short_{s['slot'].replace(' PKT','').replace(' ','_')}",title=s['title'],
      reel_approval_slot=s['reel_slot'],yt_metadata_review='PENDING: tech expert has not reviewed this YouTube metadata pack yet',prepared_at='2026-10-29T13:15+05:00')
    open(f'{d}/APPROVE.json','w').write(json.dumps(appr,separators=(',',':'))+'\n')
    cands='\n'.join(f'- {a} | {b} | {c}' for a,b,c in s['cands'])
    seo=f"""# SEO — YouTube Short #{s['n']} {s['slug']}
Slot: {s['slot']} (Studio dialog: {s['studio']}). New slot in the 2-a-day schedule (11:00 / 15:00 PKT); not a replacement.

## Title
{s['title']}

Candidates (title_candidates.txt):
{cands}

## Description (description.txt, no angle brackets)
```
{desc}```

## Tags ({len(s['tags'])}, {len(tags_str)} chars)
{tags_str}

## vidIQ
vidIQ: not checked this run (no browser). No prior scores for these keywords in keywords.txt / upload_log.md. Keywords to check before upload: {', '.join(s['vidiq_kw'])}

## Hashtags
{HT}

## Settings
- Thumbnail: cover.png (fb-in approved cover, byte copy)
- Not made for kids; Altered content: No; Category Science & Technology; Language English
- Playlist: {s['playlist']} ({s['playlist_note']})
- Related video: {s['related']} "{s['related_title']}". {s['related_reason']}

## Pinned comment
{s['pinned']}

## Comment question (video has no spoken question; matches on-screen hook + Reel caption)
CTA: {s["cta_spoken"]}. Description line: "{desc.strip().splitlines()[-1]}"
"""
    open(f'{d}/SEO.md','w').write(seo)
    # review pack
    lo=open(f'{d}/evidence/loudness_ebur128.txt').read()
    I=re.findall(r'I:\s+(-?[\d.]+) LUFS',lo)[-1]; LRA=re.findall(r'LRA:\s+([\d.]+) LU',lo)[-1]; TP=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',lo)[-1]
    fp=json.load(open(f'{d}/evidence/ffprobe.json'))
    v=[x for x in fp['streams'] if x['codec_type']=='video'][0]; a=[x for x in fp['streams'] if x['codec_type']=='audio'][0]
    bl=open(f'{d}/evidence/blackdetect.txt').read().strip(); fr=open(f'{d}/evidence/freezedetect.txt').read().strip(); sc=open(f'{d}/evidence/scene_cuts.txt').read().strip()
    tr=' / '.join(open(f'{d}/transcript.txt').read().strip().splitlines())
    sim=open(f'{d}/evidence/similarity_framehash.txt').read().strip()
    qc='\n'.join('- '+x for x in s['extra_qc'])
    rp=f"""# REVIEW PACK — YouTube Short #{s['n']} (as-is repost of approved fb-in Reel) — 2026-10-29
Status: STAGED, NOT UPLOADED. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE {s['reel_score']}, {s['reel_slot']}). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: {d}/reel.mp4
- sha256: {s['sha']} (copied byte-identical from /workspace/instagram/reels/{s['slug']}/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut)
- Not staged to upload_tmp or the store yet (this run builds the folder only)
- Source Reel: {s['source_published']}
- ffprobe (evidence/ffprobe.json): {float(fp['format']['duration']):.2f}s, {v['width']}x{v['height']} {v['codec_name'].upper()} {v['r_frame_rate'].split('/')[0]}fps {v['pix_fmt']} + {a['codec_name'].upper()} {a['sample_rate']} Hz {a['channels']}ch, 9:16
- Loudness (ebur128, evidence/loudness_ebur128.txt): {I} LUFS integrated, true peak {TP} dBFS, LRA {LRA} LU
- blackdetect: {bl}
- freezedetect: {fr}
- Scene cuts: {sc} (none; animated builds, same as #51-#53)
- fb-in gates: all PASS ({s['gates']})
- Facts: {s['facts']}

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
{s['frames_text']}

## Transcript (transcript.txt; captions.srt timed from fb-in scene_timeline; whisper not installed on the box, so the Reel's script transcript is reused)
{tr}

## Similarity vs recent uploads
{s['sim_text']}

```
{sim}
```

## Metadata
- Title: {s['title']} ({len(s['title'])} chars)
- Description: description.txt (grep '[<>]' = 0; Watch-next/Full-video link, Follow line, subscribe link, hashtags, comment question matching the on-screen hook and the Reel caption question; the video has no spoken question)
- Tags ({len(s['tags'])}): {tags_str}
- vidIQ: not checked this run. Keywords to check: {', '.join(s['vidiq_kw'])}
- Hashtags: {HT}
- Pinned comment: {s['pinned']}
- Playlist: {s['playlist']}
- Related video: {s['related']} "{s['related_title']}". {s['related_reason']}
- Thumbnail: cover.png. Not made for kids, Altered content No, Science & Technology, English
- Slot: {s['slot']} (Studio dialog GMT-0700: {s['studio']}; double-check the month is October)

## QC notes
- No blocking issues: sha match, 9:16 1080x1920 30fps, {float(fp['format']['duration']):.1f}s (under 60s), loudness {I} LUFS / TP {TP} dBFS, no black or frozen segments.
- Subscribe/Follow lines are the same as the live #53 description.txt ({SUB}).
{qc}
"""
    open(f'{d}/REVIEW_PACK.md','w').write(rp)
    print(d, 'ok', len(s['title']), len(tags_str))
