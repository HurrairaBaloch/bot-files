# Reference Reel study — 15 Nov 2026b (PKT)

Study folder: `/workspace/research/ref_reels_2026-11-15b/`
Sheets: `DfL_i9Nz-y5/sheet.png` (16 frames), `sheet_24.png` (animation sheet)
Motion strips: `motion_drop.png` (0–3.6 s), `motion_flash.png` (15–19 s)
Keyframes: `DfL_i9Nz-y5/keyframes/`
Project copy: `/workspace/video_project/ai-yotube/01_references/instagram/25_DfL_i9Nz-y5.*`

Waqas asked specifically for **video style, representation style, and animation**. The current ByteCode look is unchanged. New devices are optional templates only.

---

## The Reel

- URL: https://www.instagram.com/reel/DfL_i9Nz-y5/
- Handle: **@doagenticly** (Do Agenticly | Growth & AI, uploader_id `29779846194`)
- Uploaded: 1 Nov 2026, 10:35 PKT · **51.1 s** · 1080×1920 · 30 fps · high bitrate (~3.6 Mbps)
- 1,618 likes, 2,154 comments (the comment CTA clearly worked)
- Caption: “Comment REHOOK and I’ll DM you a free PDF with 20 copy-paste rehook lines.”

**Topic.** Why retention drops at 3 seconds is not a “bad hook” or a “long video.” The mistake is **answering the hook too early**. Three-step fix: (1) delay the answer, open one more question first; (2) add a mid-video rehook; (3) end the video the moment the payoff lands. The Reel is built on that same structure and says so.

---

## Visual style (representation)

Acid **lime on black**, close to our existing `lime` theme (`#C6FF3D`). Dark rounded chart cards, a soft lime **halftone vignette** on the left, a thin top chrome that names the *current beat of this very Reel* (`01 · RETENTION` … `THIS REEL · HOOK / DELAY / REHOOK / PAYOFF`). Headlines are white sans with **lime highlight pills** on the key words (“3 sec”, “hook”). Footer lockup stays put.

The concept is drawn as a **retention graph**, not as a bullet list:

- Eyeball avatars *sit on the line* as “people still watching.”
- A giant **100%** becomes **12%** when the curve falls; the card border flips from lime to red.
- Wrong causes are crossed out (HOOK ✕, LENGTH ✕); the real fault is a lime pill “? 1 GALTI.”
- A gift box with a lime ribbon is the delayed **JAWAB** (the answer), later padlocked, with a “JAWAB AAGE / LATE” tag.
- A **film-strip timeline** of HOOK · DELAY · REHOOK · PAYOFF, with a playhead on the active beat.
- A **checkered finish line** on the corrected, almost-flat graph, and a huge rotated **FLAT ✓** stamp.
- After the payoff, a red arrow and “+1s / +2s / +3s” marks show that every extra second after the answer makes people scroll; “viewer left −1” chips stack up.
- Close: a comments UI, letter tiles, and a “20 rehook lines” PDF card. Keyword: REHOOK.

The 3-step recap is a dashboard (`01 DELAY`, `02 REHOOK`, `03 END ON PAYOFF`), not a wall of text.

---

## Animation techniques (this is the distinctive part)

Studied at 10 fps on the hook drop (0–3.6 s) and the lime invert (15–19 s).

**The graph drop is a whip, not a slow ease.** From 0–0.8 s the line is flat at 100%, riders already on it. Around **1.0 s** the curve plunges and the number jumps 100% → 12% in roughly 0.3 s (almost linear through the cliff, then it settles). The border turns red in the same beat. **Annotations arrive after the fall**, staggered: HOOK, then LENGTH, then SCROLL −8, then “? 1 GALTI.” The headline never moves. There is no camera orbit; the frame is locked. If there is a scale, it is tiny — the drama is the line and the colour, not a zoom.

**Stamps slam with a short overshoot.** “HOOK ✓”, “JAWAB DE DIYA”, “THE END”, “FLAT ✓”, “REHOOK” are chunky, slightly rotated (−8° to −12°) rubber stamps. They pop from about 0.94, overshoot, and land. Not a TitleSlam (which is huge glowing type) and not a small mono pill.

**Full-bleed lime invert is a scene, not a 2-frame flash.** At ~15 s the entire frame cuts to lime and stays there for about four seconds. Elements *build on the lime field*: the JAWAB box, a ring of sad faces, a “Toh trick ye hai ki…” script line that trails off (the answer is visually withheld even here), an attention battery, burst rays, then the inverse stamp. Around 19 s it cuts back to black. Use this as its own Sequence.

