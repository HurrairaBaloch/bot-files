# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops`  kind: **short**  duration: 52.9 s

**Summary:** 
- ⚠ hook WEAK (48): strengthen first line (advisory; score is a hint, not a gate)

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: _not provided (add thumb_text.txt or --thumb)_

- [main] **What happens when you type a URL in browser? (interview** — score 80; issues: mobile: a mobile feed shows about "What happens when you type a URL in..." - check the subject survives; no-number: no number, date or name - the most reliable single fix
- [alt] **What happens when you type a URL in Explained in 30 Seconds** — score 98; issues: mobile: a mobile feed shows about "What happens when you type a URL in..." - check the subject survives
- [alt] **What happens when you type a URL in: The Mistake Devs Make** — score 80; issues: mobile: a mobile feed shows about "What happens when you type a URL in:..." - check the subject survives; no-number: no number, date or name - the most reliable single fix

## 2. Hook (hookscore.py, first 2 sentences)
- "You type a URL and press enter." — **38 WEAK**, formula Unclassified, weakest STAKES (22)
- "Can you name what happens next?" — **40 WEAK**, formula The Question, weakest STAKES (22)
- "You type a URL and press enter. Can you name what happens next?" — **48 WEAK**, formula The Question, weakest STAKES (22)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
