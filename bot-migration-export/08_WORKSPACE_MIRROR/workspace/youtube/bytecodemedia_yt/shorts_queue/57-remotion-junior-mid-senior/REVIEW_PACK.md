# REVIEW PACK — YouTube Short #57 (as-is repost of approved fb-in Reel) — 2026-10-30
Status: STAGED, NOT UPLOADED. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 87, 2026-10-30 fb_10:30). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/57-remotion-junior-mid-senior/reel.mp4
- sha256: 5ebee25b78a8c7907a317577aef2d9973897432b2c5ce5bf2ec7265edc060e51 (copied byte-identical from /workspace/instagram/reels/remotion-junior-mid-senior/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut). See evidence/sha256.txt
- Source Reel: FB 2026-10-30 10:30 PKT (fb-in slot fb_10:30), https://www.facebook.com/reel/1124018263338538
- ffprobe (evidence/ffprobe.json): 39.20s, 1080x1920 H264 High 60fps yuv420p + AAC 48000 Hz 2ch, 9:16, 1055 kb/s
- Loudness (ebur128, evidence/loudness_ebur128.txt): -14.0 LUFS integrated, true peak -1.4 dBFS, LRA 2.0 LU
- blackdetect (d=0.5 pix_th=0.10): no black segments
- freezedetect (n=0.003 d=2): 5 static holds: 3.60s for 2.18s, 15.28s for 2.50s, 26.23s for 2.78s, 32.35s for 2.02s, 34.37s for 2.42s. These are the smooth style's still holds between camera moves while the narration keeps playing (evidence/scene_timeline.txt); the fb-in Reel was approved with them. Not dropped/frozen video, but noted (C6).
- Scene cuts (ffmpeg scene>0.3, evidence/scene_cuts.txt): none (single-canvas Remotion camera, no hard cuts)
- fb-in gates (evidence/gates.json): all PASS
- Style: smooth Remotion style (60fps, clean font, soft cards, ease-out), the current standard (Waqas 2026-10-29 21:22 PKT)
- Facts: plain-language explainer, no code snippet run needed (no code on screen besides the mock GitHub PR review panel); no statistics claimed.

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: black/orange headline '3 years in. Still junior?'; GitHub 'Pull request #212' mock window 'feat: checkout page', red 'x Changes requested', red '14 comments from senior dev', 'title: Junior Developer'; red person-x icon tile. Hook visible at 0s.
- 1s: same composition plus kinetic captions 'Three years of coding,'
- 2s / 3s: same composition; caption 'and still called junior?' (hook ends 2.51s), then 'Not years. Scope.'
- Labels (onscreen.json): Not years. Scope. / Finishes a task / Owns a feature / Owns the problem / Code review / Asks what's wrong / Explains why / Fixes the pattern / Says no / Not more code. Ownership.
- last: loops back to the frame-0 composition (headline + PR panel), so the Short loops cleanly

## Transcript (transcript.txt; captions.srt built from fb-in word timestamps work/words.json; word list in evidence/transcript.txt; whisper not installed on the box)
Three years of coding, and still called junior?
The title isn't about years. It's about scope.
A junior finishes a task someone else planned.
A mid-level dev owns a whole feature, start to finish.
A senior owns the problem, and decides what not to build.
In code review, a junior asks what's wrong.
A mid explains why it's wrong.
A senior fixes the pattern, so it stops happening.
And seniors say no to work that doesn't matter.
So the jump isn't more code. It's more ownership. Own one thing end to end, and the title follows. Three years or not.
Note: the words of the s3 line had a zero-length alignment in words.json; captions re-timed to the real speech 26.87-29.43s (silencedetect on work/vo.wav).
Scene timeline (evidence/scene_timeline.txt):
```
hook: 0.15s - 2.51s
scope: 3.25s - 6.09s
j1: 6.74s - 9.40s
m1: 10.05s - 13.25s
s1: 13.88s - 17.12s
j2: 17.77s - 20.35s
m2: 21.00s - 22.60s
s2: 23.23s - 26.13s
s3: 26.87s - 29.43s
verdict: 29.88s - 37.94s
end: 39.20s
```

