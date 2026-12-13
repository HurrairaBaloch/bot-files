# REVIEW PACK — YouTube Short #61 (as-is repost of approved fb-in Reel) — 2026-11-01
Status: STAGED (upload follows in this run; see UPLOADED.txt). Upload only if sha256 matches REEL_APPROVE.json (copy of fb-in out/APPROVE.json, tech expert APPROVE 87, 2026-11-01 fb_10:30). YouTube metadata in this pack has not been reviewed by tech expert yet (APPROVE.json yt_metadata_review = PENDING).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/61-remotion-vpn-how-it-works/reel.mp4
- sha256: fa73b444e323eb670c33c32538cd839316b7d53bfdd043e8804e7f414af247b2 (byte-identical copy of /workspace/instagram/reels/remotion-vpn-how-it-works/out/reel.mp4, cmp exit 0; matches out/APPROVE.json and PUBLISHED.json; metadata-only repost). See evidence/sha256.txt
- Source Reel: FB 2026-11-01 10:30 PKT (fb-in slot fb_10:30), https://www.facebook.com/reel/4390129227983920
- ffprobe (evidence/ffprobe.json): 42.70s, 1080x1920 H264 High 60/1 fps yuv420p + AAC 48000 Hz 2ch, 725 kb/s
- Loudness (ebur128): -14.0 LUFS integrated, true peak -1.5 dBFS, LRA 2.0 LU
- blackdetect (d=0.5 pix_th=0.10): no black segments
- freezedetect (n=0.003 d=2): 7 static holds: 2.32s for 4.25s, 10.55s for 2.43s, 17.63s for 3.13s, 23.08s for 3.20s, 30.50s for 2.05s, 32.55s for 2.58s, 38.55s for 2.33s. Smooth-style still holds while narration continues; the fb-in Reel was approved with them.
- Scene cuts (scene>0.3): none (single-canvas Remotion camera, no hard cuts)
- fb-in gates (evidence/gates.json): {"duration_35_55": {"pass": true, "info": "42.7s"}, "first_frame_check": {"pass": true, "info": "tech=['VPN'] broken_output=\"'Anonymous' card (red eye-off icon) struck out in red at ~1s -> 'Hidden IP'; 'Ads still know it's you'\" lit=99.0% (manifest+pixels; no OCR on box)"}, "tech_spelling": {"pass": true, "info": "clean"}, "empty_frame_check": {"pass": true, "info": "samples=85 min_lit=96.96% em
- Facts: No anonymity overclaim; states what a VPN cannot hide (logins, cookies, fingerprint, VPN provider sees traffic), per fb-in build notes sourced from vendor/RFC docs; tech expert approved the Reel (87). No statistics claimed.
- tech expert Reel note: "Strike/equation/table/rail, accurate no-anonymity framing. Visuals could be bigger."

## Key frames (frames/f_0s, f_1s, f_2s, f_3s, f_last; sheet.png = 0s, 1s, 3s, last)
- 0s: light lavender canvas, headline 'Does a VPN hide you?' (VPN in violet accent); white 'Anonymous' card with red eye-off icon.
- 1s / 2s: 'Anonymous' struck out in red with an x badge; caption 'VPN,'.
- 3s: teal-outlined 'Hidden IP' check card, note 'Ads still know it's you'; caption 'you.'. Hook and wrong idea struck by 1s.
- Labels (onscreen.json): What a VPN really does / An encrypted tunnel to one server / Who sees what now? / What do websites see? / What a VPN can't hide / Hides your IP, not you
- last: animated ByteCode logo + SUBSCRIBED bell end card

## Transcript (transcript.txt; captions.srt from fb-in word timestamps)
You turned on a VPN, and ads still know you. Why?
A VPN does not make you anonymous. Here is what it really does.
It wraps your traffic in an encrypted tunnel, from your phone to the VPN server.
Your Wi-Fi and internet provider see scrambled data going to one server, not the sites you visit.
Websites see the VPN server's IP address, not your home IP address.
But it can't hide your logins, your cookies, or your browser fingerprint. And the VPN company can see where your traffic goes.
So a VPN hides your address, not you. That's why ads still know you.

Scene timeline:
```
hook: 0.15s - 3.33s
myth: 4.02s - 8.10s
tunnel: 8.68s - 13.48s
isp: 14.15s - 20.68s
sites: 21.03s - 25.93s
cant: 26.56s - 34.68s
verdict: 35.42s - 39.76s
end: 42.70s
```

## Similarity vs recent uploads
```
# frame dHash (16x16=256 bits) Hamming distance, 61-remotion-vpn-how-it-works vs recent Shorts folders #46-#61; 0 = identical, under ~40 = near-duplicate
46-neon-env-file-plain-english: no frames
47-neon-git-vs-github: frame0 80 | last 72
48-neon-java-char-plus-char: frame0 75 | last 80
49-neon-tabs-vs-spaces: frame0 94 | last 72
50-neon-aws-vs-azure: frame0 90 | last 70
51-neon-cicd-plain-english: frame0 98 | last 70
52-neon-linux-folders-plain-english: frame0 75 | last 72
53-neon-5-ways-devs-use-ai: frame0 80 | last 74
54-neon-languages-easiest-to-hardest: frame0 93 | last 87
55-neon-skills-hired-faster: frame0 84 | last 84
56-remotion-backend-one-map: frame0 70 | last 69
57-remotion-junior-mid-senior: frame0 69 | last 60
58-remotion-cs-concepts-map: frame0 60 | last 2
59-remotion-cpu-gpu-tpu-npu: frame0 54 | last 3
60-remotion-senior-code-rules: frame0 37 | last 5
```
All neon Shorts 75-98 bits at frame 0. #60 vs #61 (same day, 11:00 and 15:00): 37 bits at frame 0, just under the ~40 line: same light hook template (headline + struck-out wrong-idea card), but different topic, palette (mint/green vs lavender/violet), icon and words. Last frame 2-5 bits = shared ByteCode end card (expected). Not duplicates; C4 note on template sameness across same-day Shorts.
Title keyword overlap vs #46+ titles:
- no shared keywords

## Metadata
- Title: How a VPN Actually Works (And What It Can't Hide) (49 chars)
- Title candidates:
```
90 | How a VPN Actually Works (And What It Can't Hide) | evergreen how-it-works search phrase first, curiosity in the parenthesis, matches the video (tunnel, then what it cannot hide)
87 | Does a VPN Make You Anonymous? Here's the Truth | myth-busting question matching the on-screen hook, keyword vpn anonymous
83 | You Turned On a VPN. Why Do Ads Still Know You? | curiosity from the spoken hook, weaker search phrase
78 | VPN Explained in Plain English | plain, broad, no curiosity
```
- Description (description.txt, no angle brackets):
```
How a VPN actually works: you turned on a VPN, and ads still know it's you. Here is why.
A VPN wraps your traffic in an encrypted tunnel from your phone to the VPN server.
Your Wi-Fi and internet provider see scrambled data going to one server, not the sites you visit.
Websites see the VPN server's IP address, not your home IP address.
But it can't hide your logins, your cookies or your browser fingerprint, and the VPN company can see where your traffic goes.
So a VPN hides your address, not you.

Watch next: What Happens When You Type a URL? Finally Makes Sense: https://youtu.be/EQ4_VQ7Ktyc

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Do you use a VPN? Comment one word.
```
- Tags (14, 225 chars): vpn, how vpn works, what is a vpn, vpn explained, does a vpn make you anonymous, vpn privacy, is vpn safe, encrypted tunnel, ip address, browser fingerprinting, cybersecurity, online privacy, networking basics, tech explained
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- vidIQ keywords to check on search results pages: how vpn works, what is a vpn, vpn explained, does a vpn make you anonymous, online privacy
- Pinned comment (post after public): A VPN hides your address, not you. Do you use a VPN? Comment one word. How your request reaches a site: https://youtu.be/EQ4_VQ7Ktyc
- Comment question: Do you use a VPN? Comment one word. — No spoken comment question: the video opens on 'You turned on a VPN, and ads still know you. Why?' and closes on 'So a VPN hides your address, not you.' The description/pinned question is the FB caption question about VPNs.
- Playlist: System Design & Backend, Explained (networking explainer, same playlist as EQ4_VQ7Ktyc-style system topics. If missing, leave none.)
- Related video: EQ4_VQ7Ktyc "What Happens When You Type a URL? Finally Makes Sense". Public long video (oEmbed title confirmed 2026-11-01 12:58 PKT). Same networking topic (how your traffic travels to a site), it is the long video fb-in linked in the FB caption, and the 2026-10-31 long-video check found its reach is the leak and suggested routing topic Shorts to it. No VPN/privacy long video exists. Runner-up: j757KujtgXM JWT vs Session Authentication (security, but logins not networking).
- Thumbnail: cover.png (fb-in approved cover, byte copy). Not made for kids, Altered content No, Science & Technology, English
- Slot: 2026-11-02 15:00 PKT
