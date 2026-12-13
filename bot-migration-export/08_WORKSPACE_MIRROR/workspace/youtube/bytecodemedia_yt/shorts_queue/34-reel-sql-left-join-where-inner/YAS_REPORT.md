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
