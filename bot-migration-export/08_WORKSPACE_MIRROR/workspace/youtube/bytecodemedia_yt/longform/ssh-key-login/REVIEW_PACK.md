# REVIEW PACK: How SSH Really Logs You In, long video (planned Mon Nov 9 2026 18:00 PKT). NOT uploaded.

**Ask:** please reply with APPROVE.json (decision, score, sha256 = `494b29ef8358e751338aabadab25edc9bf1d4e513e2c4d5d68cf5840d5ff5a0c`) or REVISE notes by about **15:00 PKT Sun Nov 8**. Slot: **Mon Nov 9 2026, 18:00 PKT**.

- **mp4:** /workspace/youtube/bytecodemedia_yt/longform/ssh-key-login/video.mp4
- **sha256:** `494b29ef8358e751338aabadab25edc9bf1d4e513e2c4d5d68cf5840d5ff5a0c`
- **Duration:** 340.27 s = **5:40.3**, 1920x1080, 60 fps, h264 + AAC mono 192k
- **Thumbnail:** thumb.png (1280x720, vs layout: WHAT YOU THINK "password" struck, sent to server? vs WHAT REALLY HAPPENS key, only a signature; title HOW SSH LOGS YOU IN) + thumb_preview_168x94.png
- **Contact sheet:** contact_sheet.png (57 frames: hook 0 / 3 / 7.3 WRONG / 8 / 13.5, then every scene beat, plus end card 321 / 330 / 339.5). Single frames in frames/.
- **Source:** Remotion composition `SshLogin` at /workspace/research/smooth_ref/pilot/app/src/ssh/SshLogin.tsx (copy in this folder). Root.tsx got one import line and one Composition. MG.tsx not edited (MG_toolkit_ref.tsx copy).
- **Render:** 4 muted chunks (render/render.sh, --timeout 120000, no errors), concat -c copy, then muxed the voice (audio/vo_norm.wav).

## Palette (differs from the last two longs)
security-cream: #FFF8F1 cream paper + navy dot grid, navy #1E3A8A accent/keywords, teal #0F766E = Mira's laptop, gold #B45309 = keys and secrets, crimson #DC2626 = wrong / attacker, navy terminal cards #111C3D.
Previous: Port (Ye9S5SGgK88) dark slate #0E1726 + amber; UUID (TFPWzC7DbWU) light mint #F1F8F3 + emerald. Font Inter + JetBrains Mono, captions, smoothness, end card unchanged.

## ffprobe
```
codec_name=h264
width=1920
height=1080
r_frame_rate=60/1
duration=340.266667
bit_rate=1527855
codec_name=aac
sample_rate=48000
channels=1
r_frame_rate=0/0
duration=340.266000
bit_rate=191014
duration=340.266667
size=73640429
bit_rate=1731358
```

## ebur128 (final mp4)
```
[Parsed_ebur128_0 @ 0x7f83d4002f00] Summary:

  Integrated loudness:
    I:         -14.5 LUFS
    Threshold: -24.7 LUFS

  Loudness range:
    LRA:         2.6 LU
    Threshold: -34.7 LUFS
    LRA low:   -16.1 LUFS
    LRA high:  -13.5 LUFS

  True peak:
    Peak:       -1.4 dBFS
[out#0/null @ 0x555fc746ed80] video:0KiB audio:31900KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown
size=N/A time=00:05:40.26 bitrate=N/A speed= 371x
```
Voice: 2-pass loudnorm (ln1.json, target -13.1 so the result lands near -14 with TP -1.5) -> 48 kHz mono, muxed as AAC 192k. Final reads -14.5 LUFS, TP -1.4 dBFS.

## blackdetect (d=0.5, pix_th=0.05) + freezedetect (n=-60dB, d=3)
No events (detect.txt empty). Frame 0 already shows the terminal (typing `ssh mira@staging…`), both nodes and the chapter pill; no blank opening.

