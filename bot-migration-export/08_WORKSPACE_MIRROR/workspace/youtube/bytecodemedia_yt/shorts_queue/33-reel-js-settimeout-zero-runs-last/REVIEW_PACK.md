# REVIEW_PACK: reel-js-settimeout-zero-runs-last (YouTube Short, Interview Question #12)
Generated: 2026-10-18 ~14:30 PKT · Producer: ByteCode YouTube
Status: **HOLD, awaiting tech expert APPROVE for sha256 `99e0a788d183a0312e6bccc8ea5ed2e4f2bd1b3fef32dd0e89675471153ee760`. Not uploaded.**
Planned publish: **2026-10-18 15:00 PKT** if APPROVE lands by ~14:55; otherwise **2026-10-19 10:00 PKT**.

## 0. What changed vs the IG Reel you approved (86 at 2026-10-18 08:46, same sha `99e0a788…`)
**Nothing in the video.** Reposted as-is per the 2026-10-18 00:40 correction (metadata only, no re-cuts). The mp4 and cover are byte-identical to fb-in's `out/reel.mp4` / `out/cover.png`. Only YouTube title, description, tags, comment question and related video are new.

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/33-reel-js-settimeout-zero-runs-last/reel.mp4`
- sha256: `99e0a788d183a0312e6bccc8ea5ed2e4f2bd1b3fef32dd0e89675471153ee760` (`evidence/sha256.txt`), matches `/workspace/instagram/reels/reel-js-settimeout-zero-runs-last/out/reel.mp4` and your APPROVE.json
- Cover: `cover.png` (fb-in IDE-dark cover, "SETTIMEOUT 0 / RUNS LAST" in big type, names topic + payoff)
- Source Reel: published on IG 2026-10-18 10:00 PKT
- Related video **0YzZpwNnViw** (5 System Design Mistakes, our interview-themed long video; we have no JS long video) · Playlist: Interview Questions · Not made for kids · Science & Technology · English · AI-voice disclosure ticked

## 2. ffprobe
h264 1080x1920 30 fps (1586 frames) · AAC 48 kHz mono ~207k · video 52.87 s, audio 52.90 s, container 52.90 s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true)
Integrated **-14.2 LUFS** · LRA 2.5 LU · true peak **-1.3 dBFS** (`evidence/ebur128.txt`). Inside the -14 LUFS / TP <= -1 rule, so no audio change needed.

## 4. blackdetect / freezedetect (C6)
- blackdetect (d=0.15, pix_th=0.10): **0 segments** (`evidence/blackdetect.txt`).
- freezedetect n=0.01, d=2 s: 8 low-motion holds (starts 6.1, 10.2, 14.6, 17.9, 22.2, 24.8, 43.2, 47.8 s; 2.4–4.6 s long) (`evidence/freezedetect_strict.txt`). At **n=0.001: 0 holds** (`evidence/freezedetect_n0001.txt`), so captions/cursor keep changing; these are static IDE cards, not frozen frames. Same visuals you scored 86.
- silencedetect (<-40 dB, ≥0.7 s): **0 gaps** (`evidence/silencedetect.txt`).

## 5. Scene cuts
ffmpeg scene>0.08: 3.93, 10.17, 30.70, 43.20, 52.50 s (`evidence/scenecuts_raw.txt`). Builder timeline (9 segments, `evidence/scene_cuts.txt`):
```
hook 0.00-3.91 | demo 3.91-10.16 | analogy 10.16-17.91 | how1 17.91-24.81 | how2 24.81-30.68
fix 30.68-37.63 | summary 37.63-43.18 | cta 43.18-50.11 | loop 50.11-52.48
```

## 6. Transcript + subtitles
> [hook] 0.00-3.91s  You think setTimeout zero runs first? It runs last.
> [demo] 3.91-10.16s  Most people say the timer. Do you know? It prints A, D, C, and B comes last.
> [analogy] 10.16-17.91s  Think of one cashier. Promises get the express lane. Timers join the back of the line, even at zero.
> [how1] 17.91-24.81s  JavaScript runs one task at a time. It finishes the current code first: A, then D.
> [how2] 24.81-30.68s  Next it empties the promise queue: C. Only then does the timer run: B.
> [fix] 30.68-37.63s  The fix: zero means at least zero, not first. Need it sooner? Use queue Microtask.
> [summary] 37.63-43.18s  Timers wait their turn. Promises cut ahead, right after the current code.
> [cta] 43.18-50.11s  Save this before your next JavaScript interview. Quick test: what prints last, B or C?
> [loop] 50.11-52.48s  Still think zero means first?

Keyword "setTimeout zero" spoken at 0.36–1.32 s; "JavaScript" at ~17.9 s (title keyword "setTimeout 0" is spoken + on screen from frame 0). On-screen hook at 0 s = "Interview Question #12 / setTimeout 0 runs LAST / prints A D C B" (matches spoken hook). Loop line "Still think zero means first?" returns to the hook.
Files: `transcript.txt`, `captions.srt`, `evidence/transcript_words.json` (word timestamps). Word sync max |offset| 0.047 s, PASS (`evidence/sync_report.json`).

## 7. Key frames
`frames/f_00s.png`, `f_01s`, `f_02s`, `f_03s`, then every 5 s to 50 s, `f_last.png`. Contact sheets: `frames/contact_hook.png` (0 s, 1 s, 3 s, last) and `frames/contact.png` (5–50 s). Per-segment QA frames from fb-in: `/workspace/instagram/reels/reel-js-settimeout-zero-runs-last/out/qa/`.
**0–1 s hard rule:** frame 0 and frame 1 both show "setTimeout 0 / runs LAST" in big red type plus "prints A D C B". Topic + problem readable on a phone. PASS.

## 8. Code on screen + sandbox (C1, C2)
Demo card (3.9–10.2 s): `const p = Promise.resolve(); log("A"); setTimeout(() => log("B"), 0); p.then(() => log("C")); log("D");`, output A D C B, "B PRINTS LAST" stamp.
Fix card (30.7–37.6 s): `queueMicrotask`, "at least 0 ms".
Re-run today on Node v20.19.2 (`evidence/sandbox_run.txt`): demo prints **A D C B**; fix.js prints **sync, microtask, timer**. Matches screen and voice.
Note: fb-in's `evidence/sandbox_code_run.txt` says "RESULT: FAIL … ON-SCREEN MISMATCH" even though stdout, expected and on-screen all read A D C B. It looks like a whitespace/newline compare bug in that checker, not a content mismatch (`out/code_check.txt` says PASS).
Accuracy: "zero means at least zero, not first" and microtasks drain before the next macrotask are correct per the HTML event-loop spec / Node docs (`evidence/sources.txt`).

## 9. Watermark / safe zone / audio (C3, C6, C7)
- Only our @bytecodemedia handle; clean master, no IG/FB UI.
- Safe zone PASS (1587 frames, 24211 text boxes) `evidence/safe_zone_report.json`.
- Voice Kokoro af_heart (AI TTS), so the altered/synthetic disclosure gets ticked. Music synth_pulse_118bpm + digital SFX, self-generated CC0 (`evidence/audio_mix_report.json`).

## 10. Similarity vs recent uploads (C3, C4)
fb-in similarity vs 28 Reels: max script trigram Jaccard **0.016** (reel-js-event-loop-guess-output, an IG-only Reel never uploaded to YouTube), not a near-duplicate (`evidence/similarity_and_watermark.json`). None of the 30 uploaded Shorts (`uploaded_log.json`) covers the event loop or setTimeout; the closest is #29 JS == vs === (different topic).
Template (C4): **IDE/code** style (dark editor). The last two uploads (#31 SQL WHERE NULL, #32 Java ==) were whiteboard doodle, so this breaks the run.

## 11. Title / description / tags / hashtags / schedule
**Title (55 chars, title.py 98):** setTimeout 0 Runs LAST? JavaScript Event Loop Explained
**Alt titles:** 1) JavaScript Event Loop: Why setTimeout(0) Runs Last (94) · 2) JavaScript Interview Question #12: setTimeout 0 Runs Last (94). Picked the top one because the mobile feed cut ("setTimeout 0 Runs LAST?…") still shows the payoff and it opens on a search keyword ("settimeout javascript").
**Description:**
```
JavaScript interview question #12: why does setTimeout(fn, 0) print after a promise, even with a zero delay?
The event loop finishes the current code first (A, then D), then empties the microtask (promise) queue (C), and only then runs the timer (B). A zero delay means "at least 0 ms", not "first". Need it sooner? Use queueMicrotask.
Code from the video (Node 20): prints A, D, C, B.

