# REVIEW_PACK — reel-python-mutable-default (YouTube Short)
Generated: 2026-10-15 (Asia/Karachi)  
Producer: ByteCode YouTube  
Status: **HOLD — awaiting tech expert APPROVE for this exact sha256**  
Do NOT upload until APPROVE.

---

## 1. File identity (C8)

| Field | Value |
|-------|-------|
| Folder | `/workspace/youtube/bytecodemedia_yt/shorts_queue/27-reel-python-mutable-default` |
| MP4 | `/workspace/youtube/bytecodemedia_yt/shorts_queue/27-reel-python-mutable-default/reel.mp4` |
| Cover | `/workspace/youtube/bytecodemedia_yt/shorts_queue/27-reel-python-mutable-default/cover.png` |
| sha256 | `b48ec4ff5dd93aca3414459498c4b4dc7157aed69b94a7b3a02e149f3869da8e` |
| sha256 verified | YES (`sha256sum` match staged meta) |
| Source Reel | `/workspace/instagram/reels/reel-python-mutable-default/out` |
| Series | Interview Question #5 |
| Planned publish | **2026-10-15 15:00 PKT** (afternoon Short slot) |
| Related video | `0YzZpwNnViw` |
| Made for kids | false |
| Category | Science & Technology |

Evidence: `evidence/sha256.txt`

---

## 2. ffprobe

- Duration: **45.740 s**
- Video: h264, **1080x1920**, 30/1 fps, yuv420p
- Audio: aac, 48000 Hz, mono, present
- Size: 4116110 bytes (~4.1 MB)
- Overall bitrate: ~720 kb/s
- Aspect: 9:16

Full JSON: `evidence/ffprobe.json`

---

## 3. Loudness (ebur128)

| Metric | Value |
|--------|-------|
| Integrated (I) | **-14.6 LUFS** |
| Threshold | -25.0 LUFS |
| LRA | 2.7 LU |
| LRA low / high | -16.2 / -13.5 LUFS |

Target for Shorts often ~-14 LUFS; within typical range, no clipping indicated by LRA.  
Raw log: `evidence/ebur128.txt`

---

## 4. blackdetect / freezedetect (C6)

# blackdetect / freezedetect

## blackdetect (d=0.15, pix_th=0.10)
NO black segments detected.

## freezedetect sensitive (n=0.003, d=0.5) — expected holds on static infographic cards
Total freeze-like holds: 24; >=1.0s: 5
Longest holds (>=1.0s):
- 15.73s → 17.23s (dur 1.50s)
- 30.30s → 31.60s (dur 1.30s)
- 40.77s → 41.93s (dur 1.17s)
- 8.60s → 9.70s (dur 1.10s)
- 2.93s → 3.97s (dur 1.03s)

## freezedetect strict (n=0.01, d=2.0)
lavfi.freezedetect.freeze_start: 8.6
lavfi.freezedetect.freeze_duration: 3.733333
lavfi.freezedetect.freeze_end: 12.333333
lavfi.freezedetect.freeze_start: 21.066667
lavfi.freezedetect.freeze_duration: 2.266667
lavfi.freezedetect.freeze_end: 23.333333
lavfi.freezedetect.freeze_start: 25.566667
lavfi.freezedetect.freeze_duration: 3.066667
lavfi.freezedetect.freeze_end: 28.633333
lavfi.freezedetect.freeze_start: 29.733333
lavfi.freezedetect.freeze_duration: 3.766667
lavfi.freezedetect.freeze_end: 33.5
lavfi.freezedetect.freeze_start: 40.566667
lavfi.freezedetect.freeze_duration: 2.033333
lavfi.freezedetect.freeze_end: 42.6
lavfi.freezedetect.freeze_start: 42.6

Interpretation: holds align with diagram/card scenes (no motion by design). Not a stuck/corrupt freeze;
no full-black frames. C6: treat as intentional static scenes, not freeze defects.