## Hold scan (content area, caption excluded)
```
hold_scan: video.mp4
method: ffmpeg crop=1920:900:0:150 (y150-1050, caption excluded), scale 240x112 gray, 60fps; frame counts as changed when >0.3% of pixels differ by >12/255 from the span's first frame
frames 20416, duration 340.27s
static spans > 2.0s:
count >2s: 0; count >3s: 0
MAX content hold: 1.50s at 5:27.08
```

## Overlap / safe-area check (contact sheet + frames/)
No chip or card overlaps found. Content stays within x140-1780, y180-920; caption top band y62-146 (x100-1540) and chapter pill x1560-1850 never touch content.
- Packet labels are clamped to the wire span (left-aligned at start, right-aligned at arrival), so they never slide over the laptop/server cards (f_0013.5, f_0157.0, f_0285.0).
- Hook 7.3 s: struck password label above the wire, WRONG under it (f_0007.3).
- Myth 48 s: three cards (neighbour / real server / fake server) 40 px gaps (f_0048.0).
- Keygen 98 s: counters 32 / 64, file cards, two chips at y860 (gap ~30 px) (f_0098.0).
- Auth keys 132 s: authorized_keys card x140-1240 vs permissions card x1290-1780; chips at y800 / y910 (f_0132.0).
- Challenge 162 s: signed-data card x140-1240 vs verify card x1290-1780 (f_0162.0).
- Session 196 s: 6-key grid inside one card; K-never-crossed label single line (f_0196.0).
- Not hidden 240 s: checklist card x140-1060 vs timing graph x1100-1780 (f_0240.0).
- Agent 273.5 s / 289 s: laptop card vs terminal; chips stacked y520 / y640, quote card y770 (f_0273.5, f_0289.0).

## Scene starts (s)
- hook: 0.30
- agenda: 14.14
- myth: 28.13
- keygen: 55.01
- authkeys: 98.96
- challenge: 133.56
- session: 171.57
- nothide: 215.91
- agent: 255.71
- recap: 290.23
- outro: 313.71
- end card: 319.77 (20.5 s, spoken subscribe line)

## Rules checklist
- Running scenario: Mira, cafe laptop, ShopLane staging box, ed25519 key, all scenes.
- Hook: "So SSH sent it secretly? Wrong." -> "Wrong." at 0:07.2, password packet struck + WRONG label by 0:07.5 (no struck icon card).
- Numbered 3-item "you'll know" card fully on screen by 0:15 (highlights at 0:17 / 0:20 / 0:24).
- One top caption, 4-6 words, revealed word by word from the aligned voice; keywords navy, warnings crimson. No bottom subtitles.
- Chapter pill (1-8) + progress bar; recap table (6 rows) with shine sweep on the key column, then "password on the wire" struck -> only proof.
- Code / terminal cards 3-6 lines, key line band, no scrolling.
- Concept motion: password packet vs signature packet; private key badge pinned on the laptop ("never moved"); public key line travelling into authorized_keys; permission rows flipping to 700 / 600; challenge request -> "okay, prove it" -> signature travels back -> verify check; copied signature rejected (7f3a… vs c91e…); Diffie-Hellman public values crossing while x, y and K stay put; six session keys popping per direction; encrypted tunnel as a dot-grid wave; checklist of what the cafe watcher still sees + self-drawing timing graph with tracing dot (irregular typing vs fixed 20 ms ticks with hollow fake packets); first-connect fingerprint prompt; agent countdown ring for -t 1h; forwarded agent request/return with root abuse. Toolkit used: typing terminal, spring pop-ins, self-drawing graph + tracing dot, rolling glowing counter (32 / 64 / 6), dot-grid wave, shine text.
- Runtime: narration mentions no runtime ("By the end of this video"), so nothing to mismatch.
- Mid-video ask at 3:31.8 (62% of runtime): "If SSH finally clicked for you, hit like and subscribe." End card with animated ByteCode logo + animated SUBSCRIBE button and both end-screen thumbnails (JWT thumb_H, Linux Folders).

