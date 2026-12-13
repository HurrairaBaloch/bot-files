# PREBUILT READY — reel-teaser-url-9-stops

PLATFORM: ig_16:00 + fb_16:00 (same teaser, approved)
**Slot:** 2026-10-15 16:00 PKT ig_16:00 + fb_16:00 (same teaser, approved)
**Status:** BUILD PASS — not published
**Style:** quiz (`pipeline/build_reel_v4.py --style quiz`, see `pipeline/STYLES.md`)
**Topic:** Teaser: What happens when you type a URL (9 stops)

| Field | Value |
|---|---|
| voice | kokoro-onnx (Kokoro-82M v1.0) `af_heart` (speed 0.82) |
| duration | **52.91 s** (10 segments, voice-first: lead 0.15s + voice + tail 0.4s) |
| video | 1080x1920 h264 30/1 + aac |
| look | format versus / redteal · fonts poppins_battle · music quiz_pizzicato_96bpm · sfx gameshow |

## QA (qa_pass = true)
- duration 20-60 s: **PASS** · H.264/AAC/30 fps: **PASS**
- safe zone (+ caption band): **PASS** · cover exists + 4:5 crop: **PASS**
- voice is af_heart: **PASS** · hook text visible by 1.0 s: **PASS** (9 stops,, under 1 sec)
- word-synced reveals: **PASS** (max |offset| 0.033 s) · code checks: no code shown
- viral playbook text checks: **PASS** (hook 13w score 48 WEAK · cover 2w · 0 fail(s) · 0 warn(s))
- legacy pacing_check (info only): PASS
- contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
What happens when you type a URL in browser? (interview question)
Full video: https://youtu.be/EQ4_VQ7Ktyc
Comment one word: which stop surprised you?

#coding #programming #developer #softwareengineer #100daysofcode
@bytecodemedia
```

## Artifacts
- `reels/reel-teaser-url-9-stops/out/reel.mp4`
- `reels/reel-teaser-url-9-stops/out/cover.png`
- `reels/reel-teaser-url-9-stops/out/caption_seo.txt`
- `reels/reel-teaser-url-9-stops/out/alt_text.txt`
- `reels/reel-teaser-url-9-stops/build.py`

## Growth (pipeline/growth.py)
- covers: 3 variants in out/covers/, best copied to out/cover.png (cover_ab.json)
- retention gate: PASS
- first comment: out/first_comment.txt (includes https://youtu.be/EQ4_VQ7Ktyc)
- keywords verdict LOW (demand 22) - topic fixed by the approved long video; caption line 1 uses the YouTube-suggested phrase
- stops checked against youtube/bytecodemedia_yt/longform/what-happens-type-url/script_scenes.json
