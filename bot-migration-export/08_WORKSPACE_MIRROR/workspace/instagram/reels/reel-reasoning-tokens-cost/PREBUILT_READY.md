# PREBUILT READY — reel-reasoning-tokens-cost

PLATFORM: ig_10:00
**PLATFORM:** Instagram only · slot ig_10:00 — LATE for 2026-10-12 (box was down all morning)
**Style:** infographic (animated architecture diagram; see `pipeline/STYLES.md`)
**Slot:** 2026-10-12 ig_10:00 (LATE)
**Status:** BUILD PASS — not published
**Topic:** Reasoning tokens: what thinking mode really costs you
**Builder:** `pipeline/build_reel_infographic.py` (renderer `pipeline/infographic/info_v.py`, spec `pipeline/infographic/SPEC.md`)

| Field | Value |
|---|---|
| voice | kokoro-onnx (Kokoro-82M v1.0) `af_heart` (speed 0.82, ~149 wpm) |
| duration | **57.32 s** (6 scenes: diagram/bad, card, diagram/bad, card, diagram/good, recap) |
| video | 1080x1920 h264 30/1 fps + aac |

## Checks
- code checks: scene 3 PASS ['1186 1024 162']
- safe zone (incl. caption band, right-lower buttons): **PASS** · cover: **PASS** (THE HIDDEN / INVOICE)
- duration 30-60 s: **PASS** · 1080x1920 H.264/AAC/30 fps: **PASS**
- voice af_heart 0.82: **PASS** · hook headline visible by 1.0 s: **PASS**
- sync (cues spoken, beat gap ≤ 3.2s): **PASS** (max gap 3.2 s)
- wrong design (red) before the fix (green): **PASS** · facts sources: 3
- viral playbook text checks: **PASS** (hook 21w score 61 WORKABLE · cover 3w · 0 fail(s) · 0 warn(s))
- sfx (v2 cues): **PASS** · palette `ai` (prev same platform `None`): **PASS** · voice over bus 17.3 dB
- qa_pass: **true** · viral_ok: **true**
- QA contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
Reasoning tokens explained: what LLM thinking mode really costs you
Share this with whoever pays your team's AI bill.

#programming #webdeveloper #softwaredeveloper #100daysofcode #coder
@bytecodemedia
```

## Artifacts
- `reels/reel-reasoning-tokens-cost/out/reel.mp4`
- `reels/reel-reasoning-tokens-cost/out/cover.png`
- `reels/reel-reasoning-tokens-cost/out/caption_seo.txt`
- `reels/reel-reasoning-tokens-cost/out/alt_text.txt`
- `reels/reel-reasoning-tokens-cost/out/script.json`
