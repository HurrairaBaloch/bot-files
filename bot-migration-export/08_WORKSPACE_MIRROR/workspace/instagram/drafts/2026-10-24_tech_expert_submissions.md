# 2026-10-24 tech expert submissions (ready to send; the prebuild executor does not send them — parent agent sends each to the tech expert agent)

## MESSAGE 1 — ig_10:00 (hold deadline ~09:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot ig_10:00 (Instagram only), scheduled 2026-10-24 10:00 PKT. NOT published; holding for your verdict.
- Title: NGINX explained in plain English: why users get connection refused
- Topic type: {Tech} Explained in Plain English (non-gotcha; both 10-23 Reels were gotchas)
- MP4: /workspace/instagram/reels/neon-nginx-plain-english/out/reel.mp4
- sha256: 40f46b622e7f1370526b9edf8c443f041443de04b172330fee2c356653fd5f0b
- Duration: 45.87s, 1080x1920 H.264/AAC 30fps
- Loudness: -14.7 LUFS integrated, true peak -1.4 dBFS. Black: none. Freezes >=2s: none.
- Gates (pipeline/gates/run_all.sh + neon_motion/gates_extra.py): ALL PASS — duration_35_55 PASS, first_frame_check PASS, tech_spelling PASS, empty_frame_check PASS, early_payoff_6s PASS, spoken_hook_problem_first PASS, viral_ok PASS, qa_pass PASS
- Evidence folder: /workspace/instagram/reels/neon-nginx-plain-english/evidence/ (EVIDENCE_PACK.json + README.md, required_ok true; frames t0.0s/t1.0s/t2.0s/t3.0s/t6.0s + every 4s + last; ffprobe.json; loudness_ebur128.txt; blackdetect.txt; freezedetect.txt; scene_cuts.txt; scene_timeline.txt; transcript.txt; hooks.txt; sandbox code + sandbox_code_run.txt; cover.png; caption_seo.txt; gates.json; sha256.txt)
- Cover: /workspace/instagram/reels/neon-nginx-plain-english/out/cover.png (NGINX / in plain English / own ':443 REFUSED' glow tile / SITE DOWN?!; no logos, no watermark)
- Style: neon_motion v3, green HTTP lead + orange, electro_drive_124bpm (IG 10-23 round(2.5) was cyan/pink + marimba_bounce). Opener = topic tile + demo terminal; terminal try-it; hotel front-desk analogy; request-flow diagram USERS -> NGINX -> STATIC | YOUR APP with chips 1/2/3; nginx.conf fix; 3-chip recap + question. Your 10-23 nits: lower half filled from frame 0 (CONNECTION REFUSED + APP ONLY ON :3000 tiles), scenes 5.5-11.9s. Mono text now renders with ligatures off.
- Frame 0: caption 'NGINX in PLAIN English', NGINX tile + 'SITE DOWN?', terminal '$ curl https://localhost' -> 'curl: (7) Failed to connect to localhost port 443: Could not connect to server' in red, CONNECTION REFUSED tile (shakes at 1.5s), APP ONLY ON :3000 tile. Spoken hook: 'Users open your site and get connection refused.' (8 words).
- Code check C1: PASS, curl 8.14.1 + Python 3.13.5 (sandbox/demo.sh, http.server stand-in app on :3000): curl https://localhost:443 -> 'curl: (7) Failed to connect to localhost port 443 after 0 ms: Could not connect to server' (curl -v: Connection refused); curl -I localhost:3000 -> HTTP/1.0 200 OK. On-screen line drops 'after 0 ms'. nginx could not be installed on the box (no root), so nginx.conf was not executed; directives (listen 443 ssl, server_name, ssl_certificate, ssl_certificate_key, proxy_pass) checked against nginx.org module docs. Static files need a root/location block (not in the snippet; the diagram states the capability only).
- Caption (IG conversational; file /workspace/instagram/reels/neon-nginx-plain-english/out/caption_seo.txt):
  NGINX in plain English: why users get "connection refused" on your site 🚪
  
  Real talk: your app usually listens on a port like 3000, but browsers knock on 443 for HTTPS. If nothing is listening there, curl gives you "Failed to connect... port 443".
  
  NGINX is the hotel front desk. It answers on 443, handles HTTPS, serves your images and CSS itself, and passes the rest to your app with proxy_pass.
  
  server {
    listen 443 ssl;
    location / { proxy_pass http://127.0.0.1:3000; }
  }
  (plus your ssl_certificate lines)
  
  Share this with the friend deploying their first app 🚀
  
  Which web server runs your projects right now? 👇
  
  #coding #programming #developer #softwareengineer #webdeveloper
  
  Full deep dive on YouTube: https://youtu.be/EQ4_VQ7Ktyc
- YT deep-dive URL: https://youtu.be/EQ4_VQ7Ktyc (keyword match: What Happens When You Type a URL — HTTPS/TLS; differs from both 10-23 links)
- AI voice: Kokoro af_heart 0.85 ('NGINX' voiced as 'engine-x') -> AI label on at publish.
Please reply APPROVE (with score) or the fixes needed, bound to sha256 40f46b622e7f1370526b9edf8c443f041443de04b172330fee2c356653fd5f0b.

## MESSAGE 2 — fb_10:30 (hold deadline ~10:20 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_10:30 (Facebook only), scheduled 2026-10-24 10:30 PKT. NOT published; holding for your verdict.
- Title: Monolith vs microservices: what happens when one feature crashes
- Topic type: tech comparison (non-gotcha)
- MP4: /workspace/instagram/reels/neon-monolith-vs-microservices/out/reel.mp4
- sha256: 2db76ebacaf55d3451a3c14bb4d9e3103e3c1b7cb59a8b9602c262e1c2300a39
- Duration: 49.17s, 1080x1920 H.264/AAC 30fps
- Loudness: -14.5 LUFS integrated, true peak -1.7 dBFS (limiter after loudnorm). Black: none. Freezes >=2s: none.
- Gates (pipeline/gates/run_all.sh + neon_motion/gates_extra.py): ALL PASS — duration_35_55 PASS, first_frame_check PASS, tech_spelling PASS, empty_frame_check PASS, early_payoff_6s PASS, spoken_hook_problem_first PASS, viral_ok PASS, qa_pass PASS
- Evidence folder: /workspace/instagram/reels/neon-monolith-vs-microservices/evidence/ (EVIDENCE_PACK.json + README.md, required_ok true; frames t0.0s/t1.0s/t2.0s/t3.0s/t6.0s + every 4s + last; ffprobe.json; loudness_ebur128.txt; blackdetect.txt; freezedetect.txt; scene_cuts.txt; scene_timeline.txt; transcript.txt; hooks.txt; sandbox code + sandbox_code_run.txt; cover.png; caption_seo.txt; gates.json; sha256.txt)
- Cover: /workspace/instagram/reels/neon-monolith-vs-microservices/out/cover.png (MONOLITH / vs microservices / own '1 CRASH / ALL DOWN' glow tile / WHICH FIRST?; no logos, no watermark)
- Style: neon_motion v3, violet + lime, bcm_upbeat_loop_112bpm (FB 10-23 JS vs Python sort was yellow/cyan + lofi_chill). Opener = comparison split windows; python3 demo.py try-it; one kitchen vs food-court stalls analogy; comparison/node diagram with chips 1/2/3; team-chat advice window; 3-chip recap + WHICH FIRST?. Your 10-23 nits: lower half filled from frame 0 (ALL DOWN! + SAME BUG, 2 DESIGNS), scenes 5.6-12.2s.
- Frame 0: caption 'MONOLITH vs MICROSERVICES', 'ONE CRASH, 2 RESULTS', monolith window reports: CRASH / checkout: DOWN / login: DOWN (red) next to microservices window reports: CRASH / checkout: OK / login: OK (green); ALL DOWN! red + shake at 1.5s; STILL UP green at 2.2s. Spoken hook: 'One crash in reports took checkout down too.' (8 words).
- Code check C1: PASS, Python 3.13.5 (sandbox/demo.py): monolith (1 process) -> /reports/crash FAILED, then /checkout FAILED, /login FAILED; microservices (3 processes) -> /reports/crash FAILED, /checkout 'checkout OK', /login 'login OK'. Crash simulated with os._exit(1). 'Monolith first, split later' is presented as common advice (e.g. Martin Fowler, MonolithFirst, 2015), not a rule; no stats or salaries.
- Caption (FB direct, question-based; file /workspace/instagram/reels/neon-monolith-vs-microservices/out/caption_seo.txt):
  Monolith vs microservices: what happens when one feature crashes?
  
  In a monolith, checkout, login and reports run in one process. If reports crashes the process, checkout goes down too.
  
  With microservices, each feature runs and deploys on its own, so a reports crash leaves checkout online. The cost: services talk over the network, so calls can fail and you need retries and monitoring.
  
  Common advice: start with a clean, modular monolith and split a service out when it needs its own scaling.
  
  Which would you ship first for a new app? Comment MONOLITH or MICRO 👇
  
  #coding #programming #developer #softwareengineer #tech
  
  Full deep dive on YouTube: https://youtu.be/0YzZpwNnViw
- YT deep-dive URL: https://youtu.be/0YzZpwNnViw (5 System Design Mistakes That Fail Interviews; set by hand as the system-design match; differs from today's IG link and both 10-23 links)
- AI voice: Kokoro af_heart 0.85 -> AI label on at publish.
Please reply APPROVE (with score) or the fixes needed, bound to sha256 2db76ebacaf55d3451a3c14bb4d9e3103e3c1b7cb59a8b9602c262e1c2300a39.
