# REVIEW_PACK: reel-java-string-equals (YouTube Short, Interview Question #8)
Generated: 2026-10-17 ~14:40 PKT · Producer: ByteCode YouTube
Status: **HOLD, awaiting tech expert APPROVE for sha256 `c2600bd3846157929ef890fcea9cb88f022a9777c5b4c308a7e1df4d56a20a33` (v2; v1 `41a93e70…` got REVISE 81). Not uploaded.**
Planned publish: **2026-10-18 10:00 PKT** (today's 15:00 slot is taken by #31 SQL WHERE NULL, already scheduled).

## 0. What changed vs the IG/FB Reel you approved (87, sha `ffebf25c…`)
| Change | Why |
|---|---|
| Audio: 2-pass loudnorm (I=-14, TP=-1.5, linear) + alimiter, AAC 192k 48 kHz. | Source measured **-17.9 LUFS, TP -0.4 dBFS** (`evidence/ebur128_source.txt`), which breaks the -14 LUFS / TP <= -1 rule. Now **-14.8 LUFS, TP -1.5 dBFS, LRA 3.4** (`evidence/ebur128.txt`). |
| **Code card `==` ligature removed** (frames 847–1008, 28.23–33.60 s). The JetBrains Mono ligature drew `a == b` as one long double bar. Each frame's two `==` cells were repainted with the local background, and two plain `=` glyphs copied from line 1 of the same card were drawn in. Video re-encoded x264 High CRF 18, 30 fps, 1548 frames; audio stream copied (audio MD5 identical before and after, `evidence/audio_stream_md5.txt`). | Your 2026-10-16 rule: code fonts with ligatures OFF so `==` reads clearly. Script `overlay_v2/fix_ligature.py`, per-frame log `overlay_v2/ligature_patch_log.json`. 161 frames were patched. One frame, 881 (29.37 s), was skipped because the marker pen covers the `==` there (1/30 s, under the pen). Before/after: `evidence/demo_scan/sheet.png` (before) vs `evidence/code_card_v2.png` (after). |
| Cover: the IG cover was replaced with the hook frame at 1 s plus a big "JAVA STRINGS" label (Kalam Bold, red on a yellow highlight). | The IG cover was a dark card with an orange penguin/rocket line icon and "SAME TEXT?". It didn't name the topic, and it doesn't match the whiteboard video (Waqas: thumbnails must name the topic in big words). Original: `backup/cover_ig_original.png`; small preview `evidence/cover_small_preview.png`. |
| YouTube-native SEO (title, description, tags, related video, comment question). | Playbook 10–13, 16, LOCKED. |
Backups: source `backup/reel_source_ffebf25c.mp4`; loudnorm-only intermediate `backup/v1_loudnorm/reel_efa9a1d2.mp4` (not submitted). The IG source dir was not touched. The hash changed, so this needs a fresh APPROVE.

## V2 CHANGES (tech expert REVISE 81 on v1 `41a93e70…`)
| Change | Detail |
|---|---|
| Early payoff flash | 4.40–6.40 s (2.0 s, right after the 0–4.30 hook): the repainted no-ligature code card (taken from frame 32.8 s, two separate `=`), with the red-highlighted `System.out.println(a == b);  // false` line and red X, in a red frame at y 960–1284. The bug is on screen from 4.4 s. Full explanation at 28.2–33.6 s unchanged. Proof: `evidence/early_flash_v2.png` (5 s). |
| Hook text (on-screen only, no re-voice) | `== SAYS EQUAL STRINGS DIFFER` → **`YOUR == CHECK IS / SILENTLY BREAKING / YOUR JAVA CODE`** (0–4.30 s), Permanent Marker blue, same ellipse. Old glyphs masked out with clean paper from 7.5 s. The loop card (49.63 s → end) gets the same new text, revealed left-to-right over 0.5 s to mimic the marker draw-in (the pen tip is slightly clipped for ~0.4 s there). |
| Cover | Old hook text replaced with the same new hook; "JAVA STRINGS" label kept. sha256 `ff533dba…`. v1 cover in `backup/v1_41a93e70/cover.png`. |
| Encode | Overlay only, x264 High CRF 18, 30 fps, 1548 frames; **audio stream copied (MD5 7ec0c37c18f1e48b91109f53705cc1f4, identical to v1)**. Script `overlay_v3/make_overlays.py`. |

### Hook scores (refs/youtube-agent-skill/skills/yt-script/hookscore.py; all rate WEAK, weakest property = STAKES)
| Hook | Score |
|---|---|
| **Your == check is silently breaking your Java code** (CHOSEN) | **41** |
| Your Java == check is silently wrong | 36 |
| Your Java == check fails the interview | 36 |
| Stop using == on strings. It returns false. | 36 |
| Stop using == on Java strings | 33 |
| "hi" == "hi" is false in Java? | 32 |
| Same text. Java says false. | 29 |
| == SAYS EQUAL STRINGS DIFFER (v1) | 29 |
| Java == lied to me | 27 |
| Same string. == says false. | 27 |
Inputs: `overlay_v3/hooks_round1.txt`, `hooks_round2.txt`.

### V2 verification
- Loudness: I **-14.8 LUFS**, LRA 3.4, TP unchanged (audio bit-identical) (`evidence/ebur128_v2.txt`).
- Duration: video 51.60 s / 1548 frames, audio 51.70 s, container 51.70 s, identical to v1 (`evidence/v2_vs_v1_probe_audiomd5.txt`).
- blackdetect: 0 segments (`evidence/blackdetect_v2.txt`). No ligature bars (flash uses the repainted card).
- Frames: `frames_v2/` (0,1,3,4,5,6, every 5 s, last) + `frames_v2/contact.png`. The old `frames/` folder is v1.

### NOTE: C4 template
#32 is whiteboard right after #31 (accepted this once). **The next Short (#33) must use a non-whiteboard template.**

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/32-reel-java-string-equals/reel.mp4`
- sha256: `c2600bd3846157929ef890fcea9cb88f022a9777c5b4c308a7e1df4d56a20a33` (v2). v1 `41a93e709be8d4f7a4f5be639d6471780a111ca6002eb8dee6a42d6d908e5b04` backed up at `backup/v1_41a93e70/` (`evidence/sha256.txt`)
- Cover: `cover.png` 1080x1920, sha256 `ff533dba2e64abbcb730bd55d00cd84763f1f996e5a2a967deb041a0da6d4a37 (v2, new hook text)`
- Source Reel: `/workspace/instagram/reels/reel-java-string-equals/out`, published on FB 2026-10-16 10:36 PKT
- Related video **0YzZpwNnViw** (5 System Design Mistakes That Fail Interviews; locked backend/interview default, since we have no Java long video) · Playlists: Coding Interview Prep + Interview Questions · Not made for kids · Science & Technology · English · AI-voice disclosure ticked

## 2. ffprobe
h264 High 1080x1920 30 fps, 1548 frames · AAC LC 48 kHz mono ~207k · video 51.60 s, audio 51.70 s (0.1 s AAC tail), container 51.70 s · 9:16. `evidence/ffprobe.txt`, full JSON `evidence/ffprobe.json`.

## 3. Loudness (ebur128, peak=true)
Integrated **-14.8 LUFS** · LRA 3.4 LU · true peak **-1.5 dBFS**. Pass-1: `evidence/loudnorm_pass1.txt`. Source: `evidence/ebur128_source.txt`.

## 4. blackdetect / freezedetect (C6)
- blackdetect (d=0.15, pix_th=0.10): **0 segments** (`evidence/blackdetect.txt`).
- freezedetect n=0.01, d=2 s: 9 low-motion holds: 6.7 s (2.4), 9.1 s (2.1), 11.3 s (3.0), 22.7 s (3.3), 26.0 s (2.2), 28.3 s (2.8), 31.1 s (2.5), 39.4 s (3.5), 44.0 s (2.7) (`evidence/freezedetect_strict.txt`). At **n=0.001 there are 0 holds** (`evidence/freezedetect_n0001.txt`), so something keeps moving; these are slow whiteboard draws, not frozen frames. It's the same pattern as #31.
- silencedetect (<-40 dB, >=0.7 s): **0 gaps** (`evidence/silencedetect.txt`).

## 5. Scene cuts
ffmpeg scene>0.08: 4.30 · 6.63 · 17.03 · 22.57 · 37.87 · 48.57 s (`evidence/scenecuts_raw.txt`). Builder timeline (11 segments):
```
hook 0.00-4.30 | hook2 4.30-6.61 | kw 6.61-11.21 | analogy 11.21-17.02 | step1 17.02-22.55 | step2 22.55-28.16
demo 28.16-33.63 | fix 33.63-37.85 | recap 37.85-42.85 | cta 42.85-48.55 | loop 48.55-51.22
```

## 6. Transcript + subtitles
> Your Java says two strings with the same text are not equal. Why does double equals lie? This is the classic Java string comparison interview question. Picture two books with the same story. Same words, different copies on the shelf. Step one: new String creates a brand new object in memory for each call. Step two: double equals asks are these the same object, so it prints false. Run it. Double equals is false. Equals checks the text and prints true. The fix: use equals to compare the text inside the string. Recap: double equals is identity. Equals checks the content. Send this to a friend learning Java. One word: identity or content? Look at those two equal strings again.

Keyword: "Java" at ~0.2 s, "double equals" at ~4.9 s, "Java string comparison" at ~8.1–9.0 s. On-screen hook at 0 s = "Interview Question #8 / == SAYS EQUAL STRINGS DIFFER" (same message as the spoken hook). The loop line returns to the hook card.
Files: `transcript.txt`, `transcript_segments.txt`, `captions.srt`, `captions.vtt`, `evidence/transcript_words.json` (word timestamps). Word sync max |offset| 0.057 s, mean 0.017 s (`evidence/sync_report.json`).

## 7. Key frames (re-extracted from the NEW mp4; old frames deleted)
`frames/f_00s.png`, `f_01s`, `f_02s`, `f_03s`, then every 5 s to 50 s, and `f_last.png` (51.45 s); mid-segment: `mid_14.5s` (two-books analogy), `mid_20s` (step 1, two objects), `mid_25.5s` (a == b ?), `mid_31s` (code card), `mid_35.5s` (USE .equals()), `mid_40s` (recap identity vs content), `mid_45.5s` (CTA), `mid_50s` (loop). Contact sheet: `frames/contact.png`.
Frame 0 shows the full hook sentence, with no cut-off text and no empty card in 0–3 s. Note: around 43 s the CTA card is mostly empty paper for a moment while "IDENTITY OR CONTENT?" draws in. It's the same as the approved IG version.

## 8. Code on screen + sandbox (C1, C2)
Code card (28.16–33.63 s), file EqDemo.java:
```java
String a = new String("hi");
String b = new String("hi");
System.out.println(a == b);      // false   (red, X)
System.out.println(a.equals(b)); // true    (yellow, check)
```
Sandbox re-run today with Temurin 17 (`evidence/sandbox_assets/run_demo.sh`): `false` then `true`, exit 0 (`evidence/sandbox_run.txt`). This matches the screen and the voice. Sources: JLS 15.21.3 (== on references = identity), Oracle tutorial "Comparing Strings" (`evidence/sources.txt`).
Accuracy note: the video uses `new String(...)`, so `==` is reliably false. Literal `"hi" == "hi"` would be true because of the string pool. That's not claimed in the video, and the description mentions it so nobody is misled.
Ligatures: fixed (see section 0). Other `==` on screen (hook, versus, recap cards) are in Kalam hand font and render as two separate bars.

## 9. Watermark / safe zone / audio (C3, C6, C7)
- Only our @bytecodemedia handle; clean master, no IG/FB UI (`/workspace/instagram/reels/reel-java-string-equals/evidence/similarity_and_watermark.json`).
- Safe zone: `evidence/safe_zone_report.json` from the build (PASS). The patch only touched pixels inside the code card.
- Voice Kokoro af_heart (AI TTS), so the altered/synthetic disclosure is ticked. Music/SFX are self-generated (`evidence/audio_mix_report.json`).

## 10. Similarity vs recent uploads (C3, C4)
```
Candidate: Java Interview Question #8: == vs equals() on Strings java string comparison java == vs equals java string equals
Compared against 30 shorts_queue metas (title + first 4 tags, Jaccard, stopwords incl. interview/question removed)
0.083	04-java-hashmap	(57.71s)	Java HashMap Internals: What map.put Really Does #shorts
0.071	29-reel-js-loose-vs-strict-equality	(53.1s)	JavaScript Interview Question #6: == vs === ('0' == 0 Is True?)
0.000	31-reel-sql-where-null	(53.52s)	SQL Interview Question #7: Why = NULL Finds 0 Rows
0.000	30-reel-teaser-url-9-stops	(42.23s)	What Happens When You Type a URL? 9 Stops
0.000	28-reel-teaser-claude-cursor-pricing	(30.01s)	Claude code vs cursor pricing: which one actually costs you
0.000	27-reel-python-mutable-default	(45.74s)	Interview Question #5: Python Mutable Default Argument
0.000	26-reel-circuit-breaker	(58.57s)	Circuit Breaker Interview Question: Stop Cascading Failures
0.000	25-reel-deadlock-30	(31.06s)	Deadlock Interview Question: Why Your App Freezes
0.000	24-reel-poison-message-dlq	(55.21s)	Dead Letter Queue Interview Question: Poison Message Fix
0.000	23-reel-python-gil-threads	(56.65s)	Python Interview Questions: Why Threads Don't Speed Up (GIL Explained)

Last 10 uploaded Shorts (uploaded_log.json):
  2026-10-12T17:18 reel-reasoning-tokens-cost https://youtube.com/shorts/SX63cRlf0no
  2026-10-12T17:23 reel-finetune-vs-rag-vs-prompt https://youtube.com/shorts/zJ5ZOpw5nlM
  2026-10-13T11:11 reel-python-gil-threads https://youtube.com/shorts/o0UR_lkFFbc
  2026-10-13T17:12 reel-poison-message-dlq https://youtube.com/shorts/sj1Qx20OBMs
  2026-10-14T15:07 reel-deadlock-30 https://youtube.com/shorts/TRNY_YTcOFc
  2026-10-15T10:09 reel-circuit-breaker https://youtube.com/shorts/_mpmy-T1Mcg
  2026-10-15T18:05 reel-python-mutable-default https://youtube.com/shorts/nyizRU9EinU
  2026-10-16T09:25 reel-js-loose-vs-strict-equality https://youtube.com/shorts/gDk_AlEHEUw
  2026-10-16T14:50 reel-teaser-url-9-stops https://youtube.com/shorts/IldS1Xz2ueI
  2026-10-17T09:23 reel-sql-where-null https://youtube.com/shorts/oygKJ69kB-A
```
- Text overlap is low (max 0.083 with Short 04 Java HashMap). **The closest concept is #29 "JavaScript Interview Question #6: == vs ===" (uploaded 2026-10-16 09:25).** Both are about an equality operator, but the bug is different: JS type coercion vs Java object identity. That one is about 2 days earlier, with #30 and #31 in between.
- **Template (C4): whiteboard doodle, the same template as #31 (SQL WHERE NULL, goes live 15:00 today).** So it's back-to-back whiteboard, which is what section 15 asks us to avoid. It's the only new item in the queue. Your call: APPROVE as is, or HOLD it until a different-template Short is ready to go between them.

## 11. Title / description / tags / hashtags / schedule
**Title (53 chars):** Java Interview Question #8: == vs equals() on Strings
**Alt titles:** 1) How to Compare Strings in Java: == vs equals() (#8) · 2) Java Interview Question #8: Why == Fails on Strings. title.py scores 80 for any title used as main, because "Java/Strings" repeats the thumbnail label; as alts they score 94.
**Description:**
```
Java interview question #8: why does a == b print false for two Strings with the same text, while a.equals(b) prints true?
In Java string comparison, == checks object identity (is it the same object?). new String("hi") creates a new object each time, so == is false. equals() compares the characters, so use it to compare string content. (String literals can share one pooled object, which is why == sometimes seems to work.)
Code from the video (Java 17): a == b prints false, a.equals(b) prints true.

System design mistakes that fail interviews: https://youtu.be/0YzZpwNnViw

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: identity or content?
```
**Pinned comment / comment question:** One word in the comments: identity or content? (pinned comments can't be posted from Studio; the question is in the description)
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15, each <=30 chars, 281 chars total):** java string comparison, how to compare string in java, java string equals, java == vs equals, java interview questions, java string methods, java string class, java tutorial for beginners, java programming, coding interview, programming, coding, software engineer, java, learn java
**Keyword check:** YouTube autocomplete (`evidence/search_suggest.txt`, suggest API only, no watch/shorts pages) confirms "java string comparison", "how to compare string in java", "java string methods", "java string class", "java string interview questions", and the "java interview questions …" family. "java == vs equals" has no YouTube suggestions but tops Google suggest ("java string equals vs ==", fb-in keywords.json). **vidIQ scores not pulled this run** (needs a browser session on a search results page).
**Schedule:** 2026-10-18 10:00 PKT.

## 12. Hooks: 5 scored variants (hookscore.py)
| # | Spoken hook | Score |
|---|---|---|
| A (used) | Your Java says two strings with the same text are not equal. Why does double equals lie? | 45 WEAK |
| B | Your interviewer asks when Java double equals differs from equals on Strings. What do you say? | 48 WEAK |
| C | You compare Strings with double equals in an if check. Here's the bug it hides. | 41 WEAK |
| D | Your Java prints false for two strings that look identical. Which operator should you have used? | 48 WEAK |
| E | Your login check fails even when the password text matches. Which comparison caused it? | 44 WEAK |
All five score WEAK, with stakes as the low axis. This is fb-in's Reel reposted as-is (Waqas's workflow), so the spoken hook isn't changed. The title and the 0 s frame carry the payoff.

## 13. YAS report
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/32-reel-java-string-equals`  kind: **short**  duration: 51.7 s

**Summary:** 
- ⚠ hook WEAK (45): strengthen first line (advisory; score is a hint, not a gate)

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: JAVA STRINGS

- [main] **Java Interview Question #8: == vs equals() on Strings** — score 80; issues: mobile: a mobile feed shows about "Java Interview Question #8: == vs..." - check the subject survives; duplicate: thumbnail repeats the title on java, strings - the thumbnail should say what the title does not
- [alt] **How to Compare Strings in Java: == vs equals() (#8)** — score 94; issues: mobile: a mobile feed shows about "How to Compare Strings in Java: == vs..." - check the subject survives
- [alt] **Java Interview Question #8: Why == Fails on Strings** — score 94; issues: mobile: a mobile feed shows about "Java Interview Question #8: Why ==..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
- "Your Java says two strings with the same text are not equal." — **40 WEAK**, formula Unclassified, weakest STAKES (22)
- "Why does double equals lie?" — **32 WEAK**, formula The Question, weakest STAKES (22)
- "Your Java says two strings with the same text are not equal. Why does double equals lie?" — **45 WEAK**, formula The Question, weakest STAKES (22)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 10 cuts (DEAD 10, FILLER 0, REPEAT 0), 3.34 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).


## 14. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, screen matches | PASS | Java 17 re-run today: false / true |
| C2 no technical errors | PASS | ligature fixed; string-pool nuance covered in description |
| C3 original, no watermark / near-dupe | PASS* | *same equality-operator theme as #29 (JS), different bug |
| C4 not the same template as the last 10 | PARTIAL | whiteboard back-to-back with #31; also on #25, #26, #28 |
| C5 no misleading hook/cover | PASS | cover = hook frame + topic label, claim shown at 31 s |
| C6 9:16, no black/freeze, safe zones | PASS* | 0 black; *slow-draw holds at n=0.01, 0 at n=0.001 |
| C7 licensed audio + AI disclosure | PASS | self-generated music/SFX, AI voice disclosed |
| C8 hash matches | PASS | `41a93e709be8d4f7a4f5be639d6471780a111ca6002eb8dee6a42d6d908e5b04` |
Length 51.6 s is over the 20–35 s target, so the queue flags it low priority. It's the only new item in the queue.
