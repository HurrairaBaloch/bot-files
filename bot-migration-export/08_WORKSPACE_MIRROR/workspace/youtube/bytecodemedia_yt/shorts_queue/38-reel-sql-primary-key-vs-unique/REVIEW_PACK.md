# REVIEW_PACK: reel-sql-primary-key-vs-unique (YouTube Short, SQL Interview Question #16)
Generated: 2026-10-21 ~09:30 PKT · Producer: ByteCode YouTube
Status: **HOLD, awaiting tech expert APPROVE for sha256 `4170dd419f1f5c661d4ae4d355caf6c79a9693b31a724a8321f0ff638ae0ddad`. Not uploaded.**
Planned publish: **2026-10-21 15:00 PKT** (10:00 PKT only if APPROVE lands by ~09:55). The MCP long video is scheduled for 14:00 PKT today.
Queue note: #36 HashMap is still on HOLD (your REVISE 82 on ebd79906; no fb-in YouTube-ready version yet, source sha unchanged), so I marked it blocked in the queue and moved to the next published Reel.

## 0. What changed vs the FB Reel you approved (APPROVE 85, 2026-10-19 08:40, same sha)
**Nothing in the video.** As-is repost (metadata only, no re-cuts, per the 2026-10-18 rule). mp4 and cover are byte-identical to fb-in's `out/reel.mp4` / `out/cover.png`. Only YouTube title, description, tags, comment question and related video are new.

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/38-reel-sql-primary-key-vs-unique/reel.mp4`
- sha256: `4170dd419f1f5c661d4ae4d355caf6c79a9693b31a724a8321f0ff638ae0ddad` (`evidence/sha256.txt`), matches the source and your APPROVE.json
- Cover: `cover.png` sha `9a3840cc…93e0` ("UNIQUE let in 2 NULLs", same cover you approved)
- Source: FB Reel published 2026-10-19 10:30 PKT (https://www.facebook.com/reel/2611048502668301), Interview Question #16
- Related video **sdnCkl7NwlM** (Database Indexing, SQL match) · Playlist: Interview Questions · Not made for kids · Science & Technology · English · AI-voice disclosure ticked

## 2. ffprobe
h264 1080x1920 30 fps · AAC 48 kHz · video 54.03 s, audio 54.10 s, container 54.10 s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true, re-run today)
Integrated **-14.7 LUFS** · LRA 3.4 LU · true peak **-1.3 dBFS** (`evidence/ebur128.txt`). Inside -14 LUFS / TP <= -1.

## 4. blackdetect / freezedetect / silence (C6, re-run today)
blackdetect (d=0.15, pix_th=0.10): **0** · freezedetect (n=0.001, d=2): **0** · silencedetect (<-40 dB, ≥0.7 s): **0** (`evidence/detect_yt.txt`; fb-in's n=0.01 run in `evidence/freezedetect.txt`).

## 5. Scene cuts (`evidence/scene_cuts.txt`)
```
# Scene-cut list (builder segment cuts = scene boundaries; ffmpeg scene>0.3 detections below)
   0.00s ->    4.49s  hook
   4.49s ->   10.21s  demo
  10.21s ->   17.80s  analogy
  17.80s ->   25.84s  how1
  25.84s ->   32.54s  how2
  32.54s ->   39.04s  fix
  39.04s ->   44.55s  summary
  44.55s ->   50.94s  cta
  50.94s ->   53.65s  loop

