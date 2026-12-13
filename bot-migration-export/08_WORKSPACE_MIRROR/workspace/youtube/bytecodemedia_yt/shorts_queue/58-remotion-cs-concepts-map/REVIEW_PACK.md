# REVIEW PACK — YouTube Short #58 (as-is repost of approved fb-in Reel) — 2026-10-31
Status: STAGED (upload follows in this run; see UPLOADED.txt). Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 86, 2026-10-31 ig_10:00). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/58-remotion-cs-concepts-map/reel.mp4
- sha256: 1924074aeee9335f1af2ead4c68d47e61364e3ab00b222f544e7a8cabe56bd1c (copied byte-identical from /workspace/instagram/reels/remotion-cs-concepts-map/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut). See evidence/sha256.txt
- Source Reel: IG 2026-10-31 10:00 PKT (fb-in slot ig_10:00), https://www.instagram.com/bytecodemedia/reel/DfJWx69BOpL/
- ffprobe (evidence/ffprobe.json): 53.50s, 1080x1920 H264 High 60fps yuv420p + AAC 48000 Hz 2ch, 9:16, 625 kb/s
- Loudness (ebur128, evidence/loudness_ebur128.txt): -14.0 LUFS integrated, true peak -1.4 dBFS, LRA 2.0 LU
- blackdetect (d=0.5 pix_th=0.10): no black segments
- freezedetect (n=0.003 d=2): 8 static holds: 1.72s for 2.35s, 6.98s for 3.35s, 11.55s for 5.02s, 17.42s for 4.68s, 23.80s for 4.88s, 29.50s for 5.33s, 37.50s for 2.98s, 42.60s for 4.23s. These are the smooth style's still holds between camera moves while the narration keeps playing (evidence/scene_timeline.txt); the fb-in Reel was approved with them. Not dropped/frozen video, but noted (C6).
- Scene cuts (ffmpeg scene>0.3, evidence/scene_cuts.txt): none (single-canvas Remotion camera, no hard cuts)
- fb-in gates (evidence/gates.json): all PASS
- Style: smooth Remotion style (60fps, clean font, soft cards, ease-out), the current standard (Waqas 2026-10-29 21:22 PKT)
- Facts: plain-language explainer, no code snippet run needed (no code on screen besides the mock API GET /search mock panel with a nested O(n^2) loop); no statistics claimed.

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: black/purple headline 'Instant -> 41 s. Why?'; API GET /search mock window: users 1,000 0.04 s, red users 1,000,000 41.2 s, red nested loop # O(n^2); red hourglass tile. Hook and broken output visible at 0s.
- 1s / 2s / 3s: same composition plus kinetic captions 'Your search went from' / 'instant to forty-one seconds.'
- Labels (onscreen.json): 6 ideas, one map / Big-O / Recursion / Hash table / Trees & graphs / Stack vs heap / Concurrency / Learn all six
- last: animated ByteCode logo + SUBSCRIBED button end card

## Transcript (transcript.txt; captions.srt built from fb-in word timestamps work/words.json; word list in evidence/transcript.txt; whisper not installed on the box)
Your search went from instant to forty-one seconds. Why?
Six computer science ideas explain bugs like this. Here they are, in one map.
Big O tells you how work grows as data grows. A loop inside a loop gets slow, fast.
Recursion is a function that calls itself on a smaller piece, like folders inside folders.
A hash table finds any item by its key in one step, like a coat check ticket.
Trees and graphs store connections. Folders are a tree. Your friends list is a graph.
The stack holds short-lived function data. The heap holds objects that live longer.
Concurrency means many tasks at once. Two tasks touching the same data can collide.
Learn these six, and forty-one seconds goes back to instant.

Scene timeline (evidence/scene_timeline.txt):
```
hook: 0.15s - 3.65s
map: 4.30s - 9.72s
bigo: 10.32s - 15.86s
rec: 16.56s - 22.48s
hash: 23.22s - 28.04s
tree: 28.67s - 34.17s
mem: 34.83s - 39.85s
conc: 40.49s - 46.19s
verdict: 46.83s - 50.17s
end: 53.50s
```

