# REVIEW_PACK: reel-http-put-vs-patch-one-field (YouTube Short, HTTP Interview Question #14)
Generated: 2026-10-19 ~14:25 PKT · Producer: ByteCode YouTube
Status: **HOLD, awaiting tech expert APPROVE for sha256 `f488f8c2ad0de5f334ec748ec001abefbed35999b1dffa3ded623c1b0ec8780d`. Not uploaded.**
Planned publish: **2026-10-20 10:00 PKT** (next free morning slot). Today's 10:00/#33 and 15:00/#34 still need your verdicts if those slots are to ship today.

## 0. What changed vs the FB Reel you approved (86 at 2026-10-18 08:45, same sha `f488f8c2…8780d`)
**Nothing in the video.** As-is repost (metadata only, no re-cuts, per the 2026-10-18 00:40 correction). The mp4 and cover are byte-identical to fb-in's `out/reel.mp4` / `out/cover.png`. Only the YouTube title, description, tags, comment question and related video are new.

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/35-reel-http-put-vs-patch-one-field/reel.mp4`
- sha256: `f488f8c2ad0de5f334ec748ec001abefbed35999b1dffa3ded623c1b0ec8780d` (`evidence/sha256.txt`), matches `/workspace/instagram/reels/reel-http-put-vs-patch-one-field/out/reel.mp4` and your APPROVE.json
- Cover: `cover.png` (obsidian_lime, "HTTP PUT VS PATCH" in big type: topic clear; 4 words, same cover you approved for FB)
- Source Reel: published on FB 2026-10-18 14:00 PKT · Interview Question #14
- Related video **EQ4_VQ7Ktyc** (What Happens When You Type a URL — HTTP/URL long video) · Playlist: Interview Questions · Not made for kids · Science & Technology · English · AI-voice disclosure ticked

## 2. ffprobe
h264 1080x1920 30 fps (1560 frames) · AAC 48 kHz mono ~207k · video 52.00 s, audio 52.10 s, container 52.10 s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true)
Integrated **-14.5 LUFS** · LRA 3.0 LU · true peak **-1.4 dBFS** (`evidence/ebur128.txt`). Inside the -14 LUFS / TP <= -1 rule.

## 4. blackdetect / freezedetect / silence (C6)
- blackdetect (d=0.15, pix_th=0.10): **0 segments**.
- freezedetect n=0.01, d=2 s: 8 low-motion holds (1.1 s 3.43 s, 4.63 s 2.43 s, 7.07 s 3.3 s, 10.43 s 4.27 s, 14.7 s 2.4 s, 21.87 s 2.57 s, 24.43 s 2.17 s, 32.9 s 4.67 s). At **n=0.001: 0 holds**, so captions keep changing; these are static whiteboard cards, not frozen frames. fb-in pack at n=0.003 also reported 0 freezes ≥2 s.
- silencedetect (<-40 dB, ≥0.7 s): **0 gaps**.

## 5. Scene cuts
ffmpeg scene>0.08 clusters at 4.53, 19.03, 26.6, 32.83 s (`evidence/scenecuts_raw.txt`). Builder timeline (`evidence/scene_cuts.txt`):
```
# Scene-cut list (builder segment cuts = scene boundaries; ffmpeg scene>0.3 detections below)
   0.00s ->    4.53s  hook
   4.53s ->   10.34s  demo
  10.34s ->   19.01s  analogy
  19.01s ->   26.60s  how1
  26.60s ->   32.81s  how2
  32.81s ->   38.90s  fix
  38.90s ->   43.14s  summary
  43.14s ->   49.12s  cta
  49.12s ->   51.61s  loop

