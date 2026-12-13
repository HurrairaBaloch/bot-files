# REVIEW PACK — YouTube Short #51 (as-is repost of approved fb-in Reel) — 2026-10-27
Status: STAGED, NOT UPLOADED. Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 86, ig_2026-10-27_10:00).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/51-neon-cicd-plain-english/reel.mp4
- Staged: /workspace/youtube/bytecodemedia_yt/upload_tmp/cicd_short.mp4 | Store copy: /cursor/stores/store-c142bea7-8ac6-4906-a03f-baea4a84b247/queued/cicd_short.mp4
- sha256: c7c7986b16fa8d7e7628fbc6fc3ce427335f663613bf93be11d5724790836345 (all 3 copies re-verified against out/APPROVE.json 2026-10-27; byte-identical, metadata-only repost)
- Source Reel: IG 2026-10-27 10:00 PKT (fb-in slot ig_10:00)
- ffprobe: 47.10s, 1080x1920 H.264 30fps + AAC, 9:16
- Loudness (ebur128): -14.7 LUFS integrated, true peak -1.5 dBFS, LRA 1.6 LU
- blackdetect / freezedetect (fb-in evidence): no black >=0.5s, no freezes >=2s; scene cuts: none (animated builds)
- fb-in gates: all PASS (duration, first frame, spelling, empty frame, early payoff 1.5s, spoken hook, viral_ok, qa_pass)
- Facts: see evidence/sources.txt and evidence/code_run_output.txt (real CLI / unittest output on screen)

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: 'CI/CD in plain English' title; browser card github.com / shop / actions, CI #42 'add discount code': build PASS, test FAIL (red), deploy SKIP, red 'AssertionError: 20 != 10'; red 'DEPLOY BLOCKED' tile; 'nobody pressed deploy' / 'a robot checked it' tiles. Topic named at 0s, payoff visible at 0s.
- 1s: same composition held (hook line playing, DEPLOY BLOCKED shake)
- 2s: same composition held
- 3s: same opener plus 'one bad commit never reaches users' (hook ends 3.08s)
- last: 'Got CI YET?', 'DOES YOUR PROJECT HAVE CI?', YES / NO tiles, 'comment one word', 'send this to a friend who deploys by hand'

## Transcript (transcript.txt; captions.srt timed from fb-in scene_timeline)
A red X just stopped your code from going live. / You pushed one commit. A robot ran the tests. One failed. / That robot is CI: every change gets tested automatically. / Think of a bakery belt. Every cake is tasted before the shelf. / One: you push. Two: a fresh machine builds your code. / Three: tests run. One failure stops the line right here. / Four: deploy. Only green code ships. That part is CD. / The robot is one file. GitHub Actions runs it on every push. / Fix the bug, push again. All green, and it ships. / Push, test, ship. Red stops the line. Green goes live. / Does your project have CI yet? Comment yes or no.

## Similarity vs recent uploads
Recent Shorts: #42 Every API style, #44 NGINX, #45 Monolith vs Microservices, #46 .env, #47 Git vs GitHub (Oct 28 11:00). #47 is adjacent (git push) but a different concept (version control vs automated test/deploy pipeline). No CI/CD, testing-pipeline or GitHub Actions topic on the channel. Plain-English format like #41/#44/#46; lime/green/violet palette. Not a duplicate. TOPIC_BANK lists CI/CD as an Oct 27 approved topic (replaced Kubernetes, which is USED).

## Metadata
- Title: CI/CD Explained: How Code Ships Without Pressing Deploy (55 chars)
- Description: description.txt (grep '[<>]' = 0; subscribe link, Follow line, hashtags, comment question matching spoken CTA)
- Tags (15): ci/cd, ci cd explained, what is ci cd, ci cd pipeline, continuous integration, continuous delivery, continuous deployment, github actions, github actions tutorial, devops, devops for beginners, automated testing, software testing, git push, software engineer
- vidIQ keywords to check: ci cd explained, what is ci cd, ci cd pipeline, github actions tutorial, devops for beginners, continuous integration
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment: Does your project have CI yet? Comment YES or NO. If yes, which tool runs it: GitHub Actions, GitLab CI, Jenkins or something else?
- Playlist: System Design & Backend, Explained
- Related video: NS1a8GLcyao "Vibe Coding Bugs: 5 Mistakes AI Agents Ship to Prod". Public long video. CI/CD's whole point is stopping a bad commit before it reaches production; this is the only public ByteCode video about bugs shipping to prod, so it is the closest on-topic public pick today. Better pick once public: NlDQ3zAqyzw Git vs GitHub (CI starts on git push to GitHub; GitHub Actions runs there). It goes public Oct 28 11:00 PKT, before this Short's Oct 29 11:00 slot, so swap the Related video to NlDQ3zAqyzw any time after Oct 28 11:00 PKT. Runner-up today: tog0huZnOUw Docker vs VM (deployment infra, not CI).
- Thumbnail: cover.png. Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-10-29 11:00 PKT (Studio dialog GMT-0700: Oct 28, 2026 23:00 (GMT-0700 Local Time, 24h); double-check the month is October)
