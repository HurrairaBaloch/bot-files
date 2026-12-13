# Reel STYLES (user rule 2026-10-06 11:27 PKT, FB time 11:34 PKT): how to build each of the 3 styles

Every Reel is exactly ONE of: **whiteboard**, **quiz**, **robot**. Voice for all three: **Kokoro `af_heart`, speed 0.82** (never AndrewNeural or any male voice; the builders refuse anything else).
Schedule: IG **10:00** PKT (`ig_10:00`) + a different FB Reel at **12:00** PKT (`fb_12:00`). Which style each slot gets: `calendar-v2-progress.json` → `style_rotation.schedule[<date>][ig_10:00|fb_12:00]` (style + hook). Rule: never the same style twice in a row on one platform; the daily IG/FB pair should differ too.

Run everything from `/workspace/instagram`. Python = `/workspace/.venv-ig/bin/python`.

## 1. WHITEBOARD (ref `reels/reel-what-happens-when-you-type-a-url`) for steps / how-it-works
```
mkdir -p reels/<slug> && cp pipeline/templates/style_whiteboard_example/build.py reels/<slug>/build.py   # edit the ReelSpec
/workspace/.venv-ig/bin/python reels/<slug>/build.py --style whiteboard --platform instagram --plan          # timing only (Kokoro TTS + whisper), no render
/workspace/.venv-ig/bin/python reels/<slug>/build.py --style whiteboard --platform instagram --preview 0.5,1.0,12   # PNG frames -> out/qa/
/workspace/.venv-ig/bin/python reels/<slug>/build.py --style whiteboard --platform instagram                 # full build (~2-3 min cold)
```
## 2. QUIZ: bold split-screen (ref `reels/reel-401-vs-403`) for X vs Y / guess-the-answer
```
mkdir -p reels/<slug> && cp -r pipeline/templates/style_quiz_example/. reels/<slug>/   # build.py + assets/demo.py (code check)
/workspace/.venv-ig/bin/python reels/<slug>/build.py --style quiz --platform facebook [--plan | --preview t1,t2]
/workspace/.venv-ig/bin/python reels/<slug>/build.py --style quiz --platform facebook
```
Both are `pipeline/build_reel_v4.py` in **style mode** (`--style`): whiteboard = v4 format `whiteboard` (grid paper, marker font, marimba bed, paper SFX); quiz = v4 format `versus` (red/teal split, Poppins 900, pizzicato bed, game-show SFX). Style mode adds Kokoro af_heart voice-first timing, 3-word captions (y 1380-1472) and the QA below. `--sample` = test build: nothing logged to `rotation-log.md`. `--force-tts` re-synthesises the voice (cached in `audio/kokoro_meta.json`). `--no-captions` drops captions (not recommended).
ReelSpec needs: `title, slot, platform, style, hooks (3 options), topic_score, segments, caption, caption_question, hashtags (exactly 5 topic tags), alt_text, sources`. Segment = `Segment(id, narration, visual)` with visual = `Big | Code | Flow | Versus | Steps | Cta`.

## 3. ROBOT: v5 mascot explainer (ref `reels/reel-k8s-pod-deployment-service`) for concept explainers
```
# write reels/<slug>/script.json (example: reels/reel-n-plus-1-query-v5/script.json; spec: pipeline/v5/SPEC.md)
/workspace/.venv-ig/bin/python pipeline/build_reel_v5.py --style robot --platform instagram --topic "<topic>" --script reels/<slug>/script.json --out reels/<slug> [--preview 0.5,1.0]
```
(~50 s; Kokoro af_heart is v5's only voice.)

## QA: every style writes `out/build_summary.json` and passes only if `qa_pass: true`
- `duration_ok`: 30-60 s · `safe_zone` PASS (incl. `caption_band_overlap`: content must end above y 1365) · `cover_ok` (`out/cover.png` custom per style) · `voice_ok` (af_heart / Kokoro 0.82) · `hook_visible_by_1s` (every hook line drawn at t = 1.0 s) · `sync` (reveals within ±0.15 s of their words; v4) · `code_checks` (any code shown is run and its output asserted) · `spec_ok` (1080x1920, 30 fps, H.264/AAC).
- Passing build → `out/PREBUILT_READY.md` with a **PLATFORM:** line (Instagram only / Facebook only), `out/caption_seo.txt` (keyword line, CTA with @bytecodemedia, one comment question, blank line, exactly 5 topic hashtags), `caption.txt`, `alt_text.txt`, `out/qa/contact_sheet.png`. Failing v4 style build → `out/BUILD_FAILED.md` + exit 1.

## Timing tips (v4 styles; `--plan` prints PLAN FAIL lines)
- First spoken words = the on-screen hook (an interview question or an "X steps, 1 second" promise), first word ≤ 0.2 s.
- A new visual beat at most every **2.8 s**: add `*_at` reveal refs or split long narration.
- Reveal refs must be words actually spoken in that segment (`at="word"` or `at=("word", n)` for the n-th occurrence), and ≥ **0.40 s** after the segment's cut.
- One idea at a time, few elements on screen, save/share CTA at the end (quiz: "Send this to your dev").
- Known limits: the quiz `Big` hook doesn't reflow if a stamp sticker is clamped above the caption band, so skip the stamp on 2-line hooks. Versus pill shows `<letter> <a_label>`, so keep `a_label`/`b_label` short nouns.

Samples (throwaway, NOT for publishing): `reels/_style_tests/{wb-cors, quiz-kill-9, robot-sample}/out/` (+ `qa/contact_sheet.png`).
