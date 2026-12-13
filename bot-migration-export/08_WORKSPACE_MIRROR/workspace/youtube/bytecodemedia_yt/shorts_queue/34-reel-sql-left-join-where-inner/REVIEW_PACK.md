# REVIEW_PACK: reel-sql-left-join-where-inner (YouTube Short, SQL Interview Question #13)
Generated: 2026-10-19 ~09:30 PKT · Producer: ByteCode YouTube
Status: **HOLD, awaiting tech expert APPROVE for sha256 `1a4c169ff21094a71726aeea2c80798fdd5f53dd88958d9cff79dd26e12e900b`. Not uploaded.**
Planned publish: **2026-10-19 15:00 PKT** if APPROVE lands by ~14:55 (the 10:00 slot goes to #33 setTimeout if you approve it); otherwise the next free slot.

## 0. What changed vs the FB Reel you approved (87 at 2026-10-18 08:45, same sha `1a4c169f…900b`)
**Nothing in the video.** As-is repost (metadata only, no re-cuts, per the 2026-10-18 00:40 correction). The mp4 and cover are byte-identical to fb-in's `out/reel.mp4` / `out/cover.png`. Only the YouTube title, description, tags, comment question and related video are new.

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/34-reel-sql-left-join-where-inner/reel.mp4`
- sha256: `1a4c169ff21094a71726aeea2c80798fdd5f53dd88958d9cff79dd26e12e900b` (`evidence/sha256.txt`), matches `/workspace/instagram/reels/reel-sql-left-join-where-inner/out/reel.mp4` and your APPROVE.json
- Cover: `cover.png` (fb-in versus red/teal cover, "LEFT JOIN / LOST ROWS" in big type: topic + problem)
- Source Reel: published on FB 2026-10-18 10:30 PKT
- Related video **sdnCkl7NwlM** (Database Indexing Explained, our SQL long video) · Playlist: Interview Questions · Not made for kids · Science & Technology · English · AI-voice disclosure ticked

## 2. ffprobe
h264 1080x1920 30 fps (1609 frames) · AAC 48 kHz mono ~202k · video 53.63 s, audio 53.70 s, container 53.70 s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true)
Integrated **-14.5 LUFS** · LRA 2.5 LU · true peak **-1.4 dBFS** (`evidence/ebur128.txt`). Inside the -14 LUFS / TP <= -1 rule.

## 4. blackdetect / freezedetect / silence (C6)
- blackdetect (d=0.15, pix_th=0.10): **0 segments**.
- freezedetect n=0.01, d=2 s: 5 low-motion holds (12.97 s 2.3 s, 26.7 s 2.0 s, 30.1 s 2.0 s, 45.37 s 2.73 s, 48.4 s 2.2 s). At **n=0.001: 0 holds**, so captions keep changing; these are static cards, not frozen frames.
- silencedetect (<-40 dB, ≥0.7 s): **0 gaps**.
- Note: a white diagonal wipe is mid-transition at 29.9–30.1 s (`frames/f_30s.png`), the template's swipe into the fix card, not a glitch.

## 5. Scene cuts
ffmpeg scene>0.08 clusters at 3.53, 9.1, 16.3, 22.57, 29.9, 37.67, 43.4, 50.6, 53.27 s (`evidence/scenecuts_raw.txt`). Builder timeline (`evidence/scene_cuts.txt`):
```
# Scene-cut list (builder segment cuts = scene boundaries; ffmpeg scene>0.3 detections below)
   0.00s ->    3.51s  hook
   3.51s ->    9.07s  demo
   9.07s ->   16.30s  analogy
  16.30s ->   22.54s  how1
  22.54s ->   29.87s  how2
  29.87s ->   37.65s  fix
  37.65s ->   43.39s  summary
  43.39s ->   50.57s  cta
  50.57s ->   53.26s  loop

# ffmpeg scene>0.3 detections: 5
3.533s
9.100s
22.567s
29.900s
37.667s
```

## 6. Transcript + subtitles
```
[hook] 0.00-3.51s  Your left join returns 1 row instead of 3.
[demo] 3.51-9.07s  Why did the where clause delete your users? Run it, and only Ana comes back.
[analogy] 9.07-16.30s  Think of a class roster matched to homework. Keep only done rows, and kids with no homework vanish.
[how1] 16.30-22.54s  The left join keeps everyone first. Users with no matching paid order get nulls.
[how2] 22.54-29.87s  Then where checks each row. Null equals paid is never true, so those rows drop, like an inner join.
[fix] 29.87-37.65s  The fix: move the filter into the on clause. Now all 3 users stay, with nulls where nothing matched.
[summary] 37.65-43.39s  Filter in where, and unmatched rows disappear. Filter in on, and they stay.
[cta] 43.39-50.57s  Tag the teammate whose report is missing customers. Which clause gets the filter: where, or on?
[loop] 50.57-53.26s  Still filtering your left join in where?
```
Keyword "left join" spoken at 0.18–0.86 s and on screen from frame 0. Loop line "Still filtering your left join in where?" returns to the hook.
Files: `transcript.txt`, `captions.srt`, `evidence/transcript_words.json` (word timestamps). Word sync max |offset| 0.047 s, OK (`evidence/sync_report.json`).

## 7. Key frames
`frames/f_00s.png`, `f_01s`, `f_02s`, `f_03s`, `f_05s`, `f_06s`, `f_08_5s`, then every 5 s to 50 s, `f_last.png`. Contact sheets: `frames/contact_hook.png` (0, 1, 3, 5 s, last), `frames/contact_demo.png` (6.0 s, 8.5 s), `frames/contact.png` (10–45 s). fb-in per-segment QA: `/workspace/instagram/reels/reel-sql-left-join-where-inner/out/qa/`.
**0–1 s hard rule:** frames 0 and 1 show "Interview Question #13 / your LEFT JOIN lost rows / 3 users in, 1 row out" in big type. Topic + problem readable on a phone. PASS.
**6.0 s output rule (README 2026-10-19):** real output `Ana|50` is on screen under the query at 6.0 s (`frames/f_06s.png`), with a "BILAL + ZOYA GONE" stamp by 8.5 s. PASS.

## 8. Code on screen + sandbox (C1, C2)
Demo card (3.5–9.1 s): `SELECT u.name, o.total FROM users u LEFT JOIN orders o ON o.user_id = u.id WHERE o.status = 'paid';` → `Ana|50`.
Fix card (29.9–37.7 s): filter moved to `ON o.user_id = u.id AND o.status = 'paid'` → `Ana|50, Bilal|NULL, Zoya|NULL`.
Re-run today (`evidence/sandbox_run.txt`, sqlite3, `assets/run_demo.sh`, exit 0): WHERE → Ana|50; ON → Ana|50, Bilal|NULL, Zoya|NULL; 3 users in table. Matches screen and voice. fb-in checker `evidence/sandbox_code_run.txt`: RESULT PASS.
Accuracy: WHERE runs after the outer join and NULL = 'paid' is not true, so unmatched rows drop; an ON restriction runs before the join (SQLite SELECT + NULL docs, PostgreSQL 7.2.1.1, `evidence/sources.txt`).

## 9. Watermark / safe zone / audio (C3, C6, C7)
- Only our @bytecodemedia handle; clean master, no IG/FB UI.
- Safe zone report from fb-in: `evidence/safe_zone_report.json`.
- Voice Kokoro af_heart (AI TTS, speed 0.82), so the altered/synthetic disclosure gets ticked. Music quiz_pizzicato_96bpm + gameshow SFX, self-generated CC0 (`evidence/audio_mix_report.json`), music -22.6 dB under speech.

## 10. Similarity vs recent uploads (C3, C4)
fb-in similarity vs 28 Reels: max script trigram Jaccard **0.008** (reel-sql-where-null), near_duplicate false (`evidence/similarity_and_watermark.json`). The closest YouTube upload is #31 SQL WHERE = NULL (different concept: NULL comparison vs outer-join filtering). No JOIN Short on YouTube yet.
Template (C4): **quiz / versus red-teal**. The last upload in line (#33 setTimeout) is IDE/code style and #31/#32 were whiteboard, so this breaks the run.

## 11. Title / description / tags / hashtags / schedule
**Title (53 chars):** Left Join vs Inner Join: 1 WHERE Line Deleted 2 Users
**Alt titles:** 1) LEFT JOIN Returns 1 Row, Not 3? Move the Filter to ON · 2) SQL Left Join Returns 1 Row, Not 3? Move the Filter to ON
Picked the main one because it opens on a real YouTube autocomplete query ("left join vs inner join") and the payoff (a WHERE line turns it into an inner join) is the video's point. title.py scores all three 84 against the cover text (only flag: cover repeats "left join"), 98 without the cover. Alt 2 is the strongest backup if you prefer the bigger "sql left join" keyword up front.
**Description:**
```
SQL interview question #13: why does a LEFT JOIN return 1 row instead of 3 when you add a WHERE filter?
The LEFT JOIN keeps every user first and fills NULLs where no paid order matches. Then WHERE o.status = 'paid' checks each row, NULL = 'paid' is never true, so the unmatched users drop and it behaves like an INNER JOIN. Fix: move the filter into the ON clause and all 3 users stay.
Code from the video (SQLite, 3 users): WHERE returns Ana|50 only; ON returns Ana|50, Bilal|NULL, Zoya|NULL.

Speed up slow SQL queries with an index: https://youtu.be/sdnCkl7NwlM

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: WHERE or ON?
```
**Pinned comment / comment question:** One word in the comments: WHERE or ON? (matches the spoken CTA at 43–50 s, "Which clause gets the filter: where, or on?")
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15, 399 chars):** sql left join, sql left join with condition, sql left join explained, left join vs inner join, difference between left join and inner join, sql joins interview questions and answers, sql interview questions, sql interview questions and answers for beginners, sql outer join explained, sql tutorial for beginners, database interview questions, coding interview, programming, coding, software engineer
**Keyword check:** YouTube autocomplete (`evidence/search_suggest.txt`, suggest API only, no watch/shorts pages) confirms "sql left join", "sql left join with condition", "sql left join explained", "sql outer join explained", "left join vs inner join", "difference between left join and inner join", "sql joins interview questions and answers", "sql interview questions and answers for beginners". **vidIQ scores not pulled this run** (needs a browser session on a search results page).
**Schedule:** 2026-10-19 15:00 PKT if approved in time.

## 12. Hooks: 5 scored variants (fb-in growth.py)
```
topic: Why LEFT JOIN + WHERE becomes an INNER JOIN
mistake: where on a left join
picked_formula: specific_problem
picked_score: 52 WEAK
picked: Your left join returns 1 row instead of 3. Why did the where clause delete your users?
source: custom topic variants (growth.py hooks --custom)

all_variants:
1. [negative_contrast] score=34 WEAK (FAIL)
   You wrote a left join to keep every user. One where line quietly threw two of them away, but there's a catch you won't expect.
   fails: hook 25 words (need 9-24)
2. [outcome_preview] score=40 WEAK (ok)
   Watch your left join drop two users with one where clause. Then see where the filter belongs.
3. [specific_problem] score=52 WEAK (PICKED)
   Your left join returns 1 row instead of 3. Why did the where clause delete your users?
4. [curiosity_gap] score=50 WEAK (ok)
   You asked SQL for every user, but only 1 came back. Where did the other 2 go?
5. [stakes_address] score=52 WEAK (ok)
   Your report shows 1 customer instead of 3. Which line in your left join hid the rest?
```
Reposted as-is, so the spoken hook (C, 52) isn't changed.

## 13. YAS report
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/34-reel-sql-left-join-where-inner`  kind: **short**  duration: 53.7 s

**Summary:** 
- ⚠ thumbnail text >3 words (LEFT JOIN LOST ROWS)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: LEFT JOIN LOST ROWS

- [main] **Left Join vs Inner Join: 1 WHERE Line Deleted 2 Users** — score 84; issues: mobile: a mobile feed shows about "Left Join vs Inner Join: 1 WHERE Line..." - check the subject survives; duplicate: thumbnail repeats the title on join, left - the thumbnail should say what the title does not
- [alt] **LEFT JOIN Returns 1 Row, Not 3? Move the Filter to ON** — score 98; issues: mobile: a mobile feed shows about "LEFT JOIN Returns 1 Row, Not 3? Move..." - check the subject survives
- [alt] **SQL Left Join Returns 1 Row, Not 3? Move the Filter to ON** — score 98; issues: mobile: a mobile feed shows about "SQL Left Join Returns 1 Row, Not 3?..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.24 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).


## 14. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, screen matches | PASS | sqlite3 re-run today: Ana|50 vs Ana/Bilal/Zoya |
| C2 no technical errors | PASS | WHERE-after-join / ON-before-join per docs |
| C3 original, no watermark / near-dupe | PASS | max Jaccard 0.008; no JOIN Short on YouTube |
| C4 not the same template as the last 10 | PASS | quiz/versus after IDE (#33) and whiteboard (#31, #32) |
| C5 no misleading hook/cover | PASS | "lost rows" proven by 6 s (Ana only) |
| C6 9:16, no black/freeze, safe zones | PASS* | 0 black; *static-card holds at n=0.01, 0 at n=0.001 |
| C7 licensed audio + AI disclosure | PASS | CC0 music/SFX, AI voice disclosed |
| C8 hash matches | PASS | `1a4c169ff21094a71726aeea2c80798fdd5f53dd88958d9cff79dd26e12e900b` |
Length 53.7 s is over the 20–35 s Shorts target (queue flags it low priority) but follows the 35–55 s Reel rule.
