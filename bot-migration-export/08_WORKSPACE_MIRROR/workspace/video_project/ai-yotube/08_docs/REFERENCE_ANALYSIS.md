# Reference Analysis

Sources: `01_references/youtube` (5) and `01_references/instagram` (11 of 12 downloaded).
Raw evidence per video: `01_references/analysis/<name>/` (contact sheet + `analysis.json`),
transcripts in `06_transcripts/`. Numbers below are measured, not estimated
(`05_scripts/build_summary.py`).

> Not downloaded: Instagram reel `DfiCCKNHMo8` - Instagram requires a logged-in session for it.
> To include it, export your Instagram cookies and re-run yt-dlp with `--cookies cookies.txt`
> (see `WORKFLOW.md`). It was deliberately not pulled from your browser automatically.

## Measured data

| video | size | length | fps | cuts | words/s | language |
|---|---|---|---|---|---|---|
| instagram_01 | 1080x1920 | 34 s | 30 | 12 | 3.14 | en |
| instagram_02 | 1080x1920 | 83 s | 30 | 3 | 2.83 | en |
| instagram_03 | 1080x1920 | 102 s | 30 | 0 | 3.70 | en |
| instagram_04 | 1080x1920 | 42 s | 30 | 0 | 2.91 | hi (Hinglish) |
| instagram_05 | 1080x1920 | 148 s | 60 | 0 | 2.69 | en |
| instagram_06 | 1080x1920 | 24 s | 30 | 5 | 3.95 | en |
| instagram_07 | 1080x1920 | 102 s | 30 | 4 | 3.92 | en |
| instagram_08 | 1080x1920 | 90 s | 30 | 0 | 2.90 | en |
| instagram_09 | 1080x1920 | 43 s | 24 | 2 | 2.05 | en |
| instagram_10 | 1080x1920 | 169 s | 30 | 0 | 3.47 | en |
| instagram_11 | 1080x1920 | 39 s | 60 | 4 | 3.13 | en |
| youtube_01 | 1920x1080 | 468 s | 60 | 39* | 2.45 | en |
| youtube_02 | 1920x1080 | 761 s | 60 | 0 | 2.46 | en |
| youtube_03 | 1920x1080 | 338 s | 60 | 5 | 3.08 | en |
| youtube_04 (Short) | 608x1080 | 37 s | 30 | 5 | 2.97 | en |
| youtube_05 (Short) | 608x1080 | 51 s | 30 | 11 | 2.93 | en |

\* chapter-style hard cuts between sections; inside each section the canvas still animates.

**Takeaways from the numbers:** vertical 9:16 dominates; median length ~60-90 s; pace ~3 words/sec;
most videos have **zero** editing cuts because the whole video is one animated canvas.

## Per-video breakdown

### Instagram

**01 - AI tool news + "comment a keyword" (34 s).** Cartoon presenter bottom-right, red and lime neon on
black, serif-italic accent words inside sans lines. Structure: news hook -> what you get -> how-to
(numbered UI steps in phone mock-ups) -> comment-keyword CTA. *Steal:* UI mock-ups with numbered
badges for tutorials; the sans + serif-italic line.

**02 - WeChat "super app" (83 s).** Isometric glass layers on dark teal, a persistent tag row
(`1 APP / CHAT / PAY / MINI PROGRAMS`) that lights up as each part is explained. Hook is a
curiosity question; ends with a reflective question + "send this to a friend who...". *Steal:* the
persistent legend row that doubles as a progress indicator; isometric layers for "systems".

**03 - Ads funnel explainer (102 s).** Node-graph automation flow, then a funnel chart with live
maths, then a "check your numbers" list. Heavy on numbers and cost maths. *Steal:* the funnel/maths
visual for any "how much does it cost / what is the ratio" topic. (Topic itself is promotional; used
as a style reference only.)

**04 - Free-tier model promo, Hinglish (42 s).** Light theme: off-white, one green accent, big italic
serif numerals, dark cards with a progress bar. Whisper mis-transcribed the Hindi; the structure is
hook number -> reveal -> proof -> access steps -> benchmark -> price contrast -> comment CTA.
*Steal:* the light theme and the big-number hook; the `01 / HOOK ... 08 / CTA` section labels at
bottom-right make a 40 s video feel structured.

