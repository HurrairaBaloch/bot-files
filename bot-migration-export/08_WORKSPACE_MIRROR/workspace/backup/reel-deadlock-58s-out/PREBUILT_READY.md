# PREBUILT READY — reel-deadlock

**PLATFORM:** Facebook only
**Slot:** 2026-10-14 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)
**Status:** BUILD PASS — not published
**Style:** whiteboard (`pipeline/build_reel_v4.py --style whiteboard`, see `pipeline/STYLES.md`)
**Topic:** Deadlock interview question: two threads, two locks, forever

| Field | Value |
|---|---|
| voice | kokoro-onnx (Kokoro-82M v1.0) `af_heart` (speed 0.82) |
| duration | **58.86 s** (14 segments, voice-first: lead 0.15s + voice + tail 0.4s) |
| video | 1080x1920 h264 30/1 + aac |
| look | format whiteboard / grid · fonts marker_board · music marimba_bounce_100bpm · sfx paper |

## QA (qa_pass = true)
- duration 30-60 s: **PASS** · H.264/AAC/30 fps: **PASS**
- safe zone (+ caption band): **PASS** · cover exists + 4:5 crop: **PASS**
- voice is af_heart: **PASS** · hook text visible by 1.0 s: **PASS** (DEADLOCK?)
- word-synced reveals: **PASS** (max |offset| 0.05 s) · code checks: PASS
- viral playbook text checks: **PASS** (hook 17w score 47 WEAK · cover 2w · 0 fail(s) · 0 warn(s))
- legacy pacing_check (info only): PASS
- contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
deadlock interview question: two threads, two locks, forever
Comment below: how would you answer?

#coding #softwareengineer #computerscience #learntocode #programmer
@bytecodemedia
```

## Artifacts
- `reels/reel-deadlock/out/reel.mp4`
- `reels/reel-deadlock/out/cover.png`
- `reels/reel-deadlock/out/caption_seo.txt`
- `reels/reel-deadlock/out/alt_text.txt`
- `reels/reel-deadlock/build.py`