## Voice
Kokoro af_heart, per-sentence synthesis (speed 0.89, hook 0.95 so "Wrong." lands before 0:08), word timings re-aligned per scene with faster-whisper (hook kept per-sentence). 836 words, 318.5 s of speech = about 157 wpm; with pauses about 155 wpm over the 5:20 before the end card.

## Transcript (timestamped)
[0:00] Mira logs into the ShopLane staging box from a cafe, with no password. So SSH sent it secretly? Wrong. Nothing secret leaves her laptop. The server only gets a signature, and that is enough to let her in.

[0:14] By the end of this video, you will know three things. One: what the key pair is, and where each half lives. Two: how the server checks Mira without ever seeing her secret. Three: what SSH encrypts, and what it still cannot hide.

[0:28] First, the myth. With password login, your password really does travel to the server. The SSH standard says the password sits in the packet as plain text, but the whole packet is encrypted by the transport layer. So the person next to Mira at the cafe cannot read it. But the server still receives it, and a fake server would receive it too. Key login removes that risk, because there is no shared secret to send at all.

[0:55] Mira makes her key pair once, with ssh-keygen -t ed25519. Newer versions pick Ed25519 even with no arguments. She gets two files. id_ed25519 is the private key. It stays on her laptop, locked with a passphrase. id_ed25519.pub is the public key, one short line that starts with ssh-ed25519. An Ed25519 public key is just 32 bytes, and every signature is 64 bytes. Anyone can see the public half. It can check a signature, but it can never make one.

[1:38] Next, the server has to know her public key. Mira runs ssh-copy-id, or an admin pastes that one line into the authorized_keys file, inside the .ssh folder of her user on the staging box. One line per key. Permissions matter here. If that file, the .ssh folder, or her home folder can be written by other users, sshd refuses to use it. So keep .ssh at 700, and the file at 600. Now the server holds a lock that only her key can open.

[2:13] Now the login itself. Mira's laptop says: I am mira, and I want to use this public key. The server finds that key in authorized_keys and says, okay, prove it. So the laptop signs a message with the private key. That message includes the session identifier, a unique value for this one connection, plus her user name and the key. Only the signature travels to the server. The server checks it with the public key it already has. It matches, so she is in. The private key never moved. And because every connection has a new session identifier, a signature copied from yesterday is useless today.

[2:51] But where did that session identifier come from? Rewind to the first second of the connection, before any login. The laptop and the server run a key exchange, in the Diffie-Hellman style. Each side picks a random secret, and they swap only public values. Both end up with the same shared secret, and it never crossed the wire. From it they derive six keys: an IV, an encryption key and an integrity key for each direction. The hash of the exchange becomes the session identifier. The server also signs that hash with its host key, so the laptop knows it reached the real staging box. From here on, every byte is encrypted, even her user name. If SSH finally clicked for you, hit like and subscribe.

[3:35] So what can someone on the cafe Wi-Fi still see? Her laptop's IP address, the server's address, and port 22. The version banner each side sends first, like SSH-2.0-OpenSSH. And the size and timing of packets. OpenSSH now sends keystrokes at fixed intervals, with fake packets, to blur the rhythm of her typing, but traffic patterns are never fully hidden. One more trap. The first time Mira connects, ssh shows the server fingerprint and asks yes or no. If she says yes to a fake server, encryption cannot save her. Check the fingerprint once, and known_hosts remembers it.

[4:15] Last piece, the passphrase. Typing it for every connection gets old, so ssh-agent keeps the unlocked key in memory. Mira runs ssh-add once, types her passphrase, and the agent signs each login for her. Add -t 1h, and the key drops out of the agent after one hour. Agent forwarding, ssh -A, lets a remote box ask her agent for signatures. The key itself still never leaves, but anyone with root on that box can use her agent while she is connected. So forward it only to machines you trust.

[4:50] Quick recap. The private key stays on the laptop, locked by a passphrase. The public key sits in authorized_keys. Login is a signature over this one session, checked with the public key. The key exchange builds the session keys, and the host key proves the server. IP, port and timing stay visible. And ssh-agent signs for you, without handing out the key.

