> **LEGACY (2026-09-29): do NOT use this template for new Reels.** The user rejected the v2 look (dark card, numbered step bar, same voice every time). Build new Reels with `pipeline/build_reel_v4.py` — template `pipeline/templates/reel_v4_example/` (multi-format rotation: NEVER reuse the same layout, format or voice back to back).

# Reel build template v2 (`pipeline/build_reel_v2.py`)

**Every new Reel must be built with this template** (VIRAL-QUALITY STANDARD, 2026-09-25; HOOK_AND_TOPIC_RULES.md §7–8).
Old per-reel scripts and the Remotion setup are legacy and are kept as they were. Don't use them for new Reels.

## What the library does for you (section 8 rules)
| Rule | How v2 enforces it |
|---|---|
| Speech starts within 0.2 s | Each edge-tts segment's leading silence is trimmed (keeps 30 ms). The plan fails if the first word comes after 0.2 s |
| No pause over 0.8 s | Internal TTS pauses over 0.45 s are cut to 0.30 s. There's a 0.16 s gap between segments |
| Logo/loop tail 0.5 s or less | Tail = 0.4 s. By default it re-shows the hook frame so the Reel loops |
| Hook fully visible and moving on frame 0 | You draw scene 1 at full opacity at `lt=0` with motion. pacing_check checks frame0 content and motion in the first 1 s |
| Visual beat every 2–3 s | Every scene lists `beats` (spoken words; `0.0` = scene start is the only allowed number). The plan is checked **before rendering** (max 2.8 s) and there's a subtle punch-in zoom on beats |
| No "you'll learn" / agenda scene | `validate_spec` rejects filler text and `intro/learn/agenda` segments |
| QA frames from scene timings | `out/qa/frame0.png`, start/mid/end of every scene, and `zz_last_frame.png` |
| Voice | en-US-AndrewNeural (rate -4%), word timings from WordBoundary events |
| Palette | `palettes.pick_next_theme` rotation. Kept in `out/theme.json` for rebuilds. `--plan`/`--preview` don't commit history |
| Cover | `thumbnail.make_cover` (Pillow, real downloaded SVG icon from `cover_topic_key`), same font pair as the video |
| Fonts | `fonts.pick_font_pair(spec.topic_type)`: topic-matched pair, different from the previous Reel (`font-history.json`), kept in `out/fonts.json` for rebuilds; `--plan`/`--preview` don't commit. Code = JetBrains Mono. `c.title()`/`c.chip()` shrink to stay in the safe zone for any font |
| Voice sync | Word beats are checked on the rendered frames: each must visibly change the frame within ±0.1 s of the word (fails > 0.15 s). Report `out/sync_report.json`; build exits 1 on FAIL |
| Safe zone | Every `c.draw.text` bbox and chip/badge/title box is tracked at draw time on every frame (incl. the punch-in) against `SAFE_TOP=400` / `SAFE_BOTTOM=380` / `SAFE_SIDE=70` / `SAFE_RIGHT_LOWER=140` (lower half) / headings 420..1500. Report `out/safe_zone_report.json`; build exits 1 on FAIL. Cover text must fit the 4:5 + 3:4 crops (60 px margin). `--safe-check` = check only |
| Caption | SHORT caption (2026-09-26): `caption_line1` hook + `caption_cta` + blank + exactly 5 hashtags via `seo_tags.build_short_caption` -> `caption_seo.txt` + `caption.txt`, plus `alt_text.txt`. `caption_line2`/`caption_body` only with env `BCM_LONG_CAPTION=1` |
| Audio (v3) | SFX + quiet upbeat music bed, ON by default: whoosh on scene cuts, pop on word beats (≥ 0.9 s apart), stamp on stickers, click on dock steps, plus `sfx_events`. Bed ducked to `music_db=-24` dB under the voice's speech RMS (`music_gap_db=-20` in pauses). Mixed to `audio/mix_v3.wav` (48 kHz) → muxed; levels + every SFX in `out/audio_mix_report.json`. pacing_check runs its audio checks on the voice-only track (`--voice`). Off: `sfx=False`, `music=None` or env `BCM_NO_AUDIO_V3=1` |
| Stickers (v3) | `stickers=[R.Sticker("FREE", seg="tool1", at="free")]`: big angled bright badge slammed on the word (1.3x → 1.0 + stamp SFX), one at a time, auto-clamped into the safe zone, counted as a word beat in the sync check. Manual: `c.sticker(text, cx, cy, k=seconds_since_appear)` |
| Progress dock (v3) | `dock=R.Dock(items=[...], steps=["seg_id", ("seg_id", "word"), ...])`: numbered cards at y 1392..1486 (x 160..920), current card highlighted + click SFX, done cards ticked. Scene content must end above `R.DOCK_TOP_LIMIT` (1376) or the safe-zone check fails (`dock_overlap`). Manual: `c.progress_dock(items, current)` |
| Meta | `hook.txt` (3 options + pick + open loop), `topic_score.txt`, `sources.txt`, `script.txt`, `pacing_report.json`, `build_summary.json` |

