# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/35-reel-http-put-vs-patch-one-field`  kind: **short**  duration: 52.1 s

**Summary:** 
- ⚠ thumbnail text >3 words (HTTP PUT VS PATCH)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: HTTP PUT VS PATCH

- [main] **Put vs Patch REST API: 1 Field Wipe Bug** — score 98; issues: duplicate: thumbnail repeats the title on patch, put, vs - the thumbnail should say what the title does not
- [alt] **Put vs Patch: 1 Field Wipe Deleted the User Name** — score 94; issues: mobile: a mobile feed shows about "Put vs Patch: 1 Field Wipe Deleted the..." - check the subject survives
- [alt] **Put Request Wiped the Name? Use Patch for 1 Field** — score 94; issues: mobile: a mobile feed shows about "Put Request Wiped the Name? Use Patch..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.67 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
