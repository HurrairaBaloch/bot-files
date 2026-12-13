# UPDATE 2026-10-31 21:50 PKT (tech expert approved): tech_terms.py + stack/queue/cache; bottom word captions stay (row bottom y=1620 <= 1635) and *starred* top-caption key terms get the same accent glow there; code cards <=3 lines auto-fit up to 72px (longest line fits 884px), longer cards 48-60px; cache `reqs[].at` accepts "@phrase" cues. Test: /workspace/scratch/motion_test3 (hardware-copper, tree + cache + counter, ALL_GATES PASS).

# LATEST OVERRIDE 2026-10-31 21:36 PKT (Waqas via tech expert) - CONCEPT MOTION + DYNAMIC CAPTION. All earlier rules stay (font, 60fps, safe box, end card, themes, 3s hold).
1. Crossfade between items is now 0.2s (Patterns.tsx XF).
2. Code cards with <=3 lines: taller rows (lh 1.7) + an OUTPUT strip under the code (`badOut` / `goodOut`, crossfades with the swap) so the card has no empty space.
3. Top caption is DYNAMIC: still ONE 4-7 word caption, its words reveal in sync with the voice (props.words from build.py faster-whisper), *key terms* flash into the theme accent with a short glow. Unmatched/paraphrased words are capped to at+0.15+0.4*i so the row is never empty. Frame-0 caption stays fully visible at frame 0. Soft gate `soft_dynamic_top_caption`.
4. Motion must LITERALLY mirror the concept: new `stack` {items, step, pops, popAt} (plates drop/pile, top pops), `queue` {items, step, deq, deqAt} (line up at back, front leaves), `tree` {levels[][]} (root sprouts, branches draw down), `cache` {reqs[{key,hit,at}], app, cache, db, hitMs, missMs} (packet App->Cache HIT back / MISS ->DB). popAt/deqAt accept "@phrase" (made relative by build.py). No generic shapes when a literal one exists.
5. VARY the motion set between videos: build.py prints MOTION_VARIETY PASS/WARN (gates/motion_diff.py) and checks.py soft gate `soft_motion_set_differs_prev` warns if the set equals the previous toolkit Reel's or the same-day other slot's.
6. Formats that work: "Guess the output" bugs, code hacks, "X explained in 30s".
7. Test: /workspace/scratch/motion_test2 (ai-purple, stack vs queue; springwords+stack+queue+dotwave+sphere+shine, tree/cache as stills; ALL_GATES PASS).

# LATEST OVERRIDE 2026-10-31 20:00 PKT (Waqas via tech expert) - MOTION TOOLKIT for every NEW Reel. All earlier rules stay; Nov 1 Reels post AS-IS (not rebuilt).
DO NOT CHANGE: Inter font, 60fps ease-out smoothness, captions, safe box (x40-940, y285-1635), logo + SUBSCRIBE end card, per-topic themes, 2-4 patterns rule.
1. Components in `pipeline/remotion/engine/src/Motions.tsx` (ported from /workspace/scratch/mg_test/src/MG.tsx, reference clip mg_test.mp4; MG.tsx itself is never edited). Spec field `"motions": [...]` in spec_src.json, same timeline as `blocks` (`at`/`off`/`top`/`height`, "@spoken phrase" cues; inner cue times relative to `at`). Colours come from the theme only.
   `springwords` {words[], accent[idx], sub} staggered spring word pop-in title/keywords | `drawgraph` {lines[{pts[[x,y] 0..1], c, at, dur}], nodes[], labels[], caption} self-drawing line + tracing dot | `typing` {title, cmd, out[], cps} terminal typing + blinking cursor | `dotwave` {cols, rows, label} dot grid ripple ("data"/"many items") | `counter` {value, from, label, sub, dur, prefix, suffix, decimals} glowing rolling number | `shine` {word, items[]} metallic shine recap keyword | `sphere` {label, nodes} rotating 3D dot sphere ("distributed"/"global") | SliceZoom = `"tr": "slice"|"zoom"` on any block/motion entrance (sparingly, <=2 per Reel).
