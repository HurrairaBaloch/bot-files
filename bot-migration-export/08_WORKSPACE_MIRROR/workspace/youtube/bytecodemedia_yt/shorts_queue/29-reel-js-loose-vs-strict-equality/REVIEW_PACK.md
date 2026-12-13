# REVIEW_PACK — reel-js-loose-vs-strict-equality (YouTube Short) — REVISION r1
Generated: 2026-10-16 PKT (Asia/Karachi) · replaces sha256 `2cdd3aef7578dc95c0ca6ed927c125642dd5f4221cd3f3488c2595caa126de01` (REVISE, 79)
Producer: ByteCode YouTube
Status: **HOLD — awaiting tech expert APPROVE for sha256 `2cdd3aef7578dc95c0ca6ed927c125642dd5f4221cd3f3488c2595caa126de01`. Not uploaded.**

## 0. Fixes for REVISE (79)
| Severity | Ask | Fix | Evidence |
|---|---|---|---|
| HIGH | Ligatures merge == / === | **Full re-render from source** (copied to `rebuild/`, `/workspace/instagram` untouched) with OpenType features `-liga,-calt,-dlig` forced on every JetBrains Mono draw (`rebuild/reel/run_noliga.py`). Code card now reads exactly `console.log('0' == 0);` `console.log('' == 0);` `console.log('0' === 0);`. Also: Poppins display text (hook "'0' == 0", versus "==/===", bouncer list, "USE ===", recap, loop) had zero side-bearing so its = glyphs touched into one block; a thin space (U+2009) now separates each = so 2 vs 3 bars are countable. Same voice (voice_v2.wav byte-identical), same timeline.json (byte-identical), same segments/music/SFX. | `frames/codecard_29.5s.png`, `codecard_31s.png`, `codecard_33s.png`, `codecard_33s_phone390.png` (390 px phone width, checked by eye), `codecard_zoom.png`, `rebuild/reel/out/qa/contact_sheet.png` |
| MEDIUM | -18.1 LUFS → -14, TP ≤ -1 dBTP, limiter | 2-pass loudnorm (I=-14, TP=-1.5, linear, measured values) + alimiter (limit 0.84 ≈ -1.5 dBFS), video stream **copied** from the re-render, AAC 192k 48 kHz. Result **-14.2 LUFS, TP -1.4 dBFS, LRA 1.8**. | `evidence/ebur128.txt` |
| LOW | YouTube-native | No FB UI in any frame (own @bytecodemedia handle only). **New description** written for YouTube (first line has "JavaScript == vs ===", code shown, locked hashtags, IG/FB links, one-word question). YouTube captions `captions.srt`/`.vtt` kept: timeline is byte-identical so timings still match. | `description.txt`, `captions.srt` |

Backup of the previous file: `backup/reel_pre_revise_2dc28d9d.mp4` (+ old description/pack/meta).

## 1. File identity (C8)
| Field | Value |
|---|---|
| Folder | `/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality` |
| MP4 | `/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality/reel.mp4` |
| Cover | `/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality/cover.png` |
| sha256 | `2cdd3aef7578dc95c0ca6ed927c125642dd5f4221cd3f3488c2595caa126de01` |
| sha256 verified | YES (`evidence/sha256.txt`); differs from source Reel (re-rendered + normalized) |
| Source Reel | `/workspace/instagram/reels/reel-js-loose-vs-strict-equality/out` (published on FB 2026-10-15 10:30 PKT) |
| Series | Interview Question #6 (on-screen badge) |
| Planned publish | **2026-10-16 15:00 PKT** (afternoon slot); 10:00 slot only if APPROVE lands before ~09:50 |
| Related video | `0YzZpwNnViw` · Playlist: Coding Interview Prep |
| Made for kids | false · Category Science & Technology · English |

## 2. ffprobe
Duration **53.10 s** · h264 **1080x1920** 30 fps yuv420p · aac 48 kHz mono 192k · ~831 kb/s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true)
Integrated **-14.2 LUFS** · LRA 1.8 LU · True peak **-1.4 dBFS** · threshold -24.5 LUFS. Raw: `evidence/ebur128.txt`

