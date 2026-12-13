# REVIEW PACK: YouTube Short #70 (YouTube-first), 2026-11-06 PKT
Status: NOT UPLOADED. Waiting on tech expert APPROVE for this exact sha. Planned slot: 2026-11-08 11:00 PKT (picker (GMT+0500) Local Time).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/70-remotion-unix-vs-linux/out/reel.mp4
- Also copied to: /workspace/youtube/bytecodemedia_yt/shorts_queue/70-remotion-unix-vs-linux/reel.mp4 (same bytes)
- sha256: 1f98d92d2c47e218dfad6312289572f4b4205003b9b6d598f8ce23a4672bc510
- ffprobe: 40.90s, 1080x1920 h264 60 fps yuv420p + aac 48 kHz stereo
- Loudness (ebur128): -14.04 LUFS, true peak -1.48 dBFS, LRA 1.5 LU
- blackdetect (d=0.5 pix_th=0.10): none
- freezedetect (n=0.003 d=2): 6 holds, all under 3s (longest 2.82s from 36.25s, the recap springwords before the end card). Official content-area hold scan (soft_max_hold_3s): PASS, longest static stretch 3.00s from 6.50s (at the 3.0s limit, not over it). The rail now starts at 2.81s so the static 1991 hook does not sit past 3s.
- Scene cuts: pattern/motion crossfades only (0.2s), no hard cuts to black.
- Word match (faster-whisper vs script): 0.795. captions.srt is built from work/words.json. Unmatched tokens are interpolated by build.py; spoken script is unchanged.
- End card: ByteCode logo + SUBSCRIBE press to SUBSCRIBED (out/end_card.png). Safe-zone overlay: out/safe_zone_overlay.png.
- ALL_GATES: PASS (instagram pipeline checks.py). All soft gates PASS, including hold, theme, captions 5 words, and motion variety.

