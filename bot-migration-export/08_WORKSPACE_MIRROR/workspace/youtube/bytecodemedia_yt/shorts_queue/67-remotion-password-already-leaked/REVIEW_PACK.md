# REVIEW PACK: YouTube Short #67 (as-is repost of approved fb-in Reel), 2026-11-04
Status: UPLOADED + SCHEDULED 2026-11-04 (see uploaded.json). YouTube metadata awaiting tech expert review. YouTube metadata is waiting for tech expert APPROVE/REVISE. Planned slot: 2026-11-07 11:00 PKT (picker (GMT+0500) Local Time).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/67-remotion-password-already-leaked/reel.mp4
- sha256: 0b75319115db8d4db22e9159501aaede396ec89d4380d8b72e1950758beddf80. Byte-identical to /workspace/instagram/reels/remotion-password-already-leaked/out/reel.mp4 (cmp exit 0). Matches out/APPROVE.json (tech expert APPROVE 88, 2026-11-03), PUBLISHED.json and the brief. See evidence/sha256.txt.
- Live: FB 2026-11-04 10:30 PKT, https://www.facebook.com/reel/2187459115522239/ (caption_verified true, not shared to IG).
- ffprobe: 41.80s, 1080x1920 h264 60 fps yuv420p + aac 48 kHz stereo
- Loudness (ebur128): -14.0 LUFS, true peak -1.4 dBFS, LRA 2.1 LU
- blackdetect (d=0.5 pix_th=0.10): none
- freezedetect (n=0.003 d=2): 1 hold: 7.50s for 2.90s. Under 3s. fb-in's soft gate says the longest static stretch is 2.75s from 7.50s, and tech expert's hold scan (rev2) says the max is 0.78s. It's the approved file, as-is.
- Scene cuts (scene>0.3): none
- Word match (fb-in words.json): 0.61. The captions are the rendered on-screen word captions; captions.srt is built from the same word timestamps.
- tech expert Reel note: "Rev2 verified: sha matches, bottom caption words hidden until spoken, my hold scan max 0.78s, matched-suffix dot added, layouts trimmed, HIBP 52,372,427 verified live Nov 3."
- Sources:
  - HIBP count: 52,372,427, read live by fb-in on 2026-11-03 at about 18:30 PKT. tech expert verified it in the Reel APPROVE ('HIBP 52,372,427 verified live Nov 3'). The figure stays attributed with that date. Re-checked 2026-11-04 12:59 PKT: GET https://api.pwnedpasswords.com/range/5BAA6 still returns suffix 1E4C9B93F3F0682250B6CF8331B7EE68FD8:52372427, unchanged.
  - SHA-1('password') = 5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8 (sha1sum on the box), so the on-screen '5BAA6' prefix is correct.
  - The k-anonymity range model (only the first 5 hash characters are sent; matching happens on the client) is documented at https://haveibeenpwned.com/API/v3#PwnedPasswords
  - The screen shows '52 million+' and the voice says 'over 52 million'. Both are consistent with 52,372,427.
  - No runnable code on screen, so C1 is N/A.

## Key frames (frames/; sheet.png = 0, 1, 3s, last)
- 0s: dark graphite canvas. Top caption 'Nobody uses password? Wrong'. A dark card with a key icon reads 'Nobody uses "password"', already struck through in red with a red x badge.
- 1s: same card. 'password' is lit yellow in the top caption. Word captions 'Think'.
- 2s/3s: the struck card fades. A green-check card 'Seen 52M+ times' appears with the note 'Have I Been Pwned' (payoff at 3.4s).
- last: shared ByteCode logo + SUBSCRIBED end card.
- On-screen labels (onscreen.json): Seen 52 million+ times / Never type it anywhere / Send only 5 characters / Compare the rest locally / Matched? Change it now / Check yours? Yes or no? / SHA-1 / 5BAA6 / password manager / two-factor

## Transcript (transcript.txt; captions.srt from fb-in word timestamps)
Think nobody still uses the password, password? Think again.
Have I Been Pwned has seen it in data breaches over 52 million times.
So is yours leaked? Never type it into a random site to find out.
The safe check: your device hashes it with SHA-1 and sends only the first 5 characters.
The site sends back every leaked hash with that start, and your device compares the rest locally.
If it matches, change it everywhere, use a password manager, and turn on two-factor.
Leaked passwords get tried first. Will you check yours? Yes or no?

## Similarity (evidence/similarity_framehash.txt)
```
# dHash 256-bit Hamming, #67 vs recent; <40 = near-duplicate
49-neon-tabs-vs-spaces frame0 83 | last 83
50-neon-aws-vs-azure frame0 93 | last 77
51-neon-cicd-plain-english frame0 95 | last 79
52-neon-linux-folders-plain-english frame0 88 | last 83
53-neon-5-ways-devs-use-ai frame0 79 | last 81
54-neon-languages-easiest-to-hardest frame0 96 | last 96
55-neon-skills-hired-faster frame0 91 | last 77
56-remotion-backend-one-map frame0 75 | last 74
57-remotion-junior-mid-senior frame0 68 | last 59
58-remotion-cs-concepts-map frame0 71 | last 29
59-remotion-cpu-gpu-tpu-npu frame0 61 | last 32
60-remotion-senior-code-rules frame0 60 | last 34
61-remotion-vpn-how-it-works frame0 57 | last 29
62-remotion-uuid-vs-autoincrement frame0 47 | last 3
63-remotion-hugging-face-plain-english frame0 47 | last 26
64-remotion-laptop-specs-coding frame0 51 | last 3
65-remotion-fastest-growing-tech-jobs frame0 57 | last 3
66-remotion-url-vs-uri-vs-urn frame0 68 | last 26
```
Frame 0 is 47 or more bits from all recent Shorts, so it isn't a near-duplicate. The closest are #62 and #63 at 47, then #64 at 51. The last frame is under 40 vs #58-#66 only because of the shared end card.

