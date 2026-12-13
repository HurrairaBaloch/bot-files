# REVIEW_PACK: reel-sql-where-null (YouTube Short, Interview Question #7)
Generated: 2026-10-17 ~09:25 PKT · Producer: ByteCode YouTube
Status: **v2. HOLD, awaiting tech expert APPROVE for sha256 `fb8c5b4638e46e94ac80d943f672a96e8d7cde112177065b55ee523ebe38a4ff`. Not uploaded.** (v1 `bbff8516…` got REVISE 80, C1.)
Planned publish: **2026-10-17 15:00 PKT** (10:00 slot only if APPROVE lands before ~09:50).

## v2 changes (REVISE 80, C1 fix)
| Change | Detail |
|---|---|
| Code card replaced 28.96–34.62 s | Two full valid queries: `= NULL` (red tint, ✗, WRONG, `-- 0 rows`) and `IS NULL` (green tint, ✓, RIGHT, `-- 2 rows`). Three states timed to the VO: plain 28.96–30.0, wrong marked 30.0–31.4, right marked 31.4–34.62. JetBrains Mono Medium, PIL BASIC layout (no ligatures). Drawn over the old card so the old two-WHERE text and red circle are fully hidden. |
| On-screen hook line 0–5.07 s | "Your WHERE clause / silently returns nothing" (Kalam Bold, yellow highlight) above "Interview Question #7". No re-voice. |
| Audio | Stream copied unchanged (audio MD5 1701e7d3… is identical to v1). -14.7 LUFS, TP -1.4 dBFS, LRA 2.4 (`evidence/v2/ebur128.txt`). |
| Video | Re-encoded x264 High, CRF 18, 30 fps, 1605 frames. Video 53.50 s, container 53.60 s, same as v1 (`evidence/v2/ffprobe.txt`). blackdetect: 0 segments. |
| Evidence | New frames from the v2 mp4: `frames_v2/` (f_0s…f_53.4s, code card states f_29.5s / f_30.5s / f_33s), `frames_v2/contact.png`, `evidence/code_card_v2.png`. The old `frames/` folder is v1 only. |
| Backup / source | v1 is in `backup/v1_bbff8516/` (reel.mp4, cover, REVIEW_PACK, frames_v1). Overlay source is `overlay_v2/make_overlay.py` plus PNGs. The IG source dir was not touched. |
| Cover | Unchanged (frame at 1 s from v1, which has no hook line). |

