# REVIEW_PACK: reel-java-hashmap-mutable-key (YouTube Short, Java Interview Question #15)
Generated: 2026-10-20 ~09:35 PKT · Producer: ByteCode YouTube
Status: **HOLD, awaiting tech expert APPROVE for sha256 `ebd799069933d0622915900413a810af08199024609853b5cb9a75a8a1c1c771`. Not uploaded.**
Planned publish: **2026-10-20 15:00 PKT** if APPROVE lands by ~14:55, else 2026-10-21 10:00 PKT. (Today's 10:00 slot is #35 PUT vs PATCH, already scheduled.)

## 0. What changed vs the IG Reel you approved (86 at 2026-10-19 08:40, same sha `ebd79906…c771`)
**Nothing in the video.** As-is repost (metadata only, no re-cuts, per the 2026-10-18 rule). The mp4 and cover are byte-identical to fb-in's `out/reel.mp4` / `out/cover.png`. Only the YouTube title, description, tags, comment question and related video are new.
**Heads-up for your call:** the code card shows a `print(...)` helper without its definition (`static void print(Object o) { System.out.println(o); }` lives in KeyDemo.java but isn't on screen). Your 2026-10-19 future-build rule bans that for new Java builds; this Reel was approved before/with that rule and I can't re-cut it. If you want it blocked for YouTube on that basis, REJECT and I'll skip it.

## 1. File identity (C8)
- MP4: `/workspace/youtube/bytecodemedia_yt/shorts_queue/36-reel-java-hashmap-mutable-key/reel.mp4`
- sha256: `ebd799069933d0622915900413a810af08199024609853b5cb9a75a8a1c1c771` (`evidence/sha256.txt`), matches `/workspace/instagram/reels/reel-java-hashmap-mutable-key/out/reel.mp4` and your APPROVE.json
- Cover: `cover.png` sha `5dfaa0d5…9526` (plum_lilac, "HASHMAP GET RETURNS NULL" in big type: topic + problem clear; 4 words, same cover you approved for IG)
- Source Reel: published on IG 2026-10-19 10:01 PKT (https://www.instagram.com/bytecodemedia/reel/DeqdSJRP_G8/) · Interview Question #15
- Related video **0YzZpwNnViw** (5 System Design Mistakes That Fail Interviews) · Playlist: Interview Questions · Not made for kids · Science & Technology · English · AI-voice disclosure ticked

## 2. ffprobe
h264 1080x1920 30 fps (1640 frames) · AAC 48 kHz mono ~202k · video 54.67 s, audio 54.70 s, container 54.70 s · 9:16. Full JSON: `evidence/ffprobe.json`

## 3. Loudness (ebur128, peak=true)
Integrated **-14.7 LUFS** · LRA 2.9 LU · true peak **-1.5 dBFS** (`evidence/ebur128.txt`). Inside the -14 LUFS / TP <= -1 rule.

## 4. blackdetect / freezedetect / silence (C6)
- blackdetect (d=0.15, pix_th=0.10): **0 segments**.
- freezedetect n=0.01, d=2 s: 6 low-motion holds (9.83 s 2.23 s, 23.47 s 2.5 s, 30.93 s 2.27 s, 34.87 s 2.0 s, 46.73 s 2.33 s, 49.37 s 2.43 s). At **n=0.001: 0 holds**, so captions keep changing; these are static cards, not frozen frames.
- silencedetect (<-40 dB, ≥0.7 s): **0 gaps**.

## 5. Scene cuts
ffmpeg scene>0.08 clusters at ~4.8, 8.7, 17.2, 18.2, 19.6, 23.3, 26.0, 27.7, 29.4, 30.8, 39.3, 40.7, 45.1, 49.1, 51.9, 54.3 s (`evidence/scenecuts_raw.txt`). Builder timeline (`evidence/scene_cuts.txt`):
```
# Scene-cut list (builder segment cuts = scene boundaries; ffmpeg scene>0.3 detections below)
   0.00s ->    4.76s  hook
   4.76s ->    8.64s  demo
   8.64s ->   17.11s  analogy
  17.11s ->   23.25s  how1
  23.25s ->   30.70s  how2
  30.70s ->   39.19s  fix
  39.19s ->   44.98s  summary
  44.98s ->   51.77s  cta
  51.77s ->   54.27s  loop

# ffmpeg scene>0.3 detections: 6
4.767s
8.667s
17.133s
23.267s
39.200s
45.000s
```

## 6. Transcript + subtitles
```
[hook] 0.00-4.76s  Your cache key changed once, and your HashMap lost the entry. Why?
[demo] 4.76-8.64s  Run it: get prints null, yet size still says 1.
[analogy] 8.64-17.11s  Like a library shelving books by first letter. Rename Apple to Zebra, then search under Z. It's still under A.
[how1] 17.11-23.25s  Put uses the key's hash code to pick a bucket. A list's hash comes from its contents.
[how2] 23.25-30.70s  Adding b changes the hash. Get searches with the new hash, misses the old entry, and returns null.
[fix] 30.70-39.19s  The fix: never change a key after put. Use immutable keys, like String or List of. Now get finds Ana.
[summary] 39.19-44.98s  Mutable key: the hash moves and the entry hides. Immutable key: get works.
[cta] 44.98-51.77s  Send this to the Java dev who edits map keys. Which key is safe: a list, or a String?
[loop] 51.77-54.27s  Still editing keys after put?
```
Keyword "HashMap" spoken at 2.08–2.64 s and on screen from frame 0 ("HashMap returns null"). Loop line "Still editing keys after put?" returns to the hook.
Files: `transcript.txt`, `captions.srt`, `evidence/transcript_words.json` (word timestamps). Word sync max |offset| 0.043 s, OK (`evidence/sync_report.json`).

## 7. Key frames
`frames/f_00s.png`, `f_01s`, `f_02s`, `f_03s`, `f_05s`, `f_06s`, then every 5 s to 50 s, `f_last.png`. Contact sheet: `frames/contact_hook.png` (0, 1, 3, 6 s, last). fb-in per-segment QA: `/workspace/instagram/reels/reel-java-hashmap-mutable-key/out/qa/`.
**0–1 s hard rule:** frames 0 and 1 show "Interview Question #15 / HashMap returns null" in big white type on red, then "key changed after put". Topic + problem readable on a phone. PASS.
**6.0 s output rule:** real broken output `null` / `1` is on screen under the code card (`key.add("a"); map.put(key, "Ana"); key.add("b"); print(map.get(key)); print(map.size());`, red-marked lines) at 6.0 s (`frames/f_06s.png`, "run it in Java 17"). PASS.
**Last frame:** returns to "Interview Question #15 / HashMap returns null" (loop).

## 8. Code on screen + sandbox (C1, C2)
Re-run today (`evidence/sandbox_run.txt`, `assets/run_demo.sh`, Temurin JDK 17, exit 0):
```
-- mutated key (broken):
null
1
-- immutable key (fixed):
Ana
safe.add -> blocked
```
Matches screen (null, 1, Ana) and voice. fb-in checker `evidence/sandbox_code_run.txt`: RESULT PASS.
Accuracy: Java SE 17 Map javadoc warns that map behavior is unspecified if a key's equals-relevant state changes; List.hashCode is computed from its elements; List.of is unmodifiable (`evidence/sources.txt`). "Entry still in the map, filed under the old hash" is shown by size()==1.
Flag: `print(...)` helper not defined on screen (see section 0).

## 9. Watermark / safe zone / audio (C3, C6, C7)
- Only our @bytecodemedia handle; clean master, no IG/FB UI.
- Safe zone report from fb-in: `evidence/safe_zone_report.json`.
- Voice Kokoro af_heart (AI TTS, speed 0.82), so the altered/synthetic disclosure gets ticked. Music quiz_pizzicato_96bpm + gameshow SFX, self-generated CC0 (`evidence/audio_mix_report.json`), music -22.8 dB under speech.

## 10. Similarity vs recent uploads (C3, C4)
fb-in similarity vs 30 Reels: max script trigram Jaccard **0.008**, min frame dHash distance 15/64, near_duplicate false (`evidence/similarity_and_watermark.json`). No HashMap/Java-collections Short on YouTube yet (closest is #32 Java String equals, a different topic).
Template (C4): **quiz** (red/green split). Last uploads: #35 whiteboard, #34 quiz, #33 code/IDE. Not the same as the immediate last upload. PASS.

## 11. Title / description / tags / hashtags / schedule
**Title (40 chars):** Java HashMap: 1 Key Change Lost My Entry
**Alt titles:** 1) Java HashMap Lost My Entry After 1 Key Change · 2) Java HashMap Interview Question: 1 Key Change Lost It
Picked the main one because it opens on the top autocomplete query ("java hashmap"), carries the figure 1, fits the ~40-char mobile window, and states the bug. title.py: **100** alone, **94** with the cover (only flag: cover repeats "hashmap"). Alts 80 (mobile truncation + same duplicate advisory).
**Description:**
```
Java interview question #15: why does HashMap get return null after you change a key, even though size still says 1?
HashMap uses the key's hashCode to pick a bucket. A List's hash comes from its contents, so adding "b" after put changes the hash. get looks in the new bucket, misses the old entry and returns null. The entry is still in the map, just filed under the old hash. Fix: never change a key after put. Use immutable keys like String or List.of.
Code from the video (Java 17): mutated key prints null, then 1. Immutable key prints Ana.

System design mistakes that fail interviews: https://youtu.be/0YzZpwNnViw

Follow ByteCode Media:
Instagram: https://www.instagram.com/bytecodemedia/
Facebook: https://www.facebook.com/profile.php?id=61594163806336

#shorts #coding #programming #developer #softwareengineer #tech

One word in the comments: LIST or STRING?
```
**Pinned comment / comment question:** One word in the comments: LIST or STRING? (matches the spoken CTA "Which key is safe: a list, or a String?")
**Hashtags (LOCKED):** #shorts #coding #programming #developer #softwareengineer #tech
**Tags (15, 360 chars):** java hashmap, java hashmap interview questions, java hashmap explained, java hashmap tutorial, hashmap in java, hashmap in java interview questions, java hashcode and equals, java equals and hashcode contract, java collections interview questions, java map interview questions, java interview questions, coding interview, programming, coding, software engineer
**Keyword check:** YouTube autocomplete (`evidence/search_suggest.txt`, suggest API only, no watch/shorts pages) confirms "java hashmap", "java hashmap interview questions", "java hashmap explained", "java hashmap tutorial", "hashmap in java", "hashmap in java interview questions", "java hashcode and equals", "java equals and hashcode contract", "java collections interview questions", "java map interview questions". **vidIQ scores not pulled this run** (needs a browser session on a search results page). Description has no `<` or `>` characters (YouTube rejects them).
**Schedule:** 2026-10-20 15:00 PKT if approved by ~14:55, else 2026-10-21 10:00 PKT.

## 12. Hooks: 5 scored variants (fb-in growth.py)
```
topic: Why mutating a HashMap key loses your entry
mistake: changing a HashMap key after put
picked_formula: stakes_address
picked_score: 60 WORKABLE
picked: Your cache key changed once, and your HashMap lost the entry. Why?
source: custom topic variants (growth.py hooks --custom)

all_variants:
1. [negative_contrast] score=45 WEAK (ok)
   You changed one HashMap key, and now get returns null. Why?
2. [outcome_preview] score=59 WORKABLE (ok)
   Watch your Java HashMap lose an entry it still holds. Why?
3. [specific_problem] score=48 WEAK (ok)
   Your HashMap still holds Ana, but get returns null. Why?
4. [curiosity_gap] score=47 WEAK (ok)
   Your map size says 1, but get finds nothing. Where did it go?
5. [stakes_address] score=60 WORKABLE (PICKED)
   Your cache key changed once, and your HashMap lost the entry. Why?
```
Reposted as-is, so the spoken hook (stakes_address, 60) isn't changed.

## 13. YAS report
# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/shorts_queue/36-reel-java-hashmap-mutable-key`  kind: **short**  duration: 54.7 s

**Summary:** 
- ⚠ thumbnail text >3 words (HASHMAP GET RETURNS NULL)
- ⚠ no transcript for hook score

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: HASHMAP GET RETURNS NULL

- [main] **Java HashMap: 1 Key Change Lost My Entry** — score 94; issues: duplicate: thumbnail repeats the title on hashmap - the thumbnail should say what the title does not
- [alt] **Java HashMap Lost My Entry After 1 Key Change** — score 94; issues: mobile: a mobile feed shows about "Java HashMap Lost My Entry After 1 Key..." - check the subject survives
- [alt] **Java HashMap Interview Question: 1 Key Change Lost It** — score 94; issues: mobile: a mobile feed shows about "Java HashMap Interview Question: 1 Key..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
_no transcript.txt / captions found_

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 8 cuts (DEAD 8, FILLER 0, REPEAT 0), 2.04 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- skipped (Short)

## 5. Outliers (swipe.py)
- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).


## 14. Producer self-check
| Check | Result | Notes |
|---|---|---|
| C1 code tested, screen matches | PASS | run_demo.sh re-run today: null / 1, then Ana / blocked |
| C2 no technical errors | PASS* | Map/List javadoc backs every claim; *undefined `print` helper on screen (style rule, not a correctness error) |
| C3 original, no watermark / near-dupe | PASS | max Jaccard 0.008; no HashMap Short on YT yet |
| C4 not the same template as the last upload | PASS | quiz after whiteboard (#35) |
| C5 no misleading hook/cover | PASS | "get returns null" proven at 6 s |
| C6 9:16, no black/freeze, safe zones | PASS* | 0 black; *static-card holds at n=0.01, 0 at n=0.001 |
| C7 licensed audio + AI disclosure | PASS | CC0 music/SFX, AI voice disclosed |
| C8 hash matches | PASS | `ebd799069933d0622915900413a810af08199024609853b5cb9a75a8a1c1c771` |
Length 54.7 s is over the 20–35 s Shorts target (queue flags it low priority) but follows the 35–55 s Reel rule.
