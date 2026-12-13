# REVIEW PACK — YouTube Short #53 (as-is repost of approved fb-in Reel) — 2026-10-28
Status: STAGED, NOT UPLOADED. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 86, 2026-10-28 fb_10:30). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/53-neon-5-ways-devs-use-ai/reel.mp4
- sha256: 852d4f7c8561d5a20a338de8b772dd3a59210746b9f7edb7aef2a511e5178a6c (copied byte-identical from /workspace/instagram/reels/neon-5-ways-devs-use-ai/out/reel.mp4; sha256 re-verified after copy, cmp exit 0; matches out/APPROVE.json; metadata-only repost, no re-cut)
- Not staged to upload_tmp or the store yet (this run builds the folder only)
- Source Reel: FB 2026-10-28 10:30 PKT (fb-in slot fb_10:30), https://www.facebook.com/reel/122129742591472126
- ffprobe (evidence/ffprobe.json): 46.90s, 1080x1920 H264 30fps yuv420p + AAC 48000 Hz 1ch, 9:16
- Loudness (ebur128, evidence/loudness_ebur128.txt): -14.8 LUFS integrated, true peak -1.6 dBFS, LRA 1.8 LU
- blackdetect: no black segments >=0.5s (blackdetect d=0.5 pix_th=0.10)
- freezedetect: no freezes >=2s (freezedetect n=0.003 d=2)
- Scene cuts: scene changes (ffmpeg scene>0.3): (none; animated builds, same as #51)
- fb-in gates: all PASS (duration 46.9s, first frame, spelling, empty frame, early payoff 1.5s, spoken hook (4 words), viral_ok, qa_pass)
- Facts: see evidence/sources.txt (MDN anchors; no usage stats claimed) and evidence/code_run_output.txt (real Node v20.19.2 output for both regexes)

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: 'AI regex BUG' title; AI chat window 'regex for a 5-digit ZIP?' -> 'Sure: /\d{5}/', node line /\d{5}/.test("123456") -> red 'true'; red '6 DIGITS PASSED' tile; green 'CHECK IT: run a test'; '5 ways devs use AI daily'. Topic and payoff visible at 0s.
- 1s: same composition held (hook line playing, 6 DIGITS PASSED shake)
- 2s: same plus '+ the check for each' tile
- 3s: same as 2s (hook ends 3.72s)
- last: 'Your ANSWER?', 'DO YOU USE AI DAILY?', 1 daily / 2 not yet tiles, 'type 1 or 2 below', 'send this to a dev friend who uses AI'

## Transcript (transcript.txt; captions.srt timed from fb-in scene_timeline; whisper not installed on the box, so the Reel's script transcript is reused)
AI wrote this regex. It accepts six digits. / Run it: 123456 passes. Add ^ and $, and it fails. / AI is a fast intern. Great drafts, but you check the work. / One: explain an error. Then reproduce the fix yourself. / Two: write tests. Check each test can actually fail. / Quick vote: type 1 if you use AI daily, 2 if not yet. / Three: read unfamiliar code. Then run it with real input. / Four: draft docs. Check every command in them runs. / Five: regex and SQL. Test them on edge cases first. / Ask AI. Check the answer. Run it before you ship. / So, type 1 if you use AI daily, or 2 if not yet.

## Similarity vs recent uploads
Recent Shorts: #42 Every API style, #44 NGINX, #45 Monolith vs Microservices, #46 .env, #47 Git vs GitHub, #50 AWS vs Azure, #51 CI/CD, #52 Linux folders (Oct 29 15:00); #48/#49 private (pulled). Older AI Shorts (#12 prompt injection, #15 structured outputs, #19 slopsquatting, #21 reasoning tokens, #22 fine-tune vs RAG, #28 Claude/Cursor teaser) are about one AI concept each; none covers everyday developer AI workflows. AI-tools / Top-N format; pink lead palette. Frame dHash (evidence/similarity_framehash.txt): frame0 70-97 bits vs #39-#52. Last frame vs #50 AWS vs Azure = 36 bits (same 1-or-2 vote end-card template, different question, labels and colours); everything else 44-86. Not a duplicate. TOPIC_BANK rank 2, marked USED (approved 2026-10-28 FB).

```
# frame dHash (16x16=256 bits) Hamming distance, 53-neon-5-ways-devs-use-ai vs recent Shorts folders #39-#51 (+ each other); 0 = identical, under ~40 = near-duplicate
39-reel-java-integer-cache-128: frame0 None | last 86
42-neon-every-api-style-explained: frame0 70 | last 68
46-neon-env-file-plain-english: frame0 87 | last 83
47-neon-git-vs-github: frame0 86 | last 66
48-neon-java-char-plus-char: frame0 97 | last 74
49-neon-tabs-vs-spaces: frame0 83 | last 44
50-neon-aws-vs-azure: frame0 70 | last 36
51-neon-cicd-plain-english: frame0 85 | last 51
52-neon-linux-folders-plain-english: frame0 72 | last 66
```

## Metadata
- Title: How Developers Use AI for Coding (and Catch Its Bugs) (53 chars)
- Description: description.txt (grep '[<>]' = 0; Watch-next/Full-video link, Follow line, subscribe link, hashtags, comment question matching spoken CTA)
- Tags (15): how developers use ai, ai for coding, how to use ai for coding, ai for developers, ai coding, ai coding tips, ai coding assistant, ai generated code, ai pair programming, developer productivity, code review, software testing, javascript regex, regex, software engineer
- vidIQ: not checked this run. Keywords to check: how developers use ai, ai for coding, how to use ai for coding, ai coding tips, ai for developers, ai coding assistant
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment: Do you use AI every day for coding? Type 1 if you use AI daily, 2 if not yet. If you typed 1: which of the 5 ways do you use most?
- Playlist: AI for Developers: LLMs, RAG & Agents
- Related video: t_uXaF6orNk "How to Use AI as a Developer: 7 Senior Dev Rules". Public long video (published 9 Oct 2026). Direct topic match: both are about how working developers use AI and verify its output. fb-in used the same link in the FB caption (oEmbed title checked 2026-10-28), and TOPIC_BANK flags it as the perfect YT link for this topic. Runners-up: NS1a8GLcyao Vibe Coding Bugs: 5 Mistakes AI Agents Ship to Prod (AI-made bugs, public), EpeMZ5GYpXI MCP Server Tutorial, 52Esovl-QW4 How ChatGPT Works.
- Thumbnail: cover.png. Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-10-30 11:00 PKT (Studio dialog GMT-0700: Oct 29, 2026 23:00 (GMT-0700 Local Time, 24h); double-check the month is October)

## QC notes
- Cover (fb-in approved): 'AI DAILY / 5 ways devs use it / 5 WAYS +1 CHECK / CHECK IT!'. Matches the content.
- No blocking issues: sha match, 9:16 1080x1920 30fps, 46.9s (under 60s), loudness -14.8 LUFS / TP -1.6 dBFS, no black or frozen segments.
- Subscribe link uses the channel-ID form https://www.youtube.com/@bytecodemedia?sub_confirmation=1 (as instructed for this run); #50/#51 used https://www.youtube.com/@bytecodemedia?sub_confirmation=1. Same channel (UC74zWBZ8H5__TjldDfBUqjQ, STUDIO_PLAN.md).
- End card uses the same 1-or-2 vote template as #50 AWS vs Azure (frame dHash 36 bits on the last frame only). Different question, labels and colours; #50 posts Oct 28, #53 Oct 30. Minor, not a duplicate, but two 1/2-vote endings within 3 days.
- The vote question is asked twice (21.3s and 46.9s). The description and pinned comment use that exact question.
