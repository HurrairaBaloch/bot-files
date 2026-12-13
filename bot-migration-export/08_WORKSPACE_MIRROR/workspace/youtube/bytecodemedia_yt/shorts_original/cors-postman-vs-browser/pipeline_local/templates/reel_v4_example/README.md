# reel_v4_example — multi-format Reel template (builder: `pipeline/build_reel_v4.py`)

**Rule (user, 2026-09-29, updated 2026-10-02): NEVER reuse the same layout, format, music or cover back to back; covers must
look different on the grid.** v4 enforces it: format, music bed, SFX set and cover style each differ from the previous Reel.
**Voice is FIXED: en-US-AndrewNeural (+6%) on every Reel, never rotate** (`rotation.FIXED_VOICE`; `voice=` in the spec is ignored).
Publish: Facebook Page only (Instagram paused, incl. 11:00). Hashtags: set `hashtags=[5 topic-matched tags]` from the calendar
(no #coding/#programming/#tech fillers; `seo_tags.py` refuses them).
`build_reel_v2.py` / `reel_v2_example` are legacy only (dark card + numbered step bar = the look the user rejected).

## Steps
1. `cp -r pipeline/templates/reel_v4_example reels/reel-<slug>` (folder is taken from the file location).
2. If `out/PREBUILT_READY.md` exists and `python3 pipeline/pacing_check.py <folder>/out/reel.mp4` passes: REUSE, don't rebuild.
3. Edit `build.py`: segments, caption fields, hook options, topic score, sources, `topic_type`, `cover_title` (1–4 words),
   `cover_kicker`, code assets + `code_checks`.
4. `/workspace/.venv-ig/bin/python build.py --plan`: voice timings, beat plan, and the **rotation pick** (prints the
   previous and chosen format/music/sfx/cover; voice is always Andrew). Fix any PLAN FAIL.
5. `build.py --preview 0,3,7` → `out/qa/preview_*.png` (look at them).
6. `build.py` (full): renders `out/reel.mp4`, `out/cover.png`, `out/qa/*.png`, checks sync / safe zone / cover / pacing,
   writes `caption_seo.txt` (5 tags), `rotation_used.json`, `build_summary.json`; on PASS commits the rotation to
   `v4-rotation.json` + a `format=… voice=… music=… sfx=… cover=…` line in `rotation-log.md`.
   `--sample` renders without touching any history (demos). `--format X` forces a format (still must differ).
7. Watch the whole mp4 + cover before publishing. Put `format=<id> voice=en-US-AndrewNeural` in the publish log line too.

## Segments = (spoken text, ONE visual element)
Elements (`pipeline/v4/elements.py`) say WHAT is shown; the rotating FORMAT decides how it looks and moves, so the same
spec renders in every format (meme / ide / whiteboard / versus / news):
- `Big(text, sub, kicker, text_at, sub_at, stamp, stamp_at, tone)`: giant payoff. **Hook: `text_at=None` so the payoff
  ("10,000", "0 ROWS") is full size on frame 0**, and it must match the first spoken words.
- `Code(lines, file, focus, focus_at, marks=[(line,"bad"|"good",word)], label, label_at, label_tone, output, output_at)`:
  lines must exist verbatim in a real file under `assets/`, and `code_checks=[CodeCheck(cmd, expected_lines, source)]`
  runs it and asserts the output (build fails otherwise). JetBrains Mono is used for code automatically.
- `Flow(nodes, at, bad_node, bad_at, burst_at, good, note, gate, gate_at)`: 2–4 node diagram.
- `Versus(a, b, a_sub, b_sub, a_label, b_label, question, a_at, b_at, winner, winner_at)`: YOU vs SENIOR DEV / quiz.
- `Steps(items, at, title)`: 2–4 lines landing one by one (NOT a numbered progress bar).
- `Cta(text, sub, at, sub_at)`: closing payoff + share line.

Every `*_at` is a **spoken word of that segment** (`"word"` or `("word", n)` for the n-th occurrence) → a voice-synced
reveal + SFX (checked ±0.1 s). `None` = visible from the first frame of the scene. Rules checked by `--plan`:
first word ≤ 0.2 s, beat gap ≤ 2.8 s, **a reveal word must be ≥ 0.40 s after its scene cut** (otherwise reword, e.g.
"The fix: share one promise…" instead of "Share one promise…", or key a later word).

## Formats (`pipeline/v4/formats/`)
| id | look | fits |
|---|---|---|
| meme | bright yellow/pink/lime/white halftone BG, giant poster type, neo-brutal boxes, slam cuts + zoom punches | anything |
| ide | full-screen editor (dark/light/solar), camera zoom + pan to the focus line, red/green line bands, terminal output | code, bugs, interview traps |
| whiteboard | paper (grid/dots/board), hand-drawn marker strokes, sticky notes, circled answers | concepts, system design, flows |
| versus | split two-colour BG, VS badge + countdown ring, A/B slide-ins, loser crossed out, CORRECT sticker | X vs Y, quizzes, mistakes |
| news | photo-like drifting gradient (sunset/ocean/mint/dusk), BREAKING headline card + live ticker, code screenshot window, notification/alert cards, two social posts for A/B | AI news, model/tool launches, repos, incidents |
Restrict with `allowed_formats=[...]` if content only fits some formats (e.g. a pure code puzzle). `format=` is only a
preference; the rotation still refuses the previous Reel's format.

## Audio
Voice is FIXED (en-US-AndrewNeural +6%, never rotated), beds rotate
(lofi / electro / marimba / synth pulse / quiz pizzicato / upbeat), SFX sets rotate (punchy / digital / paper /
gameshow / classic). All CC0, see `pipeline/assets/LICENSES.md`. Mix → `audio/mix_v4.wav` (bed ducked ≈ −23 dB).

## Covers
Each format draws its own cover (`Format.cover`): huge 2–4 word title (checked ≥ 50% of the frame width, inside the
4:5 grid crop), format-specific background. The cover style rotates with the format.