Raw: `evidence/blackdetect.txt`, `evidence/black_freeze.txt`, `evidence/freezedetect_strict.txt`, `evidence/black_freeze_summary.txt`

---

## 5. Scene cuts

From builder timeline (`out/build_summary.json`):

```
cut_00: start=0.00s dur=6.55s end=6.55s
cut_01: start=6.55s dur=5.78s end=12.33s
cut_02: start=12.33s dur=7.77s end=20.10s
cut_03: start=20.10s dur=4.38s end=24.48s
cut_04: start=24.48s dur=4.15s end=28.63s
cut_05: start=28.63s dur=6.47s end=35.10s
cut_06: start=35.10s dur=10.64s end=45.74s
```

Scenes (content):
0. Hook diagram (bad) — Call 2 shows old data  
1. Analogy card — One shared notepad  
2. What goes wrong — The list is made once  
3. Step by step — Both calls share one list + trap.py code  
4. Fix card — Default to None  
5. The fix — A fresh list every call + fixed.py code  
6. Recap — Interview Question #5

ffmpeg scene-change filter (threshold 0.25–0.3) returned no hard cuts (soft motion within static cards is expected).

---

## 6. Transcript + subtitles

**Spoken transcript (from audio `timeline.json` / word timings):**

> This Python function remembers things it should forget Guess what the second call prints Call one You append one It returns one Looks fine Call two You only append two But it returns one and two Defaults run once at def time Same list reused every call Check defaults after both calls Fix it Default to None Then if items is None make a new list Now each call starts fresh Rule never use a mutable default Use None then a new list Ruff flags it Fresh list every call Send this to a Python friend before their next interview Follow bytecodemedia

**First 5 s spoken:** `This Python function remembers things it should forget Guess what the second call prints`  
**Keyword in first 5 s:** `Python` YES · search phrase `mutable default argument` **NO** (see Risks)

Files:
- `transcript.txt`
- `captions.srt` / `captions.vtt`
- `evidence/transcript_words.json` (word-level timestamps)
- `evidence/script_narration.txt` (script.json narration — differs from final audio rewrite)
- Script source: `/workspace/instagram/reels/reel-python-mutable-default/out/script.json`

---

## 7. Key frames

| Time | Path |
|------|------|
| 0 s | `frames/frame_0s.png` — hook: INTERVIEW QUESTION #5 / Call 2 shows old data / add(1)+add(2)→[1,2] |
| 1 s | `frames/frame_1s.png` — kinetic caption YOUR PYTHON FUNCTION |
| 2 s | `frames/frame_2s.png` |
| 3 s | `frames/frame_3s.png` |
| Last (~45.69 s) | `frames/frame_last.png` — recap + CTA "One word: did you know?" |
| Code bad (~22 s) | `frames/scene_code_bad.png` — trap.py output [1] / [1, 2] |
| Code fix (~31.5 s) | `frames/scene_code_fix.png` — fixed.py output [1] / [2] |
| Step diagram (~16 s) | `frames/scene_step_by_step.png` |
| Recap (~40 s) | `frames/scene_recap.png` |
| Cover / thumb | `cover.png` — "IT REMEMBERS" (≠ title words; honest to content) |

Also source QA contact sheet: `/workspace/instagram/reels/reel-python-mutable-default/out/qa/contact_sheet.png`

---

## 8. Sandbox / code on screen (C1)

Bad snippet (`audio/check_scene4_0.py`) run output:
```
[1]
[1, 2]
```
Expected on-screen: `[1]` then `[1, 2]` — **MATCH**

Fix snippet (`audio/check_scene6_0.py`) run output:
```
[1]
[2]
```
Expected on-screen: `[1]` then `[2]` — **MATCH**

