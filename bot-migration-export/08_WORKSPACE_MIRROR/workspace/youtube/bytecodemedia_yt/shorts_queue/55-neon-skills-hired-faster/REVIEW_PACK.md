# REVIEW PACK — YouTube Short #55 (as-is repost of approved fb-in Reel) — 2026-10-29
Status: STAGED, NOT UPLOADED. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 86, 2026-10-29 fb_10:30). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/55-neon-skills-hired-faster/reel.mp4
- sha256: f37b2d65623545d663a64125910a3b30134955c6d88f22b143207bbe699b46fe (copied byte-identical from /workspace/instagram/reels/neon-skills-hired-faster/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut)
- Not staged to upload_tmp or the store yet (this run builds the folder only)
- Source Reel: FB 2026-10-29 10:30 PKT (fb-in slot fb_10:30), https://www.facebook.com/reel/1811570400082940
- ffprobe (evidence/ffprobe.json): 44.67s, 1080x1920 H264 30fps yuv420p + AAC 48000 Hz 1ch, 9:16
- Loudness (ebur128, evidence/loudness_ebur128.txt): -14.8 LUFS integrated, true peak -1.5 dBFS, LRA 1.7 LU
- blackdetect: no black segments >=0.5s (blackdetect d=0.5 pix_th=0.10)
- freezedetect: no freezes >=2s (freezedetect n=0.003 d=2)
- Scene cuts: scene changes (ffmpeg scene>0.3): (none; animated builds, same as #51-#53)
- fb-in gates: all PASS (duration 44.7s, first frame, spelling, empty frame, early payoff 1.5s, spoken hook (4 words), viral_ok, qa_pass)
- Facts: see evidence/sources.txt and evidence/code_run_output.txt (real curl 8.14.1: curl: (7) Failed to connect to localhost port 3000)

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: 'Skills that get you HIRED' title; big '100 APPLICATIONS, 0 REPLIES?'; resume.pdf window 'Skills: HTML, CSS, JavaScript' / red 'Project link: localhost:3000'; red 'NO ONE CAN OPEN IT' tile; green 'Git + SQL + a live link'; '6 skills, in order'. Topic and payoff are visible at 0s.
- 1s: same composition held (hook line playing)
- 2s: same composition held
- 3s: same plus a cyan 'Git, SQL, cloud, debug, test, ship' chip (hook ends 5.81s)
- last: 'My VERDICT', '1 LIVE PROJECT', 'beats 100 more applications', inbox window '100 sent, 0 replies', 'ship it, then apply', 'send this to a friend who is job hunting'

## Transcript (transcript.txt; captions.srt timed from fb-in scene_timeline; whisper not installed on the box, so the Reel's script transcript is reused)
100 applications, zero replies. Your project is localhost-only. / Open that link on another laptop: failed to connect. Nothing loads. / Hiring is a chef trial. They taste the dish, not your recipe list. / One, Git: clean commits. Two, SQL: write a JOIN from memory. / Three, one cloud, not three. Four, debugging: find the exact line. / Five, tests that catch your bug. Six, ship it with a live link. / The fix: deploy once, check the link, put it first on your resume. / Git and SQL. One cloud. Debug, test, then ship. / Verdict: one live project beats a hundred more applications.

## Similarity vs recent uploads
Recent Shorts #46-#53: #46 .env, #47 Git vs GitHub, #48/#49 private (pulled), #50 AWS vs Azure, #51 CI/CD, #52 Linux folders, #53 5 ways devs use AI. This is the first career/skills-for-hiring Short. #50 (which cloud to learn) and #53 (a 5-ways list) are related formats but different topics; #53 uses a 1/2-vote end card and this one uses a verdict end card. Cyan lead palette with a resume-card mock window. Frame dHash (evidence/similarity_framehash.txt): frame0 78-97 bits and last frame 70-91 bits vs #46-#54, all far above the ~40 near-duplicate line. Not a duplicate. #54 (Oct 30 15:00) uses the same "My VERDICT" end-card template (last-frame distance 70 bits), with different wording and colours.

```
# frame dHash (16x16=256 bits) Hamming distance, 55-neon-skills-hired-faster vs recent Shorts folders #46-#53 (+ each other); 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: frame0 95 | last 86
47-neon-git-vs-github: frame0 96 | last 77
48-neon-java-char-plus-char: frame0 97 | last 91
49-neon-tabs-vs-spaces: frame0 83 | last 83
50-neon-aws-vs-azure: frame0 82 | last 73
51-neon-cicd-plain-english: frame0 87 | last 82
52-neon-linux-folders-plain-english: frame0 78 | last 73
53-neon-5-ways-devs-use-ai: frame0 80 | last 71
54-neon-languages-easiest-to-hardest: frame0 82 | last 70
```

## Metadata
- Title: 6 Developer Skills That Get You Hired Faster (In Order) (55 chars)
- Description: description.txt (grep '[<>]' = 0; Watch-next/Full-video link, Follow line, subscribe link, hashtags, comment question matching the on-screen hook and the Reel caption question; the video has no spoken question)
- Tags (14): skills to get a developer job, developer skills, how to get hired as a developer, software engineer skills, skills for software developers, how to get a job in tech, junior developer, developer portfolio, coding career, git, sql, debugging, deploy your project, software engineer
- vidIQ: not checked this run. Keywords to check: skills to get a developer job, developer skills, how to get hired as a developer, software engineer skills, how to get a job in tech
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment: 100 applications, 0 replies? Which of the 6 skills are you missing: Git, SQL, cloud, debugging, testing or shipping? Comment one word. Bonus: is your project live, or still localhost-only?
- Playlist: Coding Interview Prep
- Related video: UbE_WJOCx2Y "AWS vs Azure: Which Cloud Should You Learn First?". Public Short (#50, scheduled 2026-10-28 15:00 PKT; public, title confirmed by YouTube oEmbed 2026-10-29). It is the same career/what-to-learn question and covers skill 3 in this Short ("one cloud, not three") in depth. Runner-ups: NlDQ3zAqyzw Git vs GitHub: Why Your First git push Fails (public, skill 1), 0YzZpwNnViw System Design Interview: 5 Mistakes That Fail You (public long video, the link fb-in used in the FB caption; it is about interviews, not the skills list), t_uXaF6orNk How to Use AI as a Developer. No skills or career long video exists.
- Thumbnail: cover.png. Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-10-31 11:00 PKT (Studio dialog GMT-0700: Oct 30, 2026 23:00 (GMT-0700 Local Time, 24h); double-check the month is October)

## QC notes
- No blocking issues: sha match, 9:16 1080x1920 30fps, 44.7s (under 60s), loudness -14.8 LUFS / TP -1.5 dBFS, no black or frozen segments.
- Subscribe/Follow lines are the same as the live #53 description.txt (https://www.youtube.com/@bytecodemedia?sub_confirmation=1).
- tech expert Reel note: "checklist reads 2/6 while only Git is shown (~16s). Not blocking." This is carried over as-is because it is a metadata-only repost.
- The video asks no spoken comment question (it ends on a verdict). The pinned comment opens with the on-screen hook question.
- Back-to-back verdict end cards: #54 (Oct 30 15:00) and #55 (Oct 31 11:00) both end on "My VERDICT" (same template, different text and colour). This is minor.
- fb-in linked 0YzZpwNnViw in the FB caption. The YT Related video is UbE_WJOCx2Y on purpose, because it is the closer skills/career match.
