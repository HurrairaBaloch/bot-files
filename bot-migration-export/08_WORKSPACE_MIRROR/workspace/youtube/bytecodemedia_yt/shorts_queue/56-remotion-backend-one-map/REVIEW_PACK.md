# REVIEW PACK — YouTube Short #56 (as-is repost of approved fb-in Reel) — 2026-10-30
Status: STAGED, NOT UPLOADED. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 87, 2026-10-30 ig_10:00). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/56-remotion-backend-one-map/reel.mp4
- sha256: d77698a548aac463fa711cb669a52c8f54b2956db2cfd7b719cf0398d7364b6e (copied byte-identical from /workspace/instagram/reels/remotion-backend-one-map/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut). See evidence/sha256.txt
- Source Reel: IG 2026-10-30 10:00 PKT (fb-in slot ig_10:00), https://www.instagram.com/reel/DfGx_psBOQi/
- ffprobe (evidence/ffprobe.json): 44.70s, 1080x1920 H264 High 60fps yuv420p + AAC 48000 Hz 2ch, 9:16, 1056 kb/s
- Loudness (ebur128, evidence/loudness_ebur128.txt): -14.0 LUFS integrated, true peak -1.5 dBFS, LRA 2.0 LU
- blackdetect (d=0.5 pix_th=0.10): no black segments
- freezedetect (n=0.003 d=2): 5 static holds: 5.88s for 2.73s, 21.02s for 2.07s, 26.83s for 2.58s, 32.95s for 2.12s, 39.63s for 2.98s. These are the smooth style's still holds between camera moves while the narration keeps playing (evidence/scene_timeline.txt); the fb-in Reel was approved with them. Not dropped/frozen video, but noted (C6).
- Scene cuts (ffmpeg scene>0.3, evidence/scene_cuts.txt): none (single-canvas Remotion camera, no hard cuts)
- fb-in gates (evidence/gates.json): all PASS
- Style: smooth Remotion style (60fps, clean font, soft cards, ease-out), the current standard (Waqas 2026-10-29 21:22 PKT)
- Facts: plain-language explainer, no code snippet run needed (no code on screen besides the mock DevTools panel GET /checkout, HTTP 504, 8.02 s); no statistics claimed.

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: green/black headline '8 seconds to load. Which layer?'; DevTools Network mock window 'GET /checkout', red 'HTTP 504 Gateway Timeout', red 'time: 8.02 s', waterfall bar; red stopwatch icon tile. Topic and broken output visible at 0s.
- 1s: same composition plus kinetic captions 'Your page takes eight'
- 2s / 3s: same composition; caption 'Which layer is slow?' (hook ends 3.61s), then the camera moves to the map (map 4.28s)
- Map labels (onscreen.json): The whole backend, Client, DNS, Load balancer, App server, Cache, Database, Queue, File storage, CDN, 'Slow page? Walk the map'
- last: loops back to the frame-0 composition (headline + 504 panel + stopwatch), so the Short loops cleanly

## Transcript (transcript.txt; captions.srt built from fb-in word timestamps work/words.json; word list in evidence/transcript.txt; whisper not installed on the box)
Your page takes eight seconds to load. Which layer is slow?
Here is every layer a request passes through, in one map.
First, DNS turns the site name into an address.
A load balancer spreads users across many servers.
The app server runs your code.
Before it asks the database, it checks the cache, a fast memory shelf.
The database keeps everything for good.
Slow jobs, like sending emails, wait in a queue and run later.
Big files, like images, live in file storage, usually behind a CDN.
So when a page is slow, don't guess. Walk the map, box by box, and you will find the slow layer. Start at the top.

Scene timeline (evidence/scene_timeline.txt):
```
hook: 0.15s - 3.61s
map: 4.28s - 7.68s
dns: 8.21s - 11.19s
lb: 11.85s - 14.89s
app: 15.63s - 17.47s
cache: 17.88s - 22.44s
db: 23.07s - 25.07s
queue: 25.75s - 29.77s
files: 30.34s - 35.70s
verdict: 36.20s - 43.44s
end: 44.70s
```

## Similarity vs recent uploads
Frame dHash (evidence/similarity_framehash.txt):
```
# frame dHash (16x16=256 bits) Hamming distance, 56-remotion-backend-one-map vs recent Shorts folders #46-#57; 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: no frames
47-neon-git-vs-github: frame0 84 | last 87
48-neon-java-char-plus-char: frame0 99 | last 85
49-neon-tabs-vs-spaces: frame0 82 | last 83
50-neon-aws-vs-azure: frame0 96 | last 87
51-neon-cicd-plain-english: frame0 92 | last 81
52-neon-linux-folders-plain-english: frame0 93 | last 89
53-neon-5-ways-devs-use-ai: frame0 88 | last 85
54-neon-languages-easiest-to-hardest: frame0 91 | last 94
55-neon-skills-hired-faster: frame0 98 | last 93
57-remotion-junior-mid-senior: frame0 41 | last 41
```
#46 folder keeps no frames/ (not compared). All neon Shorts #47-#55: 72-99 bits (far above the ~40 near-duplicate line). Vs the other new smooth-style Short (#57): 41 bits at frame 0 and last: same smooth template (headline + mock window + icon tile, light background), but a different topic, palette (green vs orange), mock window and icon. Not a duplicate, but close to the line (C4 note: the smooth style is the new standard for all new videos; they post a day apart).
Title keyword overlap vs #46-#56 titles:
- #46 'Why Your API Key Is Undefined in Node.js (.env Explained)': explained
- #51 'CI/CD Explained: How Code Ships Without Pressing Deploy': explained
- #52 'Linux File System Explained: There Is No Settings Folder': explained

