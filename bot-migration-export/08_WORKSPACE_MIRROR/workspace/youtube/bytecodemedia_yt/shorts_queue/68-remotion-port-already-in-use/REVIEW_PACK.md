# REVIEW PACK: YouTube Short #68 (as-is repost of approved fb-in Reel), 2026-11-05
Status: NOT UPLOADED. YouTube metadata is waiting for tech expert APPROVE/REVISE. Planned slot: 2026-11-06 15:00 PKT (picker (GMT+0500) Local Time).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/68-remotion-port-already-in-use/reel.mp4
- sha256: 1f5a10866c50dfb8eff9df66cd844b58991089f01ceee08fd1b712d28b2a8e21. Byte-identical to /workspace/instagram/reels/remotion-port-already-in-use/out/reel.mp4 (cmp exit 0). Matches out/APPROVE.json (tech expert APPROVE 89, 2026-11-04), PUBLISHED.json and the brief. See evidence/sha256.txt.
- Live: IG 2026-11-05 10:00 PKT, https://www.instagram.com/bytecodemedia/reel/DfWOwECBVmj/ (published_at 10:00:02 PKT, caption_verified true, not shared to FB).
- ffprobe: 52.10s, 1080x1920 h264 60 fps yuv420p + aac 48 kHz stereo
- Loudness (ebur128): -14.0 LUFS, true peak -1.4 dBFS, LRA 2.4 LU
- blackdetect (d=0.5 pix_th=0.10): none
- freezedetect (n=0.003 d=2): 2 holds: 40.65s for 2.35s and 48.02s for 2.23s. Both under 3s (the second is the closing 'Ever hit it? Yes or no?' card before the end card at 50.24s). fb-in's soft gate says the longest static stretch is 3.00s from 0.00s (the struck hook card while the voice runs), and tech expert's hold scan says the max is 1.33s. It's the approved file, as-is.
- Scene cuts (scene>0.3): none
- Word match (fb-in words.json): 0.90. The captions are the rendered on-screen word captions; captions.srt is built from the same word timestamps.
- tech expert Reel note: "sha verified; my hold scan max 1.33s; bottom caption words appear only when spoken (frame-checked 2.8-4.4s, 15.5-17.1s); ss/lsof output realistic (lsof shows :http without -P, correct); sudo explained correctly; fix leads with systemctl stop. Becomes YT Short Nov 6 15:00 with Related jYN2qNkGYO0."
- Sources and code:
  - ss filter syntax and flags (-l listening, -t TCP, -n numeric, -p process): ss(8) man page https://man7.org/linux/man-pages/man8/ss.8.html
  - Sandbox (evidence/code_run_output.txt, box 2026-11-05 PKT): started python3 -m http.server 8080, a second bind to :8080 failed with OSError 98 'Address already in use' (EADDRINUSE), `ss -ltnp 'sport = :8080'` showed LISTEN 0.0.0.0:8080 users:(("python3",pid=...,fd=3)), and after stopping the holder the same ss line was empty. Port 8080 was used instead of 80 so no root was needed; the command shape is identical to the on-screen one.
  - The on-screen ss output 'LISTEN 0 511 *:80 users:(("apache2",pid=812,fd=4))' is an illustrative apache2 line (511 is Apache's default listen backlog). The lsof line 'TCP *:http (LISTEN)' is correct without -P (lsof shows service names). tech expert checked both in the Reel APPROVE.
  - lsof is not installed on the box, so the lsof line was not run here (tech expert confirmed the output format in the Reel APPROVE).
  - C1: the commands are runnable, and the sandbox output matches the on-screen shape.

## Key frames (frames/; sheet.png = 0, 1, 3s, last)
- 0s: light terminal-green canvas. Top caption 'Address already in use? Don't reboot'. A white card with a terminal icon reads 'Reboot the Linux server', already struck through in red with a red x badge.
- 1s: same card. 'already in' is lit green in the top caption. Word captions 'Your server won't'.
- 2s/3s: same struck card, word captions 'Address already in use.'. The card swaps to the green 'Find who holds :80' card at about 3.4-3.9s (gate payoff 3.4s).
- last: shared ByteCode logo + SUBSCRIBED end card.
- On-screen labels (onscreen.json): Address already in use? Don't reboot / Reboot the Linux server / Find who holds :80 / Something is already listening / One command: ss -ltnp / sudo ss -ltnp 'sport = :80' / Four flags, four jobs / -l listening only / -t TCP sockets / -n numeric ports / -p show the process / Root sees every process / apache2 is holding :80 / LISTEN 0 511 *:80 / sudo systemctl stop apache2 / # or run your app on :8080 / sudo lsof -i :80 / TCP *:http (LISTEN) / Find the listener first / Or move your app to :8080

## Transcript (transcript.txt; captions.srt from fb-in word timestamps)
Your server won't start. Address already in use. Don't reboot.
Another program is already listening on that port. One command finds it.
Run sudo ss -ltnp, filtered to port 80.
L means listening, T means TCP, N keeps port numbers, and P shows the process.
Why sudo? Without root, it only shows your own processes. Other users' stay hidden.
There it is: apache2 is holding port 80.
Fix it: stop that service with sudo systemctl stop apache2, or move your app to another port.
No ss? sudo lsof -i :80 works too.
Port in use means someone is already listening. Find them first. Ever hit this? Yes or no?

## Similarity (evidence/similarity_framehash.txt)
```
# dHash 256-bit Hamming, #68 vs recent (#49-#67 incl. #64 Qz4lGJZ0vIw and #65 Ke4oiNdXfew, + the other Nov 5 fb-in Short); <40 = near-duplicate
49-neon-tabs-vs-spaces frame0 83 | last 87
50-neon-aws-vs-azure frame0 94 | last 81
51-neon-cicd-plain-english frame0 101 | last 82
52-neon-linux-folders-plain-english frame0 86 | last 83
53-neon-5-ways-devs-use-ai frame0 100 | last 85
54-neon-languages-easiest-to-hardest frame0 102 | last 98
55-neon-skills-hired-faster frame0 102 | last 84
56-remotion-backend-one-map frame0 75 | last 65
57-remotion-junior-mid-senior frame0 75 | last 54
58-remotion-cs-concepts-map frame0 66 | last 13
59-remotion-cpu-gpu-tpu-npu frame0 62 | last 12
60-remotion-senior-code-rules frame0 53 | last 16
61-remotion-vpn-how-it-works frame0 50 | last 10
62-remotion-uuid-vs-autoincrement frame0 72 | last 23
63-remotion-hugging-face-plain-english frame0 74 | last 20
64-remotion-laptop-specs-coding frame0 66 | last 22
65-remotion-fastest-growing-tech-jobs frame0 82 | last 24
66-remotion-url-vs-uri-vs-urn frame0 44 | last 9
67-remotion-password-already-leaked frame0 79 | last 22
69-remotion-ai-engineer-path-2026 frame0 79 | last 20
```
Frame 0 is 44 or more bits from every recent Short, so it isn't a near-duplicate. The closest is #66 URL at 44 (same struck-card layout, different colours), then #61 at 50 and #60 at 53. The last frame is under 40 vs #58-#67 and #69 only because of the shared end card.

## Look vs neighbouring slots (theme colours from engine themes.json, deltaE76)
- Nov 6 11:00 #65 Ke4oiNdXfew tech jobs (security-navy, dark): bg dE 91.9, min accent dE 49.8. Light green vs dark navy, clearly different. Hook template also differs: #65 uses the MYTH stamp, #68 the struck icon card.
- Nov 7 11:00 #67 QwjzLk8taHo password (code-graphite, dark): bg dE 85.4, min accent dE 50.2. Clearly different colours. This fills the light/tinted slot tech expert asked for between #65 navy and #67 graphite.
- Nov 5 15:00 #66 URL vs URI (web-coral, light): bg dE 24.7, min accent dE 23.1. Both are light canvases, and both use the struck-card hook. It is 2 slots earlier (not adjacent), with #65 navy in between.
- FLAG (template, not colour): #68 (Nov 6 15:00), #67 (Nov 7 11:00) and #69 (Nov 7 15:00) all open on the same struck icon card + red x. That is 3 consecutive struck-card hooks on the channel, and #61/#62/#63/#66 also used it. The colours all differ (dE 85.4 and 38.0), and the Reels are approved as-is, so the only lever is the schedule.
- fb-in's soft theme gate (evidence/theme_diff.json) warned terminal-green vs remotion-senior-code-rules (bg dE 19.6, accent dE 13.2). On YouTube that is #60 (Nov 2 11:00), 9 slots away.

## Metadata
- Title: Port Already in Use? Find What's Holding It in 1 Command (56 chars)
```
90 | Port Already in Use? Find What's Holding It in 1 Command | search phrase "port already in use" first, curiosity question, number; honest: one ss command finds the holder
87 | Address Already in Use? Don't Reboot, Run This | exact error text + the on-screen hook line, but "Run This" is vaguer
85 | Port 80 Already in Use? One Linux Command Finds It | adds Linux keyword, but port 80 narrows it for people hitting 3000/8080
80 | ss -ltnp Explained: Who Is Holding Your Port? | command keyword, narrower audience
```
- Description (0 angle brackets):
```
Port already in use? "Address already in use" (EADDRINUSE) means another program is already listening on that port. Don't reboot the server: one Linux command shows who is holding it.
sudo ss -ltnp 'sport = :80'
-l listening sockets, -t TCP, -n numeric ports, -p the process that owns the socket.
Why sudo? Without root, ss only shows processes you own. Other users' processes stay hidden.
Found apache2 on port 80? Stop it with sudo systemctl stop apache2, or run your app on another port (like 8080). No ss? sudo lsof -i :80 does the same job.
Source: https://man7.org/linux/man-pages/man8/ss.8.html

Watch next: Linux Folders Finally Make Sense: What /etc, /bin, /home and /var Actually Hold: https://youtu.be/jYN2qNkGYO0

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Ever hit this? Yes or no? Comment one word.
```
- Tags (15, 245 chars): port already in use, address already in use, eaddrinuse, linux port in use, find process using port, ss command linux, ss -ltnp, lsof port, kill process on port, systemctl stop, linux for beginners, devops, coding, programming, software engineer
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment (post once public): Port already in use? sudo ss -ltnp 'sport = :80' (swap 80 for your port) shows which process holds it. Then stop that service or move your app to another port. Ever hit this? Yes or no? Comment one word. Linux folders explained: https://youtu.be/jYN2qNkGYO0
- Comment question: Ever hit this? Yes or no? Comment one word. It matches the spoken end line 'Ever hit this? Yes or no?' and the final spring words 'Ever hit it? Yes or no?'.
- Playlist: Linux & DevOps Basics. 'Linux & DevOps Basics' was created with the Linux long video on 2026-11-02 (docs/upload_log.md: 'Playlist Linux & DevOps Basics (new)', confirmed attached on 11-03). It is not listed in playlists.md, which still shows the original 5 playlists from 09-27. The alternative is System Design & Backend, Explained, which the earlier Linux Short #52 used.
- Related video: jYN2qNkGYO0 (Linux Folders Finally Make Sense: What /etc, /bin, /home and /var Actually Hold)
  - Why: Linux long video, public since 2026-11-03 16:00 PKT (go-live check logged in docs/upload_log.md). fb-in's approved IG caption already links it as the deep dive, the Reel APPROVE says 'Becomes YT Short Nov 6 15:00 with Related jYN2qNkGYO0', and the standing rule says a Linux/terminal Reel from Nov 5 points its Related at it.
- Thumbnail: cover.png (fb-in approved). Not made for kids. Altered content: No. Science & Technology, English.
- Slot: 2026-11-06 15:00 PKT. Studio: picker (GMT+0500) Local Time, 15:00; read zone label before saving.
- vidIQ: not checked (no browser for this build).
