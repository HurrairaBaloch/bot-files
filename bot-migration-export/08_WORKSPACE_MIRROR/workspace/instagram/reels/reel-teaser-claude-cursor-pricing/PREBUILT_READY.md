# PREBUILT READY — reel-teaser-claude-cursor-pricing

PLATFORM: ig_13:00 + fb_13:00 (same teaser, approved)
**Slot:** 2026-10-15 13:00 PKT ig_13:00 + fb_13:00 (same teaser, approved)
**Status:** BUILD PASS — not published
**Style:** whiteboard (`pipeline/build_reel_v4.py --style whiteboard`, see `pipeline/STYLES.md`)
**Topic:** Teaser: Claude Code vs Cursor pricing

| Field | Value |
|---|---|
| voice | kokoro-onnx (Kokoro-82M v1.0) `af_heart` (speed 0.82) |
| duration | **30.01 s** (7 segments, voice-first: lead 0.15s + voice + tail 0.4s) |
| video | 1080x1920 h264 30/1 + aac |
| look | format whiteboard / grid · fonts marker_board · music marimba_bounce_100bpm · sfx paper |

## QA (qa_pass = true)
- duration 20-60 s: **PASS** · H.264/AAC/30 fps: **PASS**
- safe zone (+ caption band): **PASS** · cover exists + 4:5 crop: **PASS**
- voice is af_heart: **PASS** · hook text visible by 1.0 s: **PASS** (Plan won't, cover Claude)
- word-synced reveals: **PASS** (max |offset| 0.04 s) · code checks: no code shown
- viral playbook text checks: **PASS** (hook 14w score 54 WEAK · cover 2w · 0 fail(s) · 0 warn(s))
- legacy pacing_check (info only): PASS
- contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
Claude code vs cursor pricing: which one actually costs you less?
Full video: https://youtu.be/EqL0rSYmgjo
Comment one word: money or time?

#coding #programming #developer #softwareengineer #100daysofcode
@bytecodemedia
```

## Artifacts
- `reels/reel-teaser-claude-cursor-pricing/out/reel.mp4`
- `reels/reel-teaser-claude-cursor-pricing/out/cover.png`
- `reels/reel-teaser-claude-cursor-pricing/out/caption_seo.txt`
- `reels/reel-teaser-claude-cursor-pricing/out/alt_text.txt`
- `reels/reel-teaser-claude-cursor-pricing/build.py`

## Facts note
Prices verified 2026-10-14 on cursor.com/pricing and claude.com/pricing. The long video says both Pro plans are $20; Cursor's page now shows Premium $30/mo with third-party models billed separately, so the teaser uses current prices.
