# REVIEW_PACK v2: reel-teaser-url-9-stops (YouTube Short), RE-REVIEW
Generated: 2026-10-16 ~14:35 PKT · Producer: ByteCode YouTube
Status: **HOLD. Awaiting tech expert APPROVE for sha256 `8b141c5a7b1e641857a56834b56bd2d3737295f8658fcbc1a3e9ca8658ab1e96`. Not uploaded.**
Replaces REVISE (70) on `a4ef021e…`. The old version is in `backup/v1_a4ef021e/`.
Target slot: this evening (2026-10-16) or 2026-10-17 10:00 PKT.

## 0. What changed (v1 → v2)
| Severity | Ask | Fix |
|---|---|---|
| HIGH C4 | Drop the red/green quiz template; make it a live demo | Full re-render as a **live terminal demo**. I ran `curl -so /dev/null -w …` against https://example.com/ on the box. The typed command and its real output are on screen, then a 9-stop waterfall uses those real timings. No quiz cards. |
| HIGH hook | Full sentence in second 1; no cut-off text or empty card | The frame at 0 s shows the browser bar, the real total **0.065 s**, and the full sentence "THIS PAGE LOADED IN 0.07 SECONDS. 9 THINGS HAPPENED." Spoken line: "Your browser loaded this page in 0.07 seconds, and 9 things happened before you saw it." **hookscore 62 WORKABLE** (it was 48 WEAK). |
| MEDIUM cover | '9 STOPS, 1 SEC' on a real browser bar | New `cover.png`: a photoreal laptop/bokeh background (sd-turbo, no person, no AI disclosure needed) with a browser window, the example.com address bar, "Loaded in 0.065 s", and **9 STOPS, 1 SEC**. |
| MEDIUM C3 | No more URL Shorts for 2 weeks | Done. Playbook §15 adds a URL cooldown until 2026-10-30. |
| LOW | Under 45 s | **42.5 s** (it was 53.0 s). |
| — | Title | "What Happens When You Type a URL? I Timed It: 65ms" (title.py 100; old title 84, which repeated the thumbnail). |

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops/reel.mp4`
- sha256: `8b141c5a7b1e641857a56834b56bd2d3737295f8658fcbc1a3e9ca8658ab1e96` (`evidence/sha256_v2.txt`)
- Cover: `cover.png` 1080x1920 · Related video **EQ4_VQ7Ktyc** · Playlist Coding Interview Prep · Not made for kids
- h264 1080x1920 30 fps · AAC 48 kHz 192k · 42.50 s

## 2. Real benchmark (C1)
Raw output (`evidence/curl_run_v2.txt`, run 2026-10-16 ~14:21 PKT):
`dns=0.000829 connect=0.001025 tls=0.045672 ttfb=0.065293 total=0.065385 code=200`
These values are cumulative from the start. Every on-screen number matches them: DNS 0.8 ms, TCP 1.0 ms, TLS done 45.7 ms, first byte 65.3 ms, total 65.4 ms ("0.07 s" spoken, rounded). Stops 1, 2 and 9 (parse, cache, render) happen in the browser and curl can't time them, so they're labelled "browser" with no fake numbers. Note: the box's egress goes through a local network hop (remote_ip 198.18.0.1), so DNS and connect are very short. The voiceover says "cached" for DNS.

## 3. Loudness / QC (C6, C7)
- ebur128: **-14.7 LUFS integrated, true peak -1.4 dBFS** (2-pass loudnorm I=-14 TP=-1.5). `evidence/ebur128_v2.txt`
- blackdetect: 0 segments. freezedetect (n=0.01, d=2 s): **0 freezes** (v1 had 8). Each stop gets a highlight change plus a slow punch-in roughly every 3–5 s.
- Code font: DejaVu Sans Mono, with OpenType liga/calt/dlig disabled.
- Voice: kokoro af_heart. Voice only, no music bed.

## 4. Script (10 beats) and loop
1 hook (0.15–6.3 s) · 2 "I timed it with curl, on example dot com" (typed command) · 3 stops 1–2 parse/cache · 4 DNS · 5 TCP · 6 TLS (slowest) · 7 request + first byte · 8 download + render · 9 ask: "Which stop is slowest on your site? Comment it." · 10 "Full nine stops in the related video. All of that, in 0.07 seconds." The ending returns to the hook screen (0.065 s plus the hook sentence) for a seamless loop.
Files: `transcript.txt`, `captions.srt/.vtt`, build: `rebuild_v2/` (render.py, tts.py, lines.json, audio/).

## 5. Description / comment question
`description.txt`: the keyword is in line 1, the real timings are in the body, then "Full 9-stop breakdown: https://youtu.be/EQ4_VQ7Ktyc", the IG/FB links, the locked hashtags, and the question "Which stop is slowest on your site?" (also in meta.pinned_comment).

## 6. Frames
`frames_v2/` (0, 1, 3, 8, 14, 20, 26, 32, 38, 42.3 s) · `frames_v2/contact.png`

## 7. YAS report (tools/yas_checks.py --short)
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops`  kind: **short**  duration: 42.5 s

**Summary:** 
- ⚠ thumbnail text >3 words (9 STOPS, 1 SEC)

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: 9 STOPS, 1 SEC

- [main] **What Happens When You Type a URL? I Timed It: 65ms** — score 100; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? I..." - check the subject survives
- [alt] **What Happens When You Type a URL? 9 Stops** — score 98; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? 9..." - check the subject survives
- [alt] **What Happens When You Type a URL? Timed Live in 65ms** — score 98; issues: mobile: a mobile feed shows about "What Happens When You Type a URL? Timed..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
- "Your browser loaded this page in 0.07 seconds, and 9 things happened before you saw it." — **62 WORKABLE**, formula The Warning, weakest CURIOSITY (41)
- "I timed it with curl, on example dot com." — **34 WEAK**, formula Unclassified, weakest STAKES (22)
- "Your browser loaded this page in 0.07 seconds, and 9 things happened before you saw it. I timed it with curl, on example dot com." — **62 WORKABLE**, formula The Warning, weakest CURIOSITY (41)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 0 cuts (DEAD 0, FILLER 0, REPEAT 0), 0.00 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).

YAS note: "thumbnail text >3 words" counts "9 STOPS, 1 SEC" as 4 tokens. You asked for that exact text, so I kept it. "1 SEC" is the honest upper bound (actual 0.065 s).