**Other motion, in the order it appears.**
- Path-draw: a dotted “TEASE” line from the hook on a phone to the gift box.
- A curiosity / attention bar that fills (68%, battery 97%).
- Radial burst rays behind the punch.
- Film-strip playhead walking beat to beat.
- Eyeballs as rider particles on the curve (and as a ring of leavers around the early answer).
- After-payoff: red step-down tags (+1s, +2s, +3s) and a stack of “viewer left” chips.
- Scissors / THE END cutting the strip after PAYOFF — nothing after the reveal.

**How elements build.** One persistent canvas per beat. First the chart (or the phone, or the gift). Then the line or path. Then the number. Then the stamps and verdict pills. The top chrome and the headline stay; only the mid-frame diagram changes. Scene changes are hard cuts or the lime invert, not 3D camera moves.

**Easing rules we should copy, without changing house motion.** Keep ease-out on entrances and the 0.94 scale rule. For a *metric cliff*, allow a short nearly-linear whip on the line itself (the fall is the event). Stamps can use a slightly snappier spring than a normal card (higher stiffness), still never `scale(0)`.

**Script craft, not just pictures.** The Reel delays its own answer, puts a rehook in the middle (“did you notice this Reel is built this way?”), and stops when the flat-graph payoff lands, then one CTA. That 3-step spine is worth using on ByteCode scripts: delay the definition, open one more question, end on the payoff, then Save/Share/Follow.

---

## What was already covered (not rebuilt)

`TitleSlam` is a poster name, not a rotated stamp. `LevelMetric` is a hero number and a bar, not a line that falls. `StatTiles` are three numbers. `CtaScene` already types a comment keyword. `lime` theme already exists. No need to add eyeball mascots, a halftone background (leave `Background` alone), or a gift-box prop.

## New optional components

Added to `src/shared/styles.tsx`. Demo composition: `StyleDemos15b` (original `StyleDemos` / `StyleDemos15` unchanged).

Renders: `/workspace/research/ref_reels_2026-11-15b/demos/`
- `style-demos.mp4` (12 s combined)
- `14_DropGraph.mp4`, `15_DropGraphStamp.mp4`, `16_AccentFlash.mp4`, `17_FilmStrip.mp4`
- `DEMOS_SHEET.png`

```ts
import { DropGraph, StampSlam, AccentFlash, FilmStrip } from "../../shared/styles";
```

1. **Drop graph** — `DropGraph`  
   A chart that can `drop` (100% → 12%, line and border go red, rider dots) or stay `flat` (with an optional dashed “ghost” of the bad path and a checkered finish line). Use for latency, error rate, cache-hit ratio, QPS, conversion, a queue blowing up — any “the metric falls, here’s why.”

2. **Rubber stamp** — `StampSlam`  
   Rotated accent stamp with a short overshoot (`FLAT ✓`, `TOO EARLY`, `THE END`). Sit it on a graph or a flash.

3. **Accent invert punch** — `AccentFlash`  
   The whole frame flips to the accent colour for a few seconds, one short line, optional inverse stamp. Use as its own Sequence. Do not use it as a new default look.

4. **Film-strip playhead** — `FilmStrip`  
   Named beats with the active cell lit (HOOK · DELAY · REHOOK · PAYOFF, or any short process).

Existing Reels import nothing from this file. One new device per Reel, two at most.

Preview:

```bash
cd /workspace/video_project/ai-yotube/04_projects/remotion-studio
npx remotion render src/index.ts StyleDemos15b /tmp/style-demos-15b.mp4 --concurrency 3
```

---

## Files touched

Backups (timestamp `20261115_0042`): `Root.tsx`, `styles.tsx`, `style-demos/Video.tsx`, `urls.txt`, `01_references/README.md`, `TOPIC_BANK.md`, and the 15 Nov `LEARNINGS.md`.

Added or appended, without changing existing Reels or `ui.tsx` / `brand.ts` / `Kit.tsx` / `VideoShell.tsx`:
- Four new exports in `src/shared/styles.tsx`
- `StyleDemos15b` in `src/videos/style-demos/Video.tsx`
- `Root.tsx` registers that composition only
- `25_DfL_i9Nz-y5` plus the URL and a README note
- This file, a short pointer at the end of the 15 Nov LEARNINGS, and new rows in `TOPIC_BANK.md`

`npx tsc --noEmit`: **clean (exit 0).**
