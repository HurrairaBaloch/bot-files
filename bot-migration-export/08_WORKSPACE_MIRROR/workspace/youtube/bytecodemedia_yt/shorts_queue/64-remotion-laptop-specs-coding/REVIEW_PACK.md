# REVIEW PACK: YouTube Short #64 (as-is repost of approved fb-in Reel), 2026-11-03
Status: NOT UPLOADED. YouTube metadata is waiting for tech expert APPROVE/REVISE. Planned slot: 2026-11-05 11:00 PKT (picker (GMT+0500) Local Time).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/64-remotion-laptop-specs-coding/reel.mp4
- sha256: 257052ba49bafbc3be5427f07c08814169f2aa078012d64b6fc8b635a394aa96. This is a byte-identical copy of /workspace/instagram/reels/remotion-laptop-specs-coding/out/reel.mp4 (cmp exit 0). It matches out/APPROVE.json (tech expert APPROVE 92, 2026-11-01) and PUBLISHED.json.
- Live: FB 2026-11-02 10:30 PKT, https://www.facebook.com/reel/122131408983472126 (PUBLISHED.json, caption_verified true; not shared to IG).
- ffprobe (evidence/ffprobe.json): 48.60s, 1080x1920 h264 High 60/1 fps yuv420p + aac 48000 Hz 2ch, 764 kb/s
- Loudness (ebur128): -14.0 LUFS integrated, true peak -1.5 dBFS, LRA 2.2 LU
- blackdetect (d=0.5 pix_th=0.10): no black segments
- freezedetect (n=0.003 d=2): 6.38s for 2.30s and 23.22s for 2.57s. Both are under 3s. These are smooth-style holds while the narration continues; fb-in's soft gate measured the longest static stretch at 2.25s. The Reel was approved with them.
- Scene cuts (scene>0.3): none (single-canvas Remotion, static camera)
- fb-in gates (evidence/gates.json, soft_gates.json): all pass. They cover early payoff at 3.0s, captions inside the safe box (y336 to 1596), end card, theme hardware-copper differing from the previous 3, and motions ramfill/race/cores.
- Facts/sources (official docs only): Android Studio install requirements (8 GB minimum, 16 GB with emulator, SSD with 32 GB+) and Visual Studio 2022 requirements (64-bit, quad-core+, 16 GB). No brands and no prices. Type 1/Type 2 is an editorial pick. No code on screen, so C1 is N/A.

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0, 1, 3s, last)
- 0s: dark copper-brown dot-grid canvas, top caption 'Why does your laptop freeze?', orange ask line 'Coding laptop freezing?', white 'Pricier = faster'.
- 1s/2s: 'Pricier = faster' struck through with a red rotated MYTH stamp; 'laptop'/'freeze' lit orange; word captions 'Your new coding laptop'.
- 3s: blue pill 'Check 3 specs' with 'RAM · SSD · CPU'; caption 'Was it the price?'.
- Body: RAM stick fills (8 GB goes FULL, then 16 GB), SSD 0.9s vs HDD 4.5s race, 4 core tiles, Type 1/Type 2 table, equation card.
- last: shared ByteCode logo + SUBSCRIBED end card.

## Transcript (transcript.txt; captions.srt built from fb-in word timestamps, evidence/words_final.json, whisper match 0.961)
Your new coding laptop freezes. Was it the price?
No. Three specs matter first: RAM, storage, and the processor.
RAM first. Official tool pages list 8 GB as a minimum, and 16 GB for heavy work like phone emulators.
Storage next. They recommend a solid state drive, and one tool alone wants 32 GB free.
For the processor, they recommend a 64 bit chip with 4 or more cores.
So here's the easy pick. Type 1, 8 GB, for web and Python basics. Type 2, 16 GB, for apps and emulators.
So remember. RAM, SSD, cores. Are you Type 1 or 2?


