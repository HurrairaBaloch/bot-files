# REVIEW_PACK — reel-teaser-url-9-stops (YouTube Short)
Generated: 2026-10-16 PKT (Asia/Karachi)
Producer: ByteCode YouTube
Status: **HOLD — awaiting tech expert APPROVE for sha256 `a4ef021e9417bfcaaae14d82002bb0207275e2a60b39aad39e35cb7f9f0a5a2c`. Not uploaded.**

## 0. Pre-review polish (this pack)
| Severity | Ask | Fix | Evidence |
|---|---|---|---|
| HIGH | Truncated title in meta | Replaced with search-phrase-first ≤60 title: **What Happens When You Type a URL? 9 Stops** (41 chars). Alts + scored candidates in `title_candidates.txt`. | `meta.json`, `title_candidates.txt` |
| MEDIUM | -19.0 LUFS / TP -0.4 → -14 LUFS, TP ≤ -1 dBTP | 2-pass `final_loudnorm` (I=-14, TP=-1.5, video **copied**, AAC 192k 48 kHz). Result **-14.9 LUFS, TP -1.4 dBFS, LRA 2.7**. New sha256. | `evidence/loudnorm_report.txt`, `evidence/ebur128.txt`, `backup/reel_pre_loudnorm.mp4` |
| MEDIUM | Related video | Set to **`EQ4_VQ7Ktyc`** (existing long URL 9-stop video this Short teases). Was LOCKED default `0YzZpwNnViw`. | `meta.json` |
| LOW | YouTube-native SEO | New `description.txt` (no FB UI); locked hashtags; IG/FB links; one-word question as pinned + last desc line. Tags cleaned (no truncated junk). | `description.txt`, `meta.json` |

## 1. File identity (C8)
| Field | Value |
|---|---|
| Folder | `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops` |
| MP4 | `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops/reel.mp4` |
| Cover | `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops/cover.png` |
| sha256 | `a4ef021e9417bfcaaae14d82002bb0207275e2a60b39aad39e35cb7f9f0a5a2c` |
| sha256 verified | YES (`evidence/sha256.txt`); differs from source Reel / pre-loudnorm (`f12bebbe…`) after audio-only loudnorm |
| Source Reel | `/workspace/instagram/reels/reel-teaser-url-9-stops/out` (IG/FB teaser, quiz/versus red-teal, published ~2026-10-15) |
| Series | On-screen badge "Interview Question" (no series #N in title — teaser for long URL video, not a numbered Interview Question Short) |
| Planned publish | **2026-10-16 15:00 PKT** (afternoon slot; uploaded_today=1 so morning slot already used). Status HOLD until APPROVE. |
| Related video | `EQ4_VQ7Ktyc` (What Happens When You Type a URL? long) · Playlist: Coding Interview Prep |
| Made for kids | false · Category Science & Technology · English |

## 2. ffprobe
Duration **53.00 s** (video stream 52.90 s / 1587 frames) · h264 **1080x1920** 30 fps yuv420p · aac 48 kHz mono ~202k · ~759 kb/s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true)
Integrated **-14.9 LUFS** · LRA 2.7 LU · True peak **-1.4 dBFS**. Pre-loudnorm was -19.0 LUFS / TP -0.4 dBFS. Raw: `evidence/ebur128.txt` · pre: `evidence/ebur128_pre_loudnorm.txt` · recipe: `evidence/loudnorm_report.txt`

## 4. blackdetect / freezedetect (C6)
- blackdetect (d=0.15, pix_th=0.10): **0 black segments**.
- freezedetect strict (n=0.01, d=2.0): several holds on static quiz cards (by design):
  - 8.13–10.67 s (2.53 s) — wrong-answer card
  - 17.53–19.60 s (2.07 s) — DNS card
  - 21.27–23.27 s (2.00 s) — DNS continue
  - 27.83–29.87 s (2.03 s) / 30.00–32.10 s (2.10 s) — TCP/TLS cards
  - 32.87–35.50 s (2.63 s) — HTTP card
  - 49.93–52.53 s (2.60 s) — loop/CTA hold
Raw: `evidence/blackdetect.txt`, `evidence/freezedetect_strict.txt`