System design mistakes that fail interviews: https://youtu.be/0YzZpwNnViw

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: B or C?
```
**Pinned comment / comment question:** One word in the comments: B or C? (matches the CTA spoken at 43–50 s)
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15, 399 chars):** javascript event loop, settimeout javascript, javascript event loop interview questions, javascript event loop microtasks, settimeout javascript interview questions, javascript interview questions, javascript interview questions and answers, microtask vs macrotask javascript, event loop explained, promise vs settimeout, javascript tutorial for beginners, coding interview, programming, coding, software engineer
**Keyword check:** YouTube autocomplete (`evidence/search_suggest.txt`, suggest API only, no watch/shorts pages) confirms "javascript event loop", "javascript event loop interview questions", "javascript event loop microtasks", "settimeout javascript", "settimeout javascript interview questions", "microtask vs macrotask javascript", "event loop explained" and "javascript interview questions and answers". "promise vs settimeout" is from fb-in's keywords.json. **vidIQ scores not pulled this run** (needs a browser session on a search results page).
**Schedule:** 2026-10-18 15:00 PKT if approved in time, else 2026-10-19 10:00 PKT.

## 12. Hooks: 5 scored variants (fb-in growth.py / hookscore)
| # | Spoken hook | Score |
|---|---|---|
| A | You think setTimeout with zero delay runs first. It actually runs last. Why does JavaScript make it wait? | 46 WEAK |
| B | Watch your setTimeout zero print after everything else. Then see the queue that decides the order. | 40 WEAK |
| C | Your setTimeout zero runs after a promise and two logs. Why does a zero delay still come last? | 44 WEAK |
| D | You set a timer for zero milliseconds, yet it prints last. What is JavaScript doing first? | 45 WEAK |
| E (used) | You think setTimeout zero runs first? It runs last. | 48 WEAK |
All WEAK on the stakes axis. Reposted as-is, so the spoken hook isn't changed; the 0 s frame and title carry the payoff. Full file: `evidence/hooks.txt`.

## 13. YAS report
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/33-reel-js-settimeout-zero-runs-last`  kind: **short**  duration: 52.9 s

