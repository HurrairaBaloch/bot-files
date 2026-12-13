# REVIEW PACK — YouTube Short #60 (as-is repost of approved fb-in Reel) — 2026-11-01
Status: STAGED (upload follows in this run; see UPLOADED.txt). Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 85, 2026-11-01 ig_10:00). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/60-remotion-senior-code-rules/reel.mp4
- sha256: 45ecc7907ae2ebf008362acbdc12d1f89e47f80a9b332073045174703f7ed2b6 (byte-identical copy of /workspace/instagram/reels/remotion-senior-code-rules/out/reel.mp4, cmp exit 0; matches out/APPROVE.json and PUBLISHED.json; metadata-only repost). See evidence/sha256.txt
- Source Reel: IG 2026-11-01 10:00 PKT (fb-in slot ig_10:00), https://www.instagram.com/bytecodemedia/reel/DfL7m6cPLq6/
- ffprobe (evidence/ffprobe.json): 44.10s, 1080x1920 H264 High 60/1 fps yuv420p + AAC 48000 Hz 2ch, 823 kb/s
- Loudness (ebur128): -14.0 LUFS integrated, true peak -1.5 dBFS, LRA 1.9 LU
- blackdetect (d=0.5 pix_th=0.10): no black segments
- freezedetect (n=0.003 d=2): 6 static holds: 9.45s for 4.82s, 16.63s for 3.18s, 21.95s for 2.37s, 29.48s for 2.73s, 33.08s for 2.35s, 39.95s for 2.33s. Smooth-style still holds while narration continues; the fb-in Reel was approved with them.
- Scene cuts (scene>0.3): none (single-canvas Remotion camera, no hard cuts)
- fb-in gates (evidence/gates.json): {"duration_35_55": {"pass": true, "info": "44.1s"}, "first_frame_check": {"pass": true, "info": "tech=['Python'] broken_output=\"'Comments' card (red icon) struck out in red at ~1s (the wrong fix); SnackDash: 1 change, 9 files\" lit=98.9% (manifest+pixels; no OCR on box)"}, "tech_spelling": {"pass": true, "info": "clean"}, "empty_frame_check": {"pass": true, "info": "samples=88 min_lit=98.45% empt
- Facts: Code cards are short Python bad-vs-good illustrations (tech expert approved the Reel); no statistics claimed. Principles DRY/KISS/YAGNI/SRP/fail fast are standard software-engineering terms.
- tech expert Reel note: "New rules followed (strike hook, rail, in-place code swap, checklist). Cards small/empty lower half; hook wording awkward."

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: light mint canvas, headline 'Why can't anyone change your Python?' (Python in green accent); white 'Comments' card with red comment icon.
- 1s / 2s: 'Comments' struck out in red with an x badge (the wrong fix); captions 'Your code works,'.
- 3s: green-outlined 'Better rules' check card under the struck card, note 'SnackDash: 1 change, 9 files'; caption 'Why?'. Hook and broken idea visible by 1s.
- Labels (onscreen.json): Five rules senior devs follow / 1. DRY / 2. KISS / 3. YAGNI / 4. One job per function / 5. Fail fast / Five rules, easy changes
- last: animated ByteCode logo + SUBSCRIBED bell end card

## Transcript (transcript.txt; captions.srt from fb-in word timestamps)
Your code works, but nobody can change it. Why?
More comments won't save it. Senior developers follow five rules instead.
One. Don't repeat yourself. The same tax math in three places means three bugs. Write it once.
Two. Keep it simple. A plain if beats a clever one-liner nobody can read.
Three. You aren't gonna need it. Don't build a plugin system nobody asked for.
Four. One job per function. Split the one that saves, emails, and logs.
Five. Fail fast. Check bad input at the door, not three calls later.
Follow these five, and your code is easy to change again.

Scene timeline:
```
hook: 0.15s - 3.05s
map: 3.72s - 8.44s
dry: 9.02s - 15.38s
kiss: 15.94s - 20.90s
yagni: 21.56s - 26.16s
srp: 26.73s - 31.83s
fail: 32.50s - 37.18s
verdict: 37.78s - 41.06s
end: 44.10s
```

## Similarity vs recent uploads
```
# frame dHash (16x16=256 bits) Hamming distance, 60-remotion-senior-code-rules vs recent Shorts folders #46-#61; 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: no frames
47-neon-git-vs-github: frame0 87 | last 73
48-neon-java-char-plus-char: frame0 82 | last 77
49-neon-tabs-vs-spaces: frame0 89 | last 67
50-neon-aws-vs-azure: frame0 93 | last 69
51-neon-cicd-plain-english: frame0 85 | last 71
52-neon-linux-folders-plain-english: frame0 84 | last 71
53-neon-5-ways-devs-use-ai: frame0 83 | last 71
54-neon-languages-easiest-to-hardest: frame0 86 | last 86
55-neon-skills-hired-faster: frame0 85 | last 85
56-remotion-backend-one-map: frame0 57 | last 66
57-remotion-junior-mid-senior: frame0 60 | last 59
58-remotion-cs-concepts-map: frame0 61 | last 5
59-remotion-cpu-gpu-tpu-npu: frame0 57 | last 4
61-remotion-vpn-how-it-works: frame0 37 | last 5
```
All neon Shorts 75-98 bits at frame 0. #60 vs #61 (same day, 11:00 and 15:00): 37 bits at frame 0, just under the ~40 line: same light hook template (headline + struck-out wrong-idea card), but different topic, palette (mint/green vs lavender/violet), icon and words. Last frame 2-5 bits = shared ByteCode end card (expected). Not duplicates; C4 note on template sameness across same-day Shorts.
Title keyword overlap vs #46+ titles:
- #53 'How Developers Use AI for Coding (and Catch Its Bugs)': coding, developers
- #57 'Junior vs Mid vs Senior Developer: It's Not About Years': senior

## Metadata
- Title: 5 Coding Rules Senior Developers Never Break (DRY, KISS, YAGNI) (63 chars)
- Title candidates:
```
90 | 5 Coding Rules Senior Developers Never Break (DRY, KISS, YAGNI) | Top-N + senior developer curiosity, evergreen search terms DRY/KISS/YAGNI in parentheses, matches the 5 on-screen rules
86 | Your Code Works, But Nobody Can Change It. Why? | curiosity from the spoken hook, no search keyword
83 | Clean Code Explained: 5 Rules in 45 Seconds | Explained format, broad clean code keyword, weaker curiosity
78 | DRY vs KISS vs YAGNI: Coding Principles Explained | keyword list, implies a comparison the video does not make
```
- Description (description.txt, no angle brackets):
```
5 coding rules senior developers never break: your code works, but nobody can change it. More comments won't fix that. These rules will.
1. DRY (don't repeat yourself): the same tax math in three places means three bugs. Write it once.
2. KISS (keep it simple): a plain if beats a clever one-liner nobody can read.
3. YAGNI (you aren't gonna need it): don't build a plugin system nobody asked for.
4. One job per function: split the one that saves, emails and logs.
5. Fail fast: check bad input at the door, not three calls later.
Follow these five, and your code is easy to change again.

Watch next: How to Use AI as a Developer: 7 Senior Dev Rules: https://youtu.be/t_uXaF6orNk

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Which rule do you break most? Comment one word.
```
- Tags (14, 264 chars): clean code, coding principles, dry principle, kiss principle, yagni, single responsibility principle, fail fast, software design principles, senior developer, coding best practices, how to write clean code, programming tips, coding for beginners, software engineer
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- vidIQ keywords to check on search results pages: clean code, coding principles, dry kiss yagni, senior developer, coding best practices
- Pinned comment (post after public): Your code works, but nobody can change it. Which rule do you break most: DRY, KISS, YAGNI, one job per function, or fail fast? Comment one word.
- Comment question: Which rule do you break most? Comment one word. — No spoken comment question: the video opens on 'Your code works, but nobody can change it. Why?' and closes on 'Follow these five, and your code is easy to change again.' The description/pinned question is the IG caption question about the same 5 rules.
- Playlist: ByteCode Shorts: Coding Tips & Gotchas (coding best-practice tips; Coding Interview Prep is the fallback. If neither is in the dropdown, leave none.)
- Related video: t_uXaF6orNk "How to Use AI as a Developer: 7 Senior Dev Rules". Public long video (oEmbed title confirmed 2026-11-01 12:58 PKT). Same senior-developer-rules angle, and it is the long video fb-in linked in the IG caption. No clean-code long video exists. Runner-up: NS1a8GLcyao Vibe Coding Bugs: 5 Mistakes AI Agents Ship to Prod.
- Thumbnail: cover.png (fb-in approved cover, byte copy). Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-11-02 11:00 PKT