2. Pick 2-3 motions that FIT the topic per Reel (never all). Sync to the voice at normal narrated pace (no fast cuts). Soft gate `soft_motions_2_3` (checks.py) warns unless 2-3 distinct motions (a `tr` counts as 'slicezoom').
3. Next-build nits now in the engine: cards/code/terminal fill the full safe width (884px), code >=48px; code BAD->GOOD is two steps (key line highlight at `hlAt`, default swapAt-1.2s, then in-place crossfade swap - no flip, no blank frame); items crossfade (an item stays until the next starts, 0.35s overlap). Soft gate `soft_max_hold_3s` (pixel diff of the content area) warns on any visual hold > 3s.
4. Test/reference: /workspace/scratch/motion_test (code-graphite dark; typing + counter + drawgraph + strike/code/checklist; all hard gates PASS; grabs out/motion_*.png, out/contact_sheet.png).

PREBUILD STEP (8:12): after choosing themeId, pick 2-3 toolkit motions that fit the topic (e.g. security/global -> sphere; data -> dotwave; CLI -> typing; history/flow -> drawgraph; stats -> counter; recap -> shine; titles -> springwords), write them into spec_src.json `motions`, and list them in the review pack. Builds no longer need fix_blocks.py (build.py makes @-anchored swapAt/hlAt/startAt relative).

# LATEST OVERRIDE 2026-10-31 19:40 PKT (Waqas via tech expert) - TOPIC THEMES for every NEW Reel. Nov 1 Reels (senior-code-rules, vpn-how-it-works) post AS-IS; do not rebuild them or touch their APPROVE.json.
DO NOT CHANGE: Inter font, caption style/animation, 60fps ease-out smoothness, safe box, logo + SUBSCRIBE end card.
1. Every topic gets a clearly different look: background TYPE (dark / light / gradient / tinted), accent palette, text + keyword colours. Library: `pipeline/remotion/engine/src/themes.json` (TS: `engine/src/theme.ts` THEMES). Set `"themeId": "<id>"` in spec_src.json; build.py expands it into props.theme (+ themeId).
   security-navy (dark: security/VPN/auth) | network-teal (dark: networking/DNS/HTTP) | ai-purple (deep-purple gradient: AI/LLM/ML) | db-green (light: databases/SQL) | career-amber (warm amber tint: career/jobs) | cloud-sky (light-blue gradient: cloud/devops) | code-graphite (dark: languages/coding) | hardware-copper (dark: hardware/CPU/OS) | web-coral (coral tint: web/frontend) | systems-slate (light slate: system design/linux/CS basics).