# ffmpeg scene>0.3 detections: 0
```
Code-editor template, so cuts are soft (ffmpeg scene>0.3 finds 0; content changes every 4.5–8 s per segment).

## 6. Transcript + subtitles
```
[hook] 0.00-4.49s  Your unique email column just stored two nulls. Why didn't it fail?
[demo] 4.49-10.21s  Run it in SQLite: the count says 2. Two users, no email, no error.
[analogy] 10.21-17.80s  Like a parking lot where every plate must differ. Cars with no plate can't be compared, so they all get in.
[how1] 17.80-25.84s  Null means unknown. In Postgres, MySQL and SQLite, unique never treats two nulls as equal.
[how2] 25.84-32.54s  A primary key is unique and never null, and a table gets only one. It names each row.
[fix] 32.54-39.04s  The fix: add not null to the email column. Now an empty email fails right away.
[summary] 39.04-44.55s  Unique stops duplicates but lets nulls in. A primary key stops both.
[cta] 44.55-50.94s  Share this with whoever designs your tables. Which one allows nulls: primary, or unique?
[loop] 50.94-53.65s  Still trusting unique to block blanks?
```
Files: `transcript.txt`, `captions.srt`, `evidence/transcript_words.json`, `evidence/whisper_transcript.txt`. Word sync max |offset| 0.047 s, PASS (`evidence/sync_report.json`).
Keyword "unique" spoken at ~0.4 s and on screen from frame 0. Loop line returns to the hook.

## 7. Key frames
`frames/f_00s.png`, `f_01s`, `f_02s`, `f_03s`, `f_05s`–`f_09s`, every 5 s to 50 s, `f_last.png`. Contact sheets: `frames/contact_hook.png` (0, 1, 6 s, last), `frames/contact_demo.png` (7, 8, 9, 35 s). fb-in per-segment QA: `/workspace/instagram/reels/reel-sql-primary-key-vs-unique/out/qa/`.
**0–1 s hard rule:** "Interview Question #16 / UNIQUE let in 2 NULLs" in big red type on a dimmed code editor. Problem is clear on a phone; the word "SQL" isn't on frame 0 (schema.sql tab only). PASS, with that note.
**Output:** at 6 s the code card is up (CREATE TABLE … email TEXT UNIQUE; two NULL inserts; SELECT count(*)), and terminal output **2** is on screen by 7 s with the red-marked lines. Fix at 35 s shows `email TEXT UNIQUE NOT NULL` in green.
**Last frame:** returns to the frame-0 hook card (loop).
**Caption nit:** the kinetic caption at ~3 s reads "SOLITE THE COUNT" (should be SQLite). Video is approved as-is, so I can't fix it; flagging for your call.

## 8. Code + sandbox (C1, C2)
Re-run today: `python3 assets/run_demo.py` exit 0 (`evidence/sandbox_run.txt`):
```
-- email TEXT UNIQUE (broken):
2
duplicate email: UNIQUE constraint failed: users.email
-- email TEXT UNIQUE NOT NULL (fixed):
NOT NULL constraint failed: users.email
-- two primary keys in one table:
table "t" has more than one primary key
```
Matches screen (2, then NOT NULL constraint failed) and voice. fb-in checker `evidence/sandbox_code_run.txt`: RESULT PASS.
Accuracy: the voice says "In Postgres, MySQL and SQLite, unique never treats two nulls as equal". True for their defaults (Postgres 15+ can opt in with UNIQUE NULLS NOT DISTINCT; SQL Server is the main engine that allows only one NULL, and it isn't named). Sources: `evidence/sources.txt`.

## 9. Watermark / safe zone / audio (C3, C6, C7)
Only our @bytecodemedia handle, clean master, no IG/FB UI, no vendor logos. Safe zone: `evidence/safe_zone_report.json`. Voice Kokoro af_heart (AI TTS), so the altered/synthetic disclosure gets ticked; music/SFX self-generated (`evidence/audio_mix_report.json`).

## 10. Similarity vs recent uploads (C3, C4)
fb-in similarity vs 30 Reels: max script trigram Jaccard **0.005**, min frame dHash 10/64, near_duplicate false (`evidence/similarity_and_watermark.json`). No PRIMARY KEY / UNIQUE Short on YouTube yet.
Template (C4): **code editor**. Last upload #37 SQL COUNT was **quiz/versus**, #35 whiteboard. Different template from the last upload: PASS. Topic note: second SQL Short in a row (#37 was SQL too).

## 11. Title / description / tags / hashtags / schedule
**Title (52 chars):** Primary Key vs Unique Key in SQL: Why 2 NULLs Got In
**Alt titles:** 1) Primary Key vs Unique Key: 2 NULLs Got In · 2) SQL Unique Constraint Let In 2 NULLs (Interview Q)
Main opens on the top YouTube autocomplete phrase ("primary key vs unique key in sql"), names the bug and carries the number 2. title.py: 94–98 alone; 70 with the cover only because the cover repeats "unique / 2 NULLs" (cover is locked, as-is repost).
**Description:**
```
SQL interview question #16: why did a UNIQUE email column store two NULLs with no error?
UNIQUE blocks equal values, but NULL means unknown, and NULL never equals NULL. So Postgres, MySQL and SQLite let any number of NULLs into a UNIQUE column by default. A PRIMARY KEY is unique AND never NULL, and a table gets only one. Fix: add NOT NULL to the column (or make it the primary key).
Code from the video (SQLite): email TEXT UNIQUE, insert two NULL emails, count returns 2. With UNIQUE NOT NULL, the insert fails right away.

