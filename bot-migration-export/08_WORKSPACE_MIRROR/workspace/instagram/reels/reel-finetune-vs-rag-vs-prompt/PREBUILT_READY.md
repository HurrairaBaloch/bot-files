# PREBUILT READY — reel-finetune-vs-rag-vs-prompt

PLATFORM: fb_10:30
**PLATFORM:** Facebook only · slot fb_10:30 — LATE for 2026-10-12 (box was down all morning)
**Style:** infographic (animated architecture diagram; see `pipeline/STYLES.md`)
**Slot:** 2026-10-12 fb_10:30 (LATE)
**Status:** BUILD PASS — not published
**Topic:** Fine-tuning vs RAG vs prompting: which one first
**Builder:** `pipeline/build_reel_infographic.py` (renderer `pipeline/infographic/info_v.py`, spec `pipeline/infographic/SPEC.md`)

| Field | Value |
|---|---|
| voice | kokoro-onnx (Kokoro-82M v1.0) `af_heart` (speed 0.82, ~154 wpm) |
| duration | **53.68 s** (6 scenes: diagram/bad, card, diagram/bad, card, diagram/good, recap) |
| video | 1080x1920 h264 30/1 fps + aac |

## Checks
- code checks: no code shown
- safe zone (incl. caption band, right-lower buttons): **PASS** · cover: **PASS** (WRONG / ORDER?)
- duration 30-60 s: **PASS** · 1080x1920 H.264/AAC/30 fps: **PASS**
- voice af_heart 0.82: **PASS** · hook headline visible by 1.0 s: **PASS**
- sync (cues spoken, beat gap ≤ 3.2s): **PASS** (max gap 2.9 s)
- wrong design (red) before the fix (green): **PASS** · facts sources: 3
- viral playbook text checks: **PASS** (hook 23w score 58 WORKABLE · cover 2w · 0 fail(s) · 0 warn(s))
- sfx (v2 cues): **PASS** · palette `ai` (prev same platform `None`): **PASS** · voice over bus 17.5 dB
- qa_pass: **true** · viral_ok: **true**
- QA contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
Fine-tuning vs RAG vs prompting: which one to try first for your LLM app
Share this with the teammate who wants to fine-tune today.

#computerscience #tech #programming #coder #programmer
@bytecodemedia
```

## Artifacts
- `reels/reel-finetune-vs-rag-vs-prompt/out/reel.mp4`
- `reels/reel-finetune-vs-rag-vs-prompt/out/cover.png`
- `reels/reel-finetune-vs-rag-vs-prompt/out/caption_seo.txt`
- `reels/reel-finetune-vs-rag-vs-prompt/out/alt_text.txt`
- `reels/reel-finetune-vs-rag-vs-prompt/out/script.json`
