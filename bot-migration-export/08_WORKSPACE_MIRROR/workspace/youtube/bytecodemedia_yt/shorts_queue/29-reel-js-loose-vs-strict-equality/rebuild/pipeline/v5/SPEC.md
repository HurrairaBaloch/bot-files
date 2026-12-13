# Reel pipeline v5 — SPEC (user, 2026-10-04 12:57 PKT). Supersedes older voice/caption/format rules.

Builder: `pipeline/build_reel_v5.py` + `pipeline/v5/` (theme.py, icons.py, audio.py, render.py, layout.py, cover.py).
Python: `/workspace/.venv-ig/bin/python` (kokoro-onnx, faster-whisper, pillow, pygments, resvg-py). CPU only.

```
/workspace/.venv-ig/bin/python pipeline/build_reel_v5.py --topic "<topic>" \
    --script reels/<slug>/script.json --out reels/<slug> [--horizontal] [--preview 3,12] [--force-tts]
```
`--script` (agent-authored JSON) is preferred. Without it, a generic TEMPLATE draft is generated (review before publishing).
A full ~57 s vertical Reel builds in ~25-35 s (voice ~10 s first time, whisper ~10 s first time, render+encode ~21 s, 8 procs).

## Output
- Vertical 1080x1920 by default (`--horizontal` = 1920x1080), 30 fps, MP4 H.264 (high, yuv420p) + AAC 48 kHz.
- 30-60 s, 5-7 scenes: Hook -> teaching scenes -> short 3-point recap (build fails outside 30-60 s).
- Output contract (publish routines): `reels/<slug>/out/{reel.mp4, cover.png, caption_seo.txt, alt_text.txt, PREBUILT_READY.md}`
  plus `script.json, build_summary.json (qa_pass), safe_zone_report.json, sources.txt, qa/contact_sheet.png`.

## Voice
- ONE narrator: Kokoro-82M (Apache-2.0 weights; kokoro-onnx runtime, MIT) voice `af_heart` (warm female US English), speed 0.82
  (~150-160 wpm after silence trim). Model files: `pipeline/v5/assets/kokoro/`. Replaces en-US-AndrewNeural.
- Fallback only if Kokoro can't load: edge-tts `en-US-AvaNeural` (report it). Phonemes via espeak-ng (espeakng-loader, GPL-3 binary, used as a tool).
- 1-3 short spoken sentences per scene; numbers/symbols written as spoken words ("port eighty eighty"); no emojis/markdown.
- Voice is generated FIRST per scene; scene length = 0.25 s + voice + 0.7 s. Animation length always equals the voice timeline.

## Sync
- Code typed char by char, finishing at 60% of the scene narration; OUTPUT block appears right after.
- Bullets / steps / flow nodes / layers appear one by one across ~70-75% of narration, in spoken order
  (optional `"cue": "spoken phrase"` per item pins it to that word, from faster-whisper word timestamps).
- Captions: 3 words at a time (5 horizontal), bottom (y ~1455, inside 1340-1560), big bold, black outline, current spoken word in the theme accent.
  Script words keep their spelling; timing comes from faster-whisper `small.en` word timestamps (difflib-aligned; proportional fallback if alignment collapses).
- Robot mascot below the content: mouth = real voice RMS envelope, blinks ~every 3 s, antenna/body bob, theme colours.
- Thin progress bar at the top; coloured diagonal wipe (scene colour + second colour stripe) at the start of every scene (+ soft whoosh SFX). No music bed.

## Auto-adapt
- Up to 3 techs (`techs` in the script, else detected). Palette from the main tech's brand colour (theme.py TECH table: Docker blue,
  JS yellow, Java orange, Redis red, MongoDB green, PostgreSQL blue, Kubernetes blue, Python blue/yellow, Rust orange-red, ...);
  2nd tech's brand colour = accent (if its hue is too close, the main tech's secondary brand colour); generic topic -> palette hashed from the topic.
- Very dark brand-tinted gradient background, bright primary + accent + third colour rotating per scene, white text.
- Official logos (Simple Icons SVG, CC0, cached in `pipeline/v5/assets/logos/`) on rounded white plates; flat icons on coloured plates for
  database, server, cloud, container, browser, user, lock, gear, api, queue, cache, terminal, git, network, shield, globe, file, code, page, check, cross, loop.
- Small main-tech logo + @bytecodemedia top-left on every scene.
- Fonts per category (local copies in `pipeline/v5/assets/fonts/`): DevOps/Cloud Space Grotesk+Space Mono or Montserrat+Fira Code ·
  Databases Outfit/Poppins + JetBrains/Roboto Mono · Frontend Fredoka/Poppins + Source Code Pro · Languages Sora / Bebas Neue (upper) / Oswald (upper) ·
  AI/Security Space Grotesk / Oswald (upper).
