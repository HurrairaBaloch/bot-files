# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/39-reel-java-integer-cache-128`  kind: **short**  duration: 54.6 s

**Summary:** 
- ⚠ thumbnail text >3 words (JAVA INTEGER CACHE TRAP)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: JAVA INTEGER CACHE TRAP

- [main] **Java Integer Cache: Why 128 == 128 Is False** — score 80; issues: mobile: a mobile feed shows about "Java Integer Cache: Why 128 == 128 Is..." - check the subject survives; duplicate: thumbnail repeats the title on cache, integer, java - the thumbnail should say what the title does not

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.58 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