**05 - "The 7 levels of APIs" (148 s).** The best structural reference. A gamified series frame:
`LEVEL n / 7` counter, an XP-like number, a character that climbs. Each level = a problem that the
previous level could not solve (REST -> GraphQL -> webhooks -> SSE -> WebSockets -> gRPC -> all at
once). Ends with Save / Share / Follow icons. *Steal:* the "each fix creates the next problem" chain and the
level counter. This is the model for our own multi-part explainers.

**06 - "Formula for viral content" (24 s).** Radial diagram on light background with kinetic
typography (words swap and blur in), one dark-inverted beat for "where most people mess up", ends on
"Screenshot this" with the complete diagram. *Steal:* the inverted (dark) beat for a warning; ending on
the full diagram so it is screenshot-able.

**07 - What happens when you type a URL (102 s).** Cream paper background, illustrated scientist
character, a conveyor/railway "pipeline" metaphor for the network layers, section tags like
`// 07 - shake`. Structure: misconception hook -> "four questions in this exact order" -> each
question gets a visual -> backwards walk at the server -> four-line recap. *Steal:* "N questions in
order" structure and the recap that repeats the N lines.

**08 - Indoor floor detection (90 s).** Isometric dark-blue mall; a sidebar `FLOOR L1-L5` indicator; chips
for signals (Wi-Fi, Beacons, Air pressure). Sources are shown on screen in tiny mono type
(credibility). *Steal:* the sidebar state indicator and showing sources.

**09 - DDoS and Cloudflare (43 s).** Dark industrial look: server racks, botnet as a swarm of red
packets, three live meters (`USERS SERVED / BOTS BLOCKED / SERVER LOAD`) that change as the story
progresses; background flashes red at the failure moment. *Steal:* live meters as the "scoreboard" of a
before/after story; the red flash.

**10 - How websites store passwords (169 s).** Black background, hand-drawn heading font, a blender
analogy for hashing, then terminal + DB-table + phone mock-ups. Structure: question -> analogy -> demo
-> problem (same hash) -> fix (salt) -> new problem (where is the salt) -> fix -> modern practice.
*Steal:* the analogy-first explanation and the problem/fix ladder. Closest to what our hash-table video does.

**11 - System design is six problems (39 s).** Mint-on-teal, a word-cloud of 100+ buzzwords collapses
into "6 problems", then six numbered cards each with 2-3 techniques, a progress line in the header
(`6 PROBLEMS THAT'S IT`). Ends with "which one scares you most? comment the number" and a like/follow
button mock-up. *Steal:* buzzword-cloud -> collapse hook; the numbered-cards recap.

### YouTube

**youtube_01 - Linux file system (7.8 min), youtube_02 - Backend ecosystem (12.7 min),
youtube_03 - 7 coding laws (5.6 min).** Same channel, same system: black (or white) canvas, a title
at the top with **one accent-coloured phrase**, a diagram below that builds as the voice explains,
chapter numbers (`01`, `02` ...) on a rounded tile, a tiny channel logo top-right. youtube_02 uses "follow a
single request through the whole system" as its narrative device. All three end with a one-idea
summary and a soft subscribe. *Steal:* the single-request story device for long-form; accent phrase
in the title line.

**youtube_04 - "What is an agentic harness?" (37 s Short), youtube_05 - "Jev explained" (51 s
Short).** Bold white caption at the top with a purple accent phrase, diagram below, neon-solid colour
blocks (red "NO", cyan "THE MODEL", green "AN AGENT") used as equations: `model + ? = agent`.
*Steal:* the "A + ? = B" reveal; solid colour blocks as labels.

## Cross-cutting patterns

1. **Persistent canvas, no hard cuts.**
2. **One accent colour** + semantic red/amber.
3. **Sans + serif-italic accent word** headlines; mono labels.
4. **Numbered series frame** (level / step / fix counter, progress line).
5. **Live numbers** (counters, meters, percentages) make abstract ideas feel measurable.
6. **Analogy object** for the hardest concept (blender, doorbell, phone call).
7. **Recap in N lines**, then a question + action.
8. **Word-synced captions** with accent-coloured key words.
