# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/32-reel-java-string-equals`  kind: **short**  duration: 51.7 s

**Summary:** 
- ⚠ hook WEAK (45): strengthen first line (advisory; score is a hint, not a gate)

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: JAVA STRINGS

- [main] **Java Interview Question #8: == vs equals() on Strings** — score 80; issues: mobile: a mobile feed shows about "Java Interview Question #8: == vs..." - check the subject survives; duplicate: thumbnail repeats the title on java, strings - the thumbnail should say what the title does not
- [alt] **How to Compare Strings in Java: == vs equals() (#8)** — score 94; issues: mobile: a mobile feed shows about "How to Compare Strings in Java: == vs..." - check the subject survives
- [alt] **Java Interview Question #8: Why == Fails on Strings** — score 94; issues: mobile: a mobile feed shows about "Java Interview Question #8: Why ==..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
- "Your Java says two strings with the same text are not equal." — **40 WEAK**, formula Unclassified, weakest STAKES (22)
- "Why does double equals lie?" — **32 WEAK**, formula The Question, weakest STAKES (22)
- "Your Java says two strings with the same text are not equal. Why does double equals lie?" — **45 WEAK**, formula The Question, weakest STAKES (22)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 10 cuts (DEAD 10, FILLER 0, REPEAT 0), 3.34 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
