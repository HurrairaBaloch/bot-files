# REVIEW PACK: YouTube Short #72 (YouTube-first), 2026-11-07 PKT
Status: NOT UPLOADED. Waiting on tech expert APPROVE for this exact sha. Planned slot: 2026-11-09 11:00 PKT (picker (GMT+0500) Local Time).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/72-remotion-ssh-public-key-login/out/reel.mp4
- Also copied to: /workspace/youtube/bytecodemedia_yt/shorts_queue/72-remotion-ssh-public-key-login/reel.mp4 (same bytes)
- sha256: 657f9b004c8c188958c3d85dd1bc4846d97906711d1531872886f2106fe3364a
- formatId: **terminal** (Nov 7 redesign F3)
- themeId: network-teal
- ffprobe: 36.80s, 1080x1920 h264 60 fps + aac 48 kHz stereo
- Loudness (ebur128): -14.0 LUFS, true peak -1.5 dBFS, LRA 2.6 LU
- blackdetect (d=0.5 pix_th=0.10): none
- freezedetect (n=0.003 d=2): holds <=2.13s
- Official soft_max_hold_3s: WARN longest static stretch 4.25s from 8.00s (content-area scan). Freezedetect stays under 3s.
- Word match: 0.91. captions.srt from work/words.json.
- End card: ByteCode logo + SUBSCRIBE on network-teal.
- Pipeline ALL_GATES: **PASS**

## Format / frame-0 (mandatory redesign checks)
- Banned Cover.tsx icon-tile: **not used**. Cover = frame 0 of the terminal composition.
- Frame 0: full-width terminal with `ssh ada@prod` already typed; top caption "Password never leaves laptop". No struck/red-x hook.
- 180px feed: `frames/feed_180.png`
- Side-by-side vs #71: `frames/compare_180_vs_71.png` (editor/code-card sky vs dark terminal — not interchangeable)

## Key beats
- 0s: terminal prefilled `ssh ada@prod`
- 2.5s: Offering public key id_ed25519
- ~17s: packet diagram laptop -> ed25519 signature -> prod/authorized_keys (password strike is mid-body teaching with dark label, not the hook)
- ~23s: typing compare password-auth vs publickey
- ~29s: checklist recap
- ~31s: springwords "Keys or passwords?"
- last: logo + SUBSCRIBE

## Facts (RFC 4252 / 4253 / 8709 + OpenSSH)
- Public-key auth: client proves possession of private key by signing challenge data; private key is not sent.
- Server holds public key in authorized_keys and verifies the signature.
- Password auth still sends the password over the encrypted transport; public-key auth does not.
- Sample uses ed25519 (RFC 8709).

## Related
- For now: j757KujtgXM (JWT vs Session / security).
- **After SSH long goes Public Nov 9 18:00 PKT** (APPROVE 88 sha 494b29ef): switch Related on this Short to the SSH long video id.

## Metadata
- Title: How SSH Logs You In Without a Password
- Playlist: Linux & DevOps Basics
- Description: see description.txt (subscribe link only; no IG/FB)
- Tags: see tags.txt (15)
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment: see pinned_comment.txt
- Not made for kids. Altered content: No.

## Soft WARNs (non-blocking)
- soft_theme_differs_prev3: network-teal also used on older UUID short (not same-day / adjacent Nov 9 pair).
- soft_motion_set_differs_prev: ['springwords','typing'] matches #68 Port (not same day).
- soft_max_hold_3s: 4.25s from 8s (see above).

## Engine changes for formats
- New: `/workspace/scratch/yt_shorts_engine/src/Formats.tsx` (termfull + quiz)
- Updated: Patterns.tsx (Block union + cases), Reel.tsx (JetBrains Mono @font-face), yt_shorts_build.py (diagramAt/footerAt/strikePasswordAt + notes relativize)
- public/JetBrainsMono.ttf added