## Similarity vs recent uploads
Frame dHash (evidence/similarity_framehash.txt):
```
# frame dHash (16x16=256 bits) Hamming distance, 57-remotion-junior-mid-senior vs recent Shorts folders #46-#57; 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: no frames
47-neon-git-vs-github: frame0 83 | last 82
48-neon-java-char-plus-char: frame0 94 | last 82
49-neon-tabs-vs-spaces: frame0 81 | last 74
50-neon-aws-vs-azure: frame0 89 | last 72
51-neon-cicd-plain-english: frame0 93 | last 76
52-neon-linux-folders-plain-english: frame0 88 | last 80
53-neon-5-ways-devs-use-ai: frame0 81 | last 78
54-neon-languages-easiest-to-hardest: frame0 88 | last 91
55-neon-skills-hired-faster: frame0 95 | last 88
56-remotion-backend-one-map: frame0 41 | last 41
```
#46 folder keeps no frames/ (not compared). All neon Shorts #47-#55: 72-99 bits (far above the ~40 near-duplicate line). Vs the other new smooth-style Short (#56): 41 bits at frame 0 and last: same smooth template (headline + mock window + icon tile, light background), but a different topic, palette (orange vs green), mock window and icon. Not a duplicate, but close to the line (C4 note: the smooth style is the new standard for all new videos; they post a day apart).
Title keyword overlap vs #46-#56 titles:
- #55 '6 Developer Skills That Get You Hired Faster (In Order)': developer

## Metadata
- Title: Junior vs Mid vs Senior Developer: It's Not About Years (55 chars)
- Title candidates (title_candidates.txt):
```
90 | Junior vs Mid vs Senior Developer: It's Not About Years | 3-way VS keyword first (junior vs senior developer), curiosity (then what is it about?) paid off by scope/ownership; matches on-screen 3 years in. Still junior? / Not years. Scope.
86 | Junior vs Senior Developer: The Real Difference Is Scope | keyword first but gives the answer away
82 | 3 Years of Coding and Still Junior? Here Is Why | pain hook, keyword later, here-is-why bait
75 | What Makes a Senior Developer Senior? | search phrase, misses junior and mid
```
- Description: description.txt (grep '[<>]' = 0; Watch next line to the Related video, Follow line with Instagram + Facebook, Subscribe link, the fixed hashtags, comment question)
```
Junior vs mid vs senior developer: 3 years of coding and still called junior? The title isn't about years. It's about scope.
Junior: finishes a task someone else planned.
Mid-level: owns a whole feature, start to finish.
Senior: owns the problem and decides what not to build.
In code review, a junior asks what's wrong, a mid explains why it's wrong, and a senior fixes the pattern so it stops happening.
Seniors also say no to work that doesn't matter.
So the jump isn't more code. It's more ownership. Own one thing end to end, and the title follows.

Watch next: How to Use AI as a Developer: 7 Senior Dev Rules: https://youtu.be/t_uXaF6orNk

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Which one are you right now: 1 junior, 2 mid or 3 senior? Comment one number.
```
- Tags (14, 311 chars): junior vs senior developer, junior vs mid vs senior, junior developer, mid level developer, senior developer, how to become a senior developer, software engineer levels, software engineer career, developer career growth, coding career, software engineer promotion, career in tech, code review, software engineer
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- vidIQ: vidIQ not checked (no browser in this step). Keywords to check: junior vs senior developer, how to become a senior developer, software engineer levels, junior developer, developer career growth
- Pinned comment (post after public): 3 years in and still called junior? Which one are you right now: 1 junior, 2 mid or 3 senior? Comment one number. Bonus: what is one thing you own end to end?
- Comment question: Which one are you right now: 1 junior, 2 mid or 3 senior? Comment one number. — No spoken comment question: the video opens on '3 years in. Still junior?' and loops back to it (last frame = frame 0), closing on 'Own one thing end to end, and the title follows. Three years or not.' The description/pinned question is the FB caption question (1/2/3 number vote) about the same 3 levels.
- Playlist: Coding Interview Prep (career topic; the same playlist #55 Skills uses (playlists.md has no career playlist). If it is missing from the Studio dropdown, leave none.)
- Related video: t_uXaF6orNk "How to Use AI as a Developer: 7 Senior Dev Rules". Public long video (oEmbed title confirmed 2026-10-30 12:55 PKT) and the link fb-in used in this Reel's FB caption. It is framed as senior-developer habits, so it is the natural next watch after 'what makes a senior senior', and it sends Short viewers to a long video (watch hours). No junior/mid/senior or career-ladder long video exists. Runner-ups: qbpQownxzdA 6 Developer Skills That Get You Hired Faster (career Short, public 2026-10-31 11:00 PKT, before this slot; the closest career topic, but it is a Short and is not public yet, so it can't be set at upload time today), 0YzZpwNnViw System Design Interview: 5 Mistakes That Fail You (public long, interviews not seniority).
- Thumbnail: cover.png (fb-in approved cover, byte copy). Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-10-31 15:00 PKT (Studio dialog GMT-0700: Oct 31, 2026 03:00 (GMT-0700 Local Time, 24h); double-check the month is October). New slot (31 Oct 15:00 was empty).

## QC notes
- sha match, 9:16 1080x1920 60fps, 39.2s (under 60s), -14.0 LUFS / TP -1.4 dBFS, no black frames, no hard cuts, no angle brackets in description/title/tags.
- Static holds flagged by freezedetect (listed above): narration continues over them; not blocking.
- tech expert Reel note carried over as-is (metadata-only repost): "strong hook; final map text small".
