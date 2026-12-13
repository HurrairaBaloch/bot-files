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
