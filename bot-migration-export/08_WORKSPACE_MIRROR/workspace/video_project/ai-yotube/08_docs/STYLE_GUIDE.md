# Channel Style Guide (distilled from 16 reference videos)

> **Nov 27, 2026 upgrades (current for every new Reel):** hook line in the first 2 s ("Interviewer asked:"), one drawn real-life
> analogy, SFX on every visual change + low ducked music, 1-3 word keyword captions, pan/zoom flow, INTERVIEW PREP badge +
> "save this for your next interview", edge-case cliffhanger before the CTA. How to use them (components, asset paths, mix levels,
> pitfalls): **`08_docs/REEL_UPGRADES_2026-11-27.md`**. Code: `src/shared/ReelUpgrades.tsx` (`ReelShell`). Where that note and this
> guide differ, the note wins (e.g. captions below: the pill is now legacy).

This is the "what a video of ours looks like" document. Everything here is derived from the
references in `01_references/` (see `REFERENCE_ANALYSIS.md` for the per-video evidence).
Every new video should be checkable against the **Checklist** at the bottom.

## 1. The format in one sentence

> A voice-led, **motion-graphics explainer**: one persistent animated canvas that keeps transforming
> as the narrator speaks, with word-synced captions, built around **one programming/tech idea**,
> ending in a clear engagement ask.

No talking head. No stock footage. No hard-cut editing: the references average **0-5 cuts per video**
(most are 0). The picture *morphs* instead of cutting.

## 2. Specs

| | Short-form (primary) | Long-form (secondary) |
|---|---|---|
| Aspect | 9:16, 1080x1920 | 16:9, 1920x1080 |
| Length | 35-100 s sweet spot (refs: 23-170 s) | 5-13 min |
| FPS | 30 (refs use 24-60) | 30 or 60 |
| Narration pace | ~3 words/sec (refs: 2.0-3.95, mean 3.2) | ~2.5 words/sec |
| Script size | 100-300 words | 1,000-1,900 words |
| Cuts | 0-5 | chapters instead of cuts |

Safe zones for 9:16 (platform UI overlays): keep key content out of the top **230 px** and bottom **420 px**.
Our template (`04_projects/remotion-studio`) already enforces this.

## 3. Script formula (the part that matters most)

Every reference follows the same spine. Write the script *first*, to this shape:

1. **Hook (0-5 s)** - one sentence that creates a gap. Pick ONE type:
   - *Curiosity question* - "How do websites store your password?"
   - *Misconception* - "Everyone says X. But which one actually goes first?"
   - *Regret / identity* - "I wish someone told me this on day one."
   - *Demonstration* - open mid-action: "This is a DDoS attack."
   - *News / claim* - "<Company> just released X and you no longer need to pay for Y."
   - *Premise* - "Watch one food-delivery app grow up. Every problem unlocks the next level."
2. **Promise / frame (5-12 s)** - one line: what the viewer will be able to explain after this.
3. **Escalating problem -> fix pairs.** Each fix creates the next problem ("but here's the catch").
   This is the engine: 3-7 pairs. Numbered ("Level 3", "Fix #2", "Step 4") so progress is visible.
4. **One twist** around 60-70% in ("But here's the twist...", "But did you notice the new problem?").
5. **Mental-model recap (last 10%)** - compress to a memorable count: *four questions*, *six problems*,
   *seven levels*, *four steps*. People screenshot this line.
6. **Engagement close** - ask a question *and* give an action. See section 8.

Language rules seen across all references: short sentences, spoken not written, concrete analogy
(blender = hash function, doorbell = webhook, phone call = websocket), say the **number** of things
you are about to list, never read code aloud character by character.

## 4. Visual language

**Canvas.** One scene that persists. New elements enter, old ones dim or transform. Think "a diagram
being drawn while you explain it", not "slides".