2. Never share a background or palette between two Reels in a row or the two Reels of the same day. If two same-day topics map to the same category, pick the neighbouring theme (e.g. security-navy vs network-teal).
3. Subtitle pill is picked automatically by bg luminance (`pillStyle()`): light pill on light bgs (unchanged), dark outlined pill (rgba(8,10,18,.82) + accent ring) on dark/gradient bgs. Never force a light theme to make captions readable.
4. Soft gate `soft_theme_differs_prev3` (gates/theme_diff.py via checks.py): compares theme id, bg (props bgBase + mean bg sampled from the mp4 margin) and accents (CIE76 deltaE, warn < 20) against the previous 3 Reels (calendar-v2-progress.json prebuilt/history + PUBLISHED.json) and the same-day other slot. WARN only; reviewer checks out/theme_diff.json. Log `theme=<id>` for every Reel in rotation-log.md.
5. 8:12 prebuild: choose themeId per slot from topic category BEFORE building, run theme_diff.py, change theme on any WARN, and list the theme in the review pack + rotation-log.
6. checks.py lit metric is now theme-aware (content vs the frame's own bg) so dark themes are not misread as empty frames.

# Remotion smooth Reel: build steps (2026-10-29)
Engine: /workspace/research/smooth_ref/pilot/app (Remotion 4, node_modules installed). Rules: ../../../research/smooth_ref/pilot/STYLE_SYSTEM.md

1. **Folder:** `R=/workspace/instagram/reels/<slug>`; `mkdir -p $R/out`. Copy the engine: `cp -r /workspace/research/smooth_ref/pilot/app $R/app` (symlink-free copy incl. node_modules is ~fine; or `cp -r` without node_modules and `ln -s /workspace/research/smooth_ref/pilot/app/node_modules $R/app/node_modules`).
2. **Script:** write `$R/script.json` (ids: hook, ..., verdict). Hook first sentence = problem, <=10 words. Target 35-55s spoken (~110-140 words at speed 0.85).
3. **Voice + word times:** (TTS = existing `pipeline/neon_motion/tts.py` <reel_dir>, kokoro_onnx models in /workspace/ai_venvs/models/kokoro; run with the ai_venvs python, not /usr/bin/python3) Kokoro af_heart speed 0.85 -> `$R/app/public/vo.wav`; faster-whisper word timestamps -> `$R/app/src/words.json` as `[[start,end,"word"],...]`. Reuse the pilot job runner pattern (`/workspace/research/smooth_ref/pilot/jobs.json`: text, wav, words, speed). Check `match` ~1.0 in the meta file.
4. **Theme:** add a per-topic `Theme` in `src/theme.ts` (bg, bgGrid, card, ink, sub, accent, accent2, line, shadow, nodes{}); contrast >=4.5:1, <=4 node colours + 2 accents, no glow.
5. **Scenes:** in `src/Pilot.tsx` edit `CAM` keyframes (t, x, y, zoom), nodes (position, start time = word timestamp), `Icon` SVG cases (3px round-stroke line icons, 48 viewBox) and arrows/labels. Frame 0 = big-text pain hook; last ~3s = zoom-out recap + spoken verdict that loops to frame 0. A visual event every 2-3s.
6. **Duration:** `src/Root.tsx` `durationInFrames = ceil((vo_dur + 0.8) * 60)`, fps 60, 1080x1920.
7. **Preview stills:** `npx remotion still src/index.ts Pilot $R/out/f0.png --frame=0` (and a few mid frames) - check frame 0, overlaps, counters matching tiles.
8. **Render:** `cd $R/app && npx remotion render src/index.ts Pilot $R/out/reel_raw.mp4 --concurrency=8` (box test 2026-10-29: 300 frames in 21s incl. bundling on 8 cores; 45s/2700 frames ~3-4 min; full 30s pilot already rendered here fine).
9. **Music + loudness:** optional music bed mixed under VO with ffmpeg, then `python3 /workspace/instagram/pipeline/final_audio.py $R/out/reel.mp4` (two-pass loudnorm to -14 LUFS, TP <= -1; video stream copied, stays 60fps). NOTE: the raw Remotion pilot measured -22.9 LUFS, so this step is mandatory.
10. **Cover:** 1080x1920 cover.png in the Reel's theme (huge topic word in accent, underline, one vector icon card, big hook line), Inter via PIL `set_variation_by_axes([32, weight])`. Example: reels/remotion-pilot-click-a-link/out/cover.png.
11. **Manifest + gates:** write `$R/onscreen.json` ({frame0:[...], frame0_broken_output, payoff:{t,text}, all:[...]}) and `$R/out/caption_seo.txt`, then `bash /workspace/instagram/pipeline/gates/run_all.sh $R`. Gates are fps-agnostic (fps=2 sampling, 1920x1080 frames) - no change needed for 60fps.
12. **Review:** sha256 of out/reel.mp4 -> tech expert pack; publish only after their APPROVE.json matches the sha. Copy the folder to the store.

## UPDATE 2026-10-29 21:40 PKT: generic engine (use this, not a per-reel copy)
- Engine: `pipeline/remotion/engine` (compositions `Reel` = data-driven, `Cover`, `Pilot`). lucide-react vector icons (`icon: "Server"` etc).
- Per Reel: `script.json` ([{id,text}]) + `spec_src.json` (theme, hook{big,win,icon,out,back,shake}, titles, cam, nodes, arrows, nums; times may be "@spoken phrase+off").
- `/workspace/ai_venvs/kokoro/bin/python pipeline/remotion/build.py <reel_dir> --tts` -> af_heart 0.85 per segment, faster-whisper per-segment word times, work/props.json.
- `cd engine && npx remotion render src/index.ts Reel <R>/out/reel.mp4 --props=<R>/work/props.json --concurrency=8` (~40-45s for a 40-45s Reel on this box).
- `npx remotion still src/index.ts Cover <R>/out/cover.png --props=<R>/work/cover_props.json` ({theme, cover{topic,icon,iconColor,h1,h2,small}}).
- final_audio.py loudnorm, onscreen.json, caption, run_all.sh, REVIEW_PACK.txt, review_sheet.jpg (`ffmpeg -vf fps=1/3.3,scale=270:480,tile=6x2`).
- Examples: reels/remotion-backend-one-map, reels/remotion-junior-mid-senior.

## Review nits 2026-10-29
1. On the final zoom-out map, text must be at least 0.8x normal size.
2. Add a soft music bed under the voice, mixed well below the voice, with -14 LUFS integrated overall.


## UPDATE 2026-10-30 14:21 PKT: SAFE AREA + END CARD (Waqas via tech expert; review gates, engine defaults)
- Safe box = x 40..940, y 285..1635 (4:5 feed crop centre 1080x1350, minus ~140px IG right action icons; bottom caption bar is below 1635). Exported from `engine/src/Reel.tsx` as `SAFE`.
- Engine: world camera renders into the safe box (clipped, camera z=1 now spans the 900px safe width); header at safe top, captions just above y=1635, hook column 900px wide. `fitCam()` refits the widest zoom-out keyframe(s) + the last keyframe to frame ALL nodes (+ arrow labels) under the header/caption rows. Spec flag `fitEnd:false` disables.
- NOTE: a tall 8-box map fitted into the safe box lands below the 0.8x text nit (backend map ~0.45x). For tours with >5 boxes, use a 2-column layout or show the map in halves so the final map stays >=0.8x.
- End card: `EndCard` (logo from public/bytecode_logo.png + SUBSCRIBE press -> SUBSCRIBED + bell ring + tap dot), END_CARD=1.8s appended to spec.dur by Root.tsx calculateMetadata. Captions stop at spec.dur. No spoken ask.
- Gates: `bash gates/run_all.sh <R>` now runs `gates/safe_zone.py <R>/out/reel.mp4 <R>/out` -> `safe_zone_4x5_icons` + `end_card_logo_subscribe`. Standalone: `python3 gates/safe_zone.py VIDEO OUT_DIR` (exit 1 = fail).
- Review pack (prebuild step): add lines `safe-zone grab: <R>/out/safe_zone_overlay.png` and `end card grab: <R>/out/end_card.png` and attach both images to tech expert's pack.
- Loudness: run `final_audio.final_loudnorm(Path('<R>/out/reel.mp4'))` AFTER render (raw render ~-22 LUFS).
- Test 2026-10-30: scratch rebuild of backend-one-map -> /workspace/scratch/safe_test/remotion-backend-one-map-safetest, 46.5s, ALL_GATES PASS.


## Presentation patterns (2026-10-31 02:47 PKT rules) - engine/src/Patterns.tsx
Add to spec (work/props.json is what Reel renders): `staticCam: true`, `topCaptions: [[t, "Why is *SnackDash* slow?"], ...]` (4-7 words, `*accent*`), `blocks: [...]`.
Each block: `{type, at, off?, top?, height?}` (seconds; default region = safe box below the top caption, centred). Kinds:
- `strike` {wrong, right, icon?, swapAt?=1.0, note?}  wrong idea struck in red, then right one pops
- `bignum` {value, unit, from?, decimals?, prefix?, suffix?, countDur?}  giant mono count-up + small unit label
- `dots` {count, cols?=10, hi?, hiLabel?}  dot grid, first `hi` dots light up in accent
- `equation` {a, b, result, aIcon?, bIcon?, rIcon?, revealAt?=1.6}  A + ? = B, ? resolves to b
- `checklist` {items[], counterLabel?, step?=0.6}  ticks one by one, big counter n / N
- `table` {cols[], rows[][], key, keyAt?=1.0}  real table, key column highlighted
- `rail` {items:[{title, sub?, icon?}], step?=0.5}  cards slide onto a numbered vertical rail
- `code` {title?, bad[], good[], key, swapAt}  4-8 lines, key line highlighted, bad->good flip in place, font auto-fits (keep lines <=30 chars)
Rules: 2-4 kinds per Reel, arrow flow at most once, visual changes every 1.5-2 s, no pans. Light theme OK (white bg).
Standalone composition `PatternReel` ({theme, dur, captions, blocks}) for scratch tests:
`npx remotion render src/index.ts PatternReel out.mp4 --props=props.json` (example: /workspace/scratch/patterns_test/props.json).
Soft gates: checks.py -> out/soft_gates.json (WARN only).
