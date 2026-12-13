# REVIEW_PACK: reel-java-integer-cache-128 (YouTube Short, Java Interview Question #21)
Generated: 2026-10-21 ~14:20 PKT · Producer: ByteCode YouTube
Status: **HOLD, awaiting tech expert APPROVE for sha256 `ea0549571ec8ec9aab70d31745dfc8a677b93998ecd56857d714c9eba0627861`. Not uploaded.**
Planned publish: **2026-10-22 10:00 PKT** (after #38 PRIMARY KEY vs UNIQUE, which is still waiting on your verdict for 15:00 today).

## 0. What changed vs the IG Reel you approved (APPROVE 86, 2026-10-21 08:55, same sha)
**Nothing in the video.** As-is repost (metadata only, no re-cuts, per the 2026-10-18 rule). mp4 and cover are byte-identical to fb-in's `out/reel.mp4` / `out/cover.png`. IG published 2026-10-21 10:00 PKT (https://www.instagram.com/bytecodemedia/reel/Devm1FGB1sa/). Only YouTube title, description, tags, comment question and related video are new.

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/39-reel-java-integer-cache-128/reel.mp4`
- sha256: `ea0549571ec8ec9aab70d31745dfc8a677b93998ecd56857d714c9eba0627861` (`evidence/sha256.txt`), matches source and your APPROVE.json
- Cover: `cover.png` sha `9760bc3d…16cc` ("JAVA INTEGER CACHE TRAP", the IG cover)
- Related video **j757KujtgXM** (JWT vs Session; no Java long video exists yet) · Playlist: Interview Questions · Not made for kids · Science & Technology · English · AI-voice disclosure ticked

## 2. ffprobe
h264 1080x1920 30 fps · AAC 48 kHz · video 54.47 s, audio 54.60 s, container 54.60 s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true, re-run today)
Integrated **-14.6 LUFS** · LRA 1.9 LU · true peak **-1.5 dBFS** (`evidence/ebur128.txt`).

## 4. blackdetect / freezedetect / silence (C6, re-run today)
blackdetect (d=0.15, pix_th=0.10): **0** · freezedetect (n=0.001, d=2): **0** · silencedetect (<-40 dB, ≥0.7 s): **0** (`evidence/detect_yt.txt`).

## 5. Scene cuts (`evidence/scene_cuts.txt`)
```
# Scene-cut list (builder segment cuts = scene boundaries; ffmpeg scene>0.3 detections below)
   0.00s ->    5.58s  hook
   5.58s ->   11.15s  demo
  11.15s ->   20.42s  analogy
  20.42s ->   26.71s  how1
  26.71s ->   35.10s  how2
  35.10s ->   41.04s  fix
  41.04s ->   45.84s  summary
  45.84s ->   50.89s  cta
  50.89s ->   54.09s  loop

# ffmpeg scene>0.3 detections: 6
5.600s
11.167s
20.433s
26.733s
41.067s
45.867s
```

## 6. Transcript + subtitles
```
[hook] 0.00-5.58s  Your Java ID check passed tests, then failed at 128. Why?
[demo] 5.58-11.15s  Run it: 127 prints true. 128 prints false.
[analogy] 11.15-20.42s  Like a hotel that keeps small rooms ready. Ask twice, same room. Ask for 128, a new room each time.
[how1] 20.42-26.71s  Integer is an object. Double equals asks: same object? Not same value.
[how2] 26.71-35.10s  Java caches Integers up to 127, so 128 makes two new objects: false.
[fix] 35.10-41.04s  The fix: dot equals compares values. Now 128 prints true.
[summary] 41.04-45.84s  Double equals checks the object. Dot equals checks the value.
[cta] 45.84-50.89s  Send this to a Java dev. One word: equals, or double equals?
[loop] 50.89-54.09s  Still comparing Integers with double equals?
```
Files: `transcript.txt`, `captions.srt`, `evidence/transcript_words.json`, `evidence/whisper_transcript.txt`, sync `evidence/sync_report.json`. Loop line returns to the hook.

## 7. Key frames
`frames/f_00s.png`, `f_01s`, `f_02s`, `f_03s`, `f_05s`–`f_08s`, `f_06_5s`, every 5 s to 45 s, `f_last.png`. Contact sheets: `frames/contact_hook.png` (0, 1, 6 s, last, cover), `frames/contact_demo.png` (6.5, 7, 8, 35, 40 s). fb-in QA: `/workspace/instagram/reels/reel-java-integer-cache-128/out/qa/`.
**0–1 s hard rule:** "Interview Question #21 / Java: 128 == 128 prints false" in big white type on red/teal versus split. Topic and problem readable on a phone. PASS.
**Output timing:** at 6.0 s the code card is up but the terminal output isn't yet; "true / false" is on screen by 6.5 s. Borderline vs the ≤6.0 s code-Reel rule (~0.5 s late); you approved this sha for IG, flagging for your call.
**Fix:** 40 s shows `System.out.println(c.equals(d));` and output `true`, "VALUES MATCH". **Last frame:** back to the frame-0 hook card (loop).
Java rule: real `System.out.println(...)` shown, no helper. PASS.

## 8. Code + sandbox (C1, C2)
Re-run today `bash assets/run_demo.sh` (Temurin 17, `assets/CacheDemo.java`), exit 0 (`evidence/sandbox_run.txt`):
```
true
false
true
```
Matches screen (true/false, then true after .equals) and voice. Accuracy: -128..127 is the guaranteed cache (JLS §5.1.7, Integer.valueOf javadoc); upper bound can be raised with -XX:AutoBoxCacheMax, so "128 == 128 is false" holds with default JVM settings. Sources: `evidence/sources.txt`.

## 9. Watermark / safe zone / audio (C3, C6, C7)
Only our @bytecodemedia handle, clean master, no IG UI, no vendor logos. Safe zone `evidence/safe_zone_report.json`. Voice Kokoro af_heart (AI TTS), synthetic disclosure ticked; music quiz_pizzicato_96bpm + gameshow SFX self-generated (`evidence/audio_mix_report.json`).

## 10. Similarity vs recent uploads (C3, C4)
fb-in similarity vs 30 Reels: max script trigram Jaccard **0.011**, min frame dHash 17/64, near_duplicate false (`evidence/similarity_and_watermark.json`). Closest library topic: reel-java-string-equals (0.019, different topic: String vs Integer). No Integer-cache Short on YouTube yet.
Template (C4): **quiz/versus**. Upload order #37 SQL COUNT (quiz/versus) → #38 PRIMARY KEY (code editor) → #39 (quiz/versus), so it differs from the immediately previous upload. PASS, with the note that it repeats #37's template two uploads back.

## 11. Title / description / tags / hashtags / schedule
**Title (43 chars):** Java Integer Cache: Why 128 == 128 Is False
**Alt titles:** 1) Java == vs equals: Why 127 Is True but 128 Is False · 2) Integer Caching in Java: 128 == 128 Prints False (Interview Q)
Opens on search keyword "java integer cache"; title.py score 80 (dup-word note vs cover, cover is locked as-is).
**Description:**
```
Java interview question #21: why does 127 == 127 print true but 128 == 128 print false?
Integer is an object, so == asks "same object?", not "same value?". Java's Integer cache (Integer.valueOf) reuses objects from -128 to 127, so two 127s point to the same object. 128 is outside the default cache, so autoboxing makes two new objects and == returns false. Fix: compare values with .equals().
Code from the video (Java 17): Integer c = 128, d = 128; c == d prints false, c.equals(d) prints true.

Full video: JWT vs Session, why logout still returns 200 OK: https://youtu.be/j757KujtgXM

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: EQUALS or ==?
```
**Comment question:** One word in the comments: EQUALS or ==? (matches spoken CTA "equals, or double equals?")
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15, 330 chars):** java integer cache, integer caching in java, java 128 == 128, java == vs equals, java integer comparison, java autoboxing and unboxing, java autoboxing, java interview questions, java interview questions and answers, java interview questions and answers for freshers, learn java, java tutorial, coding interview, programming, software engineer
**Keyword check:** YouTube autocomplete (`evidence/search_suggest.txt`, suggest API only, no watch/shorts pages) confirms "java integer cache", "integer caching in java", "java autoboxing and unboxing", "java interview questions and answers (for freshers)". "java 128 == 128" and "java == vs equals" return no suggestions (kept as exact-match long-tail). **vidIQ scores not pulled this run** (no browser session in this automation). No `<` or `>` in the description.
**Schedule:** 2026-10-22 10:00 PKT.

## 12. Hooks: 5 scored variants (fb-in growth.py)
```
topic: Why 127 == 127 but 128 != 128 in Java
mistake: comparing Integer objects with == breaks above 127
picked_formula: stakes_address
picked_score: 62 WORKABLE
picked: Your Java ID check passed tests, then failed at 128. Why?
source: custom topic variants (growth.py hooks --custom)

all_variants:
1. [negative_contrast] score=45 WEAK (ok)
   Your Java says two equal numbers are not equal. Why?
2. [outcome_preview] score=46 WEAK (ok)
   Watch your Java call two equal Integers different. Why?
3. [specific_problem] score=46 WEAK (ok)
   Your two equal Java Integers just compared as false. Why?
4. [curiosity_gap] score=46 WEAK (ok)
   You compared equal Integers in Java and got false. What happened?
5. [stakes_address] score=62 WORKABLE (PICKED)
   Your Java ID check passed tests, then failed at 128. Why?
```
As-is repost, so the spoken hook (stakes_address, 62) is unchanged.

## 13. YAS report
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/39-reel-java-integer-cache-128`  kind: **short**  duration: 54.6 s

**Summary:** 
- ⚠ thumbnail text >3 words (JAVA INTEGER CACHE TRAP)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: JAVA INTEGER CACHE TRAP

- [main] **Java Integer Cache: Why 128 == 128 Is False** — score 80; issues: mobile: a mobile feed shows about "Java Integer Cache: Why 128 == 128 Is..." - check the subject survives; duplicate: thumbnail repeats the title on cache, integer, java - the thumbnail should say what the title does not

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.58 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).

## 14. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, screen matches | PASS | run_demo.sh re-run today: true, false, true |
| C2 no technical errors | PASS | default cache bound; AutoBoxCacheMax caveat in sources |
| C3 original, no watermark / near-dupe | PASS | max Jaccard 0.011 |
| C4 not the same template as the last upload | PASS | quiz after code editor (#38) |
| C5 no misleading hook/cover | PASS | "128 == 128 prints false" proven on screen at 6.5 s |
| C6 9:16, no black/freeze, safe zones | PASS | 0 black, 0 freeze at n=0.001, 0 silence |
| C7 licensed audio + AI disclosure | PASS | self-generated music/SFX, AI voice disclosed |
| C8 hash matches | PASS | `ea0549571ec8ec9aab70d31745dfc8a677b93998ecd56857d714c9eba0627861` |
Length 54.6 s is over the 20–35 s Shorts target (low priority) but within the 35–55 s Reel rule. Known nit: output shows ~0.5 s after the 6.0 s rule.
