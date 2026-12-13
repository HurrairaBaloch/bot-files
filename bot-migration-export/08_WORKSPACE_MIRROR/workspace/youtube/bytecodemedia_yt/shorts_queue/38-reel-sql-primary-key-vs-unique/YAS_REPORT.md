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