## Metadata
- Title: Backend Explained: Which of 8 Layers Makes Your Page Slow? (58 chars)
- Title candidates (title_candidates.txt):
```
90 | Backend Explained: Which of 8 Layers Makes Your Page Slow? | keyword first (backend explained), number 8 = the 8 boxes on the map, curiosity question from the on-screen hook; does not copy the long video title
85 | How the Backend Works: Every Layer in One Map | strong search keyword, but close to the long video title Backend Finally Makes Sense: Every Layer in One Map
80 | Your Page Takes 8 Seconds. Which Backend Layer Is Slow? | pain hook first, keyword later
74 | DNS, Load Balancer, Cache, Queue: Backend in One Map | tool names, a list, weak curiosity
```
- Description: description.txt (grep '[<>]' = 0; Watch next line to the Related video, Follow line with Instagram + Facebook, Subscribe link, the fixed hashtags, comment question)
```
Backend explained in one map: your page takes 8 seconds to load, so which layer is actually slow?
Every request passes through the same backend layers. Walk them box by box instead of guessing:
1. Client: your browser or app sends the request
2. DNS: turns the site name into an address
3. Load balancer: spreads users across many servers
4. App server: runs your code
5. Cache: a fast memory shelf, checked before the database
6. Database: keeps everything for good
7. Queue: slow jobs like sending emails wait and run later
8. File storage: big files like images, usually behind a CDN
Slow page? Don't guess. Walk the map, box by box, and start at the top.

Watch next: What Happens When You Type a URL? Finally Makes Sense: https://youtu.be/EQ4_VQ7Ktyc

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Which box do you always blame first? Comment one word.
```
- Tags (15, 249 chars): backend explained, how backend works, backend development, backend developer, system design, system design for beginners, load balancer, dns explained, caching, database, message queue, cdn, web development, why is my website slow, software engineer
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- vidIQ: vidIQ not checked (no browser in this step). Keywords to check: backend explained, how backend works, system design for beginners, load balancer, why is my website slow
- Pinned comment (post after public): Your page takes 8 seconds to load. Which box do you always blame first: DNS, load balancer, app server, cache, database, queue or file storage? Comment one word.
- Comment question: Which box do you always blame first? Comment one word. — No spoken comment question: the video opens on the question 'Which layer is slow?' (on screen '8 seconds to load. Which layer?') and closes on 'Walk the map, box by box... Start at the top.' The description/pinned question is the same as the IG caption question ('Which box do you always blame first? Comment one word.') and is about the same 8 boxes.
- Playlist: System Design & Backend, Explained (backend layers topic; the playlist used by #50-#52 and the backend map long video (upload_plan.md).)
- Related video: EQ4_VQ7Ktyc "What Happens When You Type a URL? Finally Makes Sense". FALLBACK. The on-topic video is the new backend map long video _VLi0aG-BO4 'Backend Finally Makes Sense: Every Layer in One Map' (tech expert APPROVE 88), but its planned public time is 2026-10-30 16:00 PKT, 1 hour AFTER this Short goes public at 15:00, and oEmbed returns not-public at 12:55 PKT (it is not logged in uploaded.json/upload_log.md; upload_plan.md still says BUILT ONLY, while fb-in's calendar says public 16:00). Closest public topic video: EQ4_VQ7Ktyc (public long video, oEmbed title confirmed 2026-10-30 12:55 PKT), the request path from typing a URL through DNS to the server and back, which is the same walk as this map. Runner-ups: bG45lhLqm9g NGINX Explained (Short, load balancer/reverse proxy), 2Co6W-z2N4k Monolith vs Microservices (Short). FOLLOW-UP: after _VLi0aG-BO4 is confirmed Public (16:00 PKT or later), swap Related to _VLi0aG-BO4 and replace the description with description_after_backend_map_public.txt (only the Watch next line changes).
- Thumbnail: cover.png (fb-in approved cover, byte copy). Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-10-30 15:00 PKT (Studio dialog GMT-0700: Oct 30, 2026 03:00 (GMT-0700 Local Time, 24h); double-check the month is October). Fills the slot freed by #54 GuWE8vxLlCE (pulled 2026-10-29, private, unscheduled; Waqas: must not be posted)

## QC notes
- sha match, 9:16 1080x1920 60fps, 44.7s (under 60s), -14.0 LUFS / TP -1.5 dBFS, no black frames, no hard cuts, no angle brackets in description/title/tags.
- Static holds flagged by freezedetect (listed above): narration continues over them; not blocking.
- tech expert Reel note carried over as-is (metadata-only repost): "clean smooth style; final map text small".