## 5. Scene cuts
ffmpeg scene>0.25 cuts: 5.07, 17.33, 24.27, 32.10, 38.97, 47.93 s (`evidence/scenecuts_raw.txt`). Builder timeline (10 segments):
```
hook 0.00-2.66 | hook2 2.66-5.04 | wrong 5.04-10.66 | analogy 10.66-17.33 | dns 17.33-24.25
tcp_tls 24.25-32.07 | http 32.07-38.95 | tease 38.95-44.50 | ask 44.50-47.92 | loop 47.92-52.51 (end ~53.0)
```
Arc: open-loop question → thin wrong answer → letter analogy → DNS → TCP+TLS → HTTP+render → tease "other four in full video" → one-word ask → loop back to hook.

## 6. Transcript + subtitles
> You type a URL and press enter. Can you name what happens next? Most people say: the browser asks, the server sends the page. Too thin. Think of mailing a letter. Look up the address, call ahead, agree on a secret code, then send it. The address lookup: example dot com goes to DNS, and comes back as an IP number. Calling ahead is the TCP handshake. The secret code is TLS, the S in https. Then the HTTP request goes out, the server replies, and the browser draws the page. That's five. The other four, in the order interviewers want, are in the full video. Comment one word: which stop surprised you? Full nine stop breakdown on our YouTube: ByteCode Media.

First 5 s spoken: "You type a URL and press enter. Can you name…" — keyword **URL** ~0.16–0.58 s; on-screen hook text **"9 stops, under 1 sec"** (different words from spoken — playbook §10.5).
Files: `transcript.txt`, `captions.srt`, `captions.vtt`, `evidence/transcript_words.json` (122 words). Sync: max |offset| 0.033 s (`evidence/sync_report.json`).

## 7. Key frames
| Time | Path |
|---|---|
| 0 s | `frames/frame_0s.png` — "Interview Question" badge + "9 stops, under 1 sec" (hook visible at frame 0) |
| 1 s / 2 s / 3 s | `frames/frame_1s.png`, `frame_2s.png`, `frame_3s.png` — kinetic "YOU TYPE A URL…" / "CAN YOU NAME" |
| ~7.5 s | `frames/scene_wrong.png` — thin wrong answer |
| ~14 s | `frames/scene_analogy.png` — mailing-letter analogy |
| ~20.5 s | `frames/scene_dns.png` — example.com → DNS |
| ~28 s | `frames/scene_tcp_tls.png` — TCP + TLS |
| ~35.5 s | `frames/scene_http.png` — HTTP + render |
| ~41.5 s | `frames/scene_tease.png` — other four in full video |
| ~46 s | `frames/scene_ask.png` — comment CTA |
| ~50 s / last | `frames/scene_loop.png`, `frames/frame_last.png` — loop back toward hook |
| cover | `cover.png` — dark navy "PRESS ENTER" + cube icon (≠ title words) |
Contact sheet: `frames/contact_review.png` · builder QA: `frames/contact_sheet_source.png`

## 8. Sandbox / code on screen (C1)
**N/A** — conceptual diagram / quiz Short; no runnable code on screen. Source `code_check.txt`: "no code". Sources for claims: longform 9-stop script (`/workspace/youtube/bytecodemedia_yt/longform/what-happens-type-url/`), RFCs 1034 / 9293 / 8446 / 9110 / 9000, MDN "How browsers work". See `evidence/sandbox.txt`, `evidence/sources.txt`.

## 9. Watermark / safe zone / audio (C3, C6, C7)
- Only own @bytecodemedia handle; clean master, no IG/FB UI watermark.
- Safe zone: **PASS** (1588 frames, 14000 text boxes, 0 violations); cover 4:5 crop PASS (`evidence/safe_zone_report.json`).
- Voice Kokoro af_heart (AI TTS) → tick YouTube's altered/synthetic content disclosure at upload. Music quiz_pizzicato_96bpm + gameshow SFX are self-generated CC0 (`/workspace/instagram/pipeline/assets/LICENSES.md`). Mix report: `evidence/audio_mix_report.json`.

