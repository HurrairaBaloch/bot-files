# REVIEW PACK: The Whole Backend in One Map (built 2026-10-29 PKT; NOT uploaded, NOT scheduled)
Tech expert score: 88 (approved, thumb A banner change requested and applied).
Planned slot: Fri Oct 30 2026 16:00 PKT (pending APPROVE.json).

- video.mp4 sha256: 4fe78454f6e09ec060356e94e9ecb797a2548e623a7f5cf6bc1f3de0daf6a77f (v3, 2026-10-29: SUBSCRIBE box now has channel avatar avatar_800.png + red SUBSCRIBE pill + bell; v2 kept as video_SUPERSEDED_v2.mp4. v2 notes: 2026-10-29: mid-video like/subscribe ask + baked WATCH NEXT thumbnail + spoken subscribe line on end card; v1 kept as video_SUPERSEDED_v1.mp4, do not upload)
- Duration: 4:43.30 (283.30 s), 1920x1080 30fps H.264 CRF18 + AAC 320k 48kHz
- Loudness: -14.0 LUFS integrated, true peak -2.4 dBTP
- Voice: Kokoro af_heart (speed 0.86), 743 words / 283.3 s = 157 wpm overall
- Thumbnail A: thumb_A.png sha256 cd8729f7033d2cfbd725cbe287651fae09daa7a558899e1247630f9f803a745a ("WHERE YOUR CLICK GOES", full 9-box neon map; regenerated 2026-10-29 after tech expert review, old "THE WHOLE BACKEND" version renamed thumb_A_SUPERSEDED_old_THE_WHOLE_BACKEND.png, do not upload)
- Thumbnail B: thumb_B.png sha256 16cfb2b0dd19a20c34438884a9cf98ff02c79418b0fcb4de28c2db78714bbd1d ("1 CLICK = 8 SYSTEMS?" BUY button vs 8 tiles, 2 lit, "most devs know 2")
- Contact sheet: contact_sheet.png (every 15 s + 4:35)
- Metadata: title.txt, description.txt, tags.txt (14), pinned_comment.txt, chapters.txt, captions.srt, end_screen.txt, upload_plan.md; research/NOTES.md

## Chapters (from actual audio)
0:00 You click Buy: 8 systems wake up
0:13 1. Client: the customer at the counter
0:30 2. DNS: the internet's phone book
0:50 3. CDN: copies close to your users
1:14 4. Load balancer: the restaurant host
1:41 5. API server: where your code runs
2:09 6. Cache: hot data in memory
2:31 7. Database: the source of truth
2:58 8. Queue and workers: jobs in the background
3:23 9. Object storage: files by key
3:50 The whole backend map + verdict
4:21 Watch next

## Self-check
- Style: one 9-box map grows box by box on the right while a left panel gives WHAT IT DOES + EVERYDAY ANALOGY + one fact line; numbered badge + title top-left (00-11) with orange underline; map animates to full screen at 3:46 with each box highlighted on its cue; verdict dims all but API server + database ("DAY ONE"); end card at ~4:24.
- Hook: BUY button on frame 0, pressed on "Buy", 8 tiles pop on "eight", two light up on "two" (all within ~6 s).
- No greeting/logo intro, own vector icons, no third-party logos.
- Facts: DNS name to IP (203.0.113.7 is a reserved documentation example IP, labelled "example"); CDN copies near users; LB skips failed servers; stateless API servers; Redis in-memory; PostgreSQL transactions all-or-nothing; RabbitMQ / Amazon SQS queues; Amazon S3 launched March 2006.
- Captions burned in from script text, word highlight from per-sentence whisper alignment; whisper re-check of all 66 sentences >= 0.95 match except 3 short hook/client lines where the checker itself glitched (aligner scored them 1.00).
- Description: no angle brackets, subscribe + Follow lines, Watch next 58znTaYTDqE, hashtags #coding #programming #developer #softwareengineer #tech.
- v2 additions: spoken ask at 2:54.3 (61.5% of runtime, end of 07 Database section): 'If this map is helping, hit like and subscribe for more.'; end card from 4:21.6 (last 21.7 s) with the CPU video's real thumbnail + TAP TO WATCH; spoken 'And subscribe, so you never miss the next map.' over the end card. End-screen elements: 4:23.3-4:43.3, box positions unchanged.
