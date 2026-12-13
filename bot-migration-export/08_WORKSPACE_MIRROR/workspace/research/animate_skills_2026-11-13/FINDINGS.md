# Animation skills research — 2026-11-13

Sources visited and cloned. No page was a hard 404. OneWave and OpenDesign had no example videos to download; Revid did.

Local copies:
- `delphi-ai-animate-skill/` — clone of https://github.com/delphi-ai/animate-skill
- `emilkowalski-skills/` — sparse clone of https://github.com/emilkowalski/skills (animate, review-animations, improve-animations)
- `onewave-animate/SKILL.md` — fetched from https://raw.githubusercontent.com/OneWave-AI/claude-skills/main/animate/SKILL.md
- `examples/` — OpenDesign OG image, Revid OG, eight Revid example MP4s + ffmpeg contact sheets in `examples/sheets/`

---

## 1. OpenDesign — https://open-design.ai/skills/animate/

A catalog page for Emil Kowalski's **animate** construction skill (from `emilkowalski/skills`, MIT). It is a **UI motion** skill, not a video/motion-graphics generator. It walks an agent through a fixed sequence: should it animate at all, name the purpose in one word, pick the cheapest tool (CSS transition → @starting-style → CSS animation → WAAPI → Motion), restrict properties to transform/opacity, then lock curve and duration from tables.

Hard rules that matter even when we are in Remotion, not CSS:
- Never `ease-in` on an entrance (it delays the moment the viewer is watching). Default ease-out: `cubic-bezier(0.23, 1, 0.32, 1)`.
- Never `scale(0)`. Enter from `scale(0.9–0.97)` + opacity 0.
- Constant motion (progress, a drawing stroke) uses **linear**; on-screen morphs use ease-in-out; marketing/explanatory motion may run longer than the 150–250ms UI cap.
- Stagger group entrances 30–80ms. Delight only at rare/first-time beats.
- Sibling skills: `review-animations` (critique a diff), `improve-animations` (audit a codebase). Also mentioned: `find-animation-opportunities`, `animate-expo` (React Native).

**Example visuals:** the page itself has no demo videos or GIFs. The only image is the OpenDesign marketing OG (soft blurred bird on a pastel field) — product branding, not motion reference. Full skill text was read from the cloned `emilkowalski-skills/skills/animate/SKILL.md` and `RECIPES.md` (button, drawer, toast, stagger, tab indicator, scroll reveal, drag-to-dismiss, crossfade blur).

---

## 2. delphi-ai/animate-skill — https://github.com/delphi-ai/animate-skill

Cloned successfully to `delphi-ai-animate-skill/`. A Claude Code skill for **Next.js/React UI animation**, based on Emil Kowalski's "Animations on the Web" course. Not a video skill, but the easing/spring/type recipes transfer.

Contents: `SKILL.md`, `references/` (easing-and-timing, css-animations, framer-motion, performance-accessibility), and eight TSX examples (no MP4/GIF demos in the repo).

Key techniques:
- Easing cheat sheet: enter ease-out 200–300ms, move ease-in-out 200–300ms, exit ease-in 150–200ms (Delphi allows ease-in on exits; Emil/OpenDesign prefer ease-out on both — we follow Emil + the project: ease-out enter, slightly faster exit).
- Named curves: `--ease-out-quint: cubic-bezier(.23, 1, .32, 1)`, `--ease-out-back` for overshoot.
- Springs: snappy `{stiffness: 400, damping: 30}`, gentle `{200, 20}`, bouncy `{300, 10}`. Exits ~75% of enter duration.
- **text-reveal.tsx** — kinetic typography: split letters, `--index` stagger (`0.03s`), `translateY(100%)` + opacity, `cubic-bezier(0.19, 1, 0.22, 1)`, fill-mode backwards.
- Shared-layout `layoutId` morphs, staggered list variants, popovers that expand from the trigger (never from scale 0).

---

## 3. OneWave — https://www.onewave-ai.com/resources/claude-skills/animate

A **video / motion-graphics** skill, unlike the two above. It scaffolds a standalone Vite + React + Framer Motion project from a natural-language brief, auto-plays in the browser. Optional stacks: p5.js (particles), Three.js (3D), CSS-only (simple type).

Workflow: 3–7 scenes, 3–5s each, 15–30s total; story arc hero → problem → solution → features → CTA; one palette; `AnimatePresence mode="wait"`.

Useful transition vocabulary (we cannot use Framer directly, but the *ideas* map onto Remotion):
- Scene transitions: fadeBlur, scaleFade, slideLeft/Right, **splitHorizontal** (before/after), morphExpand (finale/CTA), clipCircle, wipe, zoomThrough, crossDissolve.
- Element motion: popIn, fadeUp, blurIn, elasticScale, pulse, float.
- Rules: `vw` sizing, every scene has a background treatment, staggerChildren 0.1–0.2, no emojis.

**Example visuals:** none on the page (no MP4/GIF). The GitHub repo `OneWave-AI/claude-skills` only ships `animate/SKILL.md` — no template videos.

