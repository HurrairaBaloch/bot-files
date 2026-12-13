> ## LATEST OVERRIDE (user 2026-10-06 ~14:00 PKT): VIRAL PLAYBOOK rules for ALL future IG + FB Reels — READ FIRST
> Source: `/workspace/youtube/bytecodemedia_yt/docs/VIRAL_PLAYBOOK.md` (sent via the ByteCode YouTube agent). Supersedes every conflicting hook / on-screen-text / cover / caption line below and in the other docs, incl. the 2026-10-06 11:27 block's "on-screen hook = the first spoken words", "interview question / X steps" hook and "caption = CTA with @bytecodemedia + one comment question". **Unchanged:** IG 10:00 + a DIFFERENT FB Reel 12:00 PKT daily · only the 3 styles (whiteboard · quiz · robot) with the rotation · Kokoro `af_heart` 0.82 for every Reel · **30–60 s (never shorten to 15–20 s)** · safe zone, run/assert code, verified facts, custom cover, PREBUILT_READY.md + `qa_pass`.
> Per-slot plan 2026-10-07 → 10-18: `calendar-v2-progress.json` → `style_rotation.schedule[date][ig_10:00|fb_12:00]` (`hook_options` ×5, `hook_spoken`, `hook_onscreen`, `cover_text`, `cover_visual`, `search_phrase`, `caption_line1`, `caption_cta`, `hashtags`, `loop_line`, `fact_flags`). Copy them into the spec/script; if you change one, re-run the plan check below.
> 1. **Hook** = the first spoken words (no intro, no "follow us", never open with who we are). It confirms the topic, opens a question the viewer can't answer yet, and promises the payoff (don't answer it in the same sentence). **Write 5, keep the best:** **9–24 words**, **"you/your" in the first 6 words**, specific (a number, name or tool), names a cost or mistake.
> 2. **Opening on-screen text uses DIFFERENT words from the spoken hook** (same promise, other half). It must still be fully visible by 1.0 s.
> 3. **A visual change every beat, one idea at a time; the last spoken line loops back to the hook** (`loop_line`). 30–60 s. A 9–24-word hook may span the first 2 segments so the ≤ 2.8 s beat rule still holds. At most ONE spoken CTA, just before the loop line.
> 4. **Cover: max 3 words in total** (`cover_title` + `cover_kicker`; leave the kicker empty), **no word shared with the caption**, readable at feed size (look at `out/cover.png` shrunk). Robot style: the v5 robot mascot on the cover plays the face; quiz: red/green split + logos; whiteboard: one bold doodle.
> 5. **Caption** (`out/caption_seo.txt`, written by the builders): line 1 = **main search phrase first**; line 2 = **ONE call to action only** (save OR share/send OR comment; a comment CTA may be a question; "Follow" also counts as a CTA); blank line; **exactly 5** topic hashtags; then the plain `@bytecodemedia` mention (appended automatically, not a second CTA). This REPLACES the old "CTA + one comment question" format. v4 ReelSpec: `caption_line1`, `caption_cta`, `search_phrase`, `caption_question=""`. v5 script: `caption.line1`, `caption.cta`, top-level `search_phrase`, no `caption.question`.
> 6. **No hype words** (amazing, incredible, insane, crazy, huge, massive, ultimate, best, powerful, secret, revolutionary, epic, perfect, complete, everything, unlock, game-changer, dive in, …). **Max 2 ALL-CAPS words** in the caption and max 2 in the spoken script (common tech acronyms such as API, SQL, LLM, CORS, SIGTERM are exempt). The bold caps look of covers / hook cards may stay, but the cover is ≤ 3 words.
> 7. **Comments (publisher routines, after a Reel is live; not automated yet):** reply within the first hours; replies < 30 words, answer in sentence 1, at most one genuine question back, never promise a video we haven't planned; pin the question most people also have (until organic comments arrive, pin the quiz answer or the key fact); log repeated questions as topic ideas. Ignore bait.
> 8. **Iteration, ONE fix at a time** (note it in the progress file): early drop / swiped away in the first 1–3 s → fix the hook · slow mid-video drain → shorten (cut, don't rewrite) · good retention but low reach → change the cover/caption.
> 9. **Original scripts and examples only; upload clean masters** (`out/reel.mp4`, never a downloaded IG/FB copy with a watermark or UI).
> **Automatic checks** (`pipeline/viral_checks.py`): both builders (`build_reel_v4.py --style quiz|whiteboard`, `build_reel_v5.py --style robot`) run them BEFORE the TTS/render (a full build stops with `VIRAL CHECK FAIL`; `--plan` / `--preview` only warn) and AND them into `qa_pass` (`checks.viral`, `checks.viral_ok`, shown in PREBUILT_READY.md): spoken hook 9–24 words · "you" in the first 6 words · narration starts with the hook · on-screen hook ≠ spoken hook (v4: hook visual text + kicker; v5: scene-1 headline + heading) · cover ≤ 3 words and no caption words · exactly 1 caption CTA · @bytecodemedia · 5 hashtags · search phrase in line 1 · hype blocklist · ALL-CAPS ≤ 2. v4 style mode also needs exactly **5** `hook["options"]` (the `chosen` one's `spoken` = the checked hook). Plan check: `/workspace/.venv-ig/bin/python pipeline/viral_checks.py --plan`. Compliant templates: `pipeline/templates/style_quiz_example/`, `style_whiteboard_example/`, `style_robot_example/script.json`.
> **Prebuilt reuse** now needs `qa_pass: true` with `checks.viral_ok: true`; any unpublished folder built before this rule (2-CTA caption) must be rebuilt. Never touch or re-post published Reels.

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
ReelSpec needs: `title, slot, platform, style, hook (exactly 5 options; `chosen` = the kept one, its `spoken` line = the first spoken words), topic_score, segments, caption_line1, search_phrase, caption_cta (the ONE CTA; leave caption_question empty), hashtags (exactly 5 topic tags), cover_title (<= 3 words, cover_kicker empty), alt_text, sources` (2026-10-06 viral playbook; copy the values from `calendar-v2-progress.json` → `style_rotation.schedule`). Segment = `Segment(id, narration, visual)` with visual = `Big | Code | Flow | Versus | Steps | Cta`.

## 3. ROBOT: v5 mascot explainer (ref `reels/reel-k8s-pod-deployment-service`) for concept explainers
```
# write reels/<slug>/script.json (compliant example: pipeline/templates/style_robot_example/script.json; spec: pipeline/v5/SPEC.md)
# 2026-10-06: scene-1 narration = spoken hook; scene-1 headline/heading in other words; top-level search_phrase; caption.cta only (no caption.question); cover_title <= 3 words, cover_kicker ""
/workspace/.venv-ig/bin/python pipeline/build_reel_v5.py --style robot --platform instagram --topic "<topic>" --script reels/<slug>/script.json --out reels/<slug> [--preview 0.5,1.0]
```
(~50 s; Kokoro af_heart is v5's only voice.)

## QA: every style writes `out/build_summary.json` and passes only if `qa_pass: true`
- `viral_ok` (2026-10-06, `pipeline/viral_checks.py`, also run before TTS: a full build stops on FAIL): hook 9-24 words + "you" in first 6 + narration starts with it · on-screen hook ≠ spoken hook · cover ≤ 3 words, no caption words · ONE caption CTA + @bytecodemedia + 5 hashtags + search phrase in line 1 · no hype words · ≤ 2 ALL-CAPS words (caption, spoken). Plan check: `/workspace/.venv-ig/bin/python pipeline/viral_checks.py --plan`.
- `duration_ok`: 30-60 s · `safe_zone` PASS (incl. `caption_band_overlap`: content must end above y 1365) · `cover_ok` (`out/cover.png` custom per style) · `voice_ok` (af_heart / Kokoro 0.82) · `hook_visible_by_1s` (every hook line drawn at t = 1.0 s) · `sync` (reveals within ±0.15 s of their words; v4) · `code_checks` (any code shown is run and its output asserted) · `spec_ok` (1080x1920, 30 fps, H.264/AAC).
- Passing build → `out/PREBUILT_READY.md` with a **PLATFORM:** line (Instagram only / Facebook only), `out/caption_seo.txt` (2026-10-06: search-phrase line, ONE CTA, blank line, exactly 5 topic hashtags, @bytecodemedia mention), `caption.txt`, `alt_text.txt`, `out/qa/contact_sheet.png`. Failing v4 style build → `out/BUILD_FAILED.md` + exit 1.

## Timing tips (v4 styles; `--plan` prints PLAN FAIL lines)
- First spoken words = the spoken hook (9-24 words, "you" in the first 6); the on-screen hook text uses DIFFERENT words (2026-10-06). First word ≤ 0.2 s. A long hook may span the first 2 segments (see the templates) so every beat still changes the visual.
- A new visual beat at most every **2.8 s**: add `*_at` reveal refs or split long narration.
- Reveal refs must be words actually spoken in that segment (`at="word"` or `at=("word", n)` for the n-th occurrence), and ≥ **0.40 s** after the segment's cut.
- One idea at a time, few elements on screen, at most ONE spoken CTA near the end, and the LAST line loops back to the hook (`loop_line`; templates use a short `loop` segment).
- Known limits: the quiz `Big` hook doesn't reflow if a stamp sticker is clamped above the caption band, so skip the stamp on 2-line hooks. Versus pill shows `<letter> <a_label>`, so keep `a_label`/`b_label` short nouns. Quiz `Big` sizes all lines by the line with the MOST CHARACTERS, so a shorter-but-wider caps line (e.g. `kill -9\nAGAIN?`) can overflow: keep `Big` lines similar in width or use one line.

Samples (throwaway, NOT for publishing): `reels/_style_tests/{wb-cors, quiz-kill-9, robot-sample}/out/` (+ `qa/contact_sheet.png`) — built BEFORE the 2026-10-06 viral rules (old hooks, 2-CTA captions). Start new Reels from `pipeline/templates/style_*_example/` (compliant; all three templates were sample-built to `qa_pass: true` with `viral_ok: true` on 2026-10-06).