## 10. Similarity vs recent uploads (C3, C4)
**CRITICAL — topic overlap with Short 05:**
- 05 title: "What Happens When You Type a URL? 5 Steps in Under a Second #shorts" (37.3 s) · title Jaccard **0.250** vs this candidate.
- 05 = complete 5-step answer Short. This (#30) = **teaser** for the 9-stop long video: covers ~5 spoken stops then open-loops "the other four… are in the full video", Related video → `EQ4_VQ7Ktyc`.
- Shared search phrase is intentional (SEO), but browse/near-dupe risk is real. Differentiator in title: **"9 Stops"** vs 05's **"5 Steps"**; different arc (complete vs teaser); different visual style (05 older; 30 quiz/versus red-teal).
- Next-highest title overlap: 0.091 (deadlock interview wording only).
- **C4 template:** same **quiz/versus red-teal** family as #29 (JS ==/===) immediately prior in queue — consecutive same-template risk; topic differs.
Full list: `evidence/similarity.txt`.

## 11. Title / description / hashtags / schedule (SEO, playbook §10–13)
**Title (41 chars):** What Happens When You Type a URL? 9 Stops
**Alt titles:** 1) What Happens When You Type a URL in Browser? · 2) What Happens When You Type a URL? Most Answers Miss 4
**Description (YouTube-native):** see `description.txt`
```
What happens when you type a URL in a browser? Most interview answers name about five stops — this Short shows why that is too thin, and points to the full 9-stop breakdown.

DNS lookup, TCP handshake, TLS (the S in https), the HTTP request, then the browser draws the page. The other four stops interviewers want are in the full video (Related video).

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

One word: DNS, TCP, TLS or render?
```
**Pinned comment / question:** One word: DNS, TCP, TLS or render? (also last line of description)
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (14):** what happens when you type a url, what happens when you type a url in browser, what happens when you type a url interview, how dns works, tcp handshake, tls handshake, http request, web interview questions, backend interview questions, system design interview, how browsers work, coding interview, programming shorts, bytecode media
**Keyword check:** YouTube search autocomplete (`evidence/search_suggest.txt`, no watch/shorts pages) confirms "what happens when you type a url", "… in browser", "… in web browser". **vidIQ scores NOT pulled this run** (needs a browser session on the search results page) — same note as pack 29.

## 12. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, on-screen matches | N/A / PASS | no code on screen; claims backed by longform sources |
| C2 no technical errors | PASS | DNS→TCP→TLS→HTTP→render order matches standard interview answer; teaser correctly says 5 shown + 4 in full video |
| C3 original, no foreign watermark / near-dupe | **RISK** | clean watermark; **topic near-dupe vs 05** (document; title differentiates 9 Stops vs 5 Steps) |
| C4 not same template as last 10 | **RISK** | quiz/versus red-teal same family as #29 (last Short in queue) |
| C5 no misleading hook/cover | PASS | "9 stops, under 1 sec" / "PRESS ENTER" paid off; does not claim this Short lists all 9 |
| C6 9:16, no black/freeze, safe zones, no clipping | PASS* | 0 black; *multiple intentional static quiz-card holds ≥2 s; TP -1.4 dBFS; safe zone PASS |
| C7 licensed audio + AI disclosure | PASS | CC0 bed/SFX; tick AI disclosure on upload |
| C8 hash matches | PASS | |

## 13. Risks for tech expert
1. **Topic similarity vs 05 URL Short (C3):** highest channel topic overlap; teaser vs complete-answer differentiation may not be enough for browse. Consider BLOCK or HUMAN_REVIEW if near-dupe policy is strict; else APPROVE with eyes open.
2. **C4 consecutive quiz/versus:** #29 was also quiz/versus red-teal.
3. **Length ~53 s:** inside 35–55 s clarity rule; longer than 25–39 s early-winner band (YAS length warning low priority).
4. **YAS hook WEAK (48)** advisory — stakes low; open-loop question formula.
5. **vidIQ scores unverified** this run.
6. Freezedetect flags several ≥2 s static cards (quiz style) — intentional, same pattern as pack 29 CTA hold.

## 14. Ask
Please return **APPROVE / REVISE / BLOCK / HUMAN_REVIEW** for sha256 `a4ef021e9417bfcaaae14d82002bb0207275e2a60b39aad39e35cb7f9f0a5a2c`
File: `/workspace/youtube/bytecodemedia_yt/shorts_queue/30-reel-teaser-url-9-stops/reel.mp4`. If APPROVE, it'll be uploaded for **2026-10-16 15:00 PKT**. Nothing has been uploaded.

### Queue note
Skipped (blocked) `28-reel-teaser-claude-cursor-pricing`: it teases the Claude Code vs Cursor long video Waqas dropped as a flop on 2026-10-15, and its pricing claims go stale fast.

### YAS checks (advisory)
From `YAS_REPORT.md`:
- Hook WEAK (48): "You type a URL and press enter. Can you name what happens next?" — stakes 22.
- Dead air: 0 gaps.
- Title scores (pre-polish truncated title): main 80; alt "Explained in 30 Seconds" 98 (but inaccurate — video is ~53 s, so not used).
- Tech expert APPROVE remains the gate.
