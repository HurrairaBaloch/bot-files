# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/longform/jwt-vs-session-logout`  kind: **long**  duration: 368.5 s

**Summary:** no flags

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: STILL LOGGED IN

- [main] **JWT vs Session: Why Logout Still Returns 200 OK** — score 84; issues: mobile: a mobile feed shows about "JWT vs Session: Why Logout Still..." - check the subject survives; duplicate: thumbnail repeats the title on still - the thumbnail should say what the title does not

## 2. Hook (hookscore.py, first 2 sentences)
- "You clicked logout, but your JWT still works." — **43 WEAK**, formula Unclassified, weakest STAKES (22)
- "Watch the server answer 200 OK, and find out why logout can't revoke it." — **42 WEAK**, formula Unclassified, weakest ADDRESS (26)
- "You clicked logout, but your JWT still works. Watch the server answer 200 OK, and find out why logout can't revoke it." — **58 WORKABLE**, formula Unclassified, weakest STAKES (36)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 19 cuts (DEAD 19, FILLER 0, REPEAT 0), 1.64 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- 11 chapters in description: VALID (00:00 first, ≥3, ≥10 s each)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
