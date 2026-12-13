# PREBUILT READY — reel-poison-message-dlq

**PLATFORM:** Facebook only
**Style:** infographic (animated architecture diagram; see `pipeline/STYLES.md`)
**Slot:** 2026-10-13 fb_10:30
**Status:** BUILD PASS — not published
**Topic:** Dead-letter queue interview question: one poison message stalls the queue
**Builder:** `pipeline/build_reel_infographic.py` (renderer `pipeline/infographic/info_v.py`, spec `pipeline/infographic/SPEC.md`)

| Field | Value |
|---|---|
| voice | kokoro-onnx (Kokoro-82M v1.0) `af_heart` (speed 0.82, ~155 wpm) |
| duration | **55.21 s** (6 scenes: diagram/bad, card, diagram/bad, card, diagram/good, recap) |
| video | 1080x1920 h264 30/1 fps + aac |

## Checks
- code checks: no code shown
- safe zone (incl. caption band, right-lower buttons): **PASS** · cover: **PASS** (STUCK / FOREVER?)
- duration 30-60 s: **PASS** · 1080x1920 H.264/AAC/30 fps: **PASS**
- voice af_heart 0.82: **PASS** · hook headline visible by 1.0 s: **PASS**
- sync (cues spoken, beat gap ≤ 3.2s): **PASS** (max gap 2.74 s)
- wrong design (red) before the fix (green): **PASS** · facts sources: 3
- viral playbook text checks: **PASS** (hook 14w score 47 WEAK · cover 2w · 0 fail(s) · 0 warn(s))
- sfx (v2 cues): **PASS** · palette `devops` (prev same platform `ai`): **PASS** · voice over bus 18.3 dB
- qa_pass: **true** · viral_ok: **true**
- QA contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
Dead-letter queue interview question: what happens to a poison message
Comment below: how would you answer this one?

#coding #programming #developer #coder #tech
@bytecodemedia
```

## Artifacts
- `reels/reel-poison-message-dlq/out/reel.mp4`
- `reels/reel-poison-message-dlq/out/cover.png`
- `reels/reel-poison-message-dlq/out/caption_seo.txt`
- `reels/reel-poison-message-dlq/out/alt_text.txt`
- `reels/reel-poison-message-dlq/out/script.json`
