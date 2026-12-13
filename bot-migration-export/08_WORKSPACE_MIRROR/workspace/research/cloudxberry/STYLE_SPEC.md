# CloudXBerry-inspired style spec (style only — no copying of content/branding)
Researched 2026-10-21. Sources: 40 Shorts + 40 long videos listed (shorts.txt, longs.txt); downloaded 5 Shorts (NGINX, LangGraph, What is an API, The Coding War, API types) + 2 longs (Backend Ecosystem 375k, Auto Increment vs UUID 126k). Frames: frames/, sheets: sheets/.
YPP: do NOT reuse their logo/watermark, titles verbatim, scripts, icon art, or the "I Bet Nobody Has Ever Explained…" wording 1:1. Build our own icon set, own palette accent, own bytecodemedia mark. Voice stays af_heart.

## Key findings
- **Format = animated motion-graphics explainers, not doodle/whiteboard.** Flat UI-style elements (rounded tiles, pills, mini browser windows, chat UIs, flow arrows) animate on a plain background. The camera barely moves; the scene changes come from elements morphing (scale-pop, slide, connect lines draw on). Scene-detect found 0–3 hard cuts per Short and 0–11 per long video, so it's continuous motion with no jump cuts.
- **Shorts:** they're on a pure black background (#000) with neon tiles: cyan #22D3EE, green #22C55E/#10D9A0, yellow #FACC15, red/orange #F05A28, pink #EC4899, purple #A855F7. White bold geometric sans in caps (Montserrat/Inter ExtraBold-like) for labels, and a small pixel/mono font for status text ("RUNNING PERFECTLY"). The top caption line has 1 key word colored ("Workflows as **connected steps**").
- **Short hook (0–1s):** the topic logo inside a glowing hexagon or rounded-square icon pops in with a radial glow. By 0.5–1s the big TOPIC WORD plus an underline and a subtitle appear ("NGINX / PLAIN ENGLISH"). From 1.5–3s it goes straight into a mini story ("Running perfectly… then suddenly", the server tile shakes and turns red, particles burst). So the problem shows up in 2–3s.
- **Short pacing:** a new visual beat every 1.5–2.5s, and each beat is a single idea. The narration is about 158 wpm (330 words in 125s), calm and clear. Lengths are 20–60s, mostly 40–57s. It ends with a summary tile stack ("Used as: Web server / Reverse proxy / Load balancer").
- **Short variants:** (a) "X Explained in Plain English / in 60 Seconds" concept explainer; (b) "racing chart" data video (e.g. "The Coding War", 1998→2026 neon line chart on black: 4.7k views); (c) X-vs-Y comparison/quiz/meme. The best Shorts are list/value ones ("Use AI Save Time" 34k, "Underrated Tech Skills…Salary" 18k). Shorts views are small overall (0.5–6k); **the channel's growth comes from long videos.**
- **Long videos:** WHITE/light background (#FFFFFF), with a purple accent (#6D28D9/#7C3AED) for the key word in each section title, and small colored icon tiles drawn as real tech logos. Every scene has a top-left section title like "07 Docker" or "Order **saved**" with a purple underline, and a numbered chapter badge. One diagram builds up progressively: the timeline in the hook gains a new logo each second ("An overwhelming list of technologies"). Lengths are 4–25 min, with the sweet spot 5–13 min. Loudness is about -19 LUFS for long videos and -24 for Shorts (quieter than ours; keep ours at -14).
- **Long thumbnails (from screenshots):** dark background, a huge title in 2–4 words ("THE BACKEND ECOSYSTEM", "MCP VS API", "8 API RULES"), and a grid or cloud of neon logo tiles.
- **Title formulas with view counts:**
  - "I Bet Nobody Has Ever Explained {X} Like This Before" (375k, 265k)
  - "{A} vs {B}: The Most Confused Topic Finally Makes Sense" (126k, 98k, 28k, 22k)
  - "{X} Will Finally Make Sense After This Video"
  - "{N} {X} Laws/Rules of Senior Engineers" (60k)
  - "10 Insanely Useful {X}" (93k)
  - "Learn {X} in 4 Minutes: The Basics You Actually Need"
- **CTA:** the end has a "Connect the dots" recap graph plus a subscribe card. There's no mid-roll begging.

## A) Shorts/Reels spec — fb-in (replaces doodle/whiteboard in build_reel_v4.py; add a new template `neon_motion`)
1. Canvas is 1080x1920 on pure #000, with a faint vignette and an optional 2% grain. Keep a safe zone of 150px at top, 350px at bottom, and 60px on the sides.
2. **Frame 0–1s (this satisfies our hard rule):**
   - A rounded-square app tile (our own vector icon) sits at center (y≈40%) with an outer glow (gaussian blur 30px at the accent color, 60% opacity). It scale-pops 0.6→1.08→1.0 over 0.35s.
   - Below it, the TOPIC in huge caps text (150–190px, Montserrat Black/ExtraBold, white or accent), with a 6px accent underline that wipes in.
   - Under that, the PROBLEM or hook line in caps at 64–80px ("EXPLAINED", "WHY IT BREAKS", "WHAT IS IT?").
   - Frame 0 must already show the tile and the topic, never a fade from black.
3. **1–3s:** a micro story that shows the failure. Examples: a status pill reads "RUNNING PERFECTLY", then the tile shakes, turns red, and particles burst, with a pill reading "500 ERROR". Or show a concrete wrong output (this keeps growth.first_frame_output_ok).
4. **Body: one beat every 1.5–2.5s.**
   - Each beat has a top caption (56–64px, Title Case, white, with 1–2 keywords in accent color) plus 1–4 UI elements.
   - Elements: tiles, pills, mini terminal/browser windows, code cards in a mono font (JetBrains Mono, ligatures off), and arrows/lines that draw on (stroke-dash animation 0.4s).
   - Motion vocab:
     - scale-pop with ease-out-back
     - slide 40px plus fade
     - line draw-on
     - pulse glow on the active node
     - shake 0.25s for errors
     - grid fill-in
     - flow dots travelling along connector lines
     - morphing one tile into another (keep it on screen; don't cut)
   - Hard cuts at most once per 10s. No camera shake. An optional slow 1.00→1.04 push-in per scene.
5. **Palette (ours, so it's not identical):**
   - Background #000
   - Primary accent #22D3EE (cyan)
   - Success #22C55E
   - Warning #FACC15
   - Error #EF4444
   - Highlight #A855F7
   - Use at most 3 accents per scene.
6. **Fonts:**
   - Montserrat ExtraBold/Black for headings
   - Inter SemiBold for labels
   - JetBrains Mono for code
   - Press Start 2P / VT323 small for status pills, used sparingly
7. **Audio:** af_heart at about 155–165 wpm, a calm explainer tone. Use a low lo-fi/ambient bed at -28 dB under the voice, plus soft SFX: whoosh on slides, a click/pop on tile spawn, a glitch on errors. Master at -14 LUFS, TP ≤ -1.
8. **Length:** 35–55s. The payoff lands by about 6s, and the ending is a summary stack of 3 colored tiles ("Used as: …"), then "Full deep dive on YouTube" for IG/FB.
9. **Cover:** black background with the TOPIC in huge accent caps at the top, one glowing icon tile in the center, and a second word ("EXPLAINED" / "IN 60 SECONDS" / "VS") below. Readable at a 200px width.
10. **Title formulas:** "{X} Explained in Plain English", "{X} Explained in 60 Seconds", "What Exactly Is {X}?", "{A} vs {B} in 45 Seconds", "Most Asked {Lang} Interview Question #{n}".
11. **Variants to rotate for template variety:** concept explainer (60%), A-vs-B split screen (20%), neon racing/line chart data story (10%), "hot take" tweet-style card using our own handle only (10%).

## B) Long-video spec — ByteCode
1. Canvas 1920x1080. Two acceptable looks:
   - **(a) Light:** #FAFAFA background, near-black #111 text, accent purple #7C3AED. This matches their high-view long videos.
   - **(b) Dark neon:** the Shorts palette, for continuity.
   - Pick one per series and keep it.
2. **Every scene:** a top-left section title (44px Inter Bold) with the keyword in accent, an 80px accent underline, and a chapter badge ("03") in a rounded square. Diagram elements are rounded cards with 12px radius, a soft shadow, and 48–64px icon tiles.
3. **Hook 0–15s:**
   - Open on the "overwhelm" or problem visual, built progressively: e.g. a roadmap line that gains one logo every 0.7s, or a request failing.
   - Say the promise ("by the end you'll understand where every piece fits").
   - Show the final result or diagram teaser within 15s.
4. **Structure:**
   - Numbered chapters (01…N). Each chapter is a scenario, then a diagram builds, then a one-line takeaway.
   - Use a running example (e.g. "an e-commerce order") through the whole video.
   - Recap at the end with a "connect the dots" full map where every earlier node lights up, then a subscribe/end screen.
5. **Motion:** the same vocab as the Shorts. The diagram persists and grows; the camera pans or zooms to the active region (smooth 0.6s ease-in-out) instead of cutting. Highlight the active node with a glow/pulse.
6. **Pacing:** 150–160 wpm af_heart, a new visual change every 2–4s. Lengths:
   - 6–8 min for "Most Confused Topic" comparisons
   - 10–14 min for "Ecosystem/Explained like this" pieces
7. **Thumbnail:** dark #0B0B12 background with a 2–4 word caps title (Montserrat Black, white plus one accent word) at top/left, and a grid/cloud of 6–12 neon-bordered icon tiles or a simple architecture diagram. No face. Mobile test at 168px width.
8. **Title formulas (adapted, not verbatim):**
   - "{A} vs {B}: Finally Explained Clearly"
   - "{X} Will Finally Click After This Video"
   - "The Complete {X} Ecosystem Explained in {N} Minutes"
   - "{N} {X} Rules Senior Engineers Follow"
   - "{X} Explained Like Nobody Has Before"
9. **Audio:** -14 LUFS, a quiet ambient bed, and subtle UI SFX.

## C) 15 topic ideas (our niche, their formula)
1. MCP vs REST API: The Most Confused AI Topic Finally Explained (long + Short)
2. How ChatGPT Reads Text: Tokens Explained in Plain English (Short) / full long video
3. Context Window Explained in 60 Seconds (Short)
4. JWT vs Session: Finally Explained Clearly (repurpose our JWT long video as a neon Short)
5. The Complete AI Coding Ecosystem Explained (Copilot, Cursor, agents, MCP, LLMs) (long)
6. Idempotency Explained in Plain English (Short) plus "Idempotency Will Finally Click After This Video" (long)
7. 8 SQL Index Rules Senior Engineers Follow (long)
8. Java == vs equals(): Most Asked Interview Question #1 (Short)
9. Rate Limiting & HTTP 429 Explained in 60 Seconds (Short)
10. Monolith vs Microservices: Finally Explained Clearly (long)
11. What Exactly Is a Vector Database? (Short)
12. Prompt Injection in MCP Explained in Plain English (Short + long)
13. HashMap Internals Explained in 60 Seconds (interview Short)
14. Git Rebase vs Merge: The Most Confused Topic Finally Explained (long)
15. The Programming Language Popularity Race 2000→2026 (neon racing-chart Short, using public survey data with the source cited)
