# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/longform/what-happens-type-url`  kind: **long**  duration: 446.1 s

**Summary:** 
- ⚠ thumbnail text >3 words (WHERE YOUR CLICK GOES)
- ⚠ hook WEAK (41): strengthen first line (advisory; score is a hint, not a gate)

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: WHERE YOUR CLICK GOES

- [main] **What Happens When You Type a URL in Browser? (Interview)** — score 84; issues: mobile: a mobile feed shows about "What Happens When You Type a URL in..." - check the subject survives; no-number: no number, date or name - the most reliable single fix
- [alt] **What Happens When You Type a URL? 9 Steps in 600ms** — score 98; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? 9..." - check the subject survives
- [alt] **Type a URL, Press Enter: The Senior Interview Answer** — score 80; issues: mobile: a mobile feed shows about "Type a URL, Press Enter: The Senior..." - check the subject survives; no-number: no number, date or name - the most reliable single fix

## 2. Hook (hookscore.py, first 2 sentences)
- "What happens when you type a URL and press enter?" — **44 WEAK**, formula The Question, weakest STAKES (22)
- "It's one of the most asked web interview questions, and most answers skip half the journey." — **34 WEAK**, formula Unclassified, weakest STAKES (22)
- "What happens when you type a URL and press enter? It's one of the most asked web interview questions, and most answers skip half the journey." — **41 WEAK**, formula The Question, weakest STAKES (22)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 45 cuts (DEAD 45, FILLER 0, REPEAT 0), 4.92 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- 19 chapters in description: VALID (00:00 first, ≥3, ≥10 s each)
  - chapter 0:00 label >8 words (aim 3-5 word promise)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
