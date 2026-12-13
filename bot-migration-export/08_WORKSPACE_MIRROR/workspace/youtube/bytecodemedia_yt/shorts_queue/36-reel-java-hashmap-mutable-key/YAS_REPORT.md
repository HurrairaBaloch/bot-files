# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/36-reel-java-hashmap-mutable-key`  kind: **short**  duration: 54.7 s

**Summary:** 
- ⚠ thumbnail text >3 words (HASHMAP GET RETURNS NULL)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: HASHMAP GET RETURNS NULL

- [main] **Java HashMap: 1 Key Change Lost My Entry** — score 94; issues: duplicate: thumbnail repeats the title on hashmap - the thumbnail should say what the title does not
- [alt] **Java HashMap Lost My Entry After 1 Key Change** — score 94; issues: mobile: a mobile feed shows about "Java HashMap Lost My Entry After 1 Key..." - check the subject survives
- [alt] **Java HashMap Interview Question: 1 Key Change Lost It** — score 94; issues: mobile: a mobile feed shows about "Java HashMap Interview Question: 1 Key..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.04 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