**Summary:** 
- ⚠ hook WEAK (40): strengthen first line (advisory; score is a hint, not a gate)

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: _not provided (add thumb_text.txt or --thumb)_

- [main] **Interview Question #12: JavaScript event loop** — score 94; issues: mobile: a mobile feed shows about "Interview Question #12: JavaScript..." - check the subject survives
- [alt] **JavaScript event loop Explained in 30 Seconds** — score 94; issues: mobile: a mobile feed shows about "JavaScript event loop Explained in 30..." - check the subject survives
- [alt] **JavaScript event loop: The Mistake Devs Make** — score 76; issues: mobile: a mobile feed shows about "JavaScript event loop: The Mistake Devs..." - check the subject survives; no-number: no number, date or name - the most reliable single fix

## 2. Hook (hookscore.py, first 2 sentences)
- "You think setTimeout zero runs first?" — **38 WEAK**, formula The Question, weakest STAKES (22)
- "It runs last." — **26 WEAK**, formula Unclassified, weakest STAKES (22)
- "You think setTimeout zero runs first? It runs last." — **40 WEAK**, formula The Impossible Claim, weakest STAKES (22)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).

## 14. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, screen matches | PASS | Node 20 re-run today: A D C B; sync/microtask/timer |
| C2 no technical errors | PASS | |
| C3 original, no watermark / near-dupe | PASS | max Jaccard 0.016; no event-loop Short on YouTube yet |
| C4 not the same template as the last 10 | PASS | IDE style after two whiteboard uploads |
| C5 no misleading hook/cover | PASS | cover = claim, proven at 3.9–10 s |
| C6 9:16, no black/freeze, safe zones | PASS* | 0 black; *static-card holds at n=0.01, 0 at n=0.001 |
| C7 licensed audio + AI disclosure | PASS | CC0 music/SFX, AI voice disclosed |
| C8 hash matches | PASS | `99e0a788d183a0312e6bccc8ea5ed2e4f2bd1b3fef32dd0e89675471153ee760` |
Length 52.9 s is over the 20–35 s Shorts target (queue flags it low priority), but it follows the current 35–55 s Reel rule. It's the only new item in the queue.
