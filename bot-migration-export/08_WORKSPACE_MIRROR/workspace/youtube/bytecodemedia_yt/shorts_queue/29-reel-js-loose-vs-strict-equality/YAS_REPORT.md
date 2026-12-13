# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality`  kind: **short**  duration: 53.1 s

**Summary:** 
- ⚠ hook WEAK (45): strengthen first line (advisory; score is a hint, not a gate)

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: _not provided (add thumb_text.txt or --thumb)_

- [main] **JavaScript Interview Question #6: == vs === ('0' == 0 Is True?)** — score 76; issues: length: 63 characters - desktop search cuts near 60; mobile: a mobile feed shows about "JavaScript Interview Question #6: == vs..." - check the subject survives
- [alt] **Double Equal vs Triple Equal in JavaScript: Why '0' == 0 Is True** — score 76; issues: length: 64 characters - desktop search cuts near 60; mobile: a mobile feed shows about "Double Equal vs Triple Equal in..." - check the subject survives
- [alt] **JavaScript Type Coercion: The == Bug Hiding in Your if Checks** — score 58; issues: length: 61 characters - desktop search cuts near 60; mobile: a mobile feed shows about "JavaScript Type Coercion: The == Bug..." - check the subject survives; no-number: no number, date or name - the most reliable single fix

## 2. Hook (hookscore.py, first 2 sentences)
- "Your JavaScript says the text zero equals the number zero." — **40 WEAK**, formula The Impossible Claim, weakest STAKES (22)
- "Why is that true, and is it safe?" — **36 WEAK**, formula The Question, weakest STAKES (22)
- "Your JavaScript says the text zero equals the number zero. Why is that true, and is it safe?" — **45 WEAK**, formula The Question, weakest STAKES (22)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 18 cuts (DEAD 18, FILLER 0, REPEAT 0), 6.09 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
