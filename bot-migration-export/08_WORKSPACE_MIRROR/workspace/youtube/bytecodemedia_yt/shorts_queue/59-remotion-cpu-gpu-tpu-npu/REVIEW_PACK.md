# REVIEW PACK — YouTube Short #59 (as-is repost of approved fb-in Reel) — 2026-10-31
Status: STAGED (upload follows in this run; see UPLOADED.txt). Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 86, 2026-10-31 fb_10:30). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/59-remotion-cpu-gpu-tpu-npu/reel.mp4
- sha256: 26ecf2048be8f613cc442aa4f7300cd3f87ab98b3481e483bf4c766884e3134d (copied byte-identical from /workspace/instagram/reels/remotion-cpu-gpu-tpu-npu/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut). See evidence/sha256.txt
- Source Reel: FB 2026-10-31 10:30 PKT (fb-in slot fb_10:30), https://www.facebook.com/reel/1687629602788117
- ffprobe (evidence/ffprobe.json): 51.10s, 1080x1920 H264 High 60fps yuv420p + AAC 48000 Hz 2ch, 9:16, 624 kb/s
- Loudness (ebur128, evidence/loudness_ebur128.txt): -14.0 LUFS integrated, true peak -1.4 dBFS, LRA 2.5 LU
- blackdetect (d=0.5 pix_th=0.10): no black segments
- freezedetect (n=0.003 d=2): 7 static holds: 5.33s for 2.95s, 10.28s for 5.90s, 19.13s for 5.00s, 25.42s for 2.83s, 30.88s for 3.60s, 37.50s for 5.15s, 42.65s for 4.47s. These are the smooth style's still holds between camera moves while the narration keeps playing (evidence/scene_timeline.txt); the fb-in Reel was approved with them. Not dropped/frozen video, but noted (C6).
- Scene cuts (ffmpeg scene>0.3, evidence/scene_cuts.txt): none (single-canvas Remotion camera, no hard cuts)
- fb-in gates (evidence/gates.json): all PASS
- Style: smooth Remotion style (60fps, clean font, soft cards, ease-out), the current standard (Waqas 2026-10-29 21:22 PKT)
- Facts: plain-language explainer, no code snippet run needed (no code on screen besides the mock Task Manager mock panel CPU 100% / GPU 4% / NPU 0%); no statistics claimed.

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: black/orange headline 'Fan at 100%. Wrong chip.'; Task Manager 'AI background blur' mock window: red CPU 100%, GPU 4%, NPU 0%, red fan max, battery -18%/h; red fan tile. Hook and broken output visible at 0s.
- 1s / 2s / 3s: same composition plus kinetic captions 'Your AI feature is' ... 'chip.'
- Labels (onscreen.json): 4 chips, 4 jobs / CPU / GPU / TPU / NPU / Low power / Right job, right chip
- last: animated ByteCode logo + SUBSCRIBED button end card

## Transcript (transcript.txt; captions.srt built from fb-in word timestamps work/words.json; word list in evidence/transcript.txt; whisper not installed on the box)
Your AI feature is running on the wrong chip.
Your devices have up to four kinds of chip. Here is what each one does.
The CPU has a few powerful cores. It runs a few dozen tasks at once, each one as fast as possible.
The GPU runs thousands of small tasks in parallel. That's why it's great for graphics and training AI.
A TPU is Google's custom chip for machine learning, built for huge matrix math.
An NPU is built for AI right on your phone or laptop, at low power, so your battery lasts.
So: general work, CPU. Thousands at once, GPU. Google scale training, TPU. AI on your device, NPU. Pick the right chip.

Scene timeline (evidence/scene_timeline.txt):
```
hook: 0.15s - 2.73s
map: 3.34s - 7.66s
cpu: 8.27s - 15.47s
gpu: 16.18s - 23.34s
tpu: 24.12s - 29.52s
npu: 30.12s - 36.52s
verdict: 37.22s - 48.02s
end: 51.10s
```