[5:13] So next time ssh lets you straight in, you know the truth. No password crossed the wire, only proof. If you want the next deep dive, subscribe, so you never miss one.

## Sources (all fetched and read during this build)
RFC 4252, SSH Authentication Protocol (publickey method section 7, password method section 8): https://www.rfc-editor.org/rfc/rfc4252
RFC 4253, SSH Transport Layer Protocol (identification string 4.2, key exchange output 7.2, Diffie-Hellman exchange hash 8): https://www.rfc-editor.org/rfc/rfc4253
RFC 8709, Ed25519 and Ed448 public key algorithms for SSH: https://www.rfc-editor.org/rfc/rfc8709
OpenSSH ssh-keygen(1): https://man.openbsd.org/ssh-keygen.1
OpenSSH sshd(8), AUTHORIZED_KEYS FILE FORMAT and FILES: https://man.openbsd.org/sshd.8
OpenSSH ssh(1), host keys and known_hosts: https://man.openbsd.org/ssh.1
OpenSSH ssh-agent(1): https://man.openbsd.org/ssh-agent.1
OpenSSH ssh-add(1), -t life: https://man.openbsd.org/ssh-add.1
OpenSSH ssh_config(5), ForwardAgent and ObscureKeystrokeTiming: https://man.openbsd.org/ssh_config.5
ssh-copy-id(1): https://man7.org/linux/man-pages/man1/ssh-copy-id.1.html

On-screen quotes / facts and where they come from:
- RFC 4252 §8: "even though the cleartext password is transmitted in the packet, the entire packet is encrypted by the transport layer."
- RFC 4252 §7: publickey query (SSH_MSG_USERAUTH_PK_OK) then signature over session identifier, SSH_MSG_USERAUTH_REQUEST, user name, service, "publickey", TRUE, algorithm, public key.
- RFC 4253 §7.2: first exchange hash H = session identifier; six keys = IV / encryption / integrity, each direction ("A"…"F"). §8: H = hash(V_C ‖ V_S ‖ I_C ‖ I_S ‖ K_S ‖ e ‖ f ‖ K), server signs H with its host key. §4.2: identification string (banner) is sent before key exchange.
- RFC 8709: Ed25519 public key 32 octets, signature 64 octets, name "ssh-ed25519".
- ssh-keygen(1): no arguments -> Ed25519; key files ~/.ssh/id_ed25519 + .pub; passphrase; "Generating public/private ed25519 key pair." output.
- sshd(8): authorized_keys recommended user read/write, not accessible by others; if the file, ~/.ssh or home is writable by others sshd will not use it unless StrictModes no; ~/.ssh recommended rwx user only.
- ssh(1): known_hosts, first-connect fingerprint prompt; ssh_config(5) ObscureKeystrokeTiming default 20 ms with fake keystroke packets; ForwardAgent default no and the root/agent-socket caveat.
- ssh-agent(1): "Authentication passphrases and private keys never go over the network". ssh-add(1): -t life = maximum lifetime.
- IPs 203.0.113.24 / 198.51.100.7 are RFC 5737 documentation addresses; session ids 7f3a… / c91e… and key strings are illustrative, not captured from a real host.

## Metadata
- **Title:** How SSH Really Logs You In (No Password on the Wire)
- **Playlist:** Linux & DevOps Basics (no security playlist exists; jYN2qNkGYO0 and Ye9S5SGgK88 are there)
- **Settings:** Not made for kids. Altered content: No. Category Education, English, captions.srt (145 cues).
- **End screen:** End screen (from 5:20 to end, 20.5s): Video element 1 = j757KujtgXM (JWT vs Session: Why Logout Still Returns 200 OK) over top WATCH NEXT box; Video element 2 = jYN2qNkGYO0 (Linux Folders Finally Make Sense) over lower box; Subscribe element over/near the left SUBSCRIBE button.
- **Tags (15):** how ssh works, ssh key authentication, ssh keys explained, ssh-keygen ed25519, authorized_keys, ssh public key private key, ssh login without password, ssh-agent, ssh-add, ssh agent forwarding, known_hosts, ssh key exchange, diffie hellman, openssh, linux commands
- **Pinned comment:** Do you still log in to any server with a password, or is it keys everywhere now? And be honest: have you ever typed yes to a new host fingerprint without checking it?
- **Related-video switch after live (log old values):** #72 SSH Short (Nov 9 11:00; not built or uploaded at build time, id TBD). Optional: #61 zvW9ymy_h04 VPN (currently EQ4_VQ7Ktyc), only if you agree. Optional: #67 QwjzLk8taHo password-leaked (currently j757KujtgXM), judgement call.