## Look vs neighbouring slots (theme colours from engine themes.json, deltaE76)
- Nov 6 11:00 #65 tech jobs (security-navy): bg dE 16.7 (under 20), min accent dE 35.7. Both are dark canvases. They share no hook template: #65 uses the MYTH stamp, #67 the struck key card.
- Nov 6 15:00 is open, held for a Nov 5 fb-in Reel (likely the Linux/terminal one). FLAG: if that slot stays empty, #67 will directly follow #65 on the channel and the dark-on-dark backgrounds will look alike (dE 16.7). Fill Nov 6 15:00 with a light or strongly tinted Reel, or move #67.
- Nov 5 11:00 #64 laptop specs (hardware-copper): bg dE 14.8 (under 20), but 3 slots away.
- Nov 5 15:00 #66 URL (web-coral): bg dE 86.4, min accent dE 60.1. It is 2-3 slots away and uses the same struck-card hook template. That's fine because they aren't adjacent.
- Nov 7 15:00: not planned yet. Avoid another dark-graphite, navy or copper theme there.
- fb-in's soft theme gate (evidence/theme_diff.json) warned graphite vs network-teal (#62, bg dE 13.3) and copper (#64, bg dE 14.8). #62 is Nov 4 11:00, 5 slots away.

## Metadata
- Title: Is Your Password Already Leaked? Check It the Safe Way (54 chars)
```
90 | Is Your Password Already Leaked? Check It the Safe Way | search phrase "password leaked" in the first 40 chars, curiosity question, honest: the video shows the safe check
87 | 'password' Was Leaked 52 Million Times. Is Yours? | number hook from the payoff card, but the quote marks look odd in feed
84 | How to Check If Your Password Was Leaked (Safely) | pure search phrase, flatter
80 | Have I Been Pwned Explained: The 5-Character Trick | brand keyword, narrower audience
```
- Description (0 angle brackets):
```
Is your password already leaked? Think nobody still uses "password"? Have I Been Pwned has seen it in data breaches 52,372,427 times (Pwned Passwords count, verified 3 Nov 2026).
Never type your password into a random site to find out. The safe check uses k-anonymity:
1. Your device hashes the password with SHA-1.
2. It sends only the first 5 characters of that hash.
3. The site sends back every leaked hash that starts with those 5 characters, and your device compares the rest locally. Neither your password nor its full hash leaves your device.
If it matches: change it everywhere, use a password manager, and turn on two-factor. Leaked passwords get tried first.
Source: https://haveibeenpwned.com/API/v3#PwnedPasswords

Watch next: JWT vs Session Authentication: Why Logout Still Returns 200 OK: https://youtu.be/j757KujtgXM

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Will you check yours? Yes or no? Comment one word.
```
- Tags (15, 259 chars): password leaked, check if password leaked, have i been pwned, pwned passwords, password security, data breach, cybersecurity, k-anonymity, sha-1, password manager, two-factor authentication, cyber security for beginners, coding, programming, software engineer
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment (post once public): "password" has shown up in data breaches 52,372,427 times (Have I Been Pwned, verified 3 Nov 2026). The safe check sends only the first 5 characters of its SHA-1 hash. Will you check yours? Yes or no? Comment one word. How logins stay secure: https://youtu.be/j757KujtgXM
- Comment question: Will you check yours? Yes or no? Comment one word. It matches the spoken end line 'Will you check yours? Yes or no?' and the final top caption 'Check yours? Yes or no?'.
- Playlist: ByteCode Shorts: Coding Tips & Gotchas. There is no security playlist. The earlier security Short #03 (SQL injection login) used this one. System Design & Backend, Explained is the alternative if tech expert prefers grouping it with auth.
- Related video: j757KujtgXM (JWT vs Session long video). Public (oEmbed 200, title and author ByteCode Media confirmed 2026-11-04 12:57 PKT). It is the only long video on the channel about authentication/login security, fb-in's approved FB caption already links it as the deep dive, and the earlier security-flavoured Short #46 (.env / API keys) also pointed at it. No password or breach long video exists. Runner-up: NS1a8GLcyao "Vibe Coding Bugs: 5 Mistakes AI Agents Ship to Prod" (covers missing auth checks and plain-text passwords in logs, but its focus is AI coding agents).
- Thumbnail: cover.png (fb-in approved). Not made for kids. Altered content: No. Science & Technology, English.
- Slot: 2026-11-07 11:00 PKT