## Reference style v3 (2026-09-26) — see MASTER_REEL_INSTRUCTIONS.md "Reference style v3"
- **Concrete metaphor** for abstract ideas (map the concept to a real object/scene and animate it), **hook** = big bold on-screen
  promise that matches the first spoken words, voice from frame 0.
- **Stickers** for the key claim of a scene (`FREE`, `O(1)`, `BUG`, `ASKED IN INTERVIEWS`): 1–3 words, max one visible, ~1 per scene.
- **SFX on every major transition/pop** and the **music bed** are automatic; add `sfx_events=[("seg", "word", "typing")]` for code
  typing reveals or `"ding"` for answer reveals.
- **Listicles / multi-step**: always use the **dock** (one card per item, short labels ≤ 9 chars).
- Visual change every 3–5 s at most (the build's beat plan already enforces ≤ 2.8 s); slow zooms on screenshots/code.
- Open-source repo Reels: real repo screenshots/UI (downloaded into `assets/`) + a one-sentence value line per tool.
- End with a clear share/follow CTA. **Never** "comment KEYWORD for a DM" (no DM automation). Still no karaoke captions, sparse text, safe zone.
- Example (this template, all checks PASS): `/workspace/instagram/pipeline/previews/v3_style_preview.mp4`.

## How to use it
**Font per video (user, 2026-09-25): each Reel picks a topic-matched font pair via pipeline/fonts.py; video and cover share it; consecutive Reels differ; JetBrains Mono for code. Voice sync: every visual beat lands on its spoken word (±0.1s), checked by the build.**

**Safe zone (user, 2026-09-26, top heading was cut off): all text inside SAFE_TOP/SAFE_BOTTOM/SAFE_SIDE, enforced by the build's safe-zone check.**
Values (`pipeline/build_reel_v2.py`): `SAFE_TOP=400` (nothing above y=400: IG/FB header UI; 4:5 feed crop starts at 285), `SAFE_BOTTOM=380` (nothing below y=1540: caption/buttons), `SAFE_SIDE=70`, `SAFE_RIGHT_LOWER=140` (below y=960 keep x ≤ 940: like/comment/share column), headings (`c.title`) inside y 420..1500. Helpers place text on `TEXT_TOP=420` (badge), `TITLE_Y=510` (headline), `CONTENT_TOP=640` (first content) .. `TEXT_BOTTOM=1520`, x inset `SAFE_X=90`, lower-half right edge `TEXT_RIGHT_LOWER=920` (20 px pad so the 3% beat punch-in can't push text out). The build tracks every `c.draw.text` bbox and every chip/badge/title box on EVERY rendered frame (after the punch-in), writes `out/safe_zone_report.json` and exits 1 on any violation (`build.py --safe-check` = check only, no mp4). The cover (`thumbnail.make_cover`) must keep all text inside the 4:5 (y 285..1635) and 3:4 (y 240..1680) centre crops with 60 px margin, 70 px from the sides, or it raises. In scene code: start content at `R.CONTENT_TOP`, keep the last chip above `R.TEXT_BOTTOM - 60`, keep wide text in the upper half or left of `R.TEXT_RIGHT_LOWER`, draw text only through `c.draw` (a fresh `ImageDraw.Draw(c.img)` bypasses the check), and register custom text boxes with `c.mark([x0, y0, x1, y1], "label")`.

1. Check whether the slot folder already exists: if `reels/<slug>/out/PREBUILT_READY.md` is there and
   `python3 pipeline/pacing_check.py reels/<slug>/out/reel.mp4` passes, **reuse it** (re-verify, then publish). Don't rebuild.
2. `cp -r /workspace/instagram/pipeline/templates/reel_v2_example /workspace/instagram/reels/reel-<slug>`
3. Edit `build.py`:
   - `SEGMENTS`: one `R.Segment(id, spoken_text, scene_fn, beats=[...])` per idea. Segment 1 = the chosen hook's spoken line, word for word.
   - Scene functions get `c` (`SceneCtx`): `c.lt` = local seconds, `c.w("word")` = when the word is spoken, `c.p(t0, dur)` = 0→1 progress,
     helpers `c.badge() c.title() c.chip() c.arrow() c.icon(lucide_name) c.progress_bar() c.sticker() c.progress_dock()`, colours `c.ACCENT c.CARD c.GOLD c.GREEN c.CYAN c.RED c.WHITE c.MUTED`.
   - A beat must be a **visible** change (something appears, moves, or gets highlighted). pacing_check measures real pixel change,
     so a declared beat that doesn't change anything still fails `max_static_gap`.
   - Keep text sparse: a headline of 6 words or fewer plus short labels. No karaoke/subtitle captions.
   - Fill in the `ReelSpec` fields: cover, SEO topic, caption line 1 + CTA, alt text, 3 hooks, topic score, sources, and the v3
     options (`stickers`, `dock` for listicles, optional `sfx_events`; audio is on by default).
   - Set `topic_type=` (`code`, `ai_news`, `vs`, `backend`, `mistakes`, `general`) so fonts.py picks a fitting pair. `font_prefer=` forces a `fonts.PAIRS` id.
   - Voice sync: key every visual to its word with `c.w("word")` (start the animation ON the word, e.g. `ease_out` from `c.w(...)`, not a ramp that begins before it) and list that word in `beats`.
   - Code Reels: save the snippet in `assets/`, **run it** (e.g. `node assets/snippet.js > assets/snippet_output.txt`) and `assert` both in build.py.
4. `/workspace/.venv-ig/bin/python build.py --plan`: voice + timeline + beat-gap check (a few seconds, cached TTS).
5. `/workspace/.venv-ig/bin/python build.py --preview 0,1.5,10`: check stills in `out/qa/preview_*.png` (each preview also prints its safe-zone result). `build.py --safe-check` renders every frame (no mp4, ~4 s) and runs only the safe-zone check.
6. `/workspace/.venv-ig/bin/python build.py`: full render (~20 s for a 45 s Reel, 8 processes). It ends with `pipeline/pacing_check.py`
   and exits 1 if pacing, the voice-sync check or the safe-zone check (video text or cover text) fails.
7. Review `out/qa/*.png`, `out/cover.png`, the caption/alt/hook files, and run the §7 checklist. Then write `out/PREBUILT_READY.md`
   (if it's built ahead of time) or publish per MASTER_REEL_INSTRUCTIONS.md.

Use the venv python (`/workspace/.venv-ig/bin/python`): it has cairosvg, Pillow+raqm, numpy and edge_tts. The system python3 lacks cairosvg.
`--force-tts` regenerates the voice after text edits (otherwise segments are cached by text hash).

Reference build: `/workspace/instagram/reels/reel-js-event-loop-guess-output/` (Calendar V2 Day 1 slot 1).