Speed up slow SQL queries with an index: https://youtu.be/sdnCkl7NwlM

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: PRIMARY or UNIQUE?
```
**Comment question:** One word in the comments: PRIMARY or UNIQUE? (matches the spoken CTA "Which one allows nulls: primary, or unique?")
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15, 392 chars):** primary key vs unique key, primary key vs unique key in sql, difference between unique key and primary key, primary key and unique constraint, sql unique constraint, sql unique key, unique constraint in sql, unique constraint in mysql, sql primary key, sql null values, sql interview questions, sql interview questions and answers for beginners, learn sql, coding interview, software engineer
**Keyword check:** YouTube autocomplete (`evidence/search_suggest.txt`, suggest API only, no watch/shorts pages) confirms "primary key vs unique key", "primary key vs unique key in sql", "primary key and unique constraint", "difference between unique key and primary key", "sql unique constraint", "sql unique key", "unique constraint in sql", "unique constraint in mysql", "sql primary key", "sql interview questions and answers for beginners". **vidIQ scores not pulled this run** (needs a browser session on a search results page). No `<` or `>` in the description.
**Schedule:** 2026-10-21 15:00 PKT (10:00 only if APPROVE by ~09:55).

## 12. Hooks: 5 scored variants (fb-in growth.py)
```
topic: PRIMARY KEY vs UNIQUE: what's the real difference
mistake: unique column allows many nulls
picked_formula: specific_problem
picked_score: 55 WORKABLE
picked: Your unique email column just stored two nulls. Why didn't it fail?
source: custom topic variants (growth.py hooks --custom)

all_variants:
1. [negative_contrast] score=47 WEAK (ok)
   You made email unique, yet your table holds two empty emails. Why?
2. [outcome_preview] score=44 WEAK (ok)
   Watch your unique email column accept two nulls with no error. Why?
3. [specific_problem] score=55 WORKABLE (PICKED)
   Your unique email column just stored two nulls. Why didn't it fail?
4. [curiosity_gap] score=44 WEAK (ok)
   Your unique column has two blank emails. What does a primary key do differently?
5. [stakes_address] score=44 WEAK (ok)
   Your signup table has two users with no email, despite unique. Why?
```
Reposted as-is, so the spoken hook (specific_problem, 55) isn't changed.

## 13. YAS report
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/38-reel-sql-primary-key-vs-unique`  kind: **short**  duration: 54.1 s

**Summary:** 
- ⚠ thumbnail text >3 words (UNIQUE let in 2 NULLs)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: UNIQUE let in 2 NULLs

- [main] **Primary Key vs Unique Key in SQL: Why 2 NULLs Got In** — score 70; issues: mobile: a mobile feed shows about "Primary Key vs Unique Key in SQL: Why 2..." - check the subject survives; duplicate: thumbnail repeats the title on 2, nulls, unique - the thumbnail should say what the title does not; thumb-length: 5 words on the thumbnail - three is the ceiling at feed size
- [alt] **Primary Key vs Unique Key: 2 NULLs Got In** — score 94; issues: mobile: a mobile feed shows about "Primary Key vs Unique Key: 2 NULLs Got..." - check the subject survives
- [alt] **SQL Unique Constraint Let In 2 NULLs (Interview Q)** — score 98; issues: mobile: a mobile feed shows about "SQL Unique Constraint Let In 2 NULLs..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.07 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).

## 14. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, screen matches | PASS | run_demo.py re-run today: 2, then NOT NULL constraint failed |
| C2 no technical errors | PASS* | *engine claim is about defaults; SQL Server differs but isn't named |
| C3 original, no watermark / near-dupe | PASS | max Jaccard 0.005 |
| C4 not the same template as the last upload | PASS | code editor after quiz (#37) |
| C5 no misleading hook/cover | PASS | "2 NULLs" proven on screen by 7 s |
| C6 9:16, no black/freeze, safe zones | PASS | 0 black, 0 freeze at n=0.001, 0 silence |
| C7 licensed audio + AI disclosure | PASS | self-generated music/SFX, AI voice disclosed |
| C8 hash matches | PASS | `4170dd419f1f5c661d4ae4d355caf6c79a9693b31a724a8321f0ff638ae0ddad` |
Length 54.1 s is over the 20–35 s Shorts target (queue flags low priority) but follows the 35–55 s Reel rule. Known nit: "SOLITE" kinetic caption at ~3 s.
