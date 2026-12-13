# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops`  kind: **short**  duration: 42.2 s

**Summary:** no flags

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: 9 STOPS, 65ms

- [main] **What Happens When You Type a URL? 9 Stops** — score 84; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? 9..." - check the subject survives; duplicate: thumbnail repeats the title on 9, stops - the thumbnail should say what the title does not
- [alt] **What Happens When You Type a URL? I Timed It: 65ms** — score 98; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? I..." - check the subject survives
- [alt] **What Happens When You Type a URL? I Timed It Live** — score 80; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? I..." - check the subject survives; no-number: no number, date or name - the most reliable single fix

## 2. Hook (hookscore.py, first 2 sentences)
- "Your request took 0.07 seconds, and 9 things happened before you saw the page." — **62 WORKABLE**, formula The Warning, weakest CURIOSITY (41)
- "I timed it with curl, on example dot com." — **34 WEAK**, formula Unclassified, weakest STAKES (22)
- "Your request took 0.07 seconds, and 9 things happened before you saw the page. I timed it with curl, on example dot com." — **62 WORKABLE**, formula The Warning, weakest CURIOSITY (41)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 0 cuts (DEAD 0, FILLER 0, REPEAT 0), 0.00 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