### Description
```
Mira types ssh on a cafe laptop and lands on the ShopLane staging box with no password prompt. So did SSH quietly send her password? No. With key login, nothing secret ever leaves her laptop. The server only gets a signature, and that is enough.

In this video, ByteCode Media follows one real login from start to finish. We cover what password login actually sends (RFC 4252 says the password is in the packet, encrypted by the transport), how ssh-keygen -t ed25519 creates the private key id_ed25519 and the public key id_ed25519.pub (32-byte public key, 64-byte signatures), how ssh-copy-id and the authorized_keys file teach the server your key and why sshd refuses it when the file or folder is writable by others, how the publickey challenge works (the laptop signs the session identifier, user name and key, and the server checks it with the public key), how the Diffie-Hellman key exchange builds six session keys and how the host key and known_hosts prove the server, what SSH still does not hide (IP addresses, port 22, the version banner, packet sizes and timing), and how ssh-agent, ssh-add -t and agent forwarding with ssh -A really work.

CHAPTERS
0:00 Password myth struck: what SSH really sends
0:55 Key pair created: ssh-keygen -t ed25519
1:38 authorized_keys: teach the server your key
2:13 Challenge and signed reply
2:51 Session keys: the key exchange before login
3:35 What SSH does not hide
4:15 ssh-agent, passphrase and agent forwarding
4:50 Recap table

WHO THIS IS FOR
Developers, students and anyone who uses git over SSH, deploys to servers, or just wants to know what ssh actually does when it logs you in.

Sources:
RFC 4252, SSH Authentication Protocol (publickey method section 7, password method section 8): https://www.rfc-editor.org/rfc/rfc4252
RFC 4253, SSH Transport Layer Protocol (identification string 4.2, key exchange output 7.2, Diffie-Hellman exchange hash 8): https://www.rfc-editor.org/rfc/rfc4253
RFC 8709, Ed25519 and Ed448 public key algorithms for SSH: https://www.rfc-editor.org/rfc/rfc8709
OpenSSH ssh-keygen(1): https://man.openbsd.org/ssh-keygen.1
OpenSSH sshd(8), AUTHORIZED_KEYS FILE FORMAT and FILES: https://man.openbsd.org/sshd.8
OpenSSH ssh(1), host keys and known_hosts: https://man.openbsd.org/ssh.1
OpenSSH ssh-agent(1): https://man.openbsd.org/ssh-agent.1
OpenSSH ssh-add(1), -t life: https://man.openbsd.org/ssh-add.1
OpenSSH ssh_config(5), ForwardAgent and ObscureKeystrokeTiming: https://man.openbsd.org/ssh_config.5
ssh-copy-id(1): https://man7.org/linux/man-pages/man1/ssh-copy-id.1.html

Watch next, JWT vs Session authentication: https://youtu.be/j757KujtgXM
Linux folders finally make sense: https://youtu.be/jYN2qNkGYO0

Subscribe for more: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#ssh #linux #cybersecurity #devops #programming
```

### Chapters
```
0:00 Password myth struck: what SSH really sends
0:55 Key pair created: ssh-keygen -t ed25519
1:38 authorized_keys: teach the server your key
2:13 Challenge and signed reply
2:51 Session keys: the key exchange before login
3:35 What SSH does not hide
4:15 ssh-agent, passphrase and agent forwarding
4:50 Recap table
```