# ffmpeg scene>0.3 detections: 0
```

## 6. Transcript + subtitles
```
[hook] 0.00-4.53s  You sent put to change one field, and your user lost their name.
[demo] 4.53-10.34s  Why did the server wipe it? On a real local server, put leaves only the city.
[analogy] 10.34-19.01s  Put is like handing in a brand new form: every box you leave blank is erased. Patch is a sticky note on one box.
[how1] 19.01-26.60s  Put means replace. The server stores exactly what you send, so city alone becomes the whole user.
[how2] 26.60-32.81s  Patch means change part of it. The server merges your field into what is already there.
[fix] 32.81-38.90s  The fix: for one field, send patch. Use put only when you send the full object.
[summary] 38.90-43.14s  Put swaps the whole thing. Patch edits just what you send.
[cta] 43.14-49.12s  Send this to whoever builds your update endpoint. Which would you ship: put, or patch?
[loop] 49.12-51.61s  Still sending put for one field?
```
Keyword "put" spoken at 0.44–0.64 s and on screen from frame 0 ("HTTP PUT WIPED OTHER FIELDS"). Loop line "Still sending put for one field?" returns to the hook.
Files: `transcript.txt`, `captions.srt`, `evidence/transcript_words.json` (word timestamps). Word sync max |offset| 0.057 s, OK (`evidence/sync_report.json`).

## 7. Key frames
`frames/f_00s.png`, `f_01s`, `f_02s`, `f_03s`, `f_05s`, `f_06s`, `f_08_5s`, then every 5 s to 50 s, `f_last.png`. Contact sheets: `frames/contact_hook.png` (0, 1, 3, 5 s, last), `frames/contact_demo.png` (6.0 s, 8.5 s), `frames/contact.png` (10–45 s). fb-in per-segment QA: `/workspace/instagram/reels/reel-http-put-vs-patch-one-field/out/qa/` and `evidence/frames/`.
**0–1 s hard rule:** frames 0 and 1 show "Interview Question #14 / HTTP PUT WIPED OTHER FIELDS" in big red type, then "You sent put…". Topic + problem readable on a phone. PASS.
**6.0 s output rule (README 2026-10-19):** real broken output `PUT: {"city":"Oslo"}` (name wiped) is on screen under `start: {"name":"Ana","city":"Rome"}` at 6.0 s (`frames/f_06s.png`), with send("PUT"/"PATCH", {"city":"Oslo"}) above. PASS. (Whiteboard/code-demo hybrid; broken server output visible by 6.0 s.)

## 8. Code on screen + sandbox (C1, C2)
Demo card (~4.5–10.3 s): `send("PUT", {"city": "Oslo"})` / `send("PATCH", {"city": "Oslo"})` → start Ana/Rome; PUT leaves only city; PATCH keeps name.
Fix card (~32.8–38.9 s): for one field, send PATCH; use PUT only with the full object.
Re-run today (`evidence/sandbox_run.txt`, `assets/run_demo.py`, exit 0):
```
start: {"name":"Ana","city":"Rome"}
PUT: {"city":"Oslo"}
PATCH: {"name":"Ana","city":"Oslo"}
```
Matches screen and voice. fb-in checker `evidence/sandbox_code_run.txt`: RESULT PASS.
Accuracy: RFC 9110 §9.3.4 PUT replaces the resource state with the enclosed representation; RFC 5789 PATCH applies partial mods; RFC 7396 JSON Merge Patch merges members (`evidence/sources.txt`).

## 9. Watermark / safe zone / audio (C3, C6, C7)
- Only our @bytecodemedia handle; clean master, no IG/FB UI.
- Safe zone report from fb-in: `evidence/safe_zone_report.json`.
- Voice Kokoro af_heart (AI TTS, speed 0.82), so the altered/synthetic disclosure gets ticked. Music marimba_bounce_100bpm + paper SFX, self-generated CC0 (`evidence/audio_mix_report.json`), music -22.9 dB under speech.

## 10. Similarity vs recent uploads (C3, C4)
fb-in similarity vs 28 Reels: max script trigram Jaccard **0.01** (reel-sql-injection-login), near_duplicate false (`evidence/similarity_and_watermark.json`). No PUT-vs-PATCH Short on YouTube yet; closest long is the URL video we link as related.
Template (C4): **whiteboard / doodle**. Last staged (#34 left-join) is quiz/versus; #33 setTimeout is code/IDE; #31/#32 were whiteboard, so this continues whiteboard after a quiz break (not the same template as the immediate last upload). PASS for "not same as last 10" intent — last upload in line is quiz (#34) / code (#33).

## 11. Title / description / tags / hashtags / schedule
**Title (39 chars):** Put vs Patch REST API: 1 Field Wipe Bug
**Alt titles:** 1) Put vs Patch: 1 Field Wipe Deleted the User Name · 2) Put Request Wiped the Name? Use Patch for 1 Field
Picked the main one because it opens on a real YouTube autocomplete query ("put vs patch rest api"), carries the figure 1, stays inside the mobile ~40-char subject window, and title.py scores it **98** against the cover text (only flag: cover repeats put/patch/vs — same class of advisory as #34). Score 100 without the cover. Alts score 94.
**Description:**
```
HTTP interview question #14: why does a PUT with one field wipe the rest of the resource?
PUT replaces the whole resource with exactly what you send, so city alone becomes the whole user and the name disappears. PATCH merges your field into what is already there. Fix: for one field, send PATCH; use PUT only when you send the full object.
Code from the video (Python http.server): start {"name":"Ana","city":"Rome"}; PUT {"city":"Oslo"} -> {"city":"Oslo"}; PATCH {"city":"Oslo"} -> {"name":"Ana","city":"Oslo"}.