## Key frames (frames/; sheet.png = 0, 1, 3s, last)
- 0s: light systems-slate canvas (#EEF0F4). Top caption "Linux is just free Unix?". Giant purple 1991 (no comma, not a mid-count year) with unit "YEAR LINUX SHIPS". Verified on the encoded first frame (frames/f_0s.png) and a Remotion still of frame 0. No struck icon card and no red x. Content is on frame 0.
- 1s/2s: 1991 stays on screen (static year, no roll) with YEAR LINUX SHIPS while the hook line is spoken. Word captions pop only when spoken.
- 3s: rail of Bell Labs 1969 / a whole family / shared ideas (starts at 2.81s, just after spoken "Wrong.", so the 1991 card does not hold past 3s).
- 12s: tree. Root "Unix ideas" splits to "UNIX™" and "like Unix", then "macOS" under UNIX™ and "Linux" under like Unix. This does not show Linux as a child of BSD or System V.
- 18-22s: table of Unix / UNIX™ / Linux / macOS. UNIX™ row highlights. No overlapping counter.
- 30s: uname -s code card (BAD "guess the OS from the UI", then GOOD with Linux and Darwin comments). On-screen good output "> Linux".
- 36s: recap springwords "Same feel / different / lineage".
- last: ByteCode logo + SUBSCRIBED end card on the light slate background.
- On-screen labels (onscreen.json): 1969, 1991, Unix, Linux, UNIX™, Open Group, Android, macOS / Darwin, uname -s, same feel / different lineage.

## Transcript (transcript.txt; captions.srt from word timestamps)
Linux is just free Unix, right? Wrong.
Unix started at Bell Labs in 1969. It became a whole family of systems.
Linux is a kernel Linus Torvalds started in 1991. It shares ideas with Unix, not the code.
UNIX in all caps is a trademark. Only Open Group certified systems may use it.
Most Linux distros are Unix-like, but not certified UNIX.
Android runs the Linux kernel. macOS is Darwin based, not Linux.
Same command feel, different lineage. Got it? Yes or no?

## Facts (checked 2026-11-06 PKT)
- Unix / 1969 / Bell Labs: The Open Group UNIX page says Thompson, Ritchie and others at Bell Labs created Unix in 1969. https://www.opengroup.org/membership/forums/platform/unix
- UNIX trademark and certification: The Open Group owns the UNIX trademark and licenses it only to products that pass the UNIX Certification Program / Single UNIX Specification. Register: https://www.opengroup.org/openbrand/register/
- "Most Linux distros are Unix-like, not certified UNIX" is the careful wording. A few Linux-based products (historically Huawei EulerOS and Inspur K-UX) have been UNIX certified; common desktop/server distros are not.
- Linux kernel started in 1991 by Linus Torvalds (announced mid-1991; 0.01 released 17 Sep 1991). The Short says "started in 1991", not a more precise day.
- Linux shares ideas with Unix, not the original Unix source: Linux is an independently written Unix-like kernel, not a fork of AT&T Unix, BSD, or System V. The first tree draft that placed Linux under BSD/System V was removed for this reason.
- Android runs the Linux kernel (AOSP kernel docs). macOS is Darwin/XNU and is a certified UNIX; it is not Linux. uname -s prints Linux on this box and Darwin on macOS.

## C1 sandbox
- On-screen command: uname -s. Ran here 2026-11-06: output `Linux`, which matches the GOOD card output "> Linux". The Darwin comment is the macOS case, illustrated next to it, not executed on this box.

## Similarity (evidence/similarity_framehash.txt)
```
# dHash 256-bit Hamming vs recent Shorts; <40 = near-duplicate
42-neon-every-api-style-explained frame0 103 | last 104
46-neon-env-file-plain-english frame0 91 | last 86
47-neon-git-vs-github frame0 105 | last 88
48-neon-java-char-plus-char frame0 98 | last 85
49-neon-tabs-vs-spaces frame0 90 | last 79
50-neon-aws-vs-azure frame0 93 | last 78
51-neon-cicd-plain-english frame0 94 | last 83
52-neon-linux-folders-plain-english frame0 87 | last 80
53-neon-5-ways-devs-use-ai frame0 103 | last 94
54-neon-languages-easiest-to-hardest frame0 93 | last 98
55-neon-skills-hired-faster frame0 109 | last 84
56-remotion-backend-one-map frame0 82 | last 71
57-remotion-junior-mid-senior frame0 74 | last 63
58-remotion-cs-concepts-map frame0 77 | last 56
59-remotion-cpu-gpu-tpu-npu frame0 75 | last 68
60-remotion-senior-code-rules frame0 76 | last 59
61-remotion-vpn-how-it-works frame0 59 | last 68
62-remotion-uuid-vs-autoincrement frame0 77 | last 62
63-remotion-hugging-face-plain-english frame0 81 | last 70
64-remotion-laptop-specs-coding frame0 83 | last 72
65-remotion-fastest-growing-tech-jobs frame0 71 | last 66
66-remotion-url-vs-uri-vs-urn frame0 57 | last 74
67-remotion-password-already-leaked frame0 72 | last 73
68-remotion-port-already-in-use frame0 65 | last 80
69-remotion-ai-engineer-path-2026 frame0 84 | last 65
71-remotion-claude-md-agents frame0 74 | last 5
```
Frame 0 closest recent Short is 66-remotion-url-vs-uri-vs-urn at 57 bits (threshold 40). Not a near-duplicate. Last-frame Hamming vs #71 is 5 bits because both end on the ByteCode subscribe card on a light background; last-frame vs earlier Shorts stayed above 54 bits.

## Look vs neighbouring slots
- Nov 7 15:00 #69 AI engineer path (career-moss, dark green): light slate vs dark moss. Hook templates also differ (this is a static 1991 year reveal; #69 used a struck card).
- Nov 8 15:00 #71 CLAUDE.md (cloud-sky, light blue): bgBase #EEF0F4 vs #E9F5FF, accents purple/cyan vs sky-blue/orange. Same-day but clearly different palettes and different hook types (number reveal vs guess-the-output).
- Nov 7 11:00 #67 password (code-graphite, dark): not adjacent in look. No same-day or back-to-back twin.

## Fixes made this turn (do not upload the first render)
The interrupted 13:22/13:32 pack used the banned struck icon card + red x, and reel.mp4 was that older file (reel_raw already had the number reveal). Re-rendered from spec so that:
1. Hook is a 1969→1991 number reveal on frame 0, not a struck card.
2. The overlapping "1991 / Linux starts" counter on top of the trademark table was removed.
3. The tree no longer implies Linux descends from BSD/System V. It is Unix ideas → UNIX™ / like Unix → macOS / Linux.
4. A recap visual was added at the verdict so the uname card does not sit past 3s.
5. Rail timing was slowed so the official hold scan is 2.75s (was 3.25s).
6. Final loudnorm to -14.0 LUFS (raw Remotion audio was about -22 LUFS).

## REVISE (tech expert, score 80, 2026-11-06 PKT)
Notes asked for two fixes. This file is the re-render. Do not upload the previous sha cda1da54f2b587760f85d88d2ba835960d2d76b695bcaee2049a8a3f084fbf36.

1. On-screen "Open Grosp": source strings were already "Open Group certified" (table row, ~17.7-23.8s) and "no Open Group stamp" (springwords sub, ~23.8s / visible ~26s). There was no "Grosp" glyph in spec_src, props, or script. Both strings were re-emitted as "Open Group" (frames/t21.png and frames/t26.png). If the earlier read was OCR, the letters are Open Group.
2. Frame-0 number: bignum now uses a plain year format (no en-US thousands comma) and the unit is "YEAR LINUX SHIPS". Frame 0 shows the count in progress (e.g. 1983); it lands on 1991 by ~2.0s.

Gates after re-render: ALL_GATES PASS. Official max hold still 2.75s from 31.00s. Independent caption measure: top_min_y=334, bottom_max_y=1583, pass=True.
Loudness after loudnorm: -14.04 LUFS, true peak -1.48 dBFS.

## REVISE (tech expert, score 83, 2026-11-06 PKT)
One remaining issue: frame 0 showed a mid-count year (1983) under the label YEAR LINUX SHIPS, which is a false fact on the first frame. Do not upload the previous sha 170e83d9fa3ff3ce6e0ec2b19f1c007ca86d335926489436c406d9c732504368.

Fix: the bignum no longer counts 1969 to 1991 during the opening. It is a static 1991 (plain, no thousands comma) with the same YEAR LINUX SHIPS label, fully faded in before t=0 (block at -0.5s). Encoded frame 0 and a Remotion still of frame 0 both show 1991, not 1983 or any other year.

To keep the official hold scan at or under 3.0s, the Bell Labs rail now starts at 2.81s (@Wrong+0.2) instead of 3.47s. Otherwise a static 1991 from 0s to 3.47s would have been a 3.47s hold. New official max hold: 3.00s from 6.50s (PASS, at the limit).

Gates after this re-render: ALL_GATES PASS. Loudness -14.04 LUFS, true peak -1.48 dBFS. Length unchanged at 40.90s.

## Metadata
- Title (43 chars): Unix vs Linux: Same Feel, Different Lineage
```
92 | Unix vs Linux: Same Feel, Different Lineage | search phrase first, matches the spoken recap and the cover
88 | Unix vs Linux: Why Linux Isn't Just Free Unix | uses the spoken hook myth
84 | Is Linux Just Free Unix? The Real Difference | question form, weaker on "Unix vs Linux" search
79 | Unix vs Linux Explained in 40 Seconds | flat how-to
```
- Description (0 angle brackets, no Instagram or Facebook line): see description.txt
- Tags (15, 226 chars): unix vs linux, unix vs linux difference, is linux unix, what is unix, what is linux, linux kernel, unix trademark, open group unix, macos darwin, android linux kernel, uname -s, linux for beginners, devops, coding, programming
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment (post once public): Unix started at Bell Labs in 1969. Linux is a 1991 kernel that is Unix-like, not certified UNIX. Android runs the Linux kernel; macOS is Darwin, not Linux. Got it? Yes or no? Linux folders explained: https://youtu.be/jYN2qNkGYO0
- Comment question: Got it? Yes or no? Matches the spoken end line.
- Playlist: Linux & DevOps Basics
- Related video: jYN2qNkGYO0 (oEmbed 200, title "Linux Folders Finally Make Sense: What /etc, /bin, /home and /var Actually Hold", author ByteCode Media). Linux/DevOps routing. After the planned Fri Nov 13 Unix vs Linux long is public, switch Related to that id and log the old value.
- Thumbnail: out/cover.png (and cover.png). Not made for kids. Altered content: No. Science & Technology, English.
- Slot: 2026-11-08 11:00 PKT. Read the (GMT+0500) picker label before saving.
- Do not upload until tech expert writes APPROVE.json for sha 1f98d92d2c47e218dfad6312289572f4b4205003b9b6d598f8ce23a4672bc510.
