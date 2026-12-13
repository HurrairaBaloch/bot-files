# PREBUILT READY — reel-python-gil-threads

**PLATFORM:** Instagram only
**Style:** infographic (animated architecture diagram; see `pipeline/STYLES.md`)
**Slot:** 2026-10-13 ig_10:00
**Status:** BUILD PASS — not published
**Topic:** Python GIL interview question: why threads don't speed up CPU work
**Builder:** `pipeline/build_reel_infographic.py` (renderer `pipeline/infographic/info_v.py`, spec `pipeline/infographic/SPEC.md`)

| Field | Value |
|---|---|
| voice | kokoro-onnx (Kokoro-82M v1.0) `af_heart` (speed 0.82, ~148 wpm) |
| duration | **56.65 s** (6 scenes: diagram/bad, card, diagram/bad, card, diagram/good, recap) |
| video | 1080x1920 h264 30/1 fps + aac |

## Checks
- code checks: no code shown
- safe zone (incl. caption band, right-lower buttons): **PASS** · cover: **PASS** (ONE LANE / ONLY)
- duration 30-60 s: **PASS** · 1080x1920 H.264/AAC/30 fps: **PASS**
- voice af_heart 0.82: **PASS** · hook headline visible by 1.0 s: **PASS**
- sync (cues spoken, beat gap ≤ 3.2s): **PASS** (max gap 2.92 s)
- wrong design (red) before the fix (green): **PASS** · facts sources: 3
- viral playbook text checks: **PASS** (hook 16w score 48 WEAK · cover 3w · 0 fail(s) · 1 warn(s))
- sfx (v2 cues): **PASS** · palette `languages` (prev same platform `ai`): **PASS** · voice over bus 16.6 dB
- qa_pass: **true** · viral_ok: **true**
- QA contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
Python GIL interview question: why threads don't speed up CPU-bound code
Comment below: how would you answer this one?

#coding #programming #developer #softwareengineer #tech
@bytecodemedia
```

## Artifacts
- `reels/reel-python-gil-threads/out/reel.mp4`
- `reels/reel-python-gil-threads/out/cover.png`
- `reels/reel-python-gil-threads/out/caption_seo.txt`
- `reels/reel-python-gil-threads/out/alt_text.txt`
- `reels/reel-python-gil-threads/out/script.json`