## Similarity vs recent uploads (evidence/similarity_framehash.txt)
```
# dHash 256-bit Hamming, #64 vs #47-#63; <40 = near-duplicate
48-neon-java-char-plus-char frame0 83 | last 82
49-neon-tabs-vs-spaces frame0 82 | last 80
50-neon-aws-vs-azure frame0 96 | last 74
51-neon-cicd-plain-english frame0 96 | last 76
52-neon-linux-folders-plain-english frame0 81 | last 80
53-neon-5-ways-devs-use-ai frame0 86 | last 78
54-neon-languages-easiest-to-hardest frame0 101 | last 95
55-neon-skills-hired-faster frame0 96 | last 76
56-remotion-backend-one-map frame0 64 | last 71
57-remotion-junior-mid-senior frame0 75 | last 56
58-remotion-cs-concepts-map frame0 66 | last 28
59-remotion-cpu-gpu-tpu-npu frame0 56 | last 29
60-remotion-senior-code-rules frame0 61 | last 31
61-remotion-vpn-how-it-works frame0 60 | last 26
62-remotion-uuid-vs-autoincrement frame0 44 | last 2
63-remotion-hugging-face-plain-english frame0 72 | last 29
```
Frame 0 is 44 to 101 bits from every Short from #48 to #63 (closest is #62 at 44), so nothing is under the ~40 near-duplicate line. The last frame is close only because of the shared end card (expected). The MYTH-stamp hook template differs from #61 VPN, #62 UUID and #63 Hugging Face. Not a duplicate.

## Look / no same-day clash
- #64 (Nov 5 11:00): hardware-copper. Dark brown/copper canvas, orange accents, blue pill.
- #63 Hugging Face (Nov 4 15:00): ai-purple. Deep purple gradient. A different day, and also clearly different.
- Nov 5 15:00 proposal: remotion-fastest-growing-tech-jobs, theme security-navy (navy/blue). It does not clash with copper on the same day. tech expert to confirm.
- #62 UUID (Nov 4 11:00) is a different day.

## Metadata
- Title: Your Coding Laptop Freezes? Check These 3 Specs First (53 chars)
- Title candidates:
```
90 | Your Coding Laptop Freezes? Check These 3 Specs First | spoken hook + promise, curious and broad, matches MYTH-stamp hook
86 | Best Laptop for Coding? Check 3 Specs Before the Price | search keyword first, flatter curiosity
83 | 8 GB or 16 GB RAM for Coding? The Easy Pick | strong search intent but narrows to RAM only
78 | Pricier Laptop = Faster Code? Not Really | contrarian, risks sounding like a brand/price review
```
- Description (description.txt, 0 angle brackets):
```
Coding laptop freezing? The price isn't the problem. Check 3 specs first: RAM, storage, and the processor.
RAM: official IDE requirement pages list 8 GB as a minimum and 16 GB for heavy work like phone emulators (Android Studio and Visual Studio system requirements, read 1 Nov 2026).
Storage: they recommend a solid state drive (SSD), and one tool alone wants 32 GB free.
Processor: a 64-bit chip with 4 or more cores.
Easy pick: Type 1, 8 GB, for web and Python basics. Type 2, 16 GB, for apps and emulators.
Remember: RAM, SSD, cores.

Watch next: CPU vs GPU vs TPU vs NPU: Finally Know What Each Chip Does: https://youtu.be/58znTaYTDqE

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Are you Type 1 or Type 2? Comment one word.
```
- Tags (15, 310 chars): laptop for coding, best laptop for programming, coding laptop, programming laptop, laptop specs, how much ram for coding, 8gb vs 16gb ram, ssd vs hdd, laptop for programming students, cpu cores, developer laptop, android studio requirements, laptop buying guide, computer science student, coding for beginners
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment (post once public): Coding laptop freezing? Check RAM, SSD, cores before the price. Are you Type 1 (8 GB) or Type 2 (16 GB)? Comment one word. How CPU vs GPU vs TPU vs NPU differ: https://youtu.be/58znTaYTDqE
- Comment question: Are you Type 1 or Type 2? Comment one word. This matches the spoken end line 'Are you Type 1 or 2?' and the last top caption '1 or 2?'.
- Playlist: ByteCode Shorts: Coding Tips & Gotchas. There is no hardware playlist. Leave it as none if tech expert prefers.
- Related video: 58znTaYTDqE, "CPU vs GPU vs TPU vs NPU: Finally Know What Each Chip Does". It's a public long video (oEmbed 200, title confirmed 2026-11-03 PKT). Why it was picked:
  - The Short is about hardware/specs and its third spec is the CPU, so the CPU long video is the closest topic match.
  - 58znTaYTDqE is the hardware long video in the routing rules.
  - fb-in's approved FB caption already links it.
  - Runner-up: t_uXaF6orNk (career/skills). It was rejected because this Short isn't about career skills.
- Thumbnail: cover.png (fb-in approved cover, byte copy). Not made for kids. Altered content: No. Science & Technology, English.
- Slot: 2026-11-05 11:00 PKT
