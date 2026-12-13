# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/33-reel-js-settimeout-zero-runs-last`  kind: **short**  duration: 52.9 s

**Summary:** 
- ⚠ title score 66 < 70
- ⚠ thumbnail text >3 words (SETTIMEOUT 0 RUNS LAST)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: SETTIMEOUT 0 RUNS LAST

- [main] **setTimeout 0 Runs LAST: JavaScript Event Loop Interview Question** — score 66; issues: length: 64 characters - desktop search cuts near 60; mobile: a mobile feed shows about "setTimeout 0 Runs LAST: JavaScript..." - check the subject survives; duplicate: thumbnail repeats the title on 0, last, runs, settimeout - the thumbnail should say what the title does not
- [alt] **JavaScript Event Loop: Why setTimeout(0) Runs Last** — score 94; issues: mobile: a mobile feed shows about "JavaScript Event Loop: Why..." - check the subject survives
- [alt] **JavaScript Interview Question #12: setTimeout 0 Runs Last** — score 94; issues: mobile: a mobile feed shows about "JavaScript Interview Question #12:..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.98 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