**Recurring visual devices** (use 2-3 per video, don't use all):
- UI mock-ups: phone frames, terminal windows, DB tables, chat/comment boxes
- Node/flow diagrams with arrows that draw themselves
- Isometric stacked layers for "systems" (3D-ish glass slabs)
- Live meters / counters that tick (users served, load %, checks, latency)
- A literal analogy object (blender, doorbell, toolbox, barrier gate)
- Error states: red flash + shake + a mono label ("COLLISION", "503")
- Success states: green glow + check mark + badge ("O(1)", "STAYS FAST")

**Layout (9:16).**
```
y   0-230   platform UI zone (keep empty)
y 118       top tag (topic pill) + segmented progress bar      <- series feel
y 262       scene headline: kicker (mono) + sans title + serif-italic accent word
y 400-1250  THE DIAGRAM (the only thing that should hold attention)
y 1310-1500 word-synced captions
y 1500+     platform UI zone (keep empty)
```

## 5. Colour

Two proven systems in the references. **Default to A.**

**A. Dark + one neon accent** (9 of 16 references): near-black base (`#060A0D`), glass cards
(white at 4-8 % with a 1.5 px border at 13 %), ONE accent colour used for highlights, active states and
key words. Seen accents: lime, mint, cyan, orange, purple, magenta. Secondary colours are
*semantic only*: red = error/bad, amber = warning/limit, cyan = alternate/secondary.

**B. Light + one accent** (3 of 16): off-white background, dark text, a single green. Serif-italic
accents. Use for "calm / editorial" topics.

Never use more than one *decorative* accent per video.

### Themes (implemented: `04_projects/remotion-studio/src/brand.ts`)

The accent colour and light/dark mode change **per video, by topic**; the layout, fonts and motion stay
the same so the channel still feels like one series. Set `"theme"` in the script JSON:

| Theme | Accent | Mode | Auto-picked for topics containing... |
|---|---|---|---|
| `mint` | `#3DFFA2` | dark | default (data structures, algorithms, system design, anything unmatched) |
| `cyan` | `#5EE7FF` | dark | network, HTTP, DNS, TCP, API, REST, web, browser, server, CDN |
| `lime` | `#C6FF3D` | dark | Docker, Kubernetes, DevOps, cloud, Linux, deploy, terminal, git |
| `orange` | `#FF7A1A` | dark | security, password, encryption, attack, DDoS, auth, crypto |
| `purple` | `#B07CFF` | dark | AI, LLM, GPT, Claude, agent, model, prompt, machine learning |
| `paper` | `#0E9F55` | **light** | career, habits, clean code, senior, mindset, productivity, roadmap |

- `"theme": "auto"` picks from `category` + `title` + optional `"tags": []` (not the narration text); an explicit
  name always wins. Rules live in `THEME_RULES` in `05_scripts/make_voiceover.py` - edit them freely.
- Preview any video in any theme without touching the script:
  `npx remotion still src/index.ts HashTable out.png --frame=600 --props=theme.json` with `{"theme":"paper"}`.
- Semantic colours stay meaningful in every theme: red = error, amber = warning/limit, `alt` = secondary.
- Adding a theme = one line in `themes` in `brand.ts`.

**What is NOT automatic:** the *visual metaphor* of each video (what the diagram looks like: table, funnel,
isometric layers, server racks, a blender...) is designed per topic when the scenes are built, in that video's own
folder `src/videos/<id>/`. Themes change colour/mode; a new video starts from a working keyword layout
(`03_exports/_themes/starter_layout_example_docker.png`) and the topic-specific diagram is built on top.

## 6. Typography

| Role | Face (ours) | Used for |
|---|---|---|
| Headline / captions | Inter 800 | titles, captions, big numbers |
| Labels, code, stats | JetBrains Mono 500/700, wide letter-spacing | tags, counters, snippets |
| Accent word | Instrument Serif Italic | ONE word per headline that carries the idea |

The sans + serif-italic combination ("Hash *table*") is the single most recognisable trait of the
modern references. Fonts live in `00_brand-kit/fonts`.

## 7. Captions

> New Reels: `KeywordCaptions` (1-3 words, unspoken words hidden, no pill) via `ReelShell`. See REEL_UPGRADES_2026-11-27.md section 4. The pill below is legacy.

- Word-synced (each word lights up as it is spoken); upcoming words dimmed to ~30 %.
- 2-5 words per chunk, break at punctuation, never leave a one-word orphan.
- Key terms in the accent colour. Mark them in the script with `*asterisks*`.
- Bold sans, ~66 px at 1080 wide, in a dark rounded pill for legibility on busy diagrams.
- Captions must reflect the **script text** (not raw speech-to-text). `make_voiceover.py` aligns them.

## 8. Engagement close (pick one, always include a question)

| Pattern | Seen in |
|---|---|
| "Which one scares you most? Comment the number." | system-design reel |
| "Send this to the friend who ..." | WeChat and indoor-maps reels |
| "Screenshot this" before the summary | system-design reel |
| "Save / Share / Follow" icon row | API-levels reel |
| "Comment KEYWORD and I'll send the guide" (lead magnet) | AI-tool news reels |
| Final question that invites opinions ("Could you live with one app?") | WeChat reel |

## 9. Motion & sound

> New Reels: `sfx()` cue kinds incl. the new `click`, ducked + looped bed, `Camera`/`PushIn`/`Drift`, `warnMotionGaps`. See REEL_UPGRADES_2026-11-27.md sections 3 and 5.

- Entrances: ease-out cubic or a light spring with a little overshoot (pop). 10-18 frames.
- Stagger lists (2-3 frames per item). Counters ease-out. Beams/arrows draw with dash-offset.
- Scene change: 8-frame cross-fade through the same background; never a wipe or glitch.
- Sound: spoken voice-over is dominant; a quiet music bed (about -22 dB under voice) and tiny SFX
  (tick, pop, whoosh, error buzz, success chime) on state changes. *(The references were analysed
  for picture and speech; their music was not analysed, so this part follows common practice.)*

## 10. Topic selection

Every reference explains **how something works** with a concrete everyday scenario: WeChat's
mini-programs, how a password is stored, what happens when you type a URL, how a phone finds
your floor in a mall, what a DDoS is. Good topics are: a concept most developers use but few can
explain in 60 seconds; has a *problem -> fix -> problem* chain; can be drawn.

## Checklist (run before export)

- [ ] Hook states the topic or tension in the first sentence (<= 5 s)
- [ ] Script is 2.5-3.2 words/sec and has a numbered structure
- [ ] One twist and one recap line ("N things")
- [ ] Single accent colour; red/amber used only semantically
- [ ] Headline has a serif-italic accent word
- [ ] Captions never overlap diagram elements; key words coloured
- [ ] Nothing important in the top 230 px / bottom 420 px
- [ ] Every sound cue lands on a visible state change
- [ ] Ends with a question + an action
- [ ] Watched once on a phone at arm's length with sound off (captions carry it)