## Similarity vs recent uploads
Frame dHash (evidence/similarity_framehash.txt):
```
# frame dHash (16x16=256 bits) Hamming distance, 58-remotion-cs-concepts-map vs recent Shorts folders #46-#59; 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: no frames
47-neon-git-vs-github: frame0 88 | last 72
48-neon-java-char-plus-char: frame0 85 | last 80
49-neon-tabs-vs-spaces: frame0 94 | last 72
50-neon-aws-vs-azure: frame0 100 | last 70
51-neon-cicd-plain-english: frame0 92 | last 70
52-neon-linux-folders-plain-english: frame0 83 | last 72
53-neon-5-ways-devs-use-ai: frame0 88 | last 74
54-neon-languages-easiest-to-hardest: frame0 91 | last 85
55-neon-skills-hired-faster: frame0 94 | last 82
56-remotion-backend-one-map: frame0 56 | last 69
57-remotion-junior-mid-senior: frame0 47 | last 62
59-remotion-cpu-gpu-tpu-npu: frame0 36 | last 3
```
#46 folder keeps no frames/ (not compared). All neon Shorts #47-#55: 79-100 bits at frame 0 (far above the ~40 near-duplicate line). Vs smooth Shorts #56/#57: 47-56 bits. #58 vs #59 (posting the same day, 11:00 and 15:00): 36 bits at frame 0 (same smooth hook template: headline + mock window + red icon tile, but different topic, palette purple vs orange, panel and icon) and 3 bits at the last frame (the shared ByteCode logo + subscribe end card, expected). Not duplicates; C4 note on template sameness.
Title keyword overlap vs #46-#56 titles:
- #55 '6 Developer Skills That Get You Hired Faster (In Order)': 6

## Metadata
- Title: 6 Computer Science Concepts Every Programmer Must Know (54 chars)
- Title candidates (title_candidates.txt):
```
90 | 6 Computer Science Concepts Every Programmer Must Know | broad evergreen search phrase (computer science concepts / every programmer should know), Top-N format, matches on-screen 6 ideas, one map
86 | Why Your Code Went From Instant to 41 Seconds (6 CS Ideas) | curiosity from the hook, keyword later
83 | Computer Science Explained: 6 Ideas in One Map | Explained format, weaker search phrase
78 | Big O, Recursion, Hash Tables: CS Basics in 50 Seconds | keywords but list-like, narrow
```
- Description: description.txt (grep '[<>]' = 0; Watch next line to the Related video, Follow line with Instagram + Facebook, Subscribe link, the fixed hashtags, comment question)
```
6 computer science concepts every programmer must know: your search went from instant to 41 seconds. Why? One of these ideas explains it.
1. Big O: how work grows as data grows. A loop inside a loop gets slow, fast.
2. Recursion: a function that calls itself on a smaller piece, like folders inside folders.
3. Hash table: finds any item by its key in one step, like a coat check ticket.
4. Trees and graphs: how connections are stored. Folders are a tree, your friends list is a graph.
5. Stack vs heap: short-lived function data vs objects that live longer.
6. Concurrency: many tasks at once, and how two tasks touching the same data collide.
Learn these six, and 41 seconds goes back to instant.

Watch next: Database Indexing Explained: 1 Line, 2,960x Faster Query: https://youtu.be/sdnCkl7NwlM

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Which one still confuses you? Comment one word.
```
- Tags (14, 269 chars): computer science, computer science concepts, computer science for beginners, programming concepts, coding for beginners, big o notation, recursion, hash table, data structures, data structures and algorithms, stack vs heap, concurrency, learn to code, software engineer
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- vidIQ: vidIQ not checked (no browser in this step). Keywords to check: computer science concepts, programming concepts, big o notation, data structures and algorithms, computer science for beginners
- Pinned comment (post after public): Your search went from instant to 41 seconds. Which of the 6 still confuses you: Big O, recursion, hash table, trees, stack vs heap or concurrency? Comment one word.
- Comment question: Which one still confuses you? Comment one word. — No spoken comment question: the video opens on 'Instant to 41 s. Why?' and closes on 'Learn these six, and forty-one seconds goes back to instant.' The description/pinned question is the IG caption question about the same 6 ideas.
- Playlist: Coding Interview Prep (CS fundamentals are core interview prep; no CS-basics playlist exists. If missing from the dropdown, leave none.)
- Related video: sdnCkl7NwlM "Database Indexing Explained: 1 Line, 2,960x Faster Query". Public long video (oEmbed title confirmed 2026-10-31 13:00 PKT). This Short's hook is a search that went from instant to 41 seconds because of how work grows with data (Big O), and the indexing video is exactly that fix (a slow query made fast with a tree index), so it is the closest on-topic long video. No CS-fundamentals long video exists. Runner-ups: 0YzZpwNnViw System Design Interview: 5 Mistakes (the link fb-in used in the IG caption, but interviews not CS basics), _VLi0aG-BO4 Backend Finally Makes Sense.
- Thumbnail: cover.png (fb-in approved cover, byte copy). Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-11-01 11:00 PKT (Studio dialog: Nov 1, 2026 11:00 (dialog default GMT+0500 Local Time; enter PKT directly; double-check the month is November))

## QC notes
- sha match, 9:16 1080x1920 60fps, 53.5s (under 60s), -14.0 LUFS / TP -1.4 dBFS, no black frames, no hard cuts, no angle brackets in description/title/tags.
- Static holds flagged by freezedetect (listed above): narration continues over them; not blocking.
- tech expert Reel note carried over as-is (metadata-only repost): "Fixed camera, full grid in frame, no dead frames, safe zone and end card OK. Grid 0.956x accepted (width-limited).".