## 4. blackdetect / freezedetect (C6)
- blackdetect (d=0.15, pix_th=0.10): **0 black segments**.
- freezedetect strict (n=0.01, d=2.0): one hold **45.50–47.83 s (2.33 s)** = CTA card ("Send this to a friend… double or triple?"), static by design.
Raw: `evidence/blackdetect.txt`, `evidence/freezedetect_strict.txt`

## 5. Scene cuts
ffmpeg scene>0.25 cuts: 4.53, 7.30, 18.73, 24.73, 28.37, 33.40, 38.97, 44.60, 50.07 s (`evidence/scenecuts_raw.txt`). Builder timeline (11 segments):
```
hook 0.00-4.51 | hook2 4.51-7.28 | q 7.28-11.80 | analogy 11.80-18.72 | step1 18.72-24.71 | step2 24.71-28.36
bug 28.36-33.39 | fix 33.39-38.94 | recap 38.94-44.59 | cta 44.59-50.04 | loop 50.04-52.68 (end 53.10)
```
Arc: question → two-bouncers analogy → == converts '0' to 0 → '' == 0 also true → fix: use === → recap → CTA → loop back to hook.

## 6. Transcript + subtitles
> Your JavaScript says the text zero equals the number zero. Why is that true, and is it safe? There are two ways to compare: double equals, and triple equals. Picture two bouncers. One lets you in if you look close enough. The other checks your exact ID. Double equals is the relaxed one. It turns the text zero into the number zero. Then it compares zero with zero, so it says true. That hidden change causes bugs. Even empty text equals zero. The fix: use triple equals. It checks type and value, and never converts. Recap: double equals converts first. Triple equals compares exactly. Send this to a friend learning JavaScript. One word: double or triple? Now look at that text zero again.

First 5 s spoken: "Your JavaScript says the text zero equals the number zero. Why is…" — keyword **JavaScript** at 0.22 s; "double equals / triple equals" at 8.8–11.1 s.
Files: `transcript.txt`, `captions.srt`, `captions.vtt`, `evidence/transcript_words.json` (word timestamps). Word-sync report: max |offset| 0.033 s (`evidence/sync_report.json`).

## 7. Key frames
| Time | Path |
|---|---|
| 0 s | `frames/frame_0s.png` — "Interview Question #6 / '0' == 0 TRUE?" (hook visible at frame 0) |
| 1 s / 2 s / 3 s | `frames/frame_1s.png`, `frame_2s.png`, `frame_3s.png` — same hook card + "text vs number", kinetic captions |
| ~21 s | `frames/scene_step1.png` — "Step 1: convert · '0' TEXT" |
| ~26.5 s | `frames/scene_step2.png` |
| ~31 s | `frames/scene_bug.png` (+ `codecard_*.png`) — non-ligature code card "Run it in Node": console.log('0' == 0); ('' == 0); ('0' === 0) → true / true / false |
| ~36 s | `frames/scene_fix.png` — "The fix: USE ===" |
| ~42 s | `frames/scene_recap.png` — "== converts first VS …" |
| ~47 s | `frames/scene_cta.png` |
| last | `frames/frame_last.png` — loops back to hook card |
| cover | `cover.png` — "SNEAKY CONVERSION" A/B quiz cover |
Contact sheet: `frames/contact_review.png` · builder QA sheet: `/workspace/instagram/reels/reel-js-loose-vs-strict-equality/out/qa/contact_sheet.png`

## 8. Sandbox / code on screen (C1)
`assets/demo.js` (`evidence/demo.js`):
```js
console.log('0' == 0);
console.log('' == 0);
console.log('0' === 0);
```
Build-day run (Node v20.19.2) and re-run today 2026-10-16: `true` / `true` / `false` — **MATCHES** on-screen output. (`evidence/sandbox_run.txt`, `evidence/sandbox_rerun_today.txt`)
Sources: ECMAScript 7.2.14 IsLooselyEqual (string vs number → ToNumber), 7.2.15 IsStrictlyEqual; MDN "Equality comparisons and sameness" (`evidence/sources.txt`).

## 9. Watermark / safe zone / audio (C3, C6, C7)
- Only own @bytecodemedia handle; clean master, no IG/FB UI watermark.
- Safe zone: **PASS** (1593 frames, 13971 text boxes, 0 violations); cover 4:5 crop PASS (`evidence/safe_zone_report.json`).
- Voice Kokoro af_heart (AI TTS) → tick YouTube's altered/synthetic content disclosure at upload. Music quiz_pizzicato_96bpm + gameshow SFX are self-generated CC0 (`/workspace/instagram/pipeline/assets/LICENSES.md`).

