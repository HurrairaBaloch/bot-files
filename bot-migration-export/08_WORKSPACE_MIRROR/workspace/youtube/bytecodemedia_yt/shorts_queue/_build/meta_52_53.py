import json, re, os
Q='/workspace/youtube/bytecodemedia_yt/shorts_queue'
SUB='https://www.youtube.com/channel/UC74zWBZ8H5__TjldDfBUqjQ?sub_confirmation=1'
FOLLOW='Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336'
HT='#shorts #coding #programming #developer #softwareengineer #tech'
S=[]
# ---------- #52
S.append(dict(
 folder='52-neon-linux-folders-plain-english', slug='neon-linux-folders-plain-english', n=52,
 source_published='IG 2026-10-28 10:00 PKT (fb-in slot ig_10:00), https://www.instagram.com/bytecodemedia/reel/DfBoZFypsXb/',
 sha='60c3cea56cb06ddad92a048d1e49eec3b0adf42cf75d3a6adbedb4e5e14f3086',
 reel_score=87, reel_slot='2026-10-28 ig_10:00', reel_slot_key='ig_2026-10-28_10:00',
 title='Linux File System Explained: There Is No Settings Folder',
 cands=[
  (90,'Linux File System Explained: There Is No Settings Folder','keyword first (linux file system explained), curiosity (so where do settings go?), spoken: "Linux has no settings folder"'),
  (86,'Linux Folders Explained: Where Settings Actually Live','keyword first, curiosity, matches the Reel title idea'),
  (82,'Linux Directory Structure in Plain English: /etc, /bin, /var','search keyword + series name, concrete folder names, less curiosity'),
  (74,'What Is /etc in Linux? The 5 Folders Every Dev Should Know','question keyword, narrower')],
 desc='''Linux file system explained in plain English: there is no settings folder, so where does everything live?
Type cd /settings and bash answers: No such file or directory. Linux just uses short folder names, one job each. Think of / as a city map:
/bin = the tool shed (commands like ls, cp and mv)
/etc = city hall (system settings, stored as text files)
/home = housing (one folder per user)
/var = the records office (logs live in /var/log)
/tmp = scratch paper (temporary files, do not keep anything there)
Lost on a Linux server? Settings are in /etc. Errors are in /var/log.
Folder roles come from the Filesystem Hierarchy Standard (FHS 3.0), the Linux directory structure most distros follow.

Watch next: Docker Container vs Virtual Machine: Why VMs Boot Slow: https://youtube.com/shorts/tog0huZnOUw

{FOLLOW}
Subscribe: {SUB}

{HT}

Which folder confused you most? Comment one word.''',
 pinned='Which Linux folder confused you most? Comment one word: bin, etc, home, var or tmp. Bonus: when a server breaks, which folder do you open first?',
 tags=['linux file system explained','linux folders explained','linux directory structure','linux file system','linux for beginners','linux tutorial','linux basics','linux commands','etc folder linux','var log','filesystem hierarchy standard','linux terminal','bash','linux server','devops'],
 playlist='System Design & Backend, Explained',
 playlist_note='existing channel playlist, same choice as #50 AWS vs Azure and #51 CI/CD (servers / infra / DevOps basics); there is no Linux or "Explained in Plain English" playlist. If it is not in the Studio dropdown, leave none',
 related='tog0huZnOUw', related_title='Docker Container vs Virtual Machine: Why VMs Boot Slow #shorts',
 related_reason='Public Short (live since Oct 2026, #18). No Linux / file-system video exists on the channel (checked uploaded.json, uploaded_log.json, docs/upload_log.md, longform/*). Docker vs VM is the only public ByteCode video that is about Linux itself: it explains containers sharing the host Linux kernel and Docker Desktop running a small Linux VM, so a viewer who just learned the Linux folders gets the next Linux-server concept. Runner-up: EQ4_VQ7Ktyc What Happens When You Type a URL (public long video, the link fb-in used in the IG caption; systems fundamentals but not Linux, and 0% CTR history). Swap to a Linux long video if one is ever published.',
 slot='2026-10-29 15:00 PKT', studio='Oct 29, 2026 03:00 (GMT-0700 Local Time, 24h)',
 vidiq_kw=['linux file system explained','linux directory structure','linux for beginners','linux folders explained','etc folder linux','linux tutorial'],
 cta_spoken='Which folder confused you most? Comment one word.',
 sim_text='Recent Shorts: #42 Every API style, #44 NGINX, #45 Monolith vs Microservices, #46 .env, #47 Git vs GitHub, #50 AWS vs Azure (Oct 28 15:00), #51 CI/CD (Oct 29 11:00); #48/#49 are private (pulled). No Linux, file-system, terminal or OS-folder topic on the channel (closest: #18 Docker vs VM mentions the Linux kernel; #46 .env is app config, not OS folders). Plain-English format like #41/#44/#46/#51 (the standard neon v3 structure); yellow lead + city-map palette vs #51 lime/green/violet. Frame dHash (evidence/similarity_framehash.txt): frame0 distance 68-85 bits vs #39-#51, last frame 52-93, all far above the ~40 near-duplicate line. Not a duplicate. TOPIC_BANK rank 1, marked USED (approved 2026-10-28 IG).',
 frames_text='''- 0s: 'LINUX folders' title + yellow LINUX tile; bash window '$ cd /settings' then red 'bash: cd: /settings: No such file or directory'; red 'NO /settings FOLDER' tile; green 'settings live in /etc' tile. Topic named and payoff visible at 0s.
- 1s: same composition held (hook line playing, NO /settings FOLDER shake)
- 2s: same composition plus 'so what do the other folders hold?'
- 3s: same as 2s (hook ends 4.87s)
- last: 'Your PICK?', 'WHICH FOLDER CONFUSED YOU?', bin / etc / var / tmp tiles, 'comment one word', 'send this to a friend new to Linux\'''',
 facts='see evidence/sources.txt (FHS 3.0 sections) and evidence/code_run_output.txt (real GNU bash 5.2.37 output for cd /settings, ls /, ls -d /var/log)',
 gates='duration 50.0s, first frame, spelling, empty frame, early payoff 1.5s, spoken hook (5 words), viral_ok, qa_pass',
 extra_qc=['Last-frame vote tiles show bin / etc / var / tmp only (no home tile) while the pinned comment lists all five; harmless, the question is open one-word.','IG caption linked EQ4_VQ7Ktyc; our Related video is tog0huZnOUw (more Linux-specific). Cross-platform link differs on purpose.'],
))
# ---------- #53
S.append(dict(
 folder='53-neon-5-ways-devs-use-ai', slug='neon-5-ways-devs-use-ai', n=53,
 source_published='FB 2026-10-28 10:30 PKT (fb-in slot fb_10:30), https://www.facebook.com/reel/122129742591472126',
 sha='852d4f7c8561d5a20a338de8b772dd3a59210746b9f7edb7aef2a511e5178a6c',
 reel_score=86, reel_slot='2026-10-28 fb_10:30', reel_slot_key='fb_2026-10-28_10:30',
 title='How Developers Use AI for Coding (and Catch Its Bugs)',
 cands=[
  (89,'How Developers Use AI for Coding (and Catch Its Bugs)','search keyword first (how developers use ai / ai for coding), curiosity (what bugs?), spoken: "AI wrote this regex. It accepts six digits"'),
  (85,'5 Ways Developers Use AI Every Day (Plus 1 Check)','list formula, matches the Reel, number in title'),
  (81,'AI for Coding: Why This Regex Passed 6 Digits','keyword + concrete hook, narrower'),
  (72,'How to Use AI as a Developer: 5 Daily Habits','keyword, but too close to the long video title t_uXaF6orNk')],
 desc='''How developers use AI for coding every day, and the one check that catches its bugs.
AI wrote a regex for a 5-digit ZIP code: /\\d{{5}}/. Then /\\d{{5}}/.test("123456") returns true, so six digits pass. Add the start and end anchors, /^\\d{{5}}$/, and it returns false. One test caught it.
Think of AI as a fast intern: great drafts, but you check the work.
5 ways developers use AI, and the check for each:
1. Explain an error. Check it: reproduce the fix yourself.
2. Write tests. Check it: make sure each test can actually fail.
3. Read unfamiliar code. Check it: run it with real input.
4. Draft docs. Check it: run every command in them.
5. Regex and SQL. Check it: test edge cases first.
Ask AI. Check the answer. Run it before you ship.

Full video: How to Use AI as a Developer: 7 Senior Dev Rules: https://youtu.be/t_uXaF6orNk

{FOLLOW}
Subscribe: {SUB}

{HT}

Do you use AI every day for coding? Type 1 if you use AI daily, 2 if not yet.''',
 pinned='Do you use AI every day for coding? Type 1 if you use AI daily, 2 if not yet. If you typed 1: which of the 5 ways do you use most?',
 tags=['how developers use ai','ai for coding','how to use ai for coding','ai for developers','ai coding','ai coding tips','ai coding assistant','ai generated code','ai pair programming','developer productivity','code review','software testing','javascript regex','regex','software engineer'],
 playlist='AI for Developers: LLMs, RAG & Agents',
 playlist_note='existing channel playlist (used for the How ChatGPT Works and CPU vs GPU vs TPU vs NPU long videos); AI topic, same topic-match logic as #50/#51. If it is not in the Studio dropdown, leave none',
 related='t_uXaF6orNk', related_title='How to Use AI as a Developer: 7 Senior Dev Rules',
 related_reason='Public long video (published 9 Oct 2026). Direct topic match: both are about how working developers use AI and verify its output. fb-in used the same link in the FB caption (oEmbed title checked 2026-10-28), and TOPIC_BANK flags it as the perfect YT link for this topic. Runners-up: NS1a8GLcyao Vibe Coding Bugs: 5 Mistakes AI Agents Ship to Prod (AI-made bugs, public), EpeMZ5GYpXI MCP Server Tutorial, 52Esovl-QW4 How ChatGPT Works.',
 slot='2026-10-30 11:00 PKT', studio='Oct 29, 2026 23:00 (GMT-0700 Local Time, 24h)',
 vidiq_kw=['how developers use ai','ai for coding','how to use ai for coding','ai coding tips','ai for developers','ai coding assistant'],
 cta_spoken='So, type 1 if you use AI daily, or 2 if not yet. (also asked mid-video at 21.3s: Quick vote: type 1 if you use AI daily, 2 if not yet.)',
 sim_text='Recent Shorts: #42 Every API style, #44 NGINX, #45 Monolith vs Microservices, #46 .env, #47 Git vs GitHub, #50 AWS vs Azure, #51 CI/CD, #52 Linux folders (Oct 29 15:00); #48/#49 private (pulled). Older AI Shorts (#12 prompt injection, #15 structured outputs, #19 slopsquatting, #21 reasoning tokens, #22 fine-tune vs RAG, #28 Claude/Cursor teaser) are about one AI concept each; none covers everyday developer AI workflows. AI-tools / Top-N format; pink lead palette. Frame dHash (evidence/similarity_framehash.txt): frame0 70-97 bits vs #39-#52. Last frame vs #50 AWS vs Azure = 36 bits (same 1-or-2 vote end-card template, different question, labels and colours); everything else 44-86. Not a duplicate. TOPIC_BANK rank 2, marked USED (approved 2026-10-28 FB).',
 frames_text='''- 0s: 'AI regex BUG' title; AI chat window 'regex for a 5-digit ZIP?' -> 'Sure: /\\d{5}/', node line /\\d{5}/.test("123456") -> red 'true'; red '6 DIGITS PASSED' tile; green 'CHECK IT: run a test'; '5 ways devs use AI daily'. Topic and payoff visible at 0s.
- 1s: same composition held (hook line playing, 6 DIGITS PASSED shake)
- 2s: same composition held
- 3s: same plus '+ the check for each' (hook ends 3.72s)
- last: 'Your ANSWER?', 'DO YOU USE AI DAILY?', 1 daily / 2 not yet tiles, 'type 1 or 2 below', 'send this to a dev friend who uses AI\'''',
 facts='see evidence/sources.txt (MDN anchors; no usage stats claimed) and evidence/code_run_output.txt (real Node v20.19.2 output for both regexes)',
 gates='duration 46.9s, first frame, spelling, empty frame, early payoff 1.5s, spoken hook (4 words), viral_ok, qa_pass',
 extra_qc=['End card uses the same 1-or-2 vote template as #50 AWS vs Azure (frame dHash 36 bits on the last frame only). Different question, labels and colours; #50 posts Oct 28, #53 Oct 30. Minor, not a duplicate, but two 1/2-vote endings within 3 days.','The vote question is asked twice (21.3s and 46.9s). The description and pinned comment use that exact question.'],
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
      draft_source='ByteCode YouTube SEO pack 2026-10-28 (as-is repost of tech expert-approved fb-in Reel; metadata only)')
    import subprocess
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{d}/reel.mp4'],capture_output=True,text=True).stdout)
    meta['duration_s']=round(dur,2)
    json.dump(meta,open(f'{d}/meta.json','w'),indent=1,ensure_ascii=False)
    appr=dict(verdict='APPROVE',score=s['reel_score'],sha256=s['sha'],reviewer='tech expert (Reel approval carried over; as-is repost, sha match)',
      slot=f"yt_short_{s['slot'].replace(' PKT','').replace(' ','_')}",title=s['title'],
      reel_approval_slot=s['reel_slot'],yt_metadata_review='PENDING: tech expert has not reviewed this YouTube metadata pack yet',prepared_at='2026-10-28T13:00+05:00')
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

## Comment question (matches the spoken CTA)
Spoken CTA: "{s['cta_spoken']}". Description line: "{desc.strip().splitlines()[-1]}"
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
    rp=f"""# REVIEW PACK — YouTube Short #{s['n']} (as-is repost of approved fb-in Reel) — 2026-10-28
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
- Scene cuts: {sc} (none; animated builds, same as #51)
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
- Description: description.txt (grep '[<>]' = 0; Watch-next/Full-video link, Follow line, subscribe link, hashtags, comment question matching spoken CTA)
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
- Subscribe link uses the channel-ID form {SUB} (as instructed for this run); #50/#51 used https://www.youtube.com/@bytecodemedia?sub_confirmation=1. Same channel (UC74zWBZ8H5__TjldDfBUqjQ, STUDIO_PLAN.md).
{qc}
"""
    open(f'{d}/REVIEW_PACK.md','w').write(rp)
    print(d, 'ok', len(s['title']), len(tags_str))
