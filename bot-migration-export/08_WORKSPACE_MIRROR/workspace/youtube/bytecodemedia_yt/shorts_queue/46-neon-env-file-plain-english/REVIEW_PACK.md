# REVIEW PACK — YouTube Short #46 (repost of approved IG Reel) — 2026-10-25
Status: STAGED, NOT UPLOADED. Waiting for tech expert APPROVE bound to the sha below.

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/46-neon-env-file-plain-english/reel.mp4
- sha256: 68628e3d5f5731fb169db11171a1508ab9b08644befa19767374dff6c2472fa5 (byte-identical to your APPROVE 86 for IG 2026-10-25 10:00, reels/neon-env-file-plain-english/out/APPROVE.json). As-is repost, metadata only, no re-cut.
- ffprobe: 50.43s, 1080x1920 H.264 30fps + AAC, 9:16
- Loudness (ebur128): -14.7 LUFS integrated, true peak -1.5 dBFS, LRA 1.9 LU
- blackdetect (d>=0.3s): none
- freezedetect (>=2s, n=0.003): none
- Scene cuts (scene>0.25): none (neon_motion animated builds, no hard cuts)
- fb-in gates: duration_35_55 PASS (50.4s), first_frame_check PASS, tech_spelling PASS, empty_frame_check PASS, early_payoff_6s PASS (1.5s), spoken_hook_problem_first PASS, viral_ok PASS, qa_pass PASS
- Evidence: evidence/ (sha256.txt, ffprobe.json, loudness_ebur128.txt, blackdetect.txt, freezedetect.txt, scene_cuts.txt)

## Key frames (frames/)
- 0s: 'NODE.JS .env BUG' title, terminal '$ node app.js -> API key: undefined' in red, 'API KEY = undefined' red tile, 'but .env is right there' pink chip
- 1s: same + .env window 'API_KEY=sk_test_123' (green)
- 2s/3s: same composition held while hook line plays
- last: 'Ever LEAKED a key?' + 'SAVE FOR YOUR NEXT APP', 'LEAKED A KEY?' / 'yes or no' chips, recap window '.env + --env-file + .gitignore'
- Contact sheet: frames/sheet.png (0s, 1s, 3s, last)

## Transcript (transcript.txt; captions.srt timed from narration clip timeline)
Your API key prints undefined in Node.js. / Run node app.js. It reads process.env and finds nothing. / Plain English: Node does not read your .env file by itself. / Think of .env as a sticky note. Nobody reads it out loud. / One: environment variables are settings that live outside your code. / Two: the .env file stores them as name equals value lines. / Three: something must load that file before your code runs. / Since Node 20.6, add the env-file flag. Now the key prints. / Then put .env in .gitignore, so keys never reach GitHub. / Settings outside code. Not auto-loaded. Load it, and gitignore it. / Save this for your next Node app. Ever leaked a key?
Keywords 'API key', 'undefined', 'Node.js' spoken in the first sentence (0-3.7s) and '.env' on screen from frame 0.
Fact check: node --env-file shipped in Node.js v20.6.0 (fb-in's script.json sources).

## Similarity vs recent uploads
Last 8 YT Shorts: #37 SQL COUNT(*), #39 Java Integer cache, #40 Python round(2.5), #41 Kafka, #42 API styles, #43 JS vs Python sort, #44 NGINX, #45 Monolith vs microservices (#42-#45 scheduled 10-25..10-28). No .env / environment-variable / Node config topic. Different topic type ({Tech} in Plain English with a Node bug) and yellow/pink palette vs #45. Not a duplicate.

## Metadata
- Title: Why Your API Key Is Undefined in Node.js (.env Explained) (57 chars)
- Alt titles: see title_candidates.txt
- Thumbnail: cover.png (fb-in's approved cover)
- Description: description.txt (no angle brackets; Related/Full video JWT vs Session https://youtu.be/j757KujtgXM; IG + FB follow links; subscribe link; comment question)
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Tags (15): env file, dotenv, node js env, process.env undefined, env file node js, node env file, environment variables, environment variables explained, api key, gitignore, node js tutorial, javascript, web development, programming, software engineer
- Pinned comment: Ever leaked an API key? One word in the comments: YES or NO.
- Related video: j757KujtgXM (JWT vs Session) | Playlist: Explained in Plain English
- Not made for kids, Altered content No, Science & Technology, English
- vidIQ: not checked this run (no browser step); will verify title/tags on vidIQ search results before upload
- Planned publish: 2026-10-29 10:00 PKT (next free daily slot)

Upload only after APPROVE bound to sha 68628e3d…2fa5.
