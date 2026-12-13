# REVIEW PACK — YouTube Short #54 (as-is repost of approved fb-in Reel) — 2026-10-29
Status: STAGED, NOT UPLOADED. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 87, 2026-10-29 ig_10:00). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/54-neon-languages-easiest-to-hardest/reel.mp4
- sha256: 3376dabefade5f2bcf7b442f9ccd99ce3e45f883f50092309513e859925e042a (copied byte-identical from /workspace/instagram/reels/neon-languages-easiest-to-hardest/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut)
- Not staged to upload_tmp or the store yet (this run builds the folder only)
- Source Reel: IG 2026-10-29 10:00 PKT (fb-in slot ig_10:00), https://www.instagram.com/bytecodemedia/reel/DfENMALhMKA/
- ffprobe (evidence/ffprobe.json): 49.67s, 1080x1920 H264 30fps yuv420p + AAC 48000 Hz 1ch, 9:16
- Loudness (ebur128, evidence/loudness_ebur128.txt): -14.6 LUFS integrated, true peak -1.5 dBFS, LRA 1.8 LU
- blackdetect: no black segments >=0.5s (blackdetect d=0.5 pix_th=0.10)
- freezedetect: no freezes >=2s (freezedetect n=0.003 d=2)
- Scene cuts: scene changes (ffmpeg scene>0.3): (none; animated builds, same as #51-#53)
- fb-in gates: all PASS (duration 49.7s, first frame, spelling, empty frame, early payoff 1.5s, spoken hook (8 words), viral_ok, qa_pass)
- Facts: see evidence/sources.txt and evidence/code_run_output.txt (real gcc 14.2.0 Segmentation fault exit 139, Python 3.13.5 AttributeError at line 2, rustc 1.85.1 error[E0382])

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: '8 languages, EASY to HARD' title; big 'PICKED THE WRONG FIRST LANGUAGE?'; bash window '$ gcc first.c && ./a.out' then red 'Segmentation fault'; red 'CRASH. NO LINE NUMBER.' tile; green 'Python: error names line 2'; 'ranked by learning difficulty'. Topic and payoff are visible at 0s.
- 1s: same composition held (hook line playing)
- 2s: same composition held
- 3s: same plus a yellow 'objective reasons only' chip (hook ends 3.70s)
- last: 'My VERDICT', 'START WITH PYTHON', 'that crash was never your fault', red Segmentation fault window, 'climb the ladder later', 'send this to a friend picking a first language'

## Transcript (transcript.txt; captions.srt timed from fb-in scene_timeline; whisper not installed on the box, so the Reel's script transcript is reused)
Your first C program crashed with no explanation. / Run it: C says segmentation fault. Python names the line. / Like driving: automatic first, manual next, race car last. / Easiest: Python and JavaScript. No compile, memory cleans itself. / Next: TypeScript, Go, Java. A compiler checks your types first. / Harder: C and C++. You allocate and free memory yourself. / Hardest: Rust. Its borrow checker blocks code until ownership is right. / So start where errors name the line. Fix it, run it, climb. / Easy: no compile. Medium: types. Hard: memory and ownership. / Verdict: start with Python. That crash was never your fault.

## Similarity vs recent uploads
Recent Shorts #46-#53: #46 .env, #47 Git vs GitHub, #48/#49 private (pulled), #50 AWS vs Azure, #51 CI/CD, #52 Linux folders, #53 5 ways devs use AI (Oct 30 11:00). None is a language ranking or Top-N language overview. Closest older Shorts are single-language gotchas (#40 Python round, #43 JS vs Python sort), which are a different format. This one is a Top-N/ladder format with a violet lead palette and a verdict end card, not a 1/2-vote end card. Frame dHash (evidence/similarity_framehash.txt): frame0 77-92 bits and last frame 68-93 bits vs #46-#53 and #55, all far above the ~40 near-duplicate line. Not a duplicate.

```
# frame dHash (16x16=256 bits) Hamming distance, 54-neon-languages-easiest-to-hardest vs recent Shorts folders #46-#53 (+ each other); 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: frame0 91 | last 86
47-neon-git-vs-github: frame0 92 | last 81
48-neon-java-char-plus-char: frame0 89 | last 93
49-neon-tabs-vs-spaces: frame0 87 | last 79
50-neon-aws-vs-azure: frame0 90 | last 79
51-neon-cicd-plain-english: frame0 77 | last 68
52-neon-linux-folders-plain-english: frame0 82 | last 83
53-neon-5-ways-devs-use-ai: frame0 88 | last 79
55-neon-skills-hired-faster: frame0 82 | last 70
```

## Metadata
- Title: Programming Languages Ranked: Which to Learn First? (51 chars)
- Description: description.txt (grep '[<>]' = 0; Watch-next/Full-video link, Follow line, subscribe link, hashtags, comment question matching the on-screen hook and the Reel caption question; the video has no spoken question)
- Tags (14): programming languages ranked, easiest programming language, which programming language to learn first, best programming language for beginners, hardest programming language, learn to code, coding for beginners, python for beginners, javascript, c programming, rust programming, segmentation fault, programming language comparison, software engineer
- vidIQ: not checked this run. Keywords to check: programming languages ranked, easiest programming language, which programming language to learn first, best programming language for beginners, hardest programming language
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment: Picked the wrong first language? Comment the one you started with, one word: Python, JavaScript, Java, C, C++ or Rust. Bonus: did your first crash tell you the line number?
- Playlist: ByteCode Shorts: Coding Tips & Gotchas
- Related video: 5jl9tOtbHZU "JavaScript sort() Puts 10 Before 2. Python Doesn't. Here's Why.". Public Short (#43, scheduled 2026-10-26 11:00 PKT; public, title confirmed by YouTube oEmbed 2026-10-29). It is the only ByteCode video that compares two programming languages head to head, and the two it compares (JavaScript and Python) are the bottom rung of this ladder. A viewer choosing a first language gets a concrete JS-vs-Python difference next. The channel has no languages long video. Runner-ups: 58znTaYTDqE CPU vs GPU vs TPU vs NPU: Finally Know What Each Chip Does (public long video, the link fb-in used in the IG caption; tech expert called it a weak match because it is about hardware, not languages) and BA7OF6SRzf0 round(2.5) (Python-only gotcha, and gotchas are paused).
- Thumbnail: cover.png. Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-10-30 15:00 PKT (Studio dialog GMT-0700: Oct 30, 2026 03:00 (GMT-0700 Local Time, 24h); double-check the month is October)

## QC notes
- No blocking issues: sha match, 9:16 1080x1920 30fps, 49.7s (under 60s), loudness -14.6 LUFS / TP -1.5 dBFS, no black or frozen segments.
- Subscribe/Follow lines are the same as the live #53 description.txt (https://www.youtube.com/@bytecodemedia?sub_confirmation=1).
- tech expert Reel note: "confirm the Python tile line number (line 2 vs 3) matches across frames." The 0-3s frames show "Python: error names line 2" and the sandbox traceback says line 2, so it matches. Already approved, as-is repost.
- The video asks no spoken comment question (it ends on a verdict). The pinned comment builds on the on-screen hook question and the IG caption question instead of quoting a spoken CTA.
- fb-in linked 58znTaYTDqE in the IG caption. The YT Related video is 5jl9tOtbHZU on purpose, because it is the closer topic match.
