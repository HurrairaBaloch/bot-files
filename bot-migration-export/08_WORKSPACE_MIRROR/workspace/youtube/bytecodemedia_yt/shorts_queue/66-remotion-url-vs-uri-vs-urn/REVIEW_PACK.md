# REVIEW PACK: YouTube Short #66 (as-is repost of approved fb-in Reel), 2026-11-04
Status: UPLOADED + SCHEDULED 2026-11-04 (see uploaded.json). YouTube metadata awaiting tech expert review. YouTube metadata is waiting for tech expert APPROVE/REVISE. Planned slot: 2026-11-05 15:00 PKT (picker (GMT+0500) Local Time).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/66-remotion-url-vs-uri-vs-urn/reel.mp4
- sha256: e0c225d9b4151c191143cdb7c081a8f2c76f5ba0c8f85619f4ca61a0fab7e4f5. Byte-identical to /workspace/instagram/reels/remotion-url-vs-uri-vs-urn/out/reel.mp4 (cmp exit 0). Matches out/APPROVE.json (tech expert APPROVE 88, 2026-11-03), PUBLISHED.json and the brief. See evidence/sha256.txt.
- Live: IG 2026-11-04 10:00 PKT, https://www.instagram.com/bytecodemedia/reel/DfTp9PzBdO6/ (caption_verified true, not shared to FB).
- ffprobe: 49.50s, 1080x1920 h264 60 fps yuv420p + aac 48 kHz stereo
- Loudness (ebur128): -14.0 LUFS, true peak -1.4 dBFS, LRA 2.1 LU
- blackdetect (d=0.5 pix_th=0.10): none
- freezedetect (n=0.003 d=2): 4 holds: 0.00s for 2.73s; 3.10s for 2.12s; 16.53s for 2.63s; 45.08s for 2.60s. They're under 3s each. fb-in's soft gate says the longest static stretch is 3.00s from 17.00s, and tech expert's hold scan (rev2) says the max is 0.83s. freezedetect at n=0.003 ignores small changes like word captions and keyword lighting. Example: 0 to 2.73s has the top caption lighting and bottom words popping in (see f_0s vs f_1s). 45.08 to 47.68s is the final 'URL or URI?' springwords before the end card. It's the approved file, as-is. Please eyeball 16.5 to 19.2s.
- Scene cuts (scene>0.3): none
- Word match (fb-in words.json): 0.95. The captions are the rendered on-screen word captions; captions.srt is built from the same word timestamps.
- tech expert Reel note: "Rev2 verified: sha matches, bottom caption words hidden until spoken, my hold scan max 0.83s, WHATWG respelled, URL subset frame sharp, facts per RFC 3986."
- Sources (checked live 2026-11-04 12:59 PKT):
  - RFC 3986 section 1.1.3: 'A URI can be further classified as a locator, a name, or both.' The section defines URL as the subset of URIs that locate a resource and URN as name-type URIs. https://www.rfc-editor.org/rfc/rfc3986#section-1.1.3
  - RFC 3986 section 1 (abstract): a URI is a compact sequence of characters that identifies an abstract or physical resource.
  - urn:isbn is the URN namespace for ISBNs (RFC 3187), so 'a URN only names it, like a book's ISBN' is accurate.
  - WHATWG URL Standard (https://url.spec.whatwg.org/) uses 'URL' for web addresses. The video makes no claim about how common URNs are.
  - No runnable code on screen, so C1 is N/A.

## Key frames (frames/; sheet.png = 0, 1, 3s, last)
- 0s: light coral canvas. Top caption 'URL or URI? Not rivals'. A white card with a link icon reads 'URL and URI are rivals', already struck through in red with a red x badge. Nothing is cut off.
- 1s: same card. 'URL' and 'URI' are lit coral in the top caption. Word captions 'URL or'.
- 2s/3s: the struck card fades. A green-check card 'Every URL is a URI' appears at 2.8s (payoff). Word captions 'Most devs think they'.
- last: shared ByteCode logo + SUBSCRIBED end card.
- On-screen labels (onscreen.json): URI is the whole family / URL = says where / URN = names it only / Locator, name, or both / WHATWG just says URL / Every URL is a URI / RFC 3986 / urn:isbn: / https://

## Transcript (transcript.txt; captions.srt from fb-in word timestamps)
URL or URI? Most devs think they are rivals. They are not.
Per RFC 3986, URI is the whole family. Any string that identifies a resource.
A URL is a URI that says where to find it, like an https link.
A URN is a URI that only names it, like a book's ISBN. It never says where to fetch it.
So a URI can be a locator, a name, or both.
And modern web specs, like WHATWG, just say URL for web addresses.
Every URL is a URI. In docs, URL is fine for anything you can fetch. URL or URI?

## Similarity (evidence/similarity_framehash.txt)
```
# dHash 256-bit Hamming, #66 vs recent; <40 = near-duplicate
49-neon-tabs-vs-spaces frame0 91 | last 71
50-neon-aws-vs-azure frame0 93 | last 69
51-neon-cicd-plain-english frame0 97 | last 69
52-neon-linux-folders-plain-english frame0 78 | last 71
53-neon-5-ways-devs-use-ai frame0 87 | last 73
54-neon-languages-easiest-to-hardest frame0 92 | last 92
55-neon-skills-hired-faster frame0 89 | last 83
56-remotion-backend-one-map frame0 77 | last 68
57-remotion-junior-mid-senior frame0 66 | last 61
58-remotion-cs-concepts-map frame0 45 | last 7
59-remotion-cpu-gpu-tpu-npu frame0 61 | last 6
60-remotion-senior-code-rules frame0 58 | last 8
61-remotion-vpn-how-it-works frame0 43 | last 7
62-remotion-uuid-vs-autoincrement frame0 51 | last 25
63-remotion-hugging-face-plain-english frame0 87 | last 52
64-remotion-laptop-specs-coding frame0 63 | last 23
65-remotion-fastest-growing-tech-jobs frame0 61 | last 25
67-remotion-password-already-leaked frame0 68 | last 26
```
Frame 0 is 43 or more bits from all recent Shorts, so it isn't a near-duplicate. The closest is #61 VPN at 43 (both are light canvases with a struck card), then #58 at 45. The last frame is under 40 vs #58-#65 and #67 only because of the shared end card.

## Look vs neighbouring slots (theme colours from engine themes.json, deltaE76)
- Nov 4 15:00 #63 Hugging Face (ai-purple gradient): bg dE 94.9, min accent dE 57.7. Clearly different.
- Nov 5 11:00 #64 laptop specs (hardware-copper, dark brown, same day): bg dE 84.2, min accent dE 47.1. Light coral vs dark brown. Hook template also differs: #64 uses the MYTH stamp + blue pill, #66 uses a struck icon card + green-check card.
- Nov 6 11:00 #65 tech jobs (security-navy): bg dE 89.9, min accent dE 41.7. Template differs (MYTH stamp).
- No look clash with any neighbour.
- Note (not a clash): #66 uses the same struck-card + green-check hook template as #61 VPN (Nov 2 15:00), #62 UUID (Nov 4 11:00) and #67 (Nov 7 11:00). None of them is in an adjacent slot.
- fb-in's soft theme gate warned web-coral vs the Reel remotion-senior-code-rules (bg dE 11.8). On YouTube that is #60 (Nov 2 11:00), 6 slots away, so it doesn't matter here.

## Metadata
- Title: URL vs URI vs URN: Most Devs Get This Wrong (43 chars)
```
90 | URL vs URI vs URN: Most Devs Get This Wrong | search phrase first, curiosity from the spoken hook "Most devs think they are rivals"
87 | Is Every URL a URI? The Difference Explained | question form, payoff line of the video, flatter
84 | URL or URI? Stop Calling Them Rivals | mirrors the struck-out card, but no URN keyword
79 | URL, URI and URN Explained (RFC 3986) | pure search phrase, no hook
```
- Description (0 angle brackets):
```
URL vs URI vs URN: most devs think URL and URI are rivals. They're not. Every URL is a URI.
Per RFC 3986 (section 1.1.3), a URI can be a locator, a name, or both:
URI: any string that identifies a resource (the whole family).
URL: a URI that also says where to find it, like an https:// link.
URN: a URI that only names it, like a book's ISBN (urn:isbn:...). It never says where to fetch it.
Modern web specs (the WHATWG URL Standard) just say URL for web addresses, so in docs, URL is fine for anything you can fetch.
Sources: https://www.rfc-editor.org/rfc/rfc3986#section-1.1.3 and https://url.spec.whatwg.org/

Watch next: What Happens When You Type a URL? Finally Makes Sense: https://youtu.be/EQ4_VQ7Ktyc

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

URL or URI? Comment one word.
```
- Tags (15, 210 chars): url vs uri, url vs uri vs urn, what is a uri, what is a url, urn, rfc 3986, uniform resource identifier, web development, web developer, http, javascript, computer science, coding interview, coding, programming
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment (post once public): Every URL is a URI, but not every URI is a URL (RFC 3986). A URN only names a thing, like an ISBN. Which word do you use in your docs: URL or URI? Comment one word. What happens when you type a URL: https://youtu.be/EQ4_VQ7Ktyc
- Comment question: URL or URI? Comment one word. It matches the spoken end line 'URL or URI?' (final springwords 'URL or URI?' and the IG caption's 'One word: URL or URI?').
- Playlist: System Design & Backend, Explained. Same playlist as the earlier networking Shorts #61 VPN and #56 backend map (both Related EQ4_VQ7Ktyc).
- Related video: EQ4_VQ7Ktyc (URL long video). Public (oEmbed 200, title and author ByteCode Media confirmed 2026-11-04 12:57 PKT). It is the networking/browser long video, the URL topic matches directly, fb-in's approved IG caption links it as the deep dive, and the 2026-10-31 long-video check found reach is its leak. Runner-up: _VLi0aG-BO4 "Backend Finally Makes Sense: Every Layer in One Map" (web stack, less direct).
- Thumbnail: cover.png (fb-in approved). Not made for kids. Altered content: No. Science & Technology, English.
- Slot: 2026-11-05 15:00 PKT