- Animated background per category, alternating two styles per scene: circuit+grid (DevOps), grid+dot matrix (databases),
  waves+bubbles (languages/frontend), falling code chars+circuit (AI/security). Subtle (alpha 4-14%).

## Scene types (mix them)
`title` (logos pop, huge headline, `highlight` words in accent, growing underline, optional `sub`) · `bullets` / `recap` (max 4 cards,
numbered circles, slide in from alternating sides) · `steps` (vertical timeline, growing connector) · `code` (editor, 3 dots + filename,
pygments highlighting in theme colours, typed + blinking cursor, then OUTPUT; max 8 lines x 36 chars; `check.setup` = hidden setup file;
the builder RUNS setup+shown lines and asserts stdout == `output`) · `terminal` (`lines`: {cmd} typed after a coloured `$`, {out, ok|err}) ·
`flow` (3-5 logo/icon + label cards, self-drawing arrows, then a glowing dot travels the chain) · `layers` (stacked bars: icon, label, desc) ·
`compare` (two panels, coloured headers, alternating points, VS badge) · `table` (SQL typed first, then rows slide in, optional `highlight_row`).
Pick by content: commands -> terminal, pipelines -> flow, architecture -> layers, SQL -> table+code, concepts -> compare, how-to -> steps.

## Content rules (validated)
Scene 1 = strong hook; last scene = 3-point recap; headings <= 6 words; bullet/compare text <= 7 words; real tech names in labels;
beginner friendly, accurate, no filler/emojis/markdown in narration.

## Script JSON (write to reels/<slug>/script.json; the builder copies it to out/script.json)
```json
{"title": "...", "topic": "...", "slot": "Sun 2026-10-04 21:30 PKT", "techs": ["python","sqlite","django"], "category": "databases",
 "cover_title": "101 QUERIES?", "cover_kicker": "The N+1 query problem",
 "caption": {"line1": "keyword-first line", "cta": "... @bytecodemedia ...", "question": "...?", "hashtags": ["#a","#b","#c","#d","#e"]},
 "alt_text": "...", "sources": ["..."],
 "scenes": [{"type": "title", "heading": "...", "headline": "...", "highlight": "101", "sub": "...", "narration": "..."},
            {"type": "code", "heading": "...", "filename": "naive.py", "lang": "python", "code": ["..."], "output": ["..."],
             "highlight_output": ["101"], "check": {"setup": "demo_setup.py"}, "narration": "..."},
            {"type": "flow", "heading": "...", "nodes": [{"label": "Django view", "icon": "django", "cue": "app"}], "narration": "..."},
            {"type": "compare", "heading": "...", "left": {"title": "Lazy", "points": [{"text": "...", "cue": "lazy"}]}, "right": {...}},
            {"type": "steps", "steps": [{"label": "...", "desc": "..."}]}, {"type": "layers", "layers": [{"label": "...", "desc": "...", "icon": "server"}]},
            {"type": "terminal", "lines": [{"cmd": "docker ps"}, {"out": "...", "ok": true}]},
            {"type": "table", "code": ["SELECT ..."], "columns": ["id","name"], "rows": [[1,"a"]], "highlight_row": 0},
            {"type": "recap", "heading": "Recap", "items": ["...", "...", "..."], "narration": "..."}]}
```
Example: `reels/reel-n-plus-1-query-v5/script.json`.

## Kept from earlier rules
Topic plan (BYTECODEMEDIA_CALENDAR_V2.md WEEK PLAN), exactly 5 topic hashtags via `pipeline/seo_tags.py` (validated, no generic tags),
custom `out/cover.png` (theme-matched, not a frame; 4:5 crop check), on-time posting (slot to slot+3 min), IG + FB routing per the latest
override, duplicate check, live caption verify, crash-safe publish logging, verified facts, run any code shown.

## caption_seo.txt format (v5)
```
<keyword-first line>
<short CTA with @bytecodemedia>
<one question inviting comments>

#t1 #t2 #t3 #t4 #t5
```

## Safe zone
Important text y 220..1540, sides 60 px, below y 960 keep x <= 965 (like/comment column); captions only inside y 1340..1560.
Checked on settled frames of every scene (+ captions on every frame) -> `out/safe_zone_report.json`.

## QA (build fails if any miss)
duration 30-60 s, H.264/AAC/30 fps, safe zone PASS, cover crop PASS, code checks PASS. `out/build_summary.json` -> `qa_pass: true`.
Then review `out/qa/contact_sheet.png` (+ mouth_open/mouth_closed.png). The legacy `pacing_check.py` reports FAIL on v5 Reels by design
(0.25 s lead + 0.7 s tail = ~1 s gaps between scenes, mandated by this spec); for v5 Reels use `qa_pass` instead of pacing_check.