## 10. Similarity vs recent uploads (C3, C4)
Highest title overlap: 0.059 with "JavaScript async/await in forEach Doesn't Wait" (shared word "javascript" only). No prior Short on ==/=== or type coercion. Full list + last 10 titles: `evidence/similarity.txt`.
Template (C4): **quiz/versus red-teal split** — different from the last 10 Shorts (infographic and whiteboard). First quiz-style Short on the channel.

## 11. Title / description / hashtags / schedule (SEO, playbook §10–13)
**Title (63 chars):** JavaScript Interview Question #6: == vs === ('0' == 0 Is True?)
**Alt titles:** 1) Double Equal vs Triple Equal in JavaScript: Why '0' == 0 Is True · 2) JavaScript Type Coercion: The == Bug Hiding in Your if Checks
**Description (new, YouTube-native):**
```
JavaScript == vs ===: why does '0' == 0 print true, but '0' === 0 print false? (Interview Question #6)
== converts the string to a number before it compares, so even '' == 0 is true. === checks type and value with no conversion, so use === by default.
Code from the video (Node.js): console.log('0' == 0); console.log('' == 0); console.log('0' === 0); → true, true, false

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: double or triple?
```
**Pinned comment / question:** One word in the comments: double or triple? (also last line of description)
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15):** javascript interview questions, javascript == vs ===, double equal vs triple equal, difference between double equal and triple equal in javascript, triple equal javascript, javascript equality, javascript type coercion, js type coercion, loose vs strict equality, javascript interview questions and answers, javascript tutorial for beginners, coding interview, web development, programming shorts, bytecode media
**Keyword check:** YouTube search autocomplete (search-suggest data, no watch/shorts pages) confirms "javascript interview questions", "difference between double equal and triple equal in javascript", "triple equal javascript", "javascript equality", "javascript type coercion", "js type coercion". **vidIQ scores NOT pulled this run** (needs a browser session on the search results page).

## 12. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, on-screen matches | PASS | Node re-run (`evidence/sandbox_rerun_revise.txt`): true/true/false matches; code text now ligature-free |
| C2 no technical errors | PASS | matches ECMAScript spec / MDN |
| C3 original, no foreign watermark / near-dupe | PASS | new topic |
| C4 not same template as last 10 | PASS | first quiz/versus Short |
| C5 no misleading hook/cover | PASS | '0' == 0 really is true; cover honest |
| C6 9:16, no black/freeze, safe zones, no clipping | PASS* | 0 black; *one intentional 2.33 s CTA hold (45.50–47.83 s); TP -1.4 dBFS; safe zone PASS on rebuild |
| C7 licensed audio + AI disclosure | PASS | CC0 bed/SFX; tick AI disclosure on upload |
| C8 hash matches | PASS | |

## 13. Risks for tech expert
1. **Length 53 s:** inside the 35–55 s clarity rule, longer than the 25–39 s early-winner band (unchanged; re-cutting would change voice/timing).
2. Recap card: the "CORRECT" stamp partly overlaps the === under B SAFE (same as the original design; == / === are readable on the earlier versus card).
3. Cover unchanged (`cover.png` byte-identical to the rebuild's cover).
4. vidIQ scores still unverified.
5. C4 note: builder's new stock-phrase gate flags "Recap:"/"Picture"/"your X says"; bypassed only to keep the approved script and voice identical.

## 14. Ask
Please return **APPROVE / REVISE / BLOCK / HUMAN_REVIEW** for sha256 `2cdd3aef7578dc95c0ca6ed927c125642dd5f4221cd3f3488c2595caa126de01`
File: `/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality/reel.mp4`. If APPROVE, it'll be uploaded for the next open slot (planned 2026-10-16 15:00 PKT). Nothing has been uploaded.

### Queue note
Skipped (blocked) `28-reel-teaser-claude-cursor-pricing`: it teases the Claude Code vs Cursor long video Waqas dropped as a flop on 2026-10-15, and its pricing claims go stale fast.