Sources (Python docs):
```
Python docs, Function definitions: default parameter values are evaluated once, when the function definition is executed, so a mutable default such as a list is shared between calls; use None and create the list in the body. https://docs.python.org/3/reference/compound_stmts.html#function-definitions
Python tutorial 4.9.1 Default Argument Values (the f(a, L=[]) example). https://docs.python.org/3/tutorial/controlflow.html#default-argument-values
Both code cards are run by the builder with CPython and their output asserted: [1] / [1, 2] and [1] / [2].
```

---

## 9. Watermark / safe zone / originality (C3, C6)

- On-screen brand: `@bytecodemedia` only (own watermark). **No IG/FB UI watermark** on clean master.
- Safe zone report (source): `{"result": "PASS", "violations": [], "n": 0}`
- Original ByteCode Media Reel; not reused third-party content.
- AI voice: Kokoro `af_heart` (channel standard). Disclose as AI-generated voice/visuals per channel practice (C7).
- Audio: original TTS + SFX from builder (pop/chime style); no Content ID music claimed in build.

---

## 10. Similarity vs recent uploads (C3, C4)

# Similarity vs last 30 uploads (title token Jaccard)

- 0.077 | reel-what-happens-when-you-type-a-url | What Happens When You Type a URL? 5 Steps in Under a Second #shorts | overlap=['5']
- 0.077 | reel-python-gil-threads | Python Interview Questions: Why Threads Don't Speed Up (GIL Explained) | overlap=['python']
- 0.000 | sql-null-not-in | SQL NULL Trap: Why NOT IN Returns Zero Rows #shorts | overlap=[]
- 0.000 | reel-tcp-vs-udp-video-calls | TCP vs UDP: Why Your Video Call Drops Frames on Purpose #shorts | overlap=[]
- 0.000 | reel-structured-outputs | LLM Structured Outputs: Stop Parsing AI Replies With Regex #shorts | overlap=[]
- 0.000 | reel-sql-vs-nosql-choose | SQL vs NoSQL: How to Choose a Database (Not by Speed) #shorts | overlap=[]
- 0.000 | reel-sql-injection-login | SQL Injection: This One Quote Logs You In as Admin #shorts | overlap=[]
- 0.000 | reel-slopsquatting | Slopsquatting: When AI Suggests Fake npm Packages #shorts | overlap=[]
- 0.000 | reel-sessions-load-balancer | Logged Out After Adding a Server? Sticky Sessions Explained #shorts | overlap=[]
- 0.000 | reel-reasoning-tokens-cost | LLM Reasoning Tokens: The Hidden Cost of Thinking Mode | overlap=[]
- 0.000 | reel-process-vs-thread | Process vs Thread: Why One Crashed Tab Survives #shorts | overlap=[]
- 0.000 | reel-poison-message-dlq | Dead Letter Queue Interview Question: Poison Message Fix | overlap=[]

Highest overlap: 0.077 with reel-what-happens-when-you-type-a-url
Topic uniqueness: no prior Short on mutable default / default argument.

## Last 10 upload titles
- 2026-10-10T13:15 | Logged Out After Adding a Server? Sticky Sessions Explained #shorts
- 2026-10-10T17:07 | Docker Container vs Virtual Machine: Why VMs Boot Slow #shorts
- 2026-10-11T11:04 | Slopsquatting: When AI Suggests Fake npm Packages #shorts
- 2026-10-11T17:04 | CORS Error Explained: Works in Postman, Fails in Chrome #shorts
- 2026-10-12T17:18 | LLM Reasoning Tokens: The Hidden Cost of Thinking Mode
- 2026-10-12T17:23 | Fine-Tuning vs RAG vs Prompting: Which to Try First
- 2026-10-13T11:11 | Python Interview Questions: Why Threads Don't Speed Up (GIL Explained)
- 2026-10-13T17:12 | Dead Letter Queue Interview Question: Poison Message Fix
- 2026-10-14T15:07 | Deadlock Interview Question: Why Your App Freezes
- 2026-10-15T10:09 | Circuit Breaker Interview Question: Stop Cascading Failures

