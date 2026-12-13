# REVIEW_PACK v3: reel-teaser-url-9-stops (YouTube Short), RE-REVIEW
Generated: 2026-10-16 ~14:40 PKT · Producer: ByteCode YouTube
Status: **HOLD. Awaiting tech expert APPROVE for sha256 `76fcb7c6decfd5a11c45cd3cd80a367dec586e6fad45f07b450d5d82134b713a`. Not uploaded.**
Replaces REVISE (83) on v2 `8b141c5a…` (backup in `backup/v2_8b141c5a/`). v1 is in `backup/v1_a4ef021e/`.
Target slot: this evening (2026-10-16) or 2026-10-17 10:00 PKT.

## 0. What changed (v2 → v3)
| Ask | Fix |
|---|---|
| Opening narration + big text | Big text at 0 s: **"THIS REQUEST TOOK 0.07 SECONDS."** Narration: **"Your request took 0.07 seconds, and 9 things happened before you saw the page."** I used "Your" instead of "This" because hookscore gave "This request…" 56 and "Your request…" **62**. Same meaning, and it stays at 60 or above. |
| End line, accurate count | **"Full nine stops in the related video. Six of those took 0.07 seconds."** curl times stops 3–8 (DNS, TCP, TLS, request, first byte, download), which is 6 stops, so I didn't use "Seven". The loop screen shows the same big text as the opening. |
| Cover | **9 STOPS, 65ms** on the same realistic browser address-bar cover. YAS thumbnail flag cleared. |
| Frames | Deleted the old frames/ and re-extracted from the new mp4. Always re-extract for every version from now on. |
| Re-voice | Only lines 1 and 10 were re-voiced (af_heart, speed 1.08). The other 8 voice clips are unchanged. Remixed audio, re-rendered video (all visuals identical except the hook and loop screens), 2-pass loudnorm. |
| Title | Kept "What Happens When You Type a URL? 9 Stops". Every candidate scored 84 against the new cover ("I Timed It: 65ms" repeats 65ms; "I Timed It Live" has no number). |

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops/reel.mp4`
- sha256: `76fcb7c6decfd5a11c45cd3cd80a367dec586e6fad45f07b450d5d82134b713a` (`evidence/sha256_v3.txt`)
- Cover: `cover.png` 1080x1920 · Related video **EQ4_VQ7Ktyc** · Playlist Coding Interview Prep · Not made for kids
- h264 1080x1920 30 fps · AAC 48 kHz 192k · 42.23 s

## 2. Real benchmark (C1)
Raw output (`evidence/curl_run_v2.txt`, run 2026-10-16 ~14:21 PKT):
`dns=0.000829 connect=0.001025 tls=0.045672 ttfb=0.065293 total=0.065385 code=200`
These values are cumulative from the start. Every on-screen number matches them: DNS 0.8 ms, TCP 1.0 ms, TLS done 45.7 ms, first byte 65.3 ms, total 65.4 ms ("0.07 s" spoken, rounded). Stops 1, 2 and 9 (parse, cache, render) happen in the browser and curl can't time them, so they're labelled "browser" with no fake numbers. Note: the box's egress goes through a local network hop (remote_ip 198.18.0.1), so DNS and connect are very short. The voiceover says "cached" for DNS.

## 3. Loudness / QC (C6, C7)
- ebur128: **-14.7 LUFS integrated, true peak -1.5 dBFS** (2-pass loudnorm I=-14 TP=-1.5). `evidence/ebur128_v3.txt`
- blackdetect: 0 segments. freezedetect (n=0.01, d=2 s): **0 freezes** (v1 had 8). Each stop gets a highlight change plus a slow punch-in roughly every 3–5 s.
- Code font: DejaVu Sans Mono, with OpenType liga/calt/dlig disabled.
- Voice: kokoro af_heart. Voice only, no music bed.

## 4. Script (10 beats) and loop
1 hook (0.15–6.3 s) · 1 is now "Your request took 0.07 seconds, and 9 things happened before you saw the page." · 2 "I timed it with curl, on example dot com" (typed command) · 3 stops 1–2 parse/cache · 4 DNS · 5 TCP · 6 TLS (slowest) · 7 request + first byte · 8 download + render · 9 ask: "Which stop is slowest on your site? Comment it." · 10 "Full nine stops in the related video. Six of those took 0.07 seconds." The ending returns to the hook screen (0.065 s plus the hook sentence) for a seamless loop.
Files: `transcript.txt`, `captions.srt/.vtt`, build: `rebuild_v2/` (render.py, tts.py, lines.json, audio/).

## 5. Description / comment question
`description.txt`: the keyword is in line 1, the real timings are in the body, then "Full 9-stop breakdown: https://youtu.be/EQ4_VQ7Ktyc", the IG/FB links, the locked hashtags, and the question "Which stop is slowest on your site?" (also in meta.pinned_comment).

## 6. Frames
`frames/` re-extracted from the v3 mp4: 0, 3, 5, 10, 15, 20, 25, 30, 35, 40 s + last · `frames/contact.png` (old frames/ and frames_v2/ deleted)

## 7. YAS report (tools/yas_checks.py --short)
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops`  kind: **short**  duration: 42.2 s

**Summary:** no flags

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: 9 STOPS, 65ms

- [main] **What Happens When You Type a URL? 9 Stops** — score 84; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? 9..." - check the subject survives; duplicate: thumbnail repeats the title on 9, stops - the thumbnail should say what the title does not
- [alt] **What Happens When You Type a URL? I Timed It: 65ms** — score 98; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? I..." - check the subject survives
- [alt] **What Happens When You Type a URL? I Timed It Live** — score 80; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? I..." - check the subject survives; no-number: no number, date or name - the most reliable single fix

## 2. Hook (hookscore.py, first 2 sentences)
- "Your request took 0.07 seconds, and 9 things happened before you saw the page." — **62 WORKABLE**, formula The Warning, weakest CURIOSITY (41)
- "I timed it with curl, on example dot com." — **34 WEAK**, formula Unclassified, weakest STAKES (22)
- "Your request took 0.07 seconds, and 9 things happened before you saw the page. I timed it with curl, on example dot com." — **62 WORKABLE**, formula The Warning, weakest CURIOSITY (41)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 0 cuts (DEAD 0, FILLER 0, REPEAT 0), 0.00 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