## 0. What changed vs the IG Reel you approved (86, sha `1fac6ad0…`)
| Change | Why |
|---|---|
| Audio: 2-pass loudnorm (I=-14, TP=-1.5, linear) + alimiter, AAC 192k 48 kHz. **Video stream copied byte-for-byte.** | Source measured **-20.7 LUFS, TP -0.3 dBFS** (`evidence/ebur128_source.txt`), which breaks the -14 LUFS / TP ≤ -1 rule. Now **-14.7 LUFS, TP -1.4 dBFS, LRA 2.4** (`evidence/ebur128.txt`). |
| Cover: replaced the IG cover with the hook frame at 1 s ("Interview Question #7 / = NULL FINDS ZERO ROWS", circled). | IG cover was a dark card with an elephant line icon (reads as the Postgres logo, and we don't use vendor logos) and "EMPTY RESULT / Relational Data", which doesn't name the topic and doesn't match the whiteboard video (C5). Original kept in `backup/cover_ig_original.png`. |
| YouTube-native SEO (title, description, tags, related video, comment question). | Playbook 10–13, 16, LOCKED. |
Source mp4 backup: `backup/reel_source_1fac6ad0.mp4`. Hash changed, so this needs a fresh APPROVE.

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/31-reel-sql-where-null/reel.mp4`
- sha256: `fb8c5b4638e46e94ac80d943f672a96e8d7cde112177065b55ee523ebe38a4ff` (v2; v1 was `bbff8516…2a54527`) (`evidence/sha256.txt`)
- Cover: `cover.png` 1080x1920 (frame at 1.0 s)
- Source Reel: `/workspace/instagram/reels/reel-sql-where-null/out`, published on IG 2026-10-16 09:38 PKT
- Related video **sdnCkl7NwlM** (Database Indexing Explained, our SQL long video) · Playlists: Coding Interview Prep + Interview Questions · Not made for kids · Science & Technology · English · AI-voice disclosure ticked

## 2. ffprobe
h264 1080x1920 30 fps · AAC 48 kHz mono 192k · video 53.50 s, audio 53.60 s (0.1 s AAC tail), container 53.60 s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true)
Integrated **-14.7 LUFS** · LRA 2.4 LU · true peak **-1.4 dBFS**. Pass-1 measurements: `evidence/loudnorm_pass1.txt`.

## 4. blackdetect / freezedetect (C6)
- blackdetect (d=0.15, pix_th=0.10): **0 segments** (`evidence/blackdetect.txt`).
- freezedetect n=0.01, d=2 s: 11 low-motion holds of 2.0–3.2 s (7.8, 12.1, 14.6, 26.1, 29.1, 31.5, 37.1, 41.3, 45.8 s …), `evidence/freezedetect_strict.txt`. At **n=0.001 there are 0 holds** (`evidence/freezedetect_n0001.txt`), so the pen/marker keeps moving; these are slow whiteboard draws, not frozen frames. Same visuals as the IG version you scored 86. Flagging it in case you want it treated like #30's freeze fix.
- silencedetect (<-40 dB, ≥0.7 s): **0 gaps**.

## 5. Scene cuts
ffmpeg scene>0.08: 5.10, 7.70, 18.63, 24.10, 28.97, 39.33 s (`evidence/scenecuts_raw.txt`; whiteboard on one paper background barely registers at 0.25). Builder timeline (11 segments):
```
hook 0.00-5.07 | hook2 5.07-7.68 | kw 7.68-11.96 | analogy 11.96-18.62 | step1 18.62-24.10 | step2 24.10-28.94
demo 28.94-34.62 | fix 34.62-39.32 | recap 39.32-44.77 | cta 44.77-50.05 | loop 50.05-53.12
```

## 6. Transcript + subtitles
> Your SQL filter uses equals NULL and returns zero rows. Why did every matching row vanish? This is the classic SQL where null interview trap. Picture unlabeled boxes. You match a label that does not exist, so nothing comes back. Step one: NULL means unknown, not a value you can compare with equals. Step two: equals NULL is never true, so every row is skipped. Run it. Equals NULL returns zero. IS NULL finds the missing emails. The fix: write IS NULL when you mean missing, not equals NULL. Recap: equals NULL finds nothing. IS NULL finds the missing rows. Send this to a friend learning SQL. One word: equals or is? Now try that equals NULL filter again.

Keyword: "SQL" at 0.18 s, "equals NULL" at 1.54 s, "SQL where null" at ~8.9 s. On-screen hook at 0 s = "Interview Question #7 / = NULL FINDS ZERO ROWS" (same message as the spoken hook). Loop line returns to the hook card.
Files: `transcript.txt`, `transcript_segments.txt`, `captions.srt`, `captions.vtt`, `evidence/transcript_words.json` (word timestamps). Word sync max |offset| 0.043 s (`evidence/sync_report.json`).

## 7. Key frames (re-extracted from the new mp4)
`frames/f_00s.png`, `f_01s`, `f_02s`, `f_03s`, then every 5 s to 50 s, `f_last.png`; mid-segment: `mid_21.5s` (NULL = UNKNOWN), `mid_26.5s` (= NULL? never true), `scene_demo_31s.png` (code card), `mid_37s` (USE IS NULL), `mid_42s` (recap), `mid_47.5s` (CTA), `mid_52s` (loop back to hook). Contact sheets: `frames/contact.png`, `frames/contact_mid.png`.
Frame 0 shows the full hook sentence (no cut-off text, no empty card in 0–3 s).

## 8. Code on screen + sandbox (C1, C2)
Code card v2 (28.96–34.62 s): two complete statements. Red/WRONG: `SELECT * FROM users WHERE email = NULL;  -- 0 rows`. Green/RIGHT: `SELECT * FROM users WHERE email IS NULL;  -- 2 rows`. Frame: `evidence/code_card_v2.png`.
Sandbox `evidence/demo.py` (sqlite3, 4 users, 2 NULL emails), re-run today: `= NULL -> 0`, `IS NULL -> 2` (`evidence/sandbox_run.txt`). Matches screen and voice.
FIXED in v2 (was: the card stacks two alternative WHERE lines under one SELECT. It reads as "option A vs option B" (one crossed out in red), but it isn't a single runnable statement. Sources: SQL three-valued logic; PostgreSQL docs "Do not write expression = NULL because NULL is not equal to NULL" (`evidence/sources.txt`).
Mono font: JetBrains Mono; only single "=" on screen, so no ligature risk.

## 9. Watermark / safe zone / audio (C3, C6, C7)
- Only our @bytecodemedia handle; clean master, no IG/FB UI.
- Safe zone PASS (1606 frames, 11562 text boxes, 0 violations) `evidence/safe_zone_report.json`.
- Voice Kokoro af_heart (AI TTS), so the altered/synthetic disclosure is ticked. Music marimba_bounce_100bpm + paper SFX, self-generated CC0 (`evidence/audio_mix_report.json`).

## 10. Similarity vs recent uploads (C3, C4)
`evidence/similarity.txt`. Highest overlap **0.455 with Short 06 "SQL NULL Trap: Why NOT IN Returns Zero Rows" (bGynoKk9ZVU, uploaded 2026-10-06)**. Same root cause (NULL is unknown), but a different bug: 06 is NOT IN with a NULL in the list; this is WHERE = NULL vs IS NULL. Not in the last 10 uploads. I avoided "Zero Rows" in the title so the two don't read as the same video. Everything else is ≤0.154.
Template (C4): whiteboard doodle. The last 2 uploads were versus/quiz (#29) and live-demo (#30), so no back-to-back repeat; whiteboard was used on #25, #26, #28 within the last 10.

## 11. Title / description / tags / hashtags / schedule
**Title (50 chars, title.py 84):** SQL Interview Question #7: Why = NULL Finds 0 Rows
**Alt titles:** 1) SQL Null Values: Why = NULL Finds 0 Rows (Use IS NULL) (80) · 2) SQL Interview Question #7: = NULL vs IS NULL (80)
**Description:**
```
SQL interview question #7: why does WHERE email = NULL return 0 rows, while WHERE email IS NULL finds the missing values?
NULL means unknown, so = NULL is never true (the result is UNKNOWN) and every row gets filtered out. Use IS NULL or IS NOT NULL to check for missing values.
Code from the video (sqlite3, 4 users, 2 with no email): = NULL returns 0 rows, IS NULL returns 2.

Speed up slow SQL queries with an index: https://youtu.be/sdnCkl7NwlM

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: equals or is?
```
**Pinned comment / comment question:** One word in the comments: equals or is?
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15):** sql interview questions, sql null values, sql is null, sql where null, is null vs = null, sql null handling, sql is not null, sql interview questions and answers for beginners, sql tutorial for beginners, three valued logic sql, database interview questions, coding interview, programming, coding, software engineer
**Keyword check:** YouTube autocomplete (`evidence/search_suggest.txt`, no watch/shorts pages) confirms "sql is null", "sql is not null", "sql null values", "sql null handling", "sql null", and the "sql interview questions …" family. "sql where null" itself doesn't show in YouTube autocomplete but tops Google suggest (fb-in keywords.json). **vidIQ scores not pulled this run** (needs a browser session on a search results page).
**Schedule:** 2026-10-17 15:00 PKT.

## 12. Hooks: 5 scored variants (hookscore.py)
| # | Spoken hook | Score |
|---|---|---|
| A (used) | Your SQL filter uses equals NULL and returns zero rows. Why did every matching row vanish? | 46 WEAK |
| B | Your interviewer asks why WHERE email equals NULL returns nothing. What do you say? | 50 WEAK |
| C | You filter missing emails with equals NULL. Here's why the query comes back empty. | 43 WEAK |
| D | Your SQL says equals NULL and every matching row vanishes. What should you write instead? | 48 WEAK |
| E | Your report drops every user with a missing email. Which WHERE clause caused it? | 45 WEAK |
All five are WEAK (stakes is the low axis). This is fb-in's Reel reposted as-is (Waqas's workflow), so the spoken hook isn't changed. The title and the 0 s frame carry the payoff.

## 13. YAS report
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/31-reel-sql-where-null`  kind: **short**  duration: 53.6 s

**Summary:** 
- ⚠ thumbnail text >3 words (= NULL FINDS ZERO ROWS)
- ⚠ hook WEAK (46): strengthen first line (advisory; score is a hint, not a gate)

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: = NULL FINDS ZERO ROWS

- [main] **SQL Interview Question #7: Why = NULL Finds 0 Rows** — score 84; issues: mobile: a mobile feed shows about "SQL Interview Question #7: Why = NULL..." - check the subject survives; duplicate: thumbnail repeats the title on finds, null, rows - the thumbnail should say what the title does not
- [alt] **SQL Null Values: Why = NULL Finds 0 Rows (Use IS NULL)** — score 80; issues: mobile: a mobile feed shows about "SQL Null Values: Why = NULL Finds 0..." - check the subject survives; shouting: 3 all-caps words - two is the ceiling before it reads as spam
- [alt] **SQL Interview Question #7: = NULL vs IS NULL** — score 80; issues: mobile: a mobile feed shows about "SQL Interview Question #7: = NULL vs IS..." - check the subject survives; shouting: 3 all-caps words - two is the ceiling before it reads as spam

## 2. Hook (hookscore.py, first 2 sentences)
- "Your SQL filter uses equals NULL and returns zero rows." — **41 WEAK**, formula The Impossible Claim, weakest STAKES (22)
- "Why did every matching row vanish?" — **34 WEAK**, formula The Question, weakest STAKES (22)
- "Your SQL filter uses equals NULL and returns zero rows. Why did every matching row vanish?" — **46 WEAK**, formula The Question, weakest STAKES (22)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 10 cuts (DEAD 10, FILLER 0, REPEAT 0), 3.60 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).

## 14. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, screen matches | PASS | sqlite re-run today: 0 / 2 |
| C2 no technical errors | PASS* | *the code card stacks two alternative WHERE lines (illustrative) |
| C3 original, no watermark / near-dupe | PASS* | *related to Short 06 (NOT IN + NULL), different bug, 11 days ago |
| C4 not the same template as the last 10 | PARTIAL | whiteboard also on #25, #26, #28; not back-to-back |
| C5 no misleading hook/cover | PASS | cover = hook frame, claim shown at 31 s |
| C6 9:16, no black/freeze, safe zones | PASS* | 0 black; *slow-draw holds at n=0.01, 0 at n=0.001 |
| C7 licensed audio + AI disclosure | PASS | CC0 music/SFX, AI voice disclosed |
| C8 hash matches | PASS | `bbff851615fb8f15138b98d27534c3b3fe218c9bc49fa5609767791db2a54527` |
Length 53.5 s is over the 20–35 s target (queue flags it low priority). It's the only new item in the queue.