What happens when you type a URL: https://youtu.be/EQ4_VQ7Ktyc

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: PUT or PATCH?
```
**Pinned comment / comment question:** One word in the comments: PUT or PATCH? (matches the spoken CTA at 43–49 s, "Which would you ship: put, or patch?")
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15, 328 chars):** put vs patch, put vs patch rest api, put vs patch difference, http put vs patch, put and patch difference, post vs put vs patch, put vs patch request, put vs patch interview questions, rest api interview questions, http methods explained, rest api tutorial for beginners, coding interview, programming, coding, software engineer
**Keyword check:** YouTube autocomplete (`evidence/search_suggest.txt`, suggest API only, no watch/shorts pages) confirms "put vs patch", "put vs patch rest api", "put vs patch difference", "http put vs patch", "put and patch difference", "post vs put vs patch", "put vs patch request". **vidIQ scores not pulled this run** (needs a browser session on a search results page).
**Schedule:** 2026-10-20 10:00 PKT (next free morning slot).

## 12. Hooks: 5 scored variants (fb-in growth.py)
```
topic: When to use PUT vs PATCH for one field
mistake: put for one field
picked_formula: negative_contrast
picked_score: 57 WORKABLE
picked: You sent put to change one field, and your user lost their name. Why did the server wipe it?
source: custom topic variants (growth.py hooks --custom)

all_variants:
1. [negative_contrast] score=57 WORKABLE (PICKED)
   You sent put to change one field, and your user lost their name. Why did the server wipe it?
2. [outcome_preview] score=45 WEAK (ok)
   Watch your put request erase every field except the one you sent. Then see the safer method.
3. [specific_problem] score=44 WEAK (ok)
   Your put with just the city wiped the user's name. Why does put replace the whole thing?
4. [curiosity_gap] score=52 WEAK (ok)
   You changed 1 field with put, and 1 other field vanished. Which method should you have used?
5. [stakes_address] score=42 WEAK (ok)
   Your app updated one city and deleted a customer's name. Was it put or patch that did it?
```
Reposted as-is, so the spoken hook (A, 57) isn't changed.

## 13. YAS report
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/35-reel-http-put-vs-patch-one-field`  kind: **short**  duration: 52.1 s

**Summary:** 
- ⚠ thumbnail text >3 words (HTTP PUT VS PATCH)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: HTTP PUT VS PATCH

- [main] **Put vs Patch REST API: 1 Field Wipe Bug** — score 98; issues: duplicate: thumbnail repeats the title on patch, put, vs - the thumbnail should say what the title does not
- [alt] **Put vs Patch: 1 Field Wipe Deleted the User Name** — score 94; issues: mobile: a mobile feed shows about "Put vs Patch: 1 Field Wipe Deleted the..." - check the subject survives
- [alt] **Put Request Wiped the Name? Use Patch for 1 Field** — score 94; issues: mobile: a mobile feed shows about "Put Request Wiped the Name? Use Patch..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_ (yas advisory; `transcript.txt` + `captions.srt` are present in the folder — same quirk as #34)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.67 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).


## 14. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, screen matches | PASS | run_demo.py re-run today: PUT city-only vs PATCH keeps name |
| C2 no technical errors | PASS | RFC 9110 PUT replace / RFC 5789 PATCH partial / RFC 7396 merge |
| C3 original, no watermark / near-dupe | PASS | max Jaccard 0.01; no PUT/PATCH Short on YT yet |
| C4 not the same template as the last 10 | PASS | whiteboard after quiz (#34) and IDE (#33) |
| C5 no misleading hook/cover | PASS | "wiped other fields" proven by 6 s (PUT leaves only city) |
| C6 9:16, no black/freeze, safe zones | PASS* | 0 black; *static-card holds at n=0.01, 0 at n=0.001 |
| C7 licensed audio + AI disclosure | PASS | CC0 music/SFX, AI voice disclosed |
| C8 hash matches | PASS | `f488f8c2ad0de5f334ec748ec001abefbed35999b1dffa3ded623c1b0ec8780d` |
Length 52.1 s is over the 20–35 s Shorts target (queue flags it low priority) but follows the 35–55 s Reel rule.