## Similarity vs recent uploads
Frame dHash (evidence/similarity_framehash.txt):
```
# frame dHash (16x16=256 bits) Hamming distance, 59-remotion-cpu-gpu-tpu-npu vs recent Shorts folders #46-#59; 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: no frames
47-neon-git-vs-github: frame0 84 | last 71
48-neon-java-char-plus-char: frame0 89 | last 81
49-neon-tabs-vs-spaces: frame0 86 | last 71
50-neon-aws-vs-azure: frame0 94 | last 69
51-neon-cicd-plain-english: frame0 98 | last 69
52-neon-linux-folders-plain-english: frame0 79 | last 71
53-neon-5-ways-devs-use-ai: frame0 88 | last 73
54-neon-languages-easiest-to-hardest: frame0 89 | last 86
55-neon-skills-hired-faster: frame0 86 | last 83
56-remotion-backend-one-map: frame0 48 | last 66
57-remotion-junior-mid-senior: frame0 49 | last 61
58-remotion-cs-concepts-map: frame0 36 | last 3
```
#46 folder keeps no frames/ (not compared). All neon Shorts #47-#55: 79-100 bits at frame 0 (far above the ~40 near-duplicate line). Vs smooth Shorts #56/#57: 47-56 bits. #58 vs #59 (posting the same day, 11:00 and 15:00): 36 bits at frame 0 (same smooth hook template: headline + mock window + red icon tile, but different topic, palette purple vs orange, panel and icon) and 3 bits at the last frame (the shared ByteCode logo + subscribe end card, expected). Not duplicates; C4 note on template sameness.
Title keyword overlap vs #46-#56 titles:
- #53 'How Developers Use AI for Coding (and Catch Its Bugs)': ai

## Metadata
- Title: CPU vs GPU vs TPU vs NPU: Your AI Is on the Wrong Chip (54 chars)
- Title candidates (title_candidates.txt):
```
90 | CPU vs GPU vs TPU vs NPU: Your AI Is on the Wrong Chip | 4-way VS keyword first (top search term on the long video is tpu gpu), curiosity matching the hook Fan at 100%. Wrong chip.; differs from the long video title
86 | CPU vs GPU vs TPU vs NPU Explained in 50 Seconds | keyword first, no curiosity
82 | Why Your Laptop Fan Hits 100% Running AI | pain hook, keyword missing
76 | What Is an NPU? (And Why Your Phone Has One) | narrow single chip
```
- Description: description.txt (grep '[<>]' = 0; Watch next line to the Related video, Follow line with Instagram + Facebook, Subscribe link, the fixed hashtags, comment question)
```
CPU vs GPU vs TPU vs NPU: your fan is at 100% and your AI feature is running on the wrong chip. Here is what each one does.
CPU: a few powerful cores, a few dozen tasks at once, each as fast as possible.
GPU: thousands of small tasks in parallel, great for graphics and training AI.
TPU: Google's custom chip for machine learning and huge matrix math.
NPU: AI right on your phone or laptop, at low power, so your battery lasts.
General work, CPU. Thousands at once, GPU. Google scale training, TPU. AI on your device, NPU.

Watch next: CPU vs GPU vs TPU vs NPU: Finally Know What Each Chip Does: https://youtu.be/58znTaYTDqE

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Which chip is doing the work in your phone right now? Comment one word.
```
- Tags (14, 237 chars): cpu vs gpu, cpu vs gpu vs tpu, gpu vs tpu, what is an npu, npu explained, tpu explained, cpu vs gpu vs tpu vs npu, ai chips, gpu for ai, how ai works, neural processing unit, computer hardware explained, tech explained, software engineer
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- vidIQ: vidIQ not checked (no browser in this step). Keywords to check: cpu vs gpu, gpu vs tpu, what is an npu, ai chips, cpu vs gpu vs tpu
- Pinned comment (post after public): Fan at 100%, wrong chip. Which chip is doing the work in your phone right now: CPU, GPU, TPU or NPU? Comment one word. Full breakdown: https://youtu.be/58znTaYTDqE
- Comment question: Which chip is doing the work in your phone right now? Comment one word. — No spoken comment question: the video opens on 'Fan at 100%. Wrong chip.' and closes on 'Pick the right chip.' The description/pinned question is the FB caption question about the same 4 chips.
- Playlist: AI for Developers: LLMs, RAG & Agents (same playlist as the CPU/GPU/TPU/NPU long video 58znTaYTDqE.)
- Related video: 58znTaYTDqE "CPU vs GPU vs TPU vs NPU: Finally Know What Each Chip Does". Same-topic public long video (oEmbed title confirmed 2026-10-31 13:00 PKT), the full deep dive fb-in linked in the FB caption. The 48h check (2026-10-30) recommended pointing an AI/hardware Short's Related video at it, since its impressions are search-only and starving while its 7.1% CTR is the best on the channel.
- Thumbnail: cover.png (fb-in approved cover, byte copy). Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-11-01 15:00 PKT (Studio dialog: Nov 1, 2026 15:00 (dialog default GMT+0500 Local Time; enter PKT directly; double-check the month is November))

## QC notes
- sha match, 9:16 1080x1920 60fps, 51.1s (under 60s), -14.0 LUFS / TP -1.4 dBFS, no black frames, no hard cuts, no angle brackets in description/title/tags.
- Static holds flagged by freezedetect (listed above): narration continues over them; not blocking.
- tech expert Reel note carried over as-is (metadata-only repost): "Fixed camera, full grid in frame, no dead frames, safe zone and end card OK. Grid 0.956x accepted (width-limited).".
