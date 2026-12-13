# LATEST OVERRIDE (2026-10-29 21:22 PKT, Waqas via tech expert; supersedes all style rules below)
- **Style:** Remotion smooth style REPLACES neon_motion for every NEW Reel. Engine: `/workspace/research/smooth_ref/pilot/app` (src/Pilot.tsx + src/theme.ts). Rules: `/workspace/research/smooth_ref/pilot/STYLE_SYSTEM.md`. Build steps: `pipeline/remotion/HOWTO.md`.
- 1080x1920 @ 60fps, Inter, soft 12px cards w/ soft shadows, ONE single-canvas pan/zoom camera (no cuts), ease-out cubic-bezier(0.22,1,0.36,1) ~0.6s, per-topic theme in theme.ts, proper vector SVG icons/assets (no crude hand-drawn shapes), no glow.
- Reels already built in neon_motion may post as-is.
- **Content rules UNCHANGED:** scene structure (hook -> build -> recap), frame 0 big-text concrete pain hook, first spoken line = problem in <=10 words, payoff <=6s, 35-55s, end on a spoken verdict that loops back to frame 0 (no on-screen 1/2 tile; one-word question in caption only), captions (direct hook, send-to-a-friend line, one-word comment question), exactly 5 broad hashtags, last line `Full deep dive on YouTube: <URL>` (oEmbed-checked), Kokoro af_heart speed 0.85, -14 LUFS / TP <= -1 dBTP, custom cover.png, tech expert APPROVE.json bound to sha before publish.

# neon_motion: THE standard Reel template (v3, approved 88/100, 2026-10-21)
Reference build: reels/proto-neon-js-float-0-1-plus-0-2 (sha 8196c0d3...). Second build: reels/neon-python-round-2-5-bankers.
Library: pipeline/neon_motion/neon.py (S=2 supersample -> LANCZOS downscale 1080x1920). TTS: tts.py (af_heart, speed 0.85).
Copy a reel's render.py + script.json as the starting point; edit scenes per topic spec.

## Scene order (one idea per scene, heading -> diagram -> result, fill y~560-1600)
1. hook: topic tile (language/tech) + BROKEN OUTPUT in big text at frame 0; 1.5-3s element turns red + shakes; payoff <= 6s
2. try it: mock window (terminal / browser / SQL client / chat) typing the real output
3. real-life analogy: tiles connected by self-drawing lines
4. growing diagram: nodes pop in one at a time, arrows draw on, numbered chips 1/2/3
5. fix: code in a terminal card (green) and/or chat window bubbles
6. recap: 3 numbered chips + pills (text >= 70px), slide UP (never out of frame) + topic tile in lower third

## Per-topic spec (vary every Reel)
- icons: SQL = DB cylinders/tables, HTTP = servers/globe, auth = lock/key, AI = bot/brain, DevOps = container/terminal. Own drawings only, no vendor logos.
- flow type: request flow | table/index | timeline | comparison | node graph
- mock window: terminal | browser | SQL client | chat
- palette lead: JS yellow, Java orange, SQL blue, HTTP green, Python cyan/violet; always multi-colour (cyan, pink, lime, orange, yellow, violet)
- opener: topic-tile + statement | demo terminal at frame 0 | comparison split | chat message
- music: rotate pipeline/assets/music/*.wav (lofi, marimba, pizzicato, synth...), bed -22..-24 dB
## Template rules (from tech expert review)
- caption on top with ONE coloured word; no small header; captions do NOT crossfade (outgoing scene caption hidden: neon.NO_CAPTION)
- tile labels auto-shrink to fit; sliding pills stay inside the frame (slide vertically near edges)
- fill the lower third (put the result/payoff tile at y~1400-1600)
- new visual every 1.5-2.5s; eased pop (overshoot)/slide/draw-on on every element; 0.3s crossfades, no hard cuts
- audio: -14 LUFS (two-pass linear loudnorm), TP <= -1 dBTP; 35-55s; ~150-155 wpm
## Gates (default): pipeline/gates/run_all.sh REEL_DIR  -> out/gates.json
duration_35_55, first_frame_check (tech named + broken output, manifest onscreen.json + pixels; no OCR on box), tech_spelling (incl. SOLITE etc), empty_frame_check (every 0.5s, >=2% lit in y400-1600), early_payoff_6s.

## Review notes 2026-10-21 (tech expert)
- Fill the lower half; diagrams must not sit only in the top 50%.
- Pace 140-155 wpm; length <= 50s.
- No heading crossfade overlap; sliding pills stay inside frame.

## 48h fix 2026-10-22
- Gate spoken_hook_problem_first: first spoken hook sentence <=10 words and states the problem; never speak the title ("X, explained in plain English"). Title stays on the tile/cover only.

## Captions (from 2026-10-25, tech expert)
- Last line: `Full deep dive on YouTube: https://youtu.be/<id>` with a topic-matched ByteCode Media long video verified via YouTube oEmbed (author_name "ByteCode Media"). NEVER the channel homepage.
- Include a send-to-a-friend line (e.g. "Send this to a friend learning Git.") plus exactly one one-word comment question (the CTA). check_caption exempts the "Send this to a friend" line.
- Code demos run on a fresh default config (e.g. `GIT_CONFIG_GLOBAL=/dev/null`); don't add flags (like `git init -b main`) that hide what beginners actually see.

- 2026-10-28 tech expert nit: the question card must not overlap the recap list during the transition (seen at ~42s in 5-ways-AI). Fully clear the recap before the question card enters.


## Frame 0 + ending rules (tech expert YouTube data, 2026-10-28)
- ALL Reels incl. X-vs-Y: frame 0 shows the concrete pain or result in big text (e.g. Git vs GitHub "first git push fails"), NEVER just the two names side by side (Monolith vs Microservices: 65% swipe-away vs ~46-50% for others).
- Ending (from Oct 29): NO on-screen "Type 1/2" tile; end on a short spoken verdict that takes a side and loops back to frame 0; one-word question in the caption only.
- checklist counters (n/6) must match the number of tiles on screen (seen 2/6 with only Git visible at ~16s in skills-hired-faster).
