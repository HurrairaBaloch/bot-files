# Reel upgrades (Nov 27, 2026): how a new Reel uses them

Source brief: `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\video_project\style\REFERENCE_UPGRADES_2026-11-27.md`. Reference clips: `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\refs_1127\ref{1..4}_*_crop.mp4`
(contact sheets in `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\refs_1127\sheets\`). Never open Instagram for these.

**What stays locked:** "How X works" title · a big, real, checkable number on frame 0 · numbered steps · one device (two at most)
from `src/shared/styles.tsx` · `InterviewSayThis` recap (step count = what is on screen) · "Could you explain X?" `CtaScene`.
Themes, `TopBar`, `Background` and `CtaScene` are unchanged. Voice is unchanged: en-US-AndrewNeural, +8%.
**Do not shorten.** The upgrades ADD ~6-8 s (the `save` and `edge` beats). Do not trim steps to make room for them.

All new code lives in **`04_projects/remotion-studio/src/shared/ReelUpgrades.tsx`**. Old videos still use `VideoShell` and are untouched.
Working proof (not a Reel): composition **`ReelUpgradesDemo`** (`src/videos/reel-upgrades-demo/Video.tsx`, reuses the JPEG timing
read-only) and **`AnalogyGallery`** (every analogy icon on one frame). Stills: `03_exports/_frames/reel_upgrades_1127/`.

## 0. Quick start for the prebuild

1. Copy `05_scripts/TEMPLATE_reel_1127.script.example.json` to `05_scripts/<id>.script.json` and fill it in. Scene order:
   `hook → problem → question → step1 (analogy) → step2 → step3 → twist → step4 → save → recap → edge → cta`
   (keep your usual number of steps; the ids only need to match what you pass to `wf()`).
2. `..\.venv\Scripts\python.exe 05_scripts\new_video.py 05_scripts\<id>.script.json`. The scaffold now starts on `ReelShell`.
3. Build scenes in `src/videos/<id>/` with the pieces below. Wrap the video in `ReelShell`, **not** `VideoShell`.
4. `npx tsc --noEmit -p .` → stills (frames 0, 45, the analogy, a camera move, save, recap, edge, cta) → render (concurrency 3).
5. `..\.venv\Scripts\python.exe 05_scripts\finalize_video.py <raw> <final> --tp=-2.0` then
   `..\.venv\Scripts\python.exe 05_scripts\check_loudness.py <final>` (must print PASS: -14 ±1 LUFS, TP ≤ -1.5 dBTP).

```tsx
import { ReelShell, HookStage, AnalogyCard, Camera, Drift, SaveForInterview, CliffhangerCard, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { CleanSeq, CtaScene } from "../../shared/Kit";
import { InterviewSayThis } from "../../shared/styles";

const cues = [ sfx(wf("hook", "500"), "chime"), sfx(wf("step1", "waiter"), "pop"), sfx(wf("step2", "step"), "whoosh"), /* ... */ ];
warnMotionGaps("<id>", [...cues.map((c) => c.f), /* camera key frames, other pops */], data.durationInFrames);

export const XVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <ReelShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><HookStage title="How X" number="500" label="PAGES" sub="answered in 2 s" numberAt={wf("hook", "500")}>{/* topic visual y 660-1250 */}</HookStage></CleanSeq>
    ...
  </ReelShell>
);
```

## 1. Hook: surprise line in the first 2 s, moving at frame 0

- **Script:** the `hook` scene is ONE short line (≤ 10 words) that is a surprise, a "you're wrong", or high stakes, with the
  number spoken early. Patterns: `Interviewer asked: how does X do <number> <thing>?` ·
  `If you think <common belief>, you're wrong.` · `<number> <things> in <time>. How?`
  Use the **"Interviewer asked:"** framing when the topic is a classic interview question; otherwise drop it.
  At +8% the voice says ~5-6 words in the first 2 s (0.35 s lead silence), so put the tension word/number in the first 6 words.
- **Visual:** `<HookStage title="How X" accent="works" number="10×" label="SMALLER PHOTO" sub="36 MB → 3.6 MB" numberAt={wf("hook","10")} asked="INTERVIEWER ASKED" />`
  - title + number card are fully readable on frame 0 (locked rule), and the frame is already moving: push-in that started
    before frame 0, a light sweep across the number card, blinking caret on the chip. `asked={false}` hides the chip.
  - `children` = the topic visual under the number card (y ~660-1250).
  - The number must be real and checkable: keep the source note at the top of `Scenes.tsx` as before.
- The separate cover composition (`<Id>Cover`) is still made as before.

## 2. Real-life analogy drawn on screen (one per Reel, early in step 1)

`<AnalogyCard preset="waiter" real="A *waiter* carries orders to the kitchen" tech="An *API* carries requests to the server" at={wf("step1","waiter") - s0} techAt={wf("step1","exactly") - s0} top={640} count={1} />`

- Presets (`ANALOGY_ICONS`): `kitchen, cook, waiter, bouncer, mail, mailbox, library, toll, lock, key, phonebook, receipt, queue, map, shelf`.
  See them all: `npx remotion still src/index.ts AnalogyGallery x.png --frame=59`. Custom: `paths={["M..", ...]}` (24×24 line art).
- `count` 1-4 repeats the icon (e.g. 3 cooks sharing a kitchen). The icon draws itself (stroke draw-on), then the real-life line,
  then the "≈ tech" mapping. `*word*` = accent. Times are scene-local (`wf(...) - sceneOf(id).startFrame`).
- It occupies about y 640-960; put the step's diagram under it or let the `Camera` move on to it.
- The analogy is not a "device" from `styles.tsx`, so it does not count against the 1-2 device limit.

## 3. Sound: SFX on every visual change + low music bed

- Cue builder: `sfx(frame, kind, volume?)`: give the frame of the visual change; it applies a lead so the transient lands on it.
  | kind | use for | default vol (`SFX_VOL`) |
  |---|---|---|
  | `pop` | text / card / chip appears | 0.50 |
  | `whoosh` | camera pan/zoom, scene change | 0.35 (ReelShell already adds a 0.22 whoosh on every scene start) |
  | `click` | UI press, toggle, typing, cursor click **(new)** | 0.50 |
  | `buzz` | wrong / error / red state | 0.40 |
  | `chime` | fix / success / big number lands | 0.55 |
  | `tick` | counters, small step marks | 0.45 |
- Files: `04_projects/remotion-studio/public/audio/sfx/{pop,whoosh,click,buzz,chime,tick}.wav` (all synthesized in-project, no
  third-party licence; `click.wav` made by `09_tools/make_sfx_click.py`). Music: `public/audio/bed.mp3` (synthesized ambient bed, -24 LUFS).
- `ReelShell` mixes: voice 1.0 · bed **0.13 under speech (~21 dB below the voice)**, rising to **0.19 in pauses > ~0.5 s**, smooth
  9-frame ramps, **looped** (bed.mp3 is only 75 s), 24-frame fade-out at the end. Constants: `MUSIC` in ReelUpgrades.tsx. Never raise
  the bed above 0.2; the music must never be louder than the voice.
- Don't put an SFX on every caption word (too busy). One SFX per *visual* change: pops, camera moves, UI clicks, red/green states.
- Loudness: finalize normalises the whole mix. Proof (`ReelUpgradesDemo` mix): raw -20.4 LUFS → final **-14.0 LUFS, TP -1.9 dBTP: PASS**.
  Always use `--tp=-2.0` and then `check_loudness.py`. If TP fails, lower the loudest chime/pop volumes by 0.1 and re-finalize.

## 4. Word-synced keyword captions (the default now)

- `ReelShell` renders **`KeywordCaptions`** by default (`captions="keyword"`). The old long pill is only used with `captions="pill"`.
- 1-3 words at a time (phrases split at punctuation and pauses > 0.6 s, one-word phrases glued to a neighbour, then balanced groups,
  e.g. 4 words → 2+2, 7 → 3+2+2). Each word pops in when spoken (scale 1.28 → 1 with a small lift); unspoken words are laid out
  but hidden, so the line never jumps. A chunk always stays on ONE line (font auto-shrinks from 84 px down to 56 px).
- Keywords: words marked `*like this*` in the script, plus any word with a digit (`keyNumbers`), in the Reel's accent with a glow.
  `captionProps={{ keyStyle: "box" }}` gives the ref-4 style (accent block behind the keyword).
- Band: centred at y 1405 (inside 1310-1500). Keep diagrams above y ~1270. `captionProps={{ hide: [[from, to]] }}` hides captions
  while a full-screen stamp or flash is up.
- Mark 1-2 keywords per sentence in the script; too many stars = nothing stands out.

## 5. Continuous flow: pan/zoom instead of hard cuts, motion every 1.5-2 s

- **`Camera`**: put the steps on ONE tall board (children absolutely positioned in board coordinates) and move between them:
  `<Camera keys={[{at:0,x:540,y:300},{at:wf("step2","step")-s0-6,x:540,y:900,zoom:1.05},{at:...,x:540,y:1500}]}>…</Camera>`
  Viewport y 380-1270 with soft masked edges; the headline (`Headline`/`SceneTitle` from Kit/ui) stays outside the camera and
  crossfades. Start each move ~6 frames before the spoken word and add `sfx(at, "whoosh")`. Default move = 20 frames ease-in-out.
  Wrap step1 → step4 in one `CleanSeq id="step1" to="step4"` so there is no hard cut between steps.
- **`PushIn`** (slow zoom, `start` may be negative) and **`Drift`** (gentle float) keep held boards from going still.
- **`warnMotionGaps(label, frames, duration, 60)`** logs every stretch > 2 s with no new visual change (pass cue frames + camera
  keys + other pop times). Fix every gap it prints (add a pop, a counter tick, a highlight, or a camera nudge).
- Inside one scene, still use `CleanSeq` (Kit) between different scenes; avoid more than ~3 cross-fades in a Reel.

## 6. INTERVIEW PREP badge + "save this for your next interview"

- `ReelShell` shows **`InterviewPrepBadge`** by default: small, persistent, in the top-bar row right after the category pill
  (x ~340-600, y ~124), same entrance as the TopBar. If the row is crowded it drops to x 60, y 200. It **never** sits on the right edge
  (IG like/comment/share). `badge={false}` turns it off; `badge="INTERVIEW CHEAT SHEET"` changes the text (keep ≤ 16 chars).
- **`save` scene** (~2 s) right before the recap. Script: `*Save* this for your next *interview*.` Visual:
  `<SaveForInterview at={wf("save","save") - sceneOf("save").startFrame} />` (bookmark draws and fills on "save"). Add
  `sfx(wf("save","save"), "pop")`.
- Then the unchanged `InterviewSayThis` recap (step count = steps on screen = the number spoken: "Four steps, ...").

## 7. Ending: edge-case cliffhanger + the existing CTA

- **`edge` scene** after the recap: `Now the edge case. What if <*edge case*>? *Comment* how you'd fix it.`
  Visual: `<CliffhangerCard question="What if the server *dies* mid-request?" at={...} promptAt={wf("edge","comment") - s0} />`
  (amber "⚠ EDGE CASE" tag on a dark plate, big question, "Comment how you'd fix it" row with a bouncing arrow).
  Pick a REAL edge case of the topic that has a known answer (so comments can be answered).
- **`cta` scene** unchanged: `CtaScene` with "Could you explain *X*?". The `typedText` can be the short fix keywords.

## Pitfalls

- **Right edge:** nothing new right of x ~900 in y 600-1700 (IG buttons). Badges/labels go left or centre.
- **Red/amber text on warm themes** (orange, magenta) always sits on a dark plate (`rgba(0,0,0,0.75)` + coloured border).
- **Frame 0:** must be readable AND moving: use `HookStage` (or your own hook wrapped in `PushIn start={-12}`), never a fade-in from black.
- **Theme:** rotate the accent per Reel (the previous one was lime). Do not change themes in `brand.ts`.
- **Loudness:** finalize with `--tp=-2.0`; run `check_loudness.py`. Don't raise `MUSIC` values.
- **Length:** keep the same depth as the JPEG/GPS Reels (~70-80 s) plus the save/edge beats. Never cut steps.
- **Captions:** if a keyword chunk looks too long, shorten the sentence in the script, not the caption code.
- Do not use the old `VideoShell` for new Reels (it has the long pill and an un-looped bed).
