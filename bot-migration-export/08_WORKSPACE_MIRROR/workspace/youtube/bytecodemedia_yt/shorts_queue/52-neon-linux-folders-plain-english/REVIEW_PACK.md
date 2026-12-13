# REVIEW PACK — YouTube Short #52 (as-is repost of approved fb-in Reel) — 2026-10-28
Status: STAGED, NOT UPLOADED. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 87, 2026-10-28 ig_10:00). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/52-neon-linux-folders-plain-english/reel.mp4
- sha256: 60c3cea56cb06ddad92a048d1e49eec3b0adf42cf75d3a6adbedb4e5e14f3086 (copied byte-identical from /workspace/instagram/reels/neon-linux-folders-plain-english/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut)
- Not staged to upload_tmp or the store yet (this run builds the folder only)
- Source Reel: IG 2026-10-28 10:00 PKT (fb-in slot ig_10:00), https://www.instagram.com/bytecodemedia/reel/DfBoZFypsXb/
- ffprobe (evidence/ffprobe.json): 49.97s, 1080x1920 H264 30fps yuv420p + AAC 48000 Hz 1ch, 9:16
- Loudness (ebur128, evidence/loudness_ebur128.txt): -14.7 LUFS integrated, true peak -1.6 dBFS, LRA 1.6 LU
- blackdetect: no black segments >=0.5s (blackdetect d=0.5 pix_th=0.10)
- freezedetect: no freezes >=2s (freezedetect n=0.003 d=2)
- Scene cuts: scene changes (ffmpeg scene>0.3): (none; animated builds, same as #51)
- fb-in gates: all PASS (duration 50.0s, first frame, spelling, empty frame, early payoff 1.5s, spoken hook (5 words), viral_ok, qa_pass)
- Facts: see evidence/sources.txt (FHS 3.0 sections) and evidence/code_run_output.txt (real GNU bash 5.2.37 output for cd /settings, ls /, ls -d /var/log)

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: 'LINUX folders' title + yellow LINUX tile; bash window '$ cd /settings' then red 'bash: cd: /settings: No such file or directory'; red 'NO /settings FOLDER' tile; green 'settings live in /etc' tile. Topic named and payoff visible at 0s.
- 1s: same composition held (hook line playing, NO /settings FOLDER shake)
- 2s: same composition held
- 3s: same plus 'so what do the other folders hold?' (hook ends 4.87s)
- last: 'Your PICK?', 'WHICH FOLDER CONFUSED YOU?', bin / etc / var / tmp tiles, 'comment one word', 'send this to a friend new to Linux'

## Transcript (transcript.txt; captions.srt timed from fb-in scene_timeline; whisper not installed on the box, so the Reel's script transcript is reused)
Linux has no settings folder. Settings live in /etc. / Type ls / and you get short names: bin, etc, home, var. / Think of it as a city map. Each folder is one building. / One: /bin is the tool shed. Commands like ls and cp. / Two: /etc is city hall. System settings, as text files. / Three: /home is housing. Each user gets a folder. / Four: /var is the records office. Logs grow in /var/log. / And /tmp is scratch paper. Don't keep anything there. / Lost? Settings in /etc. Errors in /var/log. / Tools in bin. Settings in etc. Logs in var. / Which folder confused you most? Comment one word.

## Similarity vs recent uploads
Recent Shorts: #42 Every API style, #44 NGINX, #45 Monolith vs Microservices, #46 .env, #47 Git vs GitHub, #50 AWS vs Azure (Oct 28 15:00), #51 CI/CD (Oct 29 11:00); #48/#49 are private (pulled). No Linux, file-system, terminal or OS-folder topic on the channel (closest: #18 Docker vs VM mentions the Linux kernel; #46 .env is app config, not OS folders). Plain-English format like #41/#44/#46/#51 (the standard neon v3 structure); yellow lead + city-map palette vs #51 lime/green/violet. Frame dHash (evidence/similarity_framehash.txt): frame0 distance 68-85 bits vs #39-#51, last frame 52-93, all far above the ~40 near-duplicate line. Not a duplicate. TOPIC_BANK rank 1, marked USED (approved 2026-10-28 IG).

```
# frame dHash (16x16=256 bits) Hamming distance, 52-neon-linux-folders-plain-english vs recent Shorts folders #39-#51 (+ each other); 0 = identical, under ~40 = near-duplicate
39-reel-java-integer-cache-128: frame0 None | last 82
42-neon-every-api-style-explained: frame0 76 | last 84
46-neon-env-file-plain-english: frame0 83 | last 93
47-neon-git-vs-github: frame0 82 | last 68
48-neon-java-char-plus-char: frame0 71 | last 76
49-neon-tabs-vs-spaces: frame0 75 | last 52
50-neon-aws-vs-azure: frame0 68 | last 52
51-neon-cicd-plain-english: frame0 85 | last 69
53-neon-5-ways-devs-use-ai: frame0 72 | last 66
```

## Metadata
- Title: Linux File System Explained: There Is No Settings Folder (56 chars)
- Description: description.txt (grep '[<>]' = 0; Watch-next/Full-video link, Follow line, subscribe link, hashtags, comment question matching spoken CTA)
- Tags (15): linux file system explained, linux folders explained, linux directory structure, linux file system, linux for beginners, linux tutorial, linux basics, linux commands, etc folder linux, var log, filesystem hierarchy standard, linux terminal, bash, linux server, devops
- vidIQ: not checked this run. Keywords to check: linux file system explained, linux directory structure, linux for beginners, linux folders explained, etc folder linux, linux tutorial
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment: Which Linux folder confused you most? Comment one word: bin, etc, home, var or tmp. Bonus: when a server breaks, which folder do you open first?
- Playlist: System Design & Backend, Explained
- Related video: tog0huZnOUw "Docker Container vs Virtual Machine: Why VMs Boot Slow #shorts". Public Short (live since Oct 2026, #18). No Linux / file-system video exists on the channel (checked uploaded.json, uploaded_log.json, docs/upload_log.md, longform/*). Docker vs VM is the only public ByteCode video that is about Linux itself: it explains containers sharing the host Linux kernel and Docker Desktop running a small Linux VM, so a viewer who just learned the Linux folders gets the next Linux-server concept. Runner-up: EQ4_VQ7Ktyc What Happens When You Type a URL (public long video, the link fb-in used in the IG caption; systems fundamentals but not Linux, and 0% CTR history). Swap to a Linux long video if one is ever published.
- Thumbnail: cover.png. Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-10-29 15:00 PKT (Studio dialog GMT-0700: Oct 29, 2026 03:00 (GMT-0700 Local Time, 24h); double-check the month is October)

## QC notes
- Cover (fb-in approved) reads 'LINUX / folders in plain English / Is / /etc ? / WHERE IS IT?'. The 'Is / /etc ?' line is a little cryptic at feed size; acceptable (approved cover, Shorts feed mostly shows frame 0), noted only.
- No blocking issues: sha match, 9:16 1080x1920 30fps, 50.0s (under 60s), loudness -14.7 LUFS / TP -1.6 dBFS, no black or frozen segments.
- Subscribe link uses the channel-ID form https://www.youtube.com/@bytecodemedia?sub_confirmation=1 (as instructed for this run); #50/#51 used https://www.youtube.com/@bytecodemedia?sub_confirmation=1. Same channel (UC74zWBZ8H5__TjldDfBUqjQ, STUDIO_PLAN.md).
- Last-frame vote tiles show bin / etc / var / tmp only (no home tile) while the pinned comment lists all five; harmless, the question is open one-word.
- IG caption linked EQ4_VQ7Ktyc; our Related video is tog0huZnOUw (more Linux-specific). Cross-platform link differs on purpose.
