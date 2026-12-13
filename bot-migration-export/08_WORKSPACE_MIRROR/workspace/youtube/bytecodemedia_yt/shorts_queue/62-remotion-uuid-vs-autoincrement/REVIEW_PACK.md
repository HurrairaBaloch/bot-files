# REVIEW PACK — YouTube Short #62 (as-is repost of approved fb-in Reel) — 2026-11-02
Status: UPLOADED GNQDs-Rw0Xw, scheduled 2026-11-04 11:00 PKT (GMT+0500 picker), playlist/tags/thumbnail/Related sdnCkl7NwlM set. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 90, 2026-11-02 ig_10:00). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/62-remotion-uuid-vs-autoincrement/reel.mp4
- sha256: 3514602b3c1d2a7ce16b1b04397628107dfa2f9f477478a9de8d1753855b6f1d (byte-identical copy of /workspace/instagram/reels/remotion-uuid-vs-autoincrement/out/reel.mp4, cmp exit 0; matches out/APPROVE.json and PUBLISHED.json; metadata-only repost). See evidence/sha256.txt
- Source Reel: IG 2026-11-02 10:00 PKT (fb-in slot ig_10:00), https://www.instagram.com/bytecodemedia/reel/DfOgYBuhy26/
- ffprobe (evidence/ffprobe.json): 52.00s, 1080x1920 H264 High 60/1 fps yuv420p + AAC 48000 Hz 2ch, 849 kb/s
- Loudness (ebur128): -14.0 LUFS integrated, true peak -1.4 dBFS, LRA 2.0 LU
- blackdetect (d=0.5 pix_th=0.10): no black segments
- freezedetect (n=0.003 d=2): 3 static holds: 20.32s for 2.18s, 24.65s for 2.10s, 26.75s for 2.97s. Smooth-style still holds while narration continues; the fb-in Reel was approved with them.
- Scene cuts (scene>0.3): none (single-canvas Remotion camera, no hard cuts)
- fb-in gates (evidence/gates.json): {"duration_35_55": {"pass": true, "info": "52.0s"}, "first_frame_check": {"pass": true, "info": "tech=['UUID'] broken_output=\"'/users/1, 2, 3' auto-increment card struck out, swapped to 'IDs that scale'; next ID = last + 1\" lit=13.0% (manifest+pixels; no OCR on box)"}, "tech_spelling": {"pass": true, "info": "clean"}, "empty_frame_check": {"pass": true, "info": "samples=104 min_lit=4.24% empty_a
- Facts: UUID v4 = 122 random bits and UUID v7 = 48-bit Unix millisecond timestamp first are from RFC 9562; uuidv7() is a built-in in PostgreSQL 18. tech expert approved the Reel (90). No statistics claimed.
- tech expert Reel note: "Revision verified: fixes in, captions measured y332-1596 inside the 285-1635 safe box, end card OK, concept-literal motions, distinct look."

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: dark teal dot-grid canvas, headline 'IDs 1, 2, 3 or UUID?'; teal card '# /users/1, 2, 3' with red hash icon.
- 1s: '1, 2' lit amber in the headline; the /users card is struck out in red with an x badge (wrong idea); caption 'Your user IDs go'.
- 2s / 3s: '1, 2, 3' all lit; teal-outlined check card 'IDs that scale' with note 'next ID = last + 1'; caption 'Is that bad?'. Hook and struck-out idea visible by 1s, payoff card at 3.0s.
- Labels (onscreen.json): Two servers, one ID 7 / ERROR: duplicate key / UUID v4: 122 random bits / Random IDs scatter the index / UUID v7: time first / New IDs land in order / In Postgres 18: uuidv7() / SELECT uuidv7(); / Many servers? UUID v7
- last: animated ByteCode logo + SUBSCRIBED bell end card

## Transcript (transcript.txt; captions.srt from fb-in word timestamps)
Your user IDs go 1, 2, 3. Is that bad?
Auto increment just counts up. But two servers can both hand out ID 7.
So teams switch to random UUIDs. Version 4 has 122 random bits, so servers never clash.
But random IDs scatter across the index, and the B tree pays.
UUID version 7 fixes this. RFC 9562 puts a 48 bit millisecond time stamp first, then random bits.
So new IDs sort by time, and inserts stay at the end.
In Postgres 18, just call UUID V7.
So remember. One small database? Auto increment. Many servers? UUID version 7.

Scene timeline:
```
hook: 0.15s - 3.19s
auto: 3.85s - 8.69s
v4: 9.34s - 17.28s
index: 17.97s - 21.83s
v7: 22.50s - 33.78s
order: 34.37s - 37.87s
pg: 38.41s - 41.75s
verdict: 42.37s - 48.85s
end: 52.00s
```

## Similarity vs recent uploads
```
# frame dHash (16x16=256 bits) Hamming distance, 62-remotion-uuid-vs-autoincrement vs recent Shorts folders #46-#61; 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: no frames
47-neon-git-vs-github: frame0 86 | last 80
48-neon-java-char-plus-char: frame0 81 | last 84
49-neon-tabs-vs-spaces: frame0 84 | last 82
50-neon-aws-vs-azure: frame0 82 | last 76
51-neon-cicd-plain-english: frame0 88 | last 78
52-neon-linux-folders-plain-english: frame0 73 | last 80
53-neon-5-ways-devs-use-ai: frame0 74 | last 80
54-neon-languages-easiest-to-hardest: frame0 95 | last 97
55-neon-skills-hired-faster: frame0 92 | last 78
56-remotion-backend-one-map: frame0 66 | last 71
57-remotion-junior-mid-senior: frame0 59 | last 56
58-remotion-cs-concepts-map: frame0 66 | last 30
59-remotion-cpu-gpu-tpu-npu: frame0 56 | last 31
60-remotion-senior-code-rules: frame0 53 | last 33
61-remotion-vpn-how-it-works: frame0 58 | last 28
```
Frame 0 is 53-95 bits from every recent Short (closest #60 at 53, #59 at 56); nothing under the ~40 near-duplicate line. Hook template differs from #60/#61 (dark teal dot-grid canvas, not their light canvas). Last frame 28-33 bits vs #58-#61 = shared ByteCode end card (expected). Not a duplicate.
Title keyword overlap vs #46+ titles:
- #50 'AWS vs Azure: Which Cloud Should You Learn First?': should
- #53 'How Developers Use AI for Coding (and Catch Its Bugs)': use

## Metadata
- Title: Auto-Increment vs UUID: Which ID Should Your Database Use? (58 chars)
- Title candidates:
```
90 | Auto-Increment vs UUID: Which ID Should Your Database Use? | tech-war comparison with both search keywords first, broad question matches the on-screen hook and verdict
87 | Your User IDs Go 1, 2, 3. Is That Bad? | curiosity straight from the spoken hook, no search keyword
84 | UUID v4 vs UUID v7 vs Auto-Increment Explained | keyword-rich, flatter, three-way list
79 | Database Primary Keys Explained in Plain English | broad, but the video is specifically about ID types
```
- Description (description.txt, no angle brackets):
```
Auto-increment vs UUID: which ID should your database use? Your user IDs go 1, 2, 3. Is that bad?
Auto-increment just counts up, but two servers can both hand out ID 7.
UUID v4 has 122 random bits, so servers never clash. But random IDs scatter across the B-tree index.
UUID v7 (RFC 9562) puts a 48-bit millisecond timestamp first, so new IDs sort by time and inserts stay at the end.
In PostgreSQL 18: SELECT uuidv7();
Rule of thumb: one small database, auto-increment. Many servers, UUID v7.

Watch next: Database Indexing Explained: 1 Line, 2,960x Faster Query: https://youtu.be/sdnCkl7NwlM

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Which ID does your app use? Comment one word.
```
- Tags (15, 213 chars): uuid vs auto increment, uuid, auto increment, uuid v7, uuid v4, primary key, database design, postgresql, sql, b-tree index, database indexing, distributed systems, backend development, system design, sql tutorial
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- vidIQ keywords to check on search results pages: uuid vs auto increment, uuid v7, primary key, database design, postgresql uuid
- Pinned comment (post after public): Your user IDs go 1, 2, 3. Is that bad? Which ID does your app use: auto-increment, UUID v4 or UUID v7? Comment one word. Why indexes matter: https://youtu.be/sdnCkl7NwlM
- Comment question: Which ID does your app use? Comment one word. — No spoken comment question: the video opens on 'Your user IDs go 1, 2, 3. Is that bad?' and closes on the verdict 'One small database? Auto increment. Many servers? UUID version 7.' The description/pinned question is the IG caption question ('which ID does your app use?').
- Playlist: System Design & Backend, Explained (database design / backend explainer; Coding Interview Prep is the fallback. If neither is in the dropdown, leave none.)
- Related video: sdnCkl7NwlM "Database Indexing Explained: 1 Line, 2,960x Faster Query". Public long video (oEmbed title confirmed 2026-11-02 12:50 PKT). Database topic per the locked rule (SQL/database Shorts go to sdnCkl7NwlM), and the Short's core point is how ID choice affects the B-tree index. Runner-up: _VLi0aG-BO4 Backend Finally Makes Sense (the long video fb-in linked in the IG caption).
- Thumbnail: cover.png (fb-in approved cover, byte copy). Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-11-04 11:00 PKT