**Related skills in the same OneWave catalog** (linked from the monorepo listing, not all opened): `css-animation-creator`, `motion-language-designer`, `typography-scale-builder`, `hyperframes-explainer-builder`, `hyperframes-ad-director`, `hyperframes-local-promo`, `presentation-design-enhancer`, `highlight-reel-scripter`. These sit next to animate as design/motion-adjacent tools.

---

## 4. Revid — https://www.revid.ai/claude-motion-graphics

Not a SKILL.md. A ranked wall of **64 Claude Opus 5.5 motion-graphics videos** from launch week (Sep 23–27, 2026), plus a "Use as prompt" generator. Patterns they themselves measured: 59% open on the finished result (no logo intro), 77% cut fast, median length 29s, 15-second showreel was the breakout format.

Downloaded eight 15s examples from `cdn.revid.ai` and made 5×2 contact sheets (`examples/sheets/`):

| File | Look |
|---|---|
| **stephanlivera** (The showreel that started it, 1920×1080) | Tight one-accent (red/black/cream) cuts. Starburst, giant “CLAUDE”, path-easing diagrams (“Six ways to get from A to B”), worm patterns, perspective grid, then huge kinetic words **EASE** / **LINEAR**. Ends on a logo lockup. First frame is already a graphic, not a title card. |
| **himanshutwtxs** (I make things move, 1920×1080) | Teaching-reel. A blue trail draws a path, type slams “I MAKE THINGS MOVE.”, a red **SNAP**, then **graphs of easing** (linear vs ease-in vs ease-out) with a moving dot, a follow-through particle swirl, a 180° arc. Motion *explains* the idea. Closest to what our compounding curve should feel like. |
| **darel023** (Timing, dark, precise, 1920×1080) | Black field, one orange accent. A bezier path with a glowing diamond, word “motion” then italic serif “feeling”, a “lemma complete” pill, a histogram, then a particle grid collapsing into a spiral. Extremely restrained, typographic, timed. |
| **leonabboud** (Hot orange reel, 1920×1080) | Orange/cream. Giant type, a 3D tile field, “EVERY”, a **+163% counter** with a ring, a rising bar chart, an orbit of dots, a UI card, a blob. Counters and charts as hero props. |
| **condzxyz** (Bauhaus shapes, 1920×1080) | Geometric: a single orange dot on a rule, “motion / motion design” type, worm grid, particle sphere, bouncing dots lining up, a retro HUD of numbers and bars. Shape language carries the cut. |
| **higgsfield-ai** (El Gato Prime, kinetic type, 1920×1920) | Loud kinetic typography (lime/purple): huge stacked words, a running cat, starburst type, mixed with After Effects UI cutaways. Energy is high; typography is the visual. (Square, not 9:16.) |
| **sebastianroehl** (HabitKit, **1080×1920**) | The only vertical example in this set. Dark UI, a **habit grid of colored squares** (“one square for every day”), phone UI slides, checkmark bursts, “Done for today?” type. Directly useful for a streak / daily-compound story. |
| **ajith-io** (15s résumé reel, 1920×1080) | Fast graphic punctuation: two dots, a full-bleed red “EVERY”, a single circle, a morphing blob, a stipple field, a particle ring, a yellow light streak, a typographic seal, “Claude.” Tight poster-like frames. |

---

## Techniques to adopt in today's Reel

Stay inside Waqas's Remotion project (lime theme, Save/Share/Follow end, safe x 60–1020, word-synced captions). Borrow only motion ideas that fit that system:

1. **First frame is the payoff** (Revid 59% pattern + project thumbnail rule). Giant **1%** already fully visible at frame 0 — no fade-in of the hero type.
2. **Motion that explains the idea** (himanshutwtxs / darel023). A large compounding curve draws itself with a traveling dot; day-1 looks flat, day-100 goes steep, the end labels 37×. Stroke progress is linear (constant motion); the *value* is exponential.
3. **Split before/after** (OneWave `splitHorizontal`) for 1% better vs 1% worse — two curves, lime up / red down, landing at 37× vs ~0.
4. **Kinetic but restrained type** (Delphi text-reveal + Revid EASE/SNAP, without the showreel chaos). Staggered word/letter pops on key terms using the project's `pop()` spring, enter from scale 0.94 + opacity, never scale(0). Ease-out (`eOut`) on entrances.
5. **Habit / streak grid** (HabitKit vertical reel) as the twist/do hero: squares fill daily; one miss is fine, two misses break the streak.
6. **Rising 37× counter** (leonabboud +163%) timed to the spoken “thirty-seven times.”
7. **Staggered recap rows** (Emil 30–80ms / project RecapRows) and the existing CtaScene morph (comment box + Save/Share/Follow).

Not adopted: 15-second rapid-cut showreel pacing (our Reel is voice-led, ~45–70s, 0–5 cuts), chrome 3D, AE timeline cutaways, emoji, or a second motion system that would fork the project's easing tokens.