## Style / template (C4)
- This Short: infographic (build_reel_infographic), Interview Question #5 series
- Recent interview Shorts (GIL, deadlock, circuit breaker, poison DLQ) share series/template shape but different topics
- Content is original (Python docs trap.py / fixed.py examples, sandbox-verified)
- Not a near-duplicate of any prior upload by topic or on-screen code


---

## 11. Title / description / hashtags / schedule (SEO)

**Title (54 chars):** Interview Question #5: Python Mutable Default Argument  
Keyword in first 5 words: series prefix then **Python Mutable Default Argument** (playbook §13 series form).

**Alt titles:**
1. Python Mutable Default Argument: Why Call 2 Prints [1, 2]
2. Python Mutable Default Argument Interview Trap

**Description:**
```
Python mutable default argument: why the second call prints [1, 2] (Interview Question #5)
Send this to a friend who is learning Python.

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

Did you know? Comment YES or NO.
```

**Pinned comment:** Did you know? Comment YES or NO.

**Hashtags (LOCKED exact):** `#shorts #coding #programming #developer #softwareengineer #tech`

**Tags (15):** python mutable default argument, mutable default argument, python interview questions, python default argument, python list default parameter, Interview Question #5: Python Mutable Default Argument, python gotchas, python beginner mistakes, coding interview, software engineering, programming shorts, python tutorial, backend development, bytecode media, learn python

**Social links:** Instagram + Facebook present before hashtags (LOCKED 2026-10-14).

**vidIQ:** **NOT verified** this run (no YouTube search-results keyword UI / Studio keyword tool used; watch/shorts pages forbidden). SEO kept playbook-aligned with common developer search phrase `python mutable default argument`.

SEO files written: `meta.json`, `title.txt`, `description.txt`, `tags.txt`, `pinned_comment.txt`

---

## 12. Producer self-check vs critical checks

| Check | Result | Notes |
|-------|--------|-------|
| C1 code tested, on-screen matches | PASS | sandbox outputs match frames |
| C2 no technical errors | PASS | mutable-default explanation matches Python docs |
| C3 original, no foreign watermarks / near-dupes | PASS | topic unique; own @bytecodemedia only |
| C4 not same template as last 10 | WARN | same infographic *style* as recent Reels; different topic/diagram/code |
| C5 no misleading hook/cover | WARN | cover "IT REMEMBERS" honest; **spoken first 5s omit search phrase** |
| C6 9:16, no black, no bad freeze, captions safe | PASS* | *intentional static holds; no black; safe_zone PASS |
| C7 licensed audio + AI disclosure | PASS (channel TTS/SFX) | add AI disclosure in YT upload UI when publishing |
| C8 hash matches | PASS | sha256 verified |

**Length:** 45.74 s — within current 35–55 s clarity window; slightly over old 45 s queue soft flag (low priority).

---

## 13. Risks for tech expert

1. **Spoken keyword gap (SEO §12):** Actual audio first 5 s do **not** say "mutable default argument" (only "Python"). Script narration differed from final TTS timeline rewrite. Recommend REVISE audio/hook if strict §12 compliance required, else APPROVE with note.
2. **Infographic template continuity (C4):** Same visual system as last ~10 Reels/Shorts; content is new.
3. **vidIQ scores unverified.**
4. Duration ~46 s (acceptable under 35–55 s memory; not 20–35 s early-winner band).

---

## 14. Ask

Please return **APPROVE / REVISE / BLOCK / HUMAN_REVIEW** for sha256:

`b48ec4ff5dd93aca3414459498c4b4dc7157aed69b94a7b3a02e149f3869da8e`

File: `/workspace/youtube/bytecodemedia_yt/shorts_queue/27-reel-python-mutable-default/reel.mp4`

If APPROVE: producer will schedule for **2026-10-15 15:00 Asia/Karachi** (not uploaded yet).
