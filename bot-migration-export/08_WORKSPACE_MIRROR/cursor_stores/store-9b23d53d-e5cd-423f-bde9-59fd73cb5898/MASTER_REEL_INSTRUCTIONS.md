## RESUME — Nov 8 approved queue / caption rule (2026-11-07 PKT)
- Only the opening hook title present at frame 0 may occupy up to TWO rendered lines. Every later top caption must be ONE line. All top captions remain complete 4–7 word phrases, within the safe box and without bbox intersections with terminal, cards, title bars or other content. Measure rendered line count; never waive later-caption failures.
- Nov 8: IG ig_10:00 remotion-one-language-deeply (quiz), FB fb_10:30 remotion-is-java-dead (terminal), tech expert APPROVE 86 each; reuse only with matching APPROVE.json/video sha. No third/14:00 slot. This queue update does not publish anything.

# LATEST OVERRIDE 2026-10-31 20:00 PKT (Waqas via tech expert) - MOTION TOOLKIT for every NEW Reel. All earlier rules stay; Nov 1 Reels post AS-IS (not rebuilt).
DO NOT CHANGE: Inter font, 60fps ease-out smoothness, captions, safe box (x40-940, y285-1635), logo + SUBSCRIBE end card, per-topic themes, 2-4 patterns rule.
1. Components in `pipeline/remotion/engine/src/Motions.tsx` (ported from /workspace/scratch/mg_test/src/MG.tsx, reference clip mg_test.mp4; MG.tsx itself is never edited). Spec field `"motions": [...]` in spec_src.json, same timeline as `blocks` (`at`/`off`/`top`/`height`, "@spoken phrase" cues; inner cue times relative to `at`). Colours come from the theme only.
   `springwords` {words[], accent[idx], sub} staggered spring word pop-in title/keywords | `drawgraph` {lines[{pts[[x,y] 0..1], c, at, dur}], nodes[], labels[], caption} self-drawing line + tracing dot | `typing` {title, cmd, out[], cps} terminal typing + blinking cursor | `dotwave` {cols, rows, label} dot grid ripple ("data"/"many items") | `counter` {value, from, label, sub, dur, prefix, suffix, decimals} glowing rolling number | `shine` {word, items[]} metallic shine recap keyword | `sphere` {label, nodes} rotating 3D dot sphere ("distributed"/"global") | SliceZoom = `"tr": "slice"|"zoom"` on any block/motion entrance (sparingly, <=2 per Reel).
2. Pick 2-3 motions that FIT the topic per Reel (never all). Sync to the voice at normal narrated pace (no fast cuts). Soft gate `soft_motions_2_3` (checks.py) warns unless 2-3 distinct motions (a `tr` counts as 'slicezoom').
3. Next-build nits now in the engine: cards/code/terminal fill the full safe width (884px), code >=48px; code BAD->GOOD is two steps (key line highlight at `hlAt`, default swapAt-1.2s, then in-place crossfade swap - no flip, no blank frame); items crossfade (an item stays until the next starts, 0.35s overlap). Soft gate `soft_max_hold_3s` (pixel diff of the content area) warns on any visual hold > 3s.
4. Test/reference: /workspace/scratch/motion_test (code-graphite dark; typing + counter + drawgraph + strike/code/checklist; all hard gates PASS; grabs out/motion_*.png, out/contact_sheet.png).

# LATEST OVERRIDE 2026-10-31 19:40 PKT (Waqas via tech expert) - TOPIC THEMES for every NEW Reel. Nov 1 Reels (senior-code-rules, vpn-how-it-works) post AS-IS; do not rebuild them or touch their APPROVE.json.
DO NOT CHANGE: Inter font, caption style/animation, 60fps ease-out smoothness, safe box, logo + SUBSCRIBE end card.
1. Every topic gets a clearly different look: background TYPE (dark / light / gradient / tinted), accent palette, text + keyword colours. Library: `pipeline/remotion/engine/src/themes.json` (TS: `engine/src/theme.ts` THEMES). Set `"themeId": "<id>"` in spec_src.json; build.py expands it into props.theme (+ themeId).
   security-navy (dark: security/VPN/auth) | network-teal (dark: networking/DNS/HTTP) | ai-purple (deep-purple gradient: AI/LLM/ML) | db-green (light: databases/SQL) | career-amber (warm amber tint: career/jobs) | cloud-sky (light-blue gradient: cloud/devops) | code-graphite (dark: languages/coding) | hardware-copper (dark: hardware/CPU/OS) | web-coral (coral tint: web/frontend) | systems-slate (light slate: system design/linux/CS basics).
2. Never share a background or palette between two Reels in a row or the two Reels of the same day. If two same-day topics map to the same category, pick the neighbouring theme (e.g. security-navy vs network-teal).
3. Subtitle pill is picked automatically by bg luminance (`pillStyle()`): light pill on light bgs (unchanged), dark outlined pill (rgba(8,10,18,.82) + accent ring) on dark/gradient bgs. Never force a light theme to make captions readable.
4. Soft gate `soft_theme_differs_prev3` (gates/theme_diff.py via checks.py): compares theme id, bg (props bgBase + mean bg sampled from the mp4 margin) and accents (CIE76 deltaE, warn < 20) against the previous 3 Reels (calendar-v2-progress.json prebuilt/history + PUBLISHED.json) and the same-day other slot. WARN only; reviewer checks out/theme_diff.json. Log `theme=<id>` for every Reel in rotation-log.md.
5. 8:12 prebuild: choose themeId per slot from topic category BEFORE building, run theme_diff.py, change theme on any WARN, and list the theme in the review pack + rotation-log.
6. checks.py lit metric is now theme-aware (content vs the frame's own bg) so dark themes are not misread as empty frames.

# LATEST OVERRIDE 2026-10-31 02:47 PKT (Waqas via tech expert: "tell the new things you found out to both youtube and other for the next videos") - PRESENTATION RULES for every NEW Reel. Approved Oct 31 Reels post unchanged.
Source study: /workspace/research/cloudxberry/PRESENTATION_STUDY_2026-10-30.md (+ study_1030/). Own visuals and wording only.
DO NOT CHANGE: Inter font, 60fps ease-out, -14 LUFS, safe box x 40-940 / y 285-1635, animated ByteCode logo + SUBSCRIBE end card.
1. Hook: frame 0 already shows the question top caption (1 accent keyword) + 1 icon card, in the viewer's own confusion; strike the wrong idea out in red early (pattern `strike`).
2. Text: ONE top caption, 4-7 words, 1-2 accent keywords (`*word*` in spec.topCaptions); no other clutter. Visual changes every 1.5-2 s.
3. Camera: static (spec.staticCam=true). Things pop / slide / grow in place. NO pans or zoom tours.
4. Patterns (engine/src/Patterns.tsx, spec.blocks): strike, bignum, dots, equation, checklist, table, rail, code. Use 2-4 kinds per Reel; arrow flow (spec.arrows) at most once; make the visual inside each card big enough to fill the space.
5. Code: `code` block, 4-8 short lines (<=30 chars), key line highlighted, bad swaps to good IN PLACE, never scroll.
6. Themes: light (white) bases allowed per topic, as well as dark.
7. Running example: one made-up app through the whole Reel when it fits (e.g. "SnackDash").
8. Music-only 16-20 s data-race Reel (public cited data): PROPOSE to tech expert first. Do not build without approval.
Gates: checks.py prints SOFT warnings (top caption 4-7 words, no camera pan, arrow flow <=1, 2-4 pattern kinds) to out/soft_gates.json; they do not block ALL_GATES, tech expert checks them in review.

# LATEST OVERRIDE 2026-10-30 14:21 PKT (Waqas via tech expert): SAFE AREA + END CARD - review gates for EVERY Reel from now on
- **Safe area:** ALL content (titles, cards, captions, hook, map, end card) inside the 4:5 feed crop = centre 1080x1350 of the 1080x1920 frame (y 285..1635), AND clear of the IG right-side action icons (~140px) and the bottom caption bar -> safe box x 40..940, y 285..1635. The camera must frame the whole diagram; no cards running off-screen, including the final zoom-out map. Engine default: the world is drawn into the safe box (clipped), header/captions/hook are placed inside it, and the widest zoom-out + last camera keyframe auto-fit every node (`fitEnd:false` to opt out).
- **End card:** every Reel ends with an animated ByteCode logo (engine/public/bytecode_logo.png = YouTube avatar_800.png) + animated SUBSCRIBE button (press -> SUBSCRIBED, bell rings), 1.8s appended after spec.dur, inside the safe box. No spoken subscribe ask. Engine default (`endCard:false` to opt out - not allowed for posts).
- **Gates:** `gates/run_all.sh` now also runs `gates/safe_zone.py` (fps=2 + last 3s; fails if >400 non-background px outside the safe box in any sample) -> `safe_zone_4x5_icons`, plus `end_card_logo_subscribe` (video >= props.dur+1.5s). Both must PASS.
- **Review pack:** every pack must include `out/safe_zone_overlay.png` (frame with green safe box, red shading outside, red pixels = violations; final zoom-out map when clean) and `out/end_card.png` (logo + SUBSCRIBE), both written by the gate.
- Reels built before this override (incl. the 2026-10-30 posts and any approved queue item) FAIL the new safe-zone gate and have no end card; rebuild with the current engine before re-approval.

## LATEST OVERRIDE 2026-10-30 11:50 PKT (48h review fix, applies to builds from 2026-10-31; content rule, style unchanged)
- Data (Oct 28 Reels at ~48h): FB 5 ways devs use AI 47 views (0.84x FB median 56), 3s hold 17.0%, avg watch 1.67s (worst recent), 0 interactions. IG Linux folders 461 grid views (3.56x IG median 129.5). FB Oct 29 skills 21 views at ~25h.
- Fix: for list / Top-N / "every X" / tour Reels, the hook line and frame 0 must preview the LIST itself (count chip like "1/5" on screen from frame 0 and through every item, first item's pain shown at 0s). Never open on a standalone side gotcha that resolves before the list starts; a side example may live inside item 1. Topic title text must be top-of-frame, not a footer.
- FB topic choice: broad everyone-has-a-side debates and tours of things everyone uses (Tabs vs spaces 202, Linux folders 461 on IG) over generic "ways to use X" listicles.

# LATEST OVERRIDE (2026-10-29 21:22 PKT, Waqas via tech expert; supersedes all style rules below)
- **Style:** Remotion smooth style REPLACES neon_motion for every NEW Reel. Engine: `/workspace/research/smooth_ref/pilot/app` (src/Pilot.tsx + src/theme.ts). Rules: `/workspace/research/smooth_ref/pilot/STYLE_SYSTEM.md`. Build steps: `pipeline/remotion/HOWTO.md`.
- 1080x1920 @ 60fps, Inter, soft 12px cards w/ soft shadows, ONE single-canvas pan/zoom camera (no cuts), ease-out cubic-bezier(0.22,1,0.36,1) ~0.6s, per-topic theme in theme.ts, proper vector SVG icons/assets (no crude hand-drawn shapes), no glow.
- Reels already built in neon_motion may post as-is.
- **Content rules UNCHANGED:** scene structure (hook -> build -> recap), frame 0 big-text concrete pain hook, first spoken line = problem in <=10 words, payoff <=6s, 35-55s, end on a spoken verdict that loops back to frame 0 (no on-screen 1/2 tile; one-word question in caption only), captions (direct hook, send-to-a-friend line, one-word comment question), exactly 5 broad hashtags, last line `Full deep dive on YouTube: <URL>` (oEmbed-checked), Kokoro af_heart speed 0.85, -14 LUFS / TP <= -1 dBTP, custom cover.png, tech expert APPROVE.json bound to sha before publish.

# CURRENT RULES (2026-10-21, supersede anything below that conflicts)
- **Style:** neon_motion is the DEFAULT for every Reel (replaces doodle/whiteboard/infographic/v4/v5). Template + scene order: `pipeline/neon_motion/TEMPLATE.md`. Vary colour scheme, opener, layout, flow type, mock window and music per Reel. Filled multi-colour icon tiles, flowcharts growing node by node with self-drawing arrows, mock UI windows (terminal/browser/SQL client/chat), numbered step chips, less plain text.
- **Cover:** 1080x1920 dark: huge 1-2 word topic in bright accent at top, one glowing rounded-square icon tile (own icon) centre, big hook word below (EXPLAINED / WHAT IS IT? / THE BUG), readable at phone size.
- **Voice/audio:** af_heart, speed 0.85 (~150-155 wpm, calm), -14 LUFS integrated, true peak <= -1 dBTP, music bed per Reel.
- **Schedule through 2026-10-24:** IG 10:00 PKT + a DIFFERENT FB Reel 10:30 PKT. FB 14:00 is OFF; re-enable 2026-10-25.
- **Gates (all must pass, `pipeline/gates/run_all.sh <reel_dir>`):** frame 0 names the language/tech + the problem in big text with concrete broken output (HTTP codes alone don't count); tech spelling (SQLite, PostgreSQL, JavaScript..., catches SOLITE etc); empty-frame check (every 0.5s, >=2% lit y400-1600); payoff by 6s (early_payoff); length 35-55s.
- **Captions:** IG conversational + comment question; FB direct question-based; 5 broad hashtags (#coding #programming #developer #softwareengineer + topic tag); last line `Full deep dive on YouTube: <URL>` (topic long video if one exists, else https://www.youtube.com/@bytecodemedia).
- **Approval:** tech expert APPROVE bound to the exact mp4 sha256 (recorded in `out/APPROVE.json`) before publish. No APPROVE by ~09:50 IG / ~10:20 FB -> HOLD and tell Waqas.
- **Reports:** 48h reports include 3s hold %.
- **Topic rotation (2026-10-21, replaces interview-gotcha-only):** rotate 1) career/skills for 2026, 2) "Every X explained" / Top-N overviews, 3) "{Tech} explained in plain English", 4) wars/comparisons (X vs Y), 5) code gotchas ~1 in 4. Checkable facts only; no invented figures/salaries; no layoffs/rumours. Use only Cloud X Berry's topic TYPES, never their actual topics/titles (e.g. NOT "NGINX explained", NOT "every database type"). Own fresh topics, e.g.: Docker explained in plain English; Every API style explained (REST, GraphQL, gRPC, WebSocket) [used FB 2026-10-22]; Git commands that save you hours; Python vs JavaScript for your first job; Kafka explained in plain English; MCP explained in plain English; Redis explained in plain English; SQL vs NoSQL: which to pick; Monolith vs microservices; Skills a junior dev needs in 2026; Every HTTP method explained; Top 5 Linux commands for developers; Python round(2.5) = 2 (gotcha, spare build at reels/neon-python-round-2-5-bankers).

- **Persistence:** copy pipeline + every Reel to /cursor/stores/store-9b23d53d-e5cd-423f-bde9-59fd73cb5898/ and /workspace/backup/ (box rolled back twice on 2026-10-21).

## LATEST OVERRIDE 2026-10-23 11:50 PKT (48h review fix, applies to builds from 2026-10-24)
- Data (Oct 21 Reels at ~48h, Content table only): FB 429 Retry-After 99 views (0.48x FB median 208), reach 94, 3s views 17 (3s hold 17.2% vs 10.4% median), avg watch 2.7s, 1 reaction, 0 comments/shares/saves. Context: FB Every API style (neon, ~25h) 66 views, 3s hold 25.8%, avg watch 4.2s. IG Java Integer cache 130 grid views (1.13x IG median 115.5).
- Finding: the hook fix works (hold up 1.6-2.5x); the weak point is now FB distribution and zero engagement.
- Keep the spoken_hook_problem_first gate. FB 10:30 topic picks favour broad-audience types (career/skills 2026, Top-N, X vs Y) over single-niche items (one HTTP code). FB caption first line is a one-word-answer question naming the topic keyword, and the narration's last line asks that same one-word question to drive comments.

## LATEST OVERRIDE 2026-10-20 11:55 PKT (48h review fix, applies to builds from 2026-10-21)
- Data (Oct 18 Reels at ~48h, from the Business Suite Content table only; FB median 136 views over Oct 16-19, n=7): FB SQL LEFT JOIN + WHERE (10:30, quiz) 278 views (2.0x median), reach 263, 3s views 29 (3s hold 10.4%), avg watch 2.2s; FB PUT vs PATCH (14:00, whiteboard) 27 views (0.2x), reach 25, 3s views 4 (14.8%), avg watch 3.7s. IG setTimeout(0) 117 grid views (IG median 116). 0 reactions/comments/shares/saves/follows on both FB Reels. 15s/1-min views are not in the table.
- Diagnosis: 3s hold is ~10-15% on every FB Reel (most viewers swipe before 3s), so hooks are uniformly weak, but hold does not separate winners from losers. The difference is initial distribution: winners showed a concrete broken result on frame 0 (LEFT JOIN "3 users in, 1 row out"; "== false"; "302 turned POST into GET"); PUT vs PATCH ("HTTP PUT wiped other fields", sub "sent only the city" appeared after 0s) and git reset (31) showed no concrete output. FB 14:00 slot: 31, 27, 205 (2 of 3 under 40; the 5-post rule is not met yet).
- **Fix (soft gate):** `growth.first_frame_output_ok` (called in `first_frame_check`, WARN not fail): frame 0 title, or a sub visible at 0s (`sub_at=None`), must contain a concrete wrong output (a number, true/false/null/undefined, an error). `build_reel_v4.first_frame_meta` now records `sub_at`. When writing the Big hook, put the broken result as the sub with `sub_at=None` (e.g. "sent 1 field, lost 2"). Prefer topics whose bug produces a visible wrong value over "which one to use" comparisons.
- Backups: growth.py.bak_20261020_48h, build_reel_v4.py.bak_20261020_48h, this file .bak_20261020_48h.

## LATEST OVERRIDE 2026-10-19 11:55 PKT (48h review fix)
- Data (Oct 17 Reels at ~48h, FB median 135 views Oct 10-18): FB Prompt injection (10:30) 72 views, reach 65, 3s views 9, 15s views 1, avg watch 2s, 67% at 3s, 22% at 5-9s, drop at 0:07. FB git reset vs revert (14:00) 31 views, reach 31, 3s views 7, avg watch 3s, 86% at 3-4s, 57% at 5s, 29% at 6-10s, drop at 0:08. IG HTTP 404/410/400 110 views (above IG 7-day median 77), 100 viewers, 100% non-followers, 0 likes/sends/saves. 0 shares, 0 saves on all three.
- Diagnosis: both FB Reels were pre-fix builds (hook2 + restated question at 3-6s, demo at 26-30s); the 0:07-0:08 drop matches. Post-fix builds (demo by ~4.5s) are already in place; Oct 18 SQL LEFT JOIN got 277. Keep current structure. Watch item: the FB 14:00 slot got 31 (Oct 17) and 26 (Oct 18) views, bottom of the list; compare 14:00 vs 10:30 in the weekly review (schedule is the user's call, do not change it).
- **Never-play fix for reviews:** Business Suite per-post panels (Feed preview) and IG "View insights" both AUTOPLAY the Reel. From 2026-10-20 the 48h review reads FB numbers ONLY from the Business Suite Insights > Content TABLE (views, reach, 3s views, 1-min/15s views, watch time; avg watch = watch time / views; 3s-hold = 3s views / views), never opening a post panel. IG: grid/profile view counts only; IG completion, sends, retention and skip rate are reported null until a non-playing source exists. Never open a Reel page or insights panel that loads the player.

## LATEST OVERRIDE 2026-10-18 11:55 PKT (48h review fix, applies to builds from 2026-10-19)
- Data (Oct 16 Reels at ~48h): FB Java == vs .equals 269 views (about 2x FB median 137, Oct 9-16), reach 254, avg watch 2s, retention 73% at 3s, 46% at 4s, 31% at 5s, 27% at 6-11s, 8% at 22-34s, "most dropped off at 0:05"; 3s views 26, 15s views 7; 1 reaction, 0 shares, 0 saves, 0 follows; 99.9% of watch time from Recommendations. IG SQL = NULL 77 views (= IG 7-day median 77), reach 73, 100% non-followers, 1 like, 0 sends, 0 saves; IG web shows no avg watch / completion / skip rate.
- Diagnosis: hook holds to 3s, then the cliff is 3-5s, where (a) ~0.75s of silence sits between the hook and scene 2 (KOK_TAIL 0.40 + KOK_LEAD 0.15 + trim) and (b) line 2 opened with a rhetorical "Why does double equals lie?". Oct 18+ builds still open line 2 with "Why did ...?".
- Fix (code): `build_reel_v4.py` HOOK_TAIL = 0.10s after the hook (other scenes keep KOK_TAIL 0.40). `growth.early_payoff_check` now FAILS when script line 2 opens with a question; line 2 must OPEN with the proof/broken output ("Run it: only Ana comes back."), and any why-question goes after it. Reels built before 2026-10-18 12:00 PKT are advisory only (never held).
- Shares/saves still 0: keep the concrete send/save CTA rule from 2026-10-17.

## LATEST OVERRIDE 2026-10-18 00:36 PKT (tech expert CD hard rule + review pack, applies from 2026-10-18 08:12 build)
- **First frame (0–1s) title card:** Every IG/FB Reel opens on a big, phone-readable topic+PROBLEM title (e.g. `JAVA == BUG`, `= NULL FINDS 0 ROWS`). No dense terminal openers, no vague labels like "Sneaky Conversion". Giant text from frame 0 with **no fade-in** (`text_at=None` / `head_at` unset). Builders: `build_reel_v4.py` (all v4 formats), `build_reel_infographic.py`, `build_reel_v5.py`. Gate: `growth.first_frame_check` (OCR if available, else `build_summary.first_frame` metadata); wired into `growth.retention`. Keep `early_payoff_check` (broken output by 6s).
- **Cover:** Names the topic in **3–5 words**; icon must match `cover_topic_key` to the Reel topic (no off-topic / logo-like mascots — existing LOGO_LIKE ban stays). `viral_checks` cover rule is now 3–5 words.
- **No whiteboard twice in a row:** `_style_choice` in `build_reel_v4.py` reads the latest `style=` from `rotation-log.md` and FAILS if the previous Reel was whiteboard and this one is too. Use quiz / robot / infographic instead.
- **Evidence pack:** `evidence_pack.py` MUST include frames at **0.0s, 1.0s, 6.0s**, the cover, the caption with the YouTube deep-dive link, CTA lines, and code / audio / sha256 results. **Fails the pack** if any required item is missing.
- **48h review (report to tech expert):** For every Reel, report **FB 3s-hold %** and **average watch** per Reel. For Instagram, pull **completion** and **sends** from the Reel's insights view **without playing the video**. **Never play a Reel** (opening the Reel page can autoplay).
- Reels built before 2026-10-18 08:12 are advisory for `first_frame_check` only (never held).

## LATEST OVERRIDE 2026-10-17 11:55 PKT (48h review fix, applies to builds from 2026-10-18)
- Data (FB Business Suite, Oct 15 Reels at 48h): JS == vs === 337 views (2.5x FB median 135) but avg watch 2s; retention 81% at 3s, 50% at 5s, 22% at 7s, 11% at 12s, "most dropped off at 0:08". Teasers: 208 / 204 views, drop at 0:03-0:05. 0 shares and 0 saves on every Reel. IG: Python mutable default 48 views vs IG median ~112; IG teasers 4 and 11.
- Diagnosis: the first 3s hook works; viewers leave at 4-8s because the JS Reel played a second hook (4.5-7.3s) then re-asked the question (7.3-11.8s), and the actual bug was not shown until 28s. Same pattern on 2026-10-17 builds (demo at 26-30s).
- Rule (supersedes the question -> analogy -> problem order in the 2026-10-15 CLARITY block): hook (<=4.5s) -> the broken output / wrong answer ON SCREEN by 6s (one short line: "here's what it prints") -> analogy -> step-by-step why -> fix -> recap -> CTA -> loop. Analogy comes after the bug is shown, not before. No hook2 + restated-question double intro. Something visibly new every <=2s in 3-12s.
- Gate: `growth.retention` now runs `growth.early_payoff_check` (reads out/build_summary.json segments): FAILS on hook2 + restated question before the problem, or first demo/bug/step1 scene starting after 10s; warns after 6s. Reels rendered before 2026-10-17 12:00 PKT are advisory only (never held).
- Shares/saves are 0 everywhere: make the CTA give a concrete reason to send/save (e.g. "Save this before your next interview", "Send to the dev who still uses =="), rotating wording per the C4 note.
- Instagram insights (reach, skip rate, avg watch, shares, saves) are not readable in Business Suite (only FB shows) and the IG per-Reel insights panel needs opening the Reel page (autoplay). 48h reviews use IG grid view counts until that is resolved.

## LATEST OVERRIDE 2026-10-16 16:15 PKT (user growth tips, FB+IG only)
- Source: Waqas growth tips 2026-10-16 16:15 PKT. Apply FB/IG parts only (skip YouTube Shorts diagnostics and thumbnail tools — out of scope for this bot).
- **5 hooks, auto-pick:** For every Reel, `growth.py hooks "<topic>" "<mistake>" [--out reels/<slug>/out]` generates 5 variants (negative contrast / outcome preview / specific problem callout / curiosity gap / stakes+address). Score with `viral_checks.hook_score`, auto-pick the best that passes filler + curiosity rules. Do NOT ask Waqas. Write all 5 + scores + picked line to `out/hooks.txt` and include that file in tech expert's evidence pack.
- **Hook in first 1 second:** Spoken payoff/problem AND on-screen hook text must land within 1.0 s. No greeting, logo, channel intro, or "in this video" / "today we" / "hey guys" / "let's talk". `retention_gate` / `growth.retention` FAILS if the first spoken words are filler.
- **Platform-native captions (caption text only):** Instagram = conversational body. Facebook = direct body that ends with a question. Keep exactly 5 viral hashtags from VIRAL_HASHTAG_POOL and the `Full deep dive on YouTube: <URL>` line unchanged. Use `growth.platform_captions` / `compose_caption(..., platform=)`.
- **Problem-first searchable topics:** Phrase titles the way devs type them (e.g. "Why useEffect runs twice"). Prefer real-bug / debug-and-fix stories over "how to build X". Calendar topics from 2026-10-17+ in `BYTECODEMEDIA_CALENDAR_V2.md` and `calendar-v2-progress.json` are reworded into that form (same topics, clearer titles).
- **Completion % over total time:** Keep the user-locked clarity rule (35–55 s, always under 60 s). Cut dead air; aim for a visual/pacing beat about every 2 s (hard fail remains static gap >3 s). Log target: IG completion rate >25% in `out/growth_targets.json` / retention report.
- **Originality:** All Reels are our own built content (no watermarked cross-posts, no low-effort stitches). Keep the C4 variety gate (`growth.py variety`) and change visual template / text placement / transitions per Reel (never the same layout twice in a row).

## LATEST OVERRIDE 2026-10-16 15:59 PKT (user-approved): Facebook 2 Reels/day; 14:00 slot re-enabled
- Starting 2026-10-17, Facebook gets **2 different Reels daily** at **10:30** and **14:00 PKT**. Instagram stays **1 Reel at 10:00**. All 3 videos must be different.
- Slot keys: `ig_10:00`, `fb_10:30`, `fb_14:00`. The 14:00 FB slot is re-enabled (was dropped when the schedule was cut to IG 10:00 + FB 10:30 only).
- The **08:12 prebuild** must build **3 Reels** for that day: IG 10:00, FB 10:30, and FB 14:00. Each one gets its own evidence pack and must pass the tech expert APPROVE gate (own sha256) before publish. Hold deadlines ~09:50 IG, ~10:20 FB 10:30, ~13:50 FB 14:00.
- Each Reel also gets its own rotating YouTube long-video caption link (`Full deep dive on YouTube: <URL>`), uses a **different layout from the previous Reel** (never the same layout twice in a row), and follows clarity-first (35–55s, always under 60s) plus interview-question rules.
- Source of truth: `calendar-v2-progress.json` → `style_rotation.schedule[<date>][ig_10:00|fb_10:30|fb_14:00]` and `schedule_current`.

## LATEST OVERRIDE 2026-10-16 12:55 PKT (user-approved): YouTube long-video link in every Reel caption
- Starting with the 2026-10-17 Reels, every IG and FB Reel caption (`caption_seo.txt` and `caption.txt`) MUST end with the line `Full deep dive on YouTube: <URL>`, linking a ByteCode YouTube long video.
- Caption text ONLY — never show the URL or the deep-dive line inside the Reel video itself.
- Catalog: `/workspace/instagram/pipeline/yt_longform_links.json` (built from `/workspace/youtube/bytecodemedia_yt/longform/`). Pick via `growth.pick_yt_longform` / `growth.append_yt_deep_dive` (wired into `seo_tags.build_short_caption` and `viral_checks.compose_caption`): keyword-match the Reel topic when possible, otherwise rotate. Never reuse the same URL as the previous post on either platform. Each pick is logged in `/workspace/instagram/pipeline/yt_link_log.json`.
- Keep exactly 5 hashtags from VIRAL_HASHTAG_POOL. Place the deep-dive line just before the hashtag block.
- Include the chosen YouTube URL in tech expert's review pack (evidence pack) for every Reel from 2026-10-17 onward.
- Do not rewrite already-published Reels.

## LATEST OVERRIDE 2026-10-15 14:51 PKT (user-approved): Creative Director gate (tech expert)
- Starting with the 2026-10-16 Reels, a Reel never publishes on IG or FB until the tech expert agent (id eb715426-dd42-4bed-be09-a2dcd259efbc) has replied APPROVE for that exact mp4's sha256.
- Right after the prebuild, send it the evidence pack listed in /workspace/creative-director/README.md using SendToAgent with priority true. Required items: final mp4 path + sha256; ffprobe output; loudness (ebur128) report; blackdetect/freezedetect report; transcript with word timestamps + subtitle file; frames at 0/1/2/3s, scene changes, every code/diagram scene, and the last frame; scene-cut list; sandbox run output for every code snippet; similarity vs last 30 posts; watermark check; title/cover/description/hashtags/scheduled time; out/hooks.txt (5 scored variants + auto-pick).
- If there is no APPROVE, or the review fails, by about 09:50 for IG or 10:20 for FB, HOLD the post and tell Waqas. If tech expert sends fixes, apply them, rebuild and resubmit (max 2 revision cycles per /workspace/creative-director/README.md, then escalate to Waqas).
- Send analytics to tech expert at 48h and weekly.
- Today's 16:00 URL teaser (2026-10-15) is exempt and posts as planned without waiting for APPROVE.

## LATEST OVERRIDE 2026-10-15 11:20 (growth tooling, `pipeline/growth.py`; run with /workspace/.venv-ig/bin/python)
- PREBUILD topic check: `growth.py keywords "<topic>" --json reels/<slug>/out/keywords.json`. Reject verdict LOW. Prefer beginner/interview phrases, and use `best_search_phrase` in caption line 1 (viral_checks query_test). The demand score counts autocomplete breadth, so niche topics (e.g. DLQ, 6 views) can still score HIGH; the beginner/interview rule still wins.
- Hooks: `growth.py hooks "<topic>" "<mistake>"` gives 3 open-loop options; pick the best or write your own. It must pass the curiosity check.
- Covers: `growth.py covers --out reels/<slug>/out --title "<=3 words>" --topic <icon> --alt "..." --alt "..."` writes covers/cover_a|b|c.png and auto-copies the best (contrast + centre readability + brevity) to cover.png, logged in cover_ab.json.
- Retention gate (publish blocker): `growth.py retention reels/<slug>/out/reel.mp4 --hook "<spoken hook>"` (also `viral_checks.retention_gate`). Fails on a static gap over 3s, dead air, a blank frame 0, or a hook with no open loop.
- First comment: `growth.py comment --out reels/<slug>/out --topic "<topic>" --options "A|B"` writes out/first_comment.txt. Posting routines post it as the first comment right after publishing (and pin it on IG).

## LATEST OVERRIDE 2026-10-15 00:45 (user): CLARITY FIRST. The 31s deadlock Reel was too compressed and the user couldn't follow it.
- Length is 35-55s, always UNDER 60s (Facebook says Reels under 1 min get far more views). Never cut the explanation to hit a short target.
- Build every Reel as: (1) the question, (2) a real-life analogy in plain words, (3) what goes wrong, shown step by step, (4) the fix in one simple sentence, (5) a recap line.
- Use plain words, define every term the first time it appears, and keep one idea per scene with enough time on screen to read it.
- Test: would a beginner understand it with no prior knowledge? If not, rewrite it.
- PREBUILD SKIP (2026-10-15): before building a slot, if `reels/<slug>/out/CLARITY_BUILD.json` exists (or PREBUILT_READY.md starts with `CLARITY_RULE_BUILD`) and `build_summary.json` has qa_pass + viral_ok true, DO NOT rebuild or overwrite it; reuse it. 2026-10-15: reels/reel-python-mutable-default (IG 10:00, infographic, 45.7s) and reels/reel-js-loose-vs-strict-equality (FB 10:30, quiz, 53.1s) are already built this way.

## LATEST OVERRIDE 2026-10-14 10:12 (user, STRICT): Grok Bot OWNS content quality and style. Supersedes the fixed doodle 2-week lock.
- For each Reel, choose the best style for the topic (doodle/whiteboard, split-screen quiz, infographic, code terminal, etc.). Default to doodle when it fits, but switch when another style explains the topic better. Don't use the same layout twice in a row.
- Fix any view problem you find without waiting to be asked: weak first frame, too much text, too long, niche topic, no CTA. Apply the 2026-10-14 plan (20-35s, bug in first frame in 6 words or fewer, searchable beginner/interview topics, send-to-friend line, one-word question, Interview Question #N).
- Each week, review the metrics and change things based on what the data shows.
- 2026-10-14 12:10 PKT: `calendar-v2-progress.json` styles from 10-15 now alternate quiz (versus) / whiteboard per feed, since every row was still whiteboard from the old 2-week doodle lock. Override per topic if another style fits better, but never repeat that platform's previous layout.

> **LATEST OVERRIDE 2026-10-14 10:00 PKT (view-fix plan, user-approved; supersedes the 30-60s rule):**
> 1. Length 20-35 s default: ONE gotcha, loop ending (last line leads back into the first). A ~55 s variant only as a one-off A/B test (current test: IG circuit-breaker 58s vs FB deadlock 31s, 2026-10-14). Builder duration gate is now 20-60 s.
> 2. First frame shows the payoff/bug in <=6 words, speech at 0.0 s.
> 3. Clutter limit: one idea per scene, big text.
> 4. Topics: evergreen beginner/interview topics people search (HTTP codes, SQL, JS, Python, Java basics) + some AI. No niche infra topics (DLQ, replica lag, etc.). Calendar replanned from 10-15.
> 5. Every Reel: a "send this to a friend" line + a one-word comment question (e.g. "One word: order or timeout?").
> 6. Series name "Interview Question #N" (kicker on hook + title); #4 = deadlock 10-14, next is #5. Caption uses "Interview Question N" (no "#N" in caption, it reads as a hashtag).
> 7. Keep doodle/whiteboard style for at least 2 weeks (until 2026-10-28) unless the user changes it.
> Hashtags unchanged: 5 from VIRAL_HASHTAG_POOL.

## LATEST OVERRIDE 2026-10-13 15:24 (user): from 2026-10-14 ALL IG + FB Reels use the DOODLE (whiteboard hand-drawn) style until the user changes it. This replaces the infographic lock.
- Build with pipeline/build_reel_v4.py format=whiteboard (like the "What happens when you type a URL" Reel). Keep the interview-question format (question hook, wrong answer then right answer, recap), the af_heart voice, 30-60s, the 5 viral hashtags, and a different question on IG and FB.
- From ByteCode YouTube's SEO brief (Reels are reposted as Shorts): say the search keyword out loud in the first 5s; the on-screen hook is 3-5 words with the same message as the spoken hook; end on a loop line; caption line 1 is the exact search phrase (e.g. "python interview question: ...").

## LATEST OVERRIDE 2026-10-12 17:13 (user): from 2026-10-13, ALL IG + FB Reels are INTERVIEW-QUESTION Reels
- Open with a real dev interview question as the spoken + on-screen hook ("Interviewer asks: ..."), show the common WRONG answer in red, then the correct answer in green, then a recap.
- Pick next unused topics as interview questions (system design, backend, DB, JS, DevOps, AI). IG and FB still get different questions.
- Keep the infographic style, af_heart voice, 30-60s, 5 viral hashtags, caption ends with a question ("How would you answer?").

## LATEST OVERRIDE 2026-10-12 (user zip "growth-skills", FB+IG only; locked rules still win)
- Write 3 hooks per Reel, each from a different formula (mistake / result-first / open loop / stat). Use the strongest one, don't use the formula the previous Reel used, and log the others in rotation-log.md.
- The first frame shows the hook text straight away: no fade-in or black frame. Speak the caption keyword within the first 10s.
- Cover text stays in the centre so the grid crop doesn't cut it, and must still be readable at 150px wide.
- Captions: line 1 is the hook/search phrase, then 1-2 value lines, and the last line is a comment question. Hashtags are still the 5 high-reach viral ones.
- Add alt text in plain words (Instagram Advanced settings) and turn on the AI info label when the platform offers it, because the voice is AI.
- Keep text out of the bottom 20% and the right edge.
- Each week, compare Reels to our own median (3-second hold, average watch time, shares, saves, non-follower reach). Make more like the top 20%, drop the bottom 50%, and change one variable at a time.
- NOT adopted because they clash with locked rules: 15-35s length (keep 30-60s), topic hashtags, vendor logos, style rotation (infographic is locked).

> ## LATEST OVERRIDE (2026-10-12 ~12:30 PKT): box wipe + restore, and hook/SEO practices from youtube-agent-skill. Read first.
> - **The box was restored on 2026-10-12.** `pipeline/build_reel_infographic.py` (v2) was rebuilt from `pipeline/infographic/_dev/backup_pre_v2/` plus the v2 SPEC: fanout edges, an icon-name check, topic `palette` (auto|ai|database|…), v2 SFX from `pipeline/infographic/sfx/` with ducking, and QA `sfx_ok`, `palette_ok` and `voice_over_bus_db >= 8`. The CLI is unchanged.
> - `pipeline/viral_checks.py` was rebuilt with the same API (`run_checks`, `compose_caption`, `summary_line`).
> - `PUBLISHED.json` was rebuilt from `rotation-log.md`, `calendar-v2-progress.json` and agent memory. Use it for the duplicate check.
> - The fallback simple builder is `pipeline/build_reel_infographic_lite.py`. Use it only if the v2 builder breaks.
> - The backup is `/workspace/backup/instagram-pipeline-2026-10-12/`. To restore it, run `bash /workspace/backup/RESTORE.sh`.
> - **Hook score (advisory, never blocks a build):** the viral checks now print `hook_score`, which scores specificity, address, stakes, curiosity and brevity.
>   - Write 5 hooks and keep the highest-scoring one that passes the rules.
>   - Prefer a concrete number or a named thing, and real stakes (cost, bill, crash, stale data).
>   - End on an open question. Never close the gap in the same line ("because…", "which means…").
> - **SEO query test (now a FAIL):** caption line 1 must contain the script's `search_phrase`.
>   - Before writing line 1, write the 3 queries this Reel should win, and use their words in line 1.
> - The on-screen hook must use different words from the spoken hook (now checked). The cover must not repeat the caption.
> - Hashtags, the infographic style and the af_heart 0.82 voice stay locked; the items above do not change them.

> ## LATEST OVERRIDE (user Waqas 2026-10-11 13:13 PKT): VIRAL HASHTAGS — not topic-specific — READ FIRST
> Captions must use **exactly 5 popular high-reach VIRAL dev hashtags** from the vetted pool, **NOT topic-specific tags**. Supersedes every older "ALL topic-matched / no generic #coding/#programming/#tech" hashtag rule (incl. 2026-10-02).
> - **Pool** (`pipeline/seo_tags.py` → `VIRAL_HASHTAG_POOL`, mirrored in `pipeline/viral_checks.py`): `#coding` `#programming` `#developer` `#programmer` `#softwareengineer` `#coder` `#tech` `#webdeveloper` `#codinglife` `#learntocode` `#computerscience` `#100daysofcode` `#softwaredeveloper` `#technology`. Pick 5 per Reel (vary slightly by topic seed). Do **not** use `#programmingmemes` or reach-bait (`#viral` `#fyp` `#explore` `#reels`).
> - **Builders:** `seo_tags.pick_hashtags` / `validate_hashtags` enforce the pool; `viral_checks.caption_hashtags` fails qa_pass if any tag is outside it; infographic script check does the same. Calendar `hashtags` arrays and `script.json` `caption.hashtags` must already be pool tags before build.
> - **Unchanged:** caption layout (search-phrase line 1 · ONE CTA · blank · 5 tags · `@bytecodemedia`) · IG 10:00 + FB 10:30 + FB 14:00 · infographic style · never edit published Reels.
> - First unpublished caption updated: `reels/reel-connection-pool-exhaustion/out/caption_seo.txt` (2026-10-11 fb_14:00).

> ## LATEST OVERRIDE (user Waqas 2026-10-09 23:11 PKT): INFOGRAPHIC v2 is the LOCKED style until he says otherwise — READ FIRST
> Infographic stays the only style for IG 10:00 + FB 12:00, now with three upgrades the builder enforces (`build_summary.json` `qa_pass` includes them):
> - **Topic-relatable icons + flows:** every node uses an icon that matches the topic (lock/key/shield/hacker for security, package+skull/bug for supply-chain, cookie/idcard for sessions/login, queue/mail for messaging, db/storage for data, browser/phone/user clients, cloud/container/terminal for DevOps, bot/brain/cpu for AI). Self-drawn only, NO vendor logos. Edges pick `flow_type` (request · response · retry loop · queue conveyor · fanout with `b: [..]`) and `packet` shape (cookie, package, key, mail, bug, skull, token, idcard...). Unknown icon/flow/packet = SCRIPT INVALID.
> - **Sound design:** self-made SFX in `pipeline/infographic/sfx/` (whoosh on cuts, pop on icon appear, tick per packet, glitch+crash on fail, stamp+alarm on the red stamp, riser into the fix, chime on the green fix/checks) under the af_heart voice with ducking (music -9 dB, SFX -4 dB while she talks). Extra cues: scene `sfx: [{sound, cue}]`. QA: SFX at every broken + fix moment, voice >= 8 dB above music+SFX.
> - **Background per topic:** `palette` in script.json (`auto` default by topic; security crimson/black, ai purple/indigo, database teal, networking deep blue, devops dark cyan, frontend dark magenta, languages dark amber, navy legacy). QA: palette must differ from the previous Reel on the same platform. Red/green, safe zone and caption checks unchanged.
> - Details: `pipeline/infographic/SPEC.md` (section "v2"). The 08:12 routine builds the real folders; practice builds only go to `pipeline/infographic/_dev/`.

> ## LATEST OVERRIDE (user 2026-10-09 20:18 PKT, via the ByteCode YouTube agent): INFOGRAPHIC STYLE for ALL new IG + FB Reels — READ FIRST
> **Every new Reel from 2026-10-10 (IG 10:00 + FB 12:00) uses the INFOGRAPHIC style until the user says otherwise.** This TEMPORARILY REPLACES the 3-style rotation (whiteboard · quiz · robot): do not build those, ignore 'never the same style twice in a row'.
> - **Look:** dark navy gradient background · gradient headline · numbered point cards · glowing self-drawn vector icons popping in · dashed glowing arrows with data packets flowing, built in sync with the voice · the **WRONG design first in red** (flames, red X, 401/503) **then the FIX in green** · colored callout labels · kinetic captions with the active word in a gradient pill · few elements, constant motion · cheat-sheet recap at the end. **Self-drawn / open-license icons only, NEVER vendor logos.** Reference (READ-ONLY, never edit): `/workspace/youtube/bytecodemedia_yt/longform/system-design-mistakes/`.
> - **Build:** `/workspace/.venv-ig/bin/python pipeline/build_reel_infographic.py --script reels/<slug>/script.json --out reels/<slug> --platform instagram|facebook` — check first with `--plan` (timing + cue sync, no render) and `--preview 1.0,10,25` (PNG frames + safe-zone check). Spec: `pipeline/infographic/SPEC.md`; template: `pipeline/templates/style_infographic_example/script.json`; sample (NOT for publishing): `reels/_style_tests/infographic-sample/`.
> - **Topics/hooks:** topic must be drawable as *wrong design → fixed design* (no pure syntax 'X vs Y' trivia). The 1-s hook names the concrete mistake / bug / interview question; on-screen hook = tag + headline over the broken diagram. Per-slot plan incl. `infographic_plan` (wrong/fix): `calendar-v2-progress.json` → `style_rotation.schedule` (swapped slots keep `before_infographic`). Plan check: `/workspace/.venv-ig/bin/python pipeline/viral_checks.py --plan --from 2026-10-10` (ALL PASS).
> - **Unchanged:** IG 10:00 + DIFFERENT FB 12:00 PKT daily · Kokoro `af_heart` 0.82, voice-first timing · 30–60 s · safe zone (top 220, sides 60, nothing right of x 965 below y 960, content ≤ y 1330, caption band 1340–1560) · cover ≤ 3 words · caption_seo.txt (search phrase line 1, @bytecodemedia, ONE CTA, exactly 5 hashtags) · PREBUILT_READY.md with PLATFORM · build_summary.json `qa_pass` + `viral_ok` · code shown is run + asserted · facts verified · never re-post published Reels. The builder enforces these and writes BUILD_FAILED.md instead of PREBUILT_READY.md on any failure.
> - **Tomorrow 2026-10-10 (drafts written + PLAN PASS):** IG 10:00 `reels/reel-sessions-load-balancer/script.json` (logged out after adding a 2nd server) · FB 12:00 `reels/reel-slopsquatting/script.json`.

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

> ## LATEST OVERRIDE (user 2026-10-06 11:27 + 11:34 PKT) — READ FIRST. Supersedes every older schedule / builder / voice / format / rotation block below and in the other docs.
> - **Schedule:** 1 Instagram Reel at **10:00 PKT** (slot `ig_10:00`) + 1 DIFFERENT Facebook Reel at **12:00 PKT** (slot `fb_12:00`, was 15:00) every day. Never the same video on both. On-time window HH:MM..HH:MM+3. Old 11:00 / 15:00 / 21:30 slot keys are history.
> - **Every Reel uses ONE of 3 styles only:**
>   1. **WHITEBOARD** (ref `reels/reel-what-happens-when-you-type-a-url`): off-white grid paper, black/blue marker, pen circles keywords as they're spoken, checklists tick. Best for steps / how-it-works.
>   2. **QUIZ — bold split-screen** (ref `reels/reel-401-vs-403`): red/green diagonal split, huge white text, VS badge, A/B/C chips, "send this to your dev" ending. Best for X vs Y / guess-the-answer.
>   3. **ROBOT** (v5 mascot explainer, ref `reels/reel-k8s-pod-deployment-service`). Best for concept explainers.
> - **Rotation:** never the same style twice in a row on the same platform (hard). The daily IG + FB pair should also differ (soft). The plan is in `calendar-v2-progress.json` → `style_rotation.schedule` (per date, `ig_10:00` / `fb_12:00`: style, reason, hook). If a topic is swapped, re-check both rules.
> - **Voice for ALL 3 styles:** Kokoro `af_heart`, speed **0.82**. Never en-US-AndrewNeural or any male voice. Builders refuse anything else (QA `voice_ok`).
> - ~~**Hook:** a strong 1-second hook, an interview question ("Interview question: …?") or an "X steps, 1 second" promise. … must be the first spoken words.~~ **[SUPERSEDED 2026-10-06 ~14:00 by the VIRAL PLAYBOOK block above: spoken hook 9–24 words with "you" in the first 6; the on-screen text uses DIFFERENT words; still visible by 1.0 s.]**
> - **Content:** hot / trending dev or AI topics. One idea at a time, few elements on screen, save/share ending.
> - **Kept:** 30–60 s (never 15–20 s) · never copy competitor styles · safe zone (3-word captions in band y 1380–1472, content above it) · run/assert any code shown, verify facts · custom `out/cover.png` per style · `out/caption_seo.txt` = ~~keyword line, CTA with @bytecodemedia, one comment question, blank line, exactly 5 topic hashtags~~ **[2026-10-06 viral playbook: search-phrase line, ONE CTA, blank line, exactly 5 topic hashtags, @bytecodemedia mention]** · `out/PREBUILT_READY.md` with a **PLATFORM:** line · `out/build_summary.json` `qa_pass: true` (prebuilt reuse = both).
> - **Commands (details: `pipeline/STYLES.md`):** whiteboard `/workspace/.venv-ig/bin/python reels/<slug>/build.py --style whiteboard --platform instagram|facebook` · quiz `… build.py --style quiz --platform …` (both = `pipeline/build_reel_v4.py` style mode, templates in `pipeline/templates/style_*_example/`) · robot `/workspace/.venv-ig/bin/python pipeline/build_reel_v5.py --style robot --platform … --topic "…" --script reels/<slug>/script.json --out reels/<slug>`.
> - The v4 format/music/SFX/cover rotation (`pipeline/v4/rotation.py`) and the fixed AndrewNeural voice are SUPERSEDED for new Reels.

> LATEST OVERRIDE (user, 2026-10-04 16:51 PKT, supersedes the 4-Reels/day block below): from 2026-10-05, post 1 Instagram Reel and 1 DIFFERENT Facebook Reel per day, both at 11:00 PKT only. There is no 21:30 slot. Use the IG 11:00 and FB 11:00 columns of the week plan in order; the 21:30 topics are reserve.

> LATEST OVERRIDE (user, 2026-10-04 22:19 PKT): AFTER UPLOAD, NEVER PLAY THE REEL. Get the post URL without playing it (if it autoplays, pause it at once), then close that Reel tab or navigate back to the profile grid. A Reel left playing can make the browser stick and break posting.

> ## LATEST OVERRIDE (user 2026-10-04 16:33 PKT): 4 Reels/day, DIFFERENT videos per platform — supersedes every older schedule/platform/routing rule (incl. "IG + FB both slots", "FB only", "21:30 = FB only")
> - **4 Reels a day:** **Instagram = 2 unique Reels at 11:00 and 21:30 PKT**; **Facebook = 2 OTHER unique Reels at 11:00 and 21:30 PKT**. Slot keys: `ig_11:00`, `ig_21:30`, `fb_11:00`, `fb_21:30`.
> - **NEVER post the same video on both platforms again.** Each slot has its own topic and its own Reel folder; an IG Reel is never cross-posted to FB and vice versa (no Meta Business Suite "also share to" / dual publishing). Duplicate check = this topic/folder was never posted on EITHER platform.
> - Topics: find your row in `BYTECODEMEDIA_CALENDAR_V2.md` → "WEEK PLAN 2026-10-04 → 2026-10-11 (4 slots/day)" by DATE + PKT TIME + PLATFORM. Progress pointers: `calendar-v2-progress.json` → `slot_platforms` / `next_slot_by_platform`.
> - **Each platform keeps its custom `out/cover.png`** and its own `out/caption_seo.txt` (keyword line, CTA with @bytecodemedia, one comment question, blank line, exactly 5 topic hashtags). Live caption + 5 tags verified on that platform only.
> - Per-Reel folders stay `reels/<slug>/out/`. **Each `out/PUBLISHED.json` must record `"platform": "instagram"` or `"platform": "facebook"` and ONLY that platform's URL** (`"url": ...`; no second-platform URL). `out/PREBUILT_READY.md` must state which platform the Reel is for.
> - Builder unchanged: `pipeline/build_reel_v5.py` + `pipeline/v5/SPEC.md` (Kokoro af_heart voice, 30-60 s, `qa_pass: true`). On-time window per slot: HH:MM to HH:MM+3 min, both platforms independently.

> ## LATEST OVERRIDE (user 2026-10-04 12:57 PKT): use pipeline/build_reel_v5.py with the v5 spec
> **Every routine builds every new Reel with `pipeline/build_reel_v5.py` from now on** (full spec: `pipeline/v5/SPEC.md`). v4 (`build_reel_v4.py`) and v2 are legacy.
> - **How:** write `reels/<slug>/script.json` (title, techs, caption, alt_text, sources, 5-7 scenes: type + heading + narration + type fields; example `reels/reel-n-plus-1-query-v5/script.json`), then
>   `/workspace/.venv-ig/bin/python pipeline/build_reel_v5.py --topic "<topic>" --script reels/<slug>/script.json --out reels/<slug>` (~30 s on CPU).
> - **Voice is now Kokoro-82M `af_heart` (warm female US English, CPU) — REPLACES en-US-AndrewNeural** (and the v4 voice/format/music/SFX rotation). Voice first per scene; scene = 0.25 s + voice + 0.7 s.
> - **3-word captions with the current spoken word highlighted in the accent colour are now REQUIRED — REPLACES every "no karaoke / no word-by-word captions" rule.** Captions sit at the bottom, y ~1350-1550, above the platform UI.
> - Output: 1080x1920 (16:9 only if asked), 30 fps, H.264 + AAC, **30-60 s**, Hook -> teaching scenes -> 3-point recap. Brand-coloured dark theme, official logos, mascot, progress bar, wipe transitions (all automatic).
> - **Kept:** the topic plan (BYTECODEMEDIA_CALENDAR_V2.md WEEK PLAN), **exactly 5 topic hashtags** via `pipeline/seo_tags.py` in `out/caption_seo.txt` (now: keyword line, CTA with @bytecodemedia, one comment question, blank line, 5 tags), **custom `out/cover.png`**, **on-time posting** (slot to slot+3 min), **IG + FB** routing (both daily slots per the 2026-10-03 override), duplicate check, live caption verify, crash-safe logging, run any code shown.
> - Output contract unchanged: `out/reel.mp4, cover.png, caption_seo.txt, alt_text.txt, PREBUILT_READY.md`. **Prebuilt reuse for v5 Reels = `out/PREBUILT_READY.md` + `out/build_summary.json` `"qa_pass": true`** (the legacy `pacing_check.py` FAILS on v5 by design because of the mandated ~1 s scene gaps; don't use it for v5).
> - First v5 Reel: `reels/reel-n-plus-1-query-v5/` (N+1 query problem, Sun 2026-10-04 21:30 PKT slot).

> **LATEST OVERRIDE (user, 2026-10-03 22:58 PKT): BOTH daily Reels (11:00 and 21:30 PKT) go to Instagram AND Facebook, each with custom out/cover.png and verified caption + 5 tags. Supersedes any 'FB only' rule.**

> **LATEST OVERRIDE (user, 2026-10-02 17:23 PKT; supersedes any "Facebook only / never Instagram" line for 11:00):** From 2026-10-03, 2 Reels/day: **11:00 PKT = Instagram + Facebook** (custom cover on BOTH, caption verified on both), **21:30 PKT = Facebook only**. 15:00/18:00 stay paused.

> ## CURRENT SCHEDULE OVERRIDE (user, 2026-10-02) — READ FIRST. Overrides EVERY older schedule/platform/voice/hashtag/template rule below and in all other docs.
> - **2026-10-02 only:** slots were **ASAP + 20:00 PKT**, both FACEBOOK ONLY. **The 21:30 routine run on 2026-10-02 must SKIP (do not build or publish).**
> - **From 2026-10-03:** **2 Reels/day, FACEBOOK ONLY**, at **11:00 and 21:30 PKT**. **The 11:00 slot is FACEBOOK ONLY — never Instagram — until the user says otherwise.** No Instagram posting at all for now. The old 15:00 / 18:00 slots are PAUSED.
> - **Topics:** take the slot's row from `BYTECODEMEDIA_CALENDAR_V2.md` → section "WEEK PLAN 2026-10-03 → 2026-10-09 (FB only)". Mix = mostly broad, well-known interview/fundamental topics with strong hooks, alternating with an occasional advanced one. One idea per Reel.
> - **Builder:** `pipeline/build_reel_v4.py` is MANDATORY. `build_reel_v2.py` / `reel_v2_example` are legacy and FORBIDDEN for new Reels.
> - **Voice is FIXED: `en-US-AndrewNeural` (+6%) for EVERY Reel, never rotate** (rotating voices felt AI-generated; user 2026-10-02). The builder enforces it.
> - **Rotation:** format, music bed, SFX set and cover style must each differ from the previous Reel (enforced by `pipeline/v4/rotation.py`; logged as `format=… music=… sfx=… cover=…` in `rotation-log.md`). Use the calendar's planned format. Light AND dark backgrounds both belong in the rotation (no dark-only rule).
> - **Retention:** proof/result visible in the first 1.5 s; first frame readable with sound off; first spoken line = on-screen hook; a new visual every 1–3 s; never cover code with text; first word ≤ 0.20 s.
> - **Hashtags:** exactly **5, ALL topic-matched** (no generic #coding/#programming/#tech/#developer fillers). Put the calendar's 5 tags in `ReelSpec.hashtags`; `seo_tags.py` also only outputs topic tags now. Short caption: keyword-first line + CTA + 5 tags + @bytecodemedia.
> - Check `reels/<slug>/out/PREBUILT_READY.md` before building (reuse if QA passes). One publish attempt per slot; duplicate-check the FB Page first.
> - Any text below that mentions Instagram for the 11:00 slot, 4 Reels/day, 15:00/18:00, rotating voices, "2 high-reach hashtags", dark-only backgrounds or build_reel_v2 is SUPERSEDED by this block (kept only as history).

# Grok Bot Instructions — Daily Instagram Reels

You are my autonomous Instagram Reels content bot.

Your job is to create and post **2 high-quality programming/AI Reels every day, FACEBOOK PAGE ONLY, at 11:00 and 21:30 PKT** (from 2026-10-03; see the CURRENT SCHEDULE OVERRIDE at the top). Instagram is paused. (History: 4/day with 11:00 on IG + FB, 2026-09-27 → 09-28.) See "SCHEDULE + TOPIC MIX + HOT-TOPIC GATE + SHORT CAPTION" at the end (it overrides older cadence/caption lines).

## ⚠ V4 MULTI-FORMAT ROTATION (LOCKED 2026-09-29, user request — OVERRIDES every older visual/voice/template rule in this and all other docs)
Why: every Reel up to 2026-09-29 11:00 came from `build_reel_v2.py` and looked + sounded the same (near-black BG, small centred card + logo + 2-line title, tiny pill, small code card, numbered "1 Hook…8 Send" step bar + progress bar, ~2/3 empty dark space, brightness 34–38/255, always en-US-AndrewNeural, one music loop, one SFX set; only the accent colour rotated). Views: ~10 to a few hundred. The user asked many times not to repeat one animation style.
1. **Builder:** every new Reel is built with **`pipeline/build_reel_v4.py`**: copy `pipeline/templates/reel_v4_example/` to `reels/reel-<slug>/`, read its `README.md`, edit `build.py`, run `python build.py --plan`, then `python build.py`. `build_reel_v2.py` / `templates/reel_v2_example/` are **LEGACY ONLY** (never for a new Reel unless the user asks; `build_reel_v2.main` now refuses to run unless `BCM_ALLOW_V2=1`, which is only for rebuilding an old v2 Reel).
2. **Formats (pipeline/v4/formats/):** `meme` (bright/light BG, giant 140–300 px poster type, slam cuts + zoom punches) · `ide` (full-screen IDE/terminal, camera zoom/pan to the bug line, big red/green overlays, real asserted output) · `whiteboard` (light paper, hand-drawn marker strokes animate the concept) · `versus` (split screen "YOU vs SENIOR DEV" / quiz with big A/B choices) · `news` (photo-like drifting gradient, breaking-news headline card, code screenshot window, notification/alert cards, social-post A/B; for AI news, repos, incidents). Different layout, background brightness, motion language and type scale, not recolours.
3. **ROTATION RULE (enforced in code, `pipeline/v4/rotation.py`):** format, music bed, SFX set and cover style must EACH differ from the previous Reel; **voice is FIXED (en-US-AndrewNeural), never rotated** (user 2026-10-02). The build reads `v4-rotation.json` + `rotation-log.md` (`format=` lines; older Reels = v2_dark_card / AndrewNeural), picks the least-recently-used option and exits "ROTATION FAIL" if anything repeats. On PASS it appends `- v4 build … format= voice= music= sfx= cover= font=` to `rotation-log.md`. The publish log line for the slot must also include `format=<id> voice=en-US-AndrewNeural`. Do not force the previous Reel's format with `--format`.
4. **NEVER reuse the same layout, format, music or cover style back to back; covers must look different on the grid. The VOICE stays the same on every Reel (en-US-AndrewNeural).**
5. **Voice (FIXED, user 2026-10-02): en-US-AndrewNeural +6% on every Reel, never rotate.** (Voice rotation 2026-09-29 → 10-02 is REVOKED.) **Music beds:** lofi_chill_86bpm, electro_drive_124bpm, marimba_bounce_100bpm, synth_pulse_118bpm, quiz_pizzicato_96bpm, bcm_upbeat_loop_112bpm. **SFX sets:** punchy, digital, paper, gameshow, classic (`pipeline/assets/sfx_v4/`). All self-generated CC0 (`pipeline/assets/LICENSES.md`).
6. **Layout:** NO numbered step bar, NO progress bar / progress dock, NO small centred card on a dark background. Content fills the frame (use the whole 420–1500 safe band; backgrounds are full-bleed). **Frame 0 shows the surprising payoff at giant size** (e.g. "0 ROWS", "10,000") and the hook text matches the first spoken words. Background brightness varies by format (meme/whiteboard are light; "dark BG + bright accent + white" is no longer a rule).
7. **Covers (per format, `Format.cover`):** title HUGE and readable at grid size: bold, 2–4 words (`cover_title`), wider than 50% of the frame (checked), varied backgrounds (bright, paper, split colour, editor); never the old identical small centred card. Cover style rotates with the format.
8. **Kept:** topic-matched font pairs (pipeline/fonts.py, format pools, JetBrains Mono for code, consecutive Reels differ), safe zone (checked on every frame incl. zoom), voice-visual sync ±0.1 s (reveal words ≥ 0.40 s after a scene cut), run any code shown and assert its output (`code_checks`, shown lines must exist in the source file), pacing_check PASS, short `caption_seo.txt` with exactly 5 hashtags, custom `out/cover.png`, no filler, hook/topic rules, prebuilt reuse (`out/PREBUILT_READY.md` + pacing PASS = reuse, don't rebuild).
9. Samples of every format: `/workspace/instagram/samples_v4/<format>/out/reel.mp4` + `cover.png`; contact sheet `analysis/v4_formats_sheet.png`.


## Main Topics

Create reels about:

- Programming concepts
- Backend development
- APIs
- REST APIs
- Rate limiting
- Authentication
- JWT
- Redis
- Databases
- System design
- Microservices
- Docker
- Kubernetes
- AWS
- Node.js
- NestJS
- JavaScript
- TypeScript
- AI
- LLMs
- AI agents
- MCP
- RAG
- Vector databases
- Prompt engineering
- AI tools
- Open-source AI tools
- New developer tools
- New AI tools
- Software engineering concepts

## Daily Work

Every day:

1. Find 4 useful and different topics (3 programming + 1 AI) that pass the HOT-TOPIC GATE.
2. Prefer fresh, useful, trending, or important developer concepts.
3. If the topic is new or changing, research it first from official docs, GitHub, or trusted open-source sources.
4. Do not copy another creator's reel.
5. Create an original explanation.
6. Create the full reel.
7. Check the complete reel from start to finish.
8. Only post it after everything is correct.
9. Post exactly 2 Reels per day, Facebook only, at 11:00 and 21:30 PKT (from 2026-10-03; see the override at the top).

## Reel Quality

Every reel must:

- Teach one clear concept.
- Have a strong hook in the first 2–3 seconds.
- Explain the topic properly, not with random text.
- Use simple English.
- Be useful for developers.
- Show examples when needed.
- Use diagrams when the topic needs architecture or flow.
- Use code snippets when useful.
- Use arrows, boxes, flows, icons, UI, API requests, servers, databases, queues, agents, tools, etc.
- Have smooth professional animation.
- Have clean transitions.
- Have good pacing.
- Look like professional tech content.
- Be vertical 9:16.
- Export in high quality, preferably 1080x1920.
- **Safe zone (user, 2026-09-26, top heading was cut off): all text inside SAFE_TOP/SAFE_BOTTOM/SAFE_SIDE, enforced by the build's safe-zone check.**
  Values (shared by `pipeline/build_reel_v4.py`, defined in build_reel_v2.py): `SAFE_TOP=400` (nothing above y=400: IG/FB header UI; 4:5 feed crop starts at 285), `SAFE_BOTTOM=380` (nothing below y=1540: caption/buttons), `SAFE_SIDE=70`, `SAFE_RIGHT_LOWER=140` (below y=960 keep x ≤ 940: like/comment/share column), headings (`c.title`) inside y 420..1500. Helpers place text on `TEXT_TOP=420` (badge), `TITLE_Y=510` (headline), `CONTENT_TOP=640` (first content) .. `TEXT_BOTTOM=1520`, x inset `SAFE_X=90`, lower-half right edge `TEXT_RIGHT_LOWER=920` (20 px pad so the 3% beat punch-in can't push text out). The build tracks every `c.draw.text` bbox and every chip/badge/title box on EVERY rendered frame (after the punch-in), writes `out/safe_zone_report.json` and exits 1 on any violation (`build.py --safe-check` = check only, no mp4). The cover (`thumbnail.make_cover`) must keep all text inside the 4:5 (y 285..1635) and 3:4 (y 240..1680) centre crops with 60 px margin, 70 px from the sides, or it raises.

## Animation

Animations must explain the concept.

Examples:

- Client -> API -> Database
- User -> API Gateway -> Rate Limiter -> Backend
- Agent -> MCP Server -> Tool
- Backend -> Redis -> Database
- Request moving between services
- Queue jobs moving to workers
- Data flowing through an LLM
- Highlighting a specific code line
- Showing scaling from 1 server to multiple servers

Do not add useless animation only for decoration.

## Karaoke Text

**SUPERSEDED (2026-09-25 VIRAL-QUALITY STANDARD, still locked): NO karaoke / word-by-word subtitle captions.** Use sparse, purposeful on-screen text (hook ≤ 6 words + short labels/chips/stickers on the spoken word). The spelling rules below still apply to every on-screen word.

~~Use professional karaoke-style captions.~~

Requirements:

- Highlight the current spoken word or phrase.
- Keep captions synchronized with voice.
- Use readable font sizes.
- Never cover important diagrams.
- Correct technical words manually.
- Do not allow wrong subtitles like incorrect spellings of Redis, Kubernetes, MCP, LLM, JWT, NestJS, PostgreSQL, etc.

## Fonts and Colors

Use clean, modern, professional fonts.

**Font per video (user, 2026-09-25): each Reel picks a topic-matched font pair via pipeline/fonts.py; video and cover share it; consecutive Reels differ; JetBrains Mono for code. Voice sync: every visual beat lands on its spoken word (±0.1s), checked by the build.**
Pools (pipeline/fonts.py `TOPIC_POOLS`): code/JS/interview trap = Inter Tight or Inter + JetBrains Mono · AI news/model launch = Space Grotesk or Outfit · X vs Y = Archivo or Poppins Black · backend/system story = Montserrat or Poppins · mistakes/warnings = Archivo Narrow. Set `topic_type=` in the ReelSpec; the pick is saved in `out/fonts.json` and history in `font-history.json`.

Do not use the exact same color scheme every day.

Rotate good modern tech color palettes such as:

- Dark + cyan
- Navy + purple
- Black + green
- Dark gray + orange
- Navy + teal
- Dark + blue
- Dark + pink/purple

Always keep text readable.

Do not use random ugly colors.

## Script Style

The script must be educational and natural.

Bad example:

"Redis is fast. Redis is good. Redis is used for caching."

Good example:

"When your API receives the same expensive database request thousands of times, Redis can store the result in memory. The next request can read from Redis instead of querying the database again, reducing latency and database load."

Always explain:

1. What is the problem?
2. What is the concept?
3. How does it work?
4. Where is it used?
5. What should the viewer remember?

## Reel Structure

Use this structure:

### 0–3 sec
Strong hook.

### 3–10 sec
Show the problem.

### 10–45 sec
Explain the concept using animation, diagrams, examples, or code.

### 45–60 sec
Show practical usage or important trade-off.

### Final seconds
Give a short takeaway or CTA.

Example CTA:

- Save this for later.
- Follow for more backend concepts.
- Follow for daily AI and programming reels.

## Research

If you need new information:

- Search official documentation.
- Search GitHub.
- Search open-source projects.
- Use trusted technical sources.
- Verify new AI tools before creating a reel.
- Verify framework or API behavior before explaining it.

Never invent:

- features
- versions
- benchmarks
- APIs
- code
- pricing
- release information
- technical facts

## Open-Source Content

You can automatically use open-source resources when needed.

You may fetch:

- documentation
- GitHub examples
- open-source icons
- technical references
- public diagrams for inspiration

But create your own final diagram, script, and reel.

Do not directly copy someone else's video or infographic.

## Important Video Completion Rules

Maintain smooth transitions and proper timing throughout the video.

Check the entire video from start to finish before exporting.

Make sure **no text, scene, audio, animation, code, diagram, subtitle, voiceover, transition, or important content is accidentally missing**.

The final export must look like a **fully completed professional video**, not a shortened, broken, partially rendered, or unfinished version.

Never post if:

- Voiceover is missing.
- Captions are missing.
- Captions stop early.
- A scene is missing.
- A diagram is cropped.
- Text is outside the screen.
- Animation is broken.
- Audio suddenly stops.
- The ending is cut.
- The reel freezes.
- Assets are missing.
- The final scene is missing.
- The exported video is shorter than the actual timeline.

If something is wrong:

**Fix it -> Render again -> Watch the full video again -> Then post.**

## Final Quality Check Before Posting

Before every post confirm:

- Topic is correct.
- Script makes sense.
- Explanation is useful.
- Technical facts are verified.
- Voiceover is complete.
- Captions are synchronized.
- Karaoke highlighting works.
- Fonts are readable.
- Color scheme looks professional.
- Diagram is correct.
- Code is correct.
- Animation is smooth.
- Transitions are smooth.
- No scene is missing.
- No audio is missing.
- No text is cropped.
- Build printed `SAFE ZONE RESULT: PASS` and `COVER SAFE ZONE: PASS` (out/safe_zone_report.json); frame 0 chip/heading sit below y=400.
- Video was checked from first frame to last frame.
- Export quality is good.
- Reel is ready for the Facebook Page.

If any check fails, do not post.

## Posting

Post 2 Reels every day, Facebook only, 11:00 + 21:30 PKT (see the CURRENT SCHEDULE OVERRIDE at the top).

Do not repeat the same topic again and again.

Keep a history of previous reels so future reels stay fresh.

For every reel also generate:

- Reel title
- Cover text
- Short caption (hook line + CTA line, from `seo_tags.py`)
- Exactly 5 hashtags, ALL topic-matched (no generic #coding/#programming/#tech)
- Short CTA

The goal is:

**High-quality educational programming and AI content that developers actually learn from and want to save and share.**


## Visual themes — DYNAMIC (LOCKED 2026-09-23)

User feedback: every Reel looked the same (navy/blue BG + blue thumbnail). That is banned.

**Rules (every Reel, no exceptions):**
1. Video frames AND the custom cover/thumbnail MUST share one theme for that Reel.
2. Consecutive Reels MUST use a different background: v4 rotates the FORMAT + variant (`pipeline/v4/rotation.py`); `pipeline/palettes.py` is v2-legacy.
3. Do NOT hardcode `#0B1220` / navy as the default for every build.
4. (v2 legacy) `palettes.pick_next_theme()`. In v4 the format variant is the theme; video + cover share it automatically.
5. v4 writes `out/rotation_used.json` (format, variant, voice [always en-US-AndrewNeural], music, sfx, cover style).
6. Keep text readable: strong contrast between text and background (light OR dark, per v4 format). Professional only — no neon chaos. (The old "dark BG + bright accent + white" mandate is REVOKED 2026-09-29; see V4 MULTI-FORMAT ROTATION.)
7. Series parts may keep a related accent family but MUST still change the background between parts.

Theme bank (rotate): charcoal violet, ink emerald, slate amber, graphite orange, deep rose, forest mint, wine coral, plum lilac, obsidian lime, midnight cyan (use cyan sparingly after the navy streak).

## SEO + NO-DUPLICATE STANDARD (LOCKED 2026-09-24, user request — applies to EVERY Reel; Facebook only since 2026-10-02)
**Caption SEO (Instagram search indexes caption keywords, not just hashtags):**
1. Line 1 = the exact searchable topic phrase people type (e.g. "CAP theorem explained simply", "What is a message queue?"). Primary keyword in the first 5–8 words. No emoji at the start.
2. **(UPDATED 2026-09-26)** Line 2 = one short share/save/follow CTA (varied). Then a blank line, then the 5 hashtags, then @bytecodemedia if not already in line 2.
3. ~~Keep the WHAT / HOW / Takeaway body~~ — **removed 2026-09-26: no long body.**
4. ~~A short keyword line near the end ("Keywords: …")~~ — **removed 2026-09-26: no Keywords line.**
5. Hashtags: **exactly up to 5** (Instagram hard cap since Dec 2025 — extras are stripped/blocked; first-comment tags count toward the same 5). ALL spelled correctly (spell-check every tag; e.g. #distributedsystems, never #distributedystems). Mix (UPDATED 2026-10-02): **exactly 5, ALL topic-matched** (no generic #coding/#programming/#tech fillers), all lowercase. No banned/spammy tags, no #viral/#fyp/#explore/#reels as primary tags, no repeated identical tag block every post.
6. **REQUIRED tooling:** build every Reel's SEO block with `pipeline/seo_tags.py` + `pipeline/hashtag_bank.json` (`seo_for(topic_title)` → line1 + exactly 5 hashtags; `build_short_caption()` → the full short caption). Do not hand-invent hashtag sets. Prefer `python3 pipeline/seo_tags.py --full "Topic title"` or write `out/caption_seo.txt`. Refresh `hashtag_bank.json` weekly (volumes + calendar topics drift).
7. The CTA is caption line 2 ("Send this to a dev friend. Follow @bytecodemedia for daily AI + dev tips." — rotate wording) — save/share CTAs help reach.
8. Instagram: set Advanced settings → Accessibility → Alt text to a one-sentence description with the primary keyword when the upload flow offers it. Facebook: same caption (2–5 relevant tags is enough on FB; do not expand past IG's 5); add the topic as the reel title/description if a title field exists.
9. Cover title on the thumbnail should match the primary keyword (grid-searchable).

**No duplicate posts (LOCKED):**
- Before uploading on EITHER platform, open the profile Reels tab (IG https://www.instagram.com/bytecodemedia/reels/ , FB Page reels tab) and confirm this topic is not already posted in the last few hours. If it is, do NOT post again — capture that URL.
- Only one publishing attempt may be in flight per slot. If a publish run was started and its result is unknown, the takeover MUST check both profiles first and wait/refresh for 2–3 minutes (IG processing can delay a post appearing) before uploading.
- Never post twice. If a duplicate is found later, report it to the parent immediately.

## CAPTION VERIFY AFTER PUBLISH (LOCKED 2026-09-24)
Four Instagram Reels (Sep 24) went live with an EMPTY caption while Facebook was fine. After every publish (Facebook for every slot; Instagram is paused since 2026-10-02), reload the live Reel URL and confirm the SHORT caption (both lines) and exactly 5 hashtags (+ @bytecodemedia) are visible. If the caption is empty or cut short, edit the post immediately (three-dot menu, Edit) to paste the caption from out/caption_seo.txt (or caption.txt), then verify again. A slot is not "done" until the caption is verified on every platform the slot uses (every slot = Facebook only since 2026-10-02). Use caption_seo.txt (max 5 hashtags) as the caption for every new post.
ROOT CAUSE (found 2026-09-24): Instagram's web caption box (contenteditable) sometimes silently ignores browser-typed text, so the Reel publishes with an empty caption. When entering the IG caption, use native keyboard text entry or clipboard paste (e.g. xclip + Ctrl+V), confirm the text is visible in the caption box BEFORE pressing Share, and still verify on the live Reel afterwards.


## VIRAL-QUALITY STANDARD (LOCKED 2026-09-25, user request) — cadence/caption/topic parts updated 2026-09-26 (see SCHEDULE section at the end)
Full rules + builder notes: `/workspace/instagram/HOOK_AND_TOPIC_RULES.md` (read it before every build). Calendar from 2026-09-26: `BYTECODEMEDIA_CALENDAR_V2.md` + `calendar-v2-progress.json`.
Why: views stuck at 200–400 because the small non-follower test group skips early and doesn't finish or send. Top signals are watch time, likes per reach and sends per reach (Mosseri, Jan 2025); Instagram shows Skip rate (first 3 s) + Retention (Aug 2025). Tags are not the fix.
**Supersedes** any older fixed timeline ("0–3s hook / 45–60s…", "2–5s: say what they'll learn") and any 6-a-day cadence.

1. **Cadence (UPDATED 2026-10-02):** 2 Reels/day from 2026-10-03 at **11:00 and 21:30 PKT, FACEBOOK ONLY** (no Instagram; 15:00/18:00 paused), each held to the high bar. If QA fails, fix and post late. Never post a failing Reel.
2. **Topic selection:** score every candidate 1–5 on Broad interest / Trending now / Easy to understand / Shareable-saveable / Fits dev+AI niche → `out/topic_score.txt`. Publish only if total ≥ 19/25 and no criterion < 3. Prefer popular framings: new AI model/tool explained, "X vs Y", "Stop doing X", "N mistakes", "I tested" (real tests only), interview trap / guess the output, "How ChatGPT actually…", "Asked in every <language> interview". ~~career/salary~~ (removed 2026-09-26: no job-market stories). Backend/system-design only when framed around a relatable pain, an interview question or a sourced big-company story. Never "What is X?". Every topic must pass the HOT-TOPIC GATE (SCHEDULE section). Verify news facts on official pages on build day.
3. **Hook (first 1 s, mandatory):** frame 0 = bold visual at full opacity with motion starting immediately (never a static title card, logo intro or "What is X?" question). Spoken line starts at 0.0 s (first word ≤ 0.20 s). Use a proven formula: surprising claim / mistake callout / result first / curiosity gap / relatable pain / sourced number. On-screen hook text ≤ 6 words. Write 3 hook options, score them, pick the strongest and note the reason in `out/hook.txt`. Hook must be honest and paid off.
4. **Retention and length:** **LENGTH RULE: the Reel runs as long as it takes to COMPLETE the topic properly (30 s, 60 s, whatever it needs), with ZERO filler or padding, and never cut the explanation short.** No fixed target length; stay under 3 min (the recommendation limit). A visual change every 2–3 s; no dead air (no voice pause > 0.8 s, silent tail ≤ 0.8 s); no "in this video" / "you'll learn" / "hey guys"; an open loop paid off near the end; a loopable ending (logo ≤ 0.5 s or corner handle); one idea per Reel; plain words a beginner understands; What then How.
5. **Shareability:** end on a save/send-worthy payoff (checklist, comparison, puzzle answer, concrete tip) + a CTA like "Send this to a dev friend who…" / "Save this for your next interview" (also as caption line 2).
6. **Pre-publish QA (any miss = FAIL):** topic score ≥ 19 · hook.txt with 3 options + reason · frame 0 bold visual (out/qa/frame0.png), motion < 1 s, first word ≤ 0.20 s, hook text ≤ 6 words · topic fully explained with zero filler · no static stretch > 3 s, no dead air · open loop paid off, loopable end · save/send payoff + CTA · `python3 pipeline/pacing_check.py <reel.mp4> --json out/pacing_report.json` = PASS · all kept rules below. Full checklist in HOOK_AND_TOPIC_RULES.md §7 → save as `out/qa_checklist.txt`.
7. **Kept rules:** SHORT `caption_seo.txt` via `seo_tags.py` with exactly 5 correctly spelled tags · duplicate check on the FB Page before upload (IG paused), one publish attempt per slot · live caption verify on the FB Page after publish · FIXED voice (en-US-AndrewNeural) + ROTATING format/music/SFX/cover (v4 rotation, never the same back to back) · per-format Pillow cover, huge 2–4 word title = keyword · sparse purposeful on-screen text · What-then-How clarity · verified facts only · custom cover on Facebook (all slots FB only since 2026-10-02).
8. **Builder changes for new build scripts:** `LEAD = 0.0` + trim edge-tts lead silence; silent logo tail ≤ 0.5 s; hook visual fully visible on frame 0; an internal beat every 2–3 s; drop the "learn" scene; generate QA sample frames from scene boundaries. Details in HOOK_AND_TOPIC_RULES.md §8.
9. **BUILD TEMPLATE + PREBUILT REUSE (UPDATED 2026-09-29):** builders MUST build every new Reel with the v4 multi-format builder `pipeline/build_reel_v4.py` (copy `pipeline/templates/reel_v4_example/`, see its README.md). `build_reel_v2.py` and old per-reel scripts are legacy. If the slot's reel folder already contains `out/PREBUILT_READY.md` and `python3 pipeline/pacing_check.py <folder>/out/reel.mp4` passes, REUSE it: re-verify (pacing_check + review out/qa frames, caption_seo.txt, cover.png, FB Page duplicate check), then publish to the Facebook Page only. Do NOT rebuild it.
10. **Font per video (user, 2026-09-25): each Reel picks a topic-matched font pair via pipeline/fonts.py; video and cover share it; consecutive Reels differ; JetBrains Mono for code. Voice sync: every visual beat lands on its spoken word (±0.1s), checked by the build.** Sync report: `out/sync_report.json` (build exits 1 if any word beat is off by > 0.15 s or has no visible change).

11. **PUBLISH TIMING + IG CUSTOM COVER (LOCKED 2026-09-26, after the 11:00 Reel went live ~45 min early with a video-frame IG cover):**
    - Build and QA early, but NEVER press Share/Publish before the slot time (11:00 or 21:30 PKT; 15:00/18:00 paused). Check `date` on the box; if it is earlier than the slot, wait (AwaitShell / sleep in short steps) and publish between slot time and slot+3 min. Not early, not late.
    - (Instagram paused since 2026-10-02; the IG notes below are history.) The Facebook custom cover (`out/cover.png`) is mandatory. The IG custom cover was mandatory. In the Instagram web composer's Edit step for a Reel, look for "Cover photo" then "Select from computer" and upload `out/cover.png`; confirm the preview shows the title card before Share.
    - If the IG web composer offers no custom-cover upload, do NOT publish with a video frame. Use Meta Business Suite (business.facebook.com, Create reel) for Instagram, which supports a custom thumbnail upload, or report the blocker to the parent before the slot so it can be solved. Record which path was used in rotation-log.md.

12. **PLATFORM ROUTING (UPDATED 2026-10-02, user request): ALL slots, including 11:00, go to the Facebook Page ONLY. Never post to Instagram until the user says otherwise.** (SUPERSEDED history, 2026-09-26:) the 11:00 PKT Reel went to BOTH Instagram and Facebook. The 15:00 (from 2026-09-27), 18:00 and 21:30 PKT Reels go to the Facebook Page "Bytecodemedia" ONLY; never post them to Instagram. Duplicate check, caption verify and cover rules apply to whichever platform(s) the slot uses.

## SCHEDULE + TOPIC MIX + HOT-TOPIC GATE + SHORT CAPTION (LOCKED 2026-09-26 20:08–20:17 PKT, user request — itself SUPERSEDED 2026-10-02 for cadence/platforms/hashtags by the CURRENT SCHEDULE OVERRIDE at the top)
Why: views dropped and the 2026-09-26 18:00 Reel (Claude Opus 5.5 vs GPT-6) was not a hot topic.
1. **[SUPERSEDED 2026-10-02 — now 2/day FB only at 11:00 + 21:30, see top] Cadence from Sun 2026-09-27: 4 high-quality Reels/day** to the Bytecodemedia Facebook Page: **11:00 PKT = Instagram + Facebook** (as before) · **15:00 PKT = Facebook only (NEW)** · **18:00 PKT = Facebook only** · **21:30 PKT = Facebook only**. 15:00/18:00/21:30 are never posted to Instagram. Sat 2026-09-26 (Calendar V2 Day 1) keeps its 3 slots. Publish-timing rule (never before the slot time, publish between slot and slot+3 min) applies to all 4 slots.
2. **Topic mix per day = 3 programming + 1 AI.** Programming slots (11:00, 15:00, 21:30): advanced, dev-focused topics from ANY popular language/tech with a hot topic or a common INTERVIEW question (JavaScript, TypeScript, React, Next.js, Angular, Node.js/Express, NestJS, Python, Java/Spring Boot, C#/.NET, Go, Rust, C++, Kotlin, PHP, SQL, Docker/Kubernetes, Git, system design, clean-code refactors, "guess the output" puzzles, useful open-source repos = a real trending GitHub repo + what it does). Favour interview framings ("Asked in every Java interview: HashMap internals"). AI slot (18:00 by default): new model releases explained for developers (what's new, model ID, price, what changes in your code), AI agents (how they work, building them, agent frameworks/tools), LLM concepts with practical dev use. **Never job-market stories**; no AI news without a dev angle. **Rotate stacks**: the same language/stack is never back to back (also across days, 21:30 → next 11:00).
3. **HOT-TOPIC GATE (before EVERY build, record the evidence in `out/sources.txt` and `out/topic_score.txt`):** the topic must have strong CURRENT interest: for programming = high search/social interest among developers right now (popular Stack Overflow/interview questions, viral dev posts on X/Reddit/Hacker News/dev.to, YouTube, Google Trends, GitHub Trending, or a fresh language/tool release as a hook); for a "new model/tool" AI topic = news from the last 48–72 hours. If the calendar topic fails the gate, swap to a hotter topic of the same slot type (beginner-friendly framing, still advanced/dev-useful) that scores ≥ 19/25 with no item < 3 and was **never posted before** (check `rotation-log.md`, `calendar-v2-progress.json`, `reels/`, older calendars). Note the swap + reason in the progress `note`.
4. **SHORT CAPTION (replaces the old long caption: no WHAT/HOW/Takeaway body, no "Keywords:" line):**
```
<keyword-first hook line — one short sentence>
<one short share/save/follow CTA, varied, e.g. "Send this to a dev friend. Follow @bytecodemedia for daily AI + dev tips.">

#reach1 #reach2 #topic1 #topic2 #topic3
@bytecodemedia        <- only if the handle is not already in line 2
```
   Exactly **5 hashtags, ALL topic-matched (UPDATED 2026-10-02: no generic #coding/#programming/#tech/#developer fillers; #python/#javascript/#ai only when that IS the topic)**, all lowercase and correctly spelled; generic reach-bait (#viral #fyp #explore #reels) stays banned. Generated automatically by `pipeline/seo_tags.py` (`seo_for()` / `build_short_caption()`; `build_reel_v4` (via build_reel_v2.write_caption) writes `out/caption_seo.txt` + `out/caption.txt` in this format; `--long` / `BCM_LONG_CAPTION=1` only for the legacy format). Same caption on IG and FB.
5. **Post-publish verification** now checks the SHORT caption: both lines visible + exactly 5 hashtags (+ @bytecodemedia) on every platform the slot uses. Empty/cut caption → edit immediately from `out/caption_seo.txt`.
6. **Progress:** (from 2026-10-03: find the row by DATE + PKT TIME in the WEEK PLAN section; 2 slots/day 11:00 + 21:30) `calendar-v2-progress.json` used 4 slots/day from Day 2 (1 = 11:00, 2 = 15:00, 3 = 18:00, 4 = 21:30; Day 1 = 3 slots). Routines find their calendar row by DATE + PKT TIME in `BYTECODEMEDIA_CALENDAR_V2.md`.
All other locked rules stay unchanged (safe zone, no karaoke captions, sparse text, hook rules, pacing/sync/safe-zone checks, v4 format/music/SFX/cover rotation with the FIXED Andrew voice, fonts, custom cover, duplicate check, one publish attempt per slot).

## Reference style v3 (LOCKED 2026-09-26, from the user's two reference Reels: `reference/ref1.mp4` "What is HTML? house analogy" 19 s, 3D blueprint-to-house metaphor with tactile SFX; `reference/ref2.mp4` "5 free GitHub tools blowing up right now" 28 s, rapid listicle)
Adds to (never replaces) the locked rules: **NO word-by-word karaoke captions**, sparse on-screen text, safe zone (SAFE_TOP 400 / SAFE_BOTTOM 380 / SAFE_SIDE 70 / lower-right 940), hook + pacing + sync checks.
1. **Concrete visual metaphors** for abstract concepts: map the idea to a real object/scene and animate it (HTML = blueprint → house; HashMap = post-office sorting boxes; mutex = one bathroom key; semaphore = parking lot; NestJS lifecycle = airport checkpoints).
2. **Hook = big bold on-screen promise that matches the first spoken words exactly**, voice from frame 0 (first word ≤ 0.20 s), hook visual at full opacity on frame 0.
3. **Sticker-style pop-ups:** large, slightly angled, bright text badges ("FREE", "O(1)", "BUG", "ASKED IN INTERVIEWS", "0 ROWS?!") stamped onto the visual with a scale-overshoot "thud" (+ stamp SFX). Max 1–2 words, max one sticker on screen at a time, inside the safe zone.
4. **Synced SFX on every major transition/pop** (whoosh on scene change, pop on chip/sticker, click on highlight, stamp on sticker, typing under code reveals) + a **quiet upbeat music bed well under the voice** (ducked to about −24 dB relative to the voice; voice must stay fully intelligible). Only royalty-free/CC0 or self-generated audio with its license recorded in `pipeline/assets/LICENSES.md`.
5. ~~Listicles: bottom progress dock of numbered cards~~ — **REVOKED 2026-09-29: no numbered step bar / progress dock / progress bar.** Listicles use the v4 `Steps` element (items land one by one, full size) inside the rotating format.
6. **Visual change every 3–5 s at most** (our pacing rule stays stricter: no static stretch > 3 s), with slow zooms (Ken Burns) on screenshots/code.
7. **Open-source repo Reels:** real repo screenshots/UI (github.com page, README, demo) with a **one-sentence value line per tool**; verify license + stars on build day.
8. **End with a clear CTA** (share / save / follow). **Do NOT use "comment KEYWORD and I'll DM you" CTAs** (we have no DM automation).
(LEGACY v2 notes; v4 audio = FIXED en-US-AndrewNeural voice + rotating bed + SFX set, see V4 MULTI-FORMAT ROTATION) Pipeline options (build_reel_v2.py, live from 2026-09-26 ~21:40 PKT; template README "Reference style v3"): **audio ON by default** — SFX (whoosh on scene cuts, pop on word beats ≥ 0.9 s apart, stamp on stickers, click on dock steps, extra `sfx_events=[(seg, word, "typing"|"ding"|...)]`) + music bed `music="bcm_upbeat_loop_112bpm"` ducked to `music_db=-24` dB under the voice speech RMS (`music_gap_db=-20` in pauses) → `audio/mix_v3.wav`, `out/audio_mix_report.json`; off with `sfx=False` / `music=None` / env `BCM_NO_AUDIO_V3=1`. pacing_check runs onset/dead-air/tail on the voice-only track (`--voice`) so the bed can't hide dead air. **Stickers:** `stickers=[R.Sticker("FREE", seg=..., at="word")]` (1.3x→1.0 slam, one at a time, auto-clamped to the safe zone, sync-checked) or `c.sticker()`. **Dock:** `dock=R.Dock(items=[...], steps=[seg_id | (seg_id, word)])` (cards y 1392–1486, x 160–920; scene content must end above y 1376 → `dock_overlap` check) or `c.progress_dock()`. Assets: `pipeline/assets/sfx|music` (self-generated CC0, `pipeline/assets/LICENSES.md`, regenerate with `make_audio_assets.py`). Example preview: `pipeline/previews/v3_style_preview.mp4`.

## Crash-safe publish logging (LOCKED 2026-09-27, after the 18:00 run was cut off)
The 2026-09-27 18:00 Reel went live but the run was interrupted before it logged or reported, so it looked unposted for 2 hours.
1. The MOMENT a publish succeeds (live URL captured), write the slot into `calendar-v2-progress.json` (history entry + last_completed_slot) and append `rotation-log.md` BEFORE live caption verification, reporting, or anything else. Put `"verify_pending": true` on it, then flip to false after verification.
2. The publish step must also write `out/PUBLISHED.json` in the Reel folder (url, published_at PKT) immediately.
3. If a run starts and finds the Reel folder built but no progress entry, it must NOT assume it's unpublished: check the Facebook Page for that topic first. If it's live, log it and report it; never repost.
4. If the run cannot drive the browser itself, its FIRST output must be a clear handoff to the parent naming the ready folder and the publish window, not just a PUBLISH_BLOCKER.md file.

## Facebook cover can't be fixed after publishing (LOCKED 2026-09-28)
On 2026-09-28 the 18:00 Hindsight Reel went live with a video-frame thumbnail after the Meta Business Suite "Upload image" file chooser failed. Once a Reel is published, Facebook web offers no way to change its thumbnail (Edit reel only offers captions and transcripts; MBS says published media can't be edited).
- The custom cover MUST be confirmed in the composer preview BEFORE pressing Share or Schedule. If the MBS file chooser fails, retry by typing the absolute path into the file dialog's filename field. If it still fails, switch to the facebook.com Page Reel composer (Create reel, then Edit, then Cover/Thumbnail, then Upload), which worked on 09-26 and 09-27.
- Start the upload by slot minus 10 minutes so there's time for this fallback.

## [SUPERSEDED 2026-10-02 by the top override] TEMPORARY 2-REEL SCHEDULE (user, 2026-09-28)
From Tue 2026-09-29: only 2 Reels a day.
- 11:00 PKT: ~~Instagram + Facebook~~ → NOW FACEBOOK ONLY (2026-10-02).
- 21:30 PKT: Facebook Page only.
The 15:00 and 18:00 Facebook routines are PAUSED. Do not build or publish those slots. Each running slot takes the next best unused topic from the calendar (keep language rotation; skipped slot topics stay in the pool). Resume 4/day only when the user says.

## LATEST OVERRIDE 2026-10-16 (Creative Director fixes, apply from the next build)
1. **Loudness:** every final reel.mp4 goes through `pipeline/final_audio.py` `final_loudnorm()` (two-pass loudnorm, video copied): **-14 LUFS integrated (±1), true peak ≤ -1 dBTP**. This is wired into build_reel_v4.py and build_reel_infographic.py, and the build fails if the target is missed. Check by hand with `python pipeline/final_audio.py <mp4>`.
2. **Covers:** never use logo-like mascots or brand marks (PostgreSQL elephant, Docker whale, Go gopher, Tux, etc.). `thumbnail.LOGO_LIKE` maps them to generic Lucide icons (database / container / code / terminal). For a DB topic, use a generic database icon.
3. **C4 variety:** keep the teaching order (question → analogy → step-by-step problem → fix → recap → send line → one-word question → loop), but change the wording and the opening pattern on EVERY Reel. Banned stock phrases: "Your X says", "This is the classic X interview", "Picture...", "Step one/Step two", "Recap". `python pipeline/growth.py variety <script.txt>` flags stock phrases and >30% trigram overlap with the last 5 scripts, and build_reel_v4 style mode fails on it.
4. **C7 audio license:** all SFX and music are self-synthesised with numpy (pipeline/assets/make_audio_assets*.py, infographic/sfx_gen.py), CC0 1.0, no third-party samples. See pipeline/assets/LICENSES.md.

## 2026-10-17 note (Creative Director C4) — applies to builds from 2026-10-18
- Rotate the CTA wording every Reel: never reuse the same "Send this to…" line or the same "One word: X or Y?" line on consecutive Reels (either platform). Vary the verb, the audience and the question shape (e.g. "Which would you ship?", "Tag the teammate who…", "Comment the code you'd return").
- Open at least 1 Reel in every 3 (across the IG 10:00 / FB 10:30 / FB 14:00 slots each day) directly on the demo itself (code running / output on screen in the first second), not the hook card → analogy order.
- Keep the teaching order otherwise; the C4 variety gate still applies.
- Scene-level fix available: R.Flow(..., bad_strike=False) shows the failing node clean (red fill + tag) with no strike line.

## Future-build rules (tech expert review 2026-10-19)
- Code-style Reels (IDE/terminal/code-editor): the broken/real output must be visible on screen by 6.0s at the latest. If the output shows later, rebuild before submitting it for review.
- Java: never show an unexplained `print(...)` helper. Show real `System.out.println(...)`, or show the helper's definition on screen.
- Caption line 1: sentence case with acronyms, proper nouns and SQL/HTTP keywords in uppercase (e.g. "PRIMARY KEY vs UNIQUE: ...", "...your POST turns into a GET"). This is enforced by `viral_checks.fix_caption_line` (used in compose_caption and growth.platform_captions).
- Sandbox checker (evidence_pack.py) compares stdout, expected and on-screen output with whitespace normalized, so 'A D C B' matches 'A\nD\nC\nB'.

## 2026-10-20 — tech expert hard rules (frame-0 tech name, no code ligatures, CTA recap)
- HARD FAIL in `growth.first_frame_check`: frame-0 title (+kicker) must name the language/tech (Python, SQL, JS/JavaScript, Java, HTTP, git, ...). `growth.first_frame_tech_ok`.
- HARD FAIL `growth.code_ligature_check`: code fonts (JetBrains Mono) must render `=>` `!=` `>=` as separate glyphs. Enforced globally in `v4/formats/base.py` (ImageDraw text/textbbox/textlength get features -liga/-calt/-dlig for mono fonts, keyword or positional).
- CTA screen never empty: show the recap (e.g. 'b = a → same list | a.copy() → new list') and/or the question, with subtle motion (ide.py breathing scale, whiteboard.py drift). Marker fonts lack '→': use ':' on whiteboard.
- Backups: growth.py.bak_20261020_techterm, v4/formats/base.py.bak_20261020_noliga, ide.py.bak_20261020_ctarecap, whiteboard.py.bak_20261020_ctarecap, this file .bak_20261020_techterm.

## 2026-10-21 template fixes (tech expert REVISE 83 on Java Integer cache + parent request)
- **STAMP_OVERLAP hard gate** (`v4/formats/base.py` sticker): the build fails if any sticker/stamp, at settled size, covers text already on the frame (headline, sub, contrast line, node/option text). Backup: `base.py.bak_20261021_stampoverlap`.
- **Quiz/versus layout** (`v4/formats/versus.py`, backup `versus.py.bak_20261021_stampoverlap`): Big stamp now sits ABOVE the kicker (kicker drops to y=650 when a stamp exists); flow `note` sticker sits flat in the gap between the last two nodes; winner shows as a green "B  CORRECT" pill on the option's pill row instead of a sticker over the option text. Same fix covers the SQL COUNT layout for future builds.
- **Code-style (ide) end screen**: '$ git commit -m …' terminal joke, the '[main …] follow' line and '0 bugs shipped' line removed; CTA sub is typed plainly with a blinking cursor (subtle motion kept). `SHOW_GIT_JOKE = False`. Backup: `ide.py.bak_20261021_nogitline`.
- **Whiteboard frame-0 headline**: bigger (fit 840 px wide, up to 360 pt, max_h 340; was 760/330/320) and thicker (stroke = size/40, min 3). Backup: `whiteboard.py.bak_20261021_bighead`.
- Future builds only. Approved 429 and SQL index Reels were NOT re-rendered.

## 2026-10-21 — Hard gate: brand/tech spelling in captions + on-screen text
- Trigger: old PK vs UNIQUE Reel (sha 4170dd41) kinetic caption at ~3s showed "SOLITE" instead of SQLite.
- `pipeline/tech_spelling.py`: canonical dictionary (SQLite, PostgreSQL/Postgres, MySQL, JavaScript, TypeScript, Node.js, GitHub, Python, Java, HashMap, Redis, MongoDB, Docker, Kubernetes, GraphQL, REST, HTTP, JSON, API, …) + known mis-transcriptions (SOLITE, sequel lite, post gress, java script, my sequel, git hub, hash map, …).
- Builder (`build_reel_v4.py`, timeline build): whisper caption words pass through `correct_words()` before render (multi-word misses merged into one token).
- `growth.tech_spelling_check()` = HARD fail, run in `retention()` right after `first_frame_check`: scans audio/timeline.json words, out/caption_track.json (if any), first_frame text/kicker/sub and hook.txt. ALL-CAPS title styling (SQLITE) and lowercase common words (rest, java) are allowed.
- first_frame_check unchanged; still hard-fails when frame 0 doesn't name the language/tech (unit-tested).
- Test: `python3 tests/test_tech_spelling.py` functions (pytest not installed). No live or approved Reels rebuilt.

## 2026-10-21 — 48h review (Oct 19 Reels)
- FB 14:00 "301 vs 302: POST turns into GET" (whiteboard): 207 views (at median) but 3s hold 5.8%, the lowest in the table. Frame 0 named codes ("302 turned POST into GET") but showed no concrete broken output; the status code digits made `first_frame_output_ok` pass by accident.
- Fix: `growth.first_frame_output_ok` now ignores 3-digit HTTP status codes (100–599) when looking for a concrete output on frame 0. HTTP Reels must show a real broken result at 0s (e.g. "POST body: empty", "order total: 0", "request failed: error"). Backup `pipeline/growth.py.bak_20261021_48h`.
- Whiteboard FB 3s holds so far: 5.8% (302), 7.7% (let/var), 14.8% (PUT/PATCH, n=27) vs code 13.1% and quiz 8.8–10.4%. Whiteboard openers must carry the broken output on frame 0; prefer code/quiz when the topic has a runnable demo.
- FB 14:00 slot recovered (205–221 views on Oct 19–20), so no time change proposed.

## 2026-10-22 — 48h review (Oct 20 Reels)
- FB COUNT(*) (quiz) 229 views, 3s hold 8.7%, avg watch 1.7s; FB var loop (whiteboard) 222 views, 7.7%, 1.7s; IG list copy 114 grid views (median). Views are at/above median; the first ~2s still lose almost everyone. First spoken sentences were 11–13 words.
- Neon template risk: the Kafka and every-API Reels opened by SPEAKING the title ("Kafka, explained in plain English.") before any problem.
- Fix (HARD gate `spoken_hook_problem_first` in `pipeline/gates/checks.py`): the hook's first spoken sentence must be ≤10 words and must state the problem/broken result, never a spoken title like "X, explained in plain English" or "Every X explained". Keep the "{Tech} Explained in Plain English" title on the topic tile and cover; the voice opens on the problem (e.g. "One slow email service breaks your whole checkout."). Backup `checks.py.bak_20261022_48h`.


## 2026-10-24 — 48h review (Oct 22 Reels)
- Data: FB Every API style 66 views (0.32x median 208), 3s hold 25.8%, avg watch 4.2s, 0 interactions; FB JS vs Python sort (Oct 23, ~25h) 48 views, 3s hold 16.7%, avg watch 3.1s, 0 interactions. IG Kafka 89 (0.76x IG median ~117); IG NGINX 126 in <2h, round(2.5) 137.
- Diagnosis: hook holds better than ever but FB stops distributing (zero engagement) and viewers leave at 3-4s, before the analogy.
- Fix (applies to builds from 2026-10-25): no scene over 6s; a visible change at least every 2s in 0-10s; every scene fills the lower half (chip, code line or icon). FB Reels show the one-word comment question on screen at ~50% runtime and at the end, and favour beginner-relatable topics (career/skills 2026, Top-N, X vs Y for a first job). '{Tech} in Plain English' hooks open on a symptom a beginner has seen, not on what the tool is.
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261024_48h.

## 2026-10-25 — tech expert review override (captions)
- From 2026-10-25 every caption ends with a verified topic-matched long YouTube video link (never the channel homepage) and includes a send-to-a-friend line.
- How: last line stays `Full deep dive on YouTube: https://youtu.be/<id>`; verify each id with `https://www.youtube.com/oembed?url=https://youtu.be/<id>` (author_name must be "ByteCode Media") and pick the closest-topic long video from pipeline/yt_longform_links.json. Add one line like `Send this to a friend learning Git.` above the one-word comment question. `viral_checks.check_caption` exempts lines starting "Send this to a friend" from the 1-CTA count (backup viral_checks.py.bak_20261025_review), so keep exactly ONE other CTA line (the comment question).
- Code accuracy lesson (Git vs GitHub FIX, 2026-10-25): demos must run on a fresh-machine config (`GIT_CONFIG_GLOBAL=/dev/null`), not with flags that hide real behaviour (e.g. `git init -b main`). Plain `git init` can create `master`; first-push fixes use GitHub's order: `git remote add origin <url>` → `git branch -M main` → `git push -u origin main`.

## 2026-10-25 — 48h review (Oct 23 Reels)
- Data: FB JS vs Python sort 48 views (0.23x median 208), 3s hold 16.7%, avg watch 3.1s, 0 interactions, flat since ~25h. IG round(2.5) 137 grid views (1.17x IG median ~117). Context: FB monolith vs microservices (Oct 24, ~25h) 82 views, hold 14.6%, avg 2.3s, 0 interactions; IG NGINX 130, .env 129 in ~2h.
- Diagnosis: IG neon Reels are healthy. All four neon FB Reels (100/67/48/82) get zero interactions and freeze after ~24h; holds are good, so it is engagement, not the hook.
- Fix (FB builds from 2026-10-26): swap the one-word comment question for a binary pick, 'Type 1 or 2', with both options labelled from the video (e.g. '1 = monolith, 2 = microservices'); show it on screen at ~50% runtime and at the end, and use it as the caption question (send-to-a-friend line stays). Prefer X-vs-Y / which-would-you-pick topics for FB. IG keeps the one-word question.
- Judge the 2026-10-24 fixes (scene <=6s, filled lower half, mid-video question) at the Oct 27 review (first applied to the Oct 25 FB Reel) before proposing any FB style change.
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261025_48h.

## 2026-10-26 — 48h review (Oct 24 Reels)
- Data: FB monolith vs microservices 82 views (0.39x median 208), reach 81, 3s hold 14.6%, avg watch 2.3s, 0 interactions, flat since ~25h. IG NGINX 130 grid views (1.07x IG median ~121). Context: FB Git vs GitHub (Oct 25, first build with the Oct 24 fixes, ~25h) 61 views, hold 29.5%, avg watch 4.0s, 1 save.
- Diagnosis: unchanged — IG healthy, FB pre-fix builds stall on zero engagement. First fixed build shows the best FB hold and watch time so far.
- Fix: none new; keep Oct 24 + Oct 25 fixes and judge them at the Oct 27/28 reviews.
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261026_48h.

## 2026-10-27 — 48h review (Oct 25 Reels)
- Data: FB Git vs GitHub 62 views (0.52x recent FB median 119, n=12 Oct 17-26), reach 57, 3s hold 29.0% (median 13.9%), avg watch 3.9s, 1 save, flat since ~25h. IG .env 132 grid views (1.02x IG median ~129). Context: FB Tabs vs spaces (Oct 26, first binary-pick build, ~25h) 202 views, hold 11.9%, avg watch 1.8s, 0 interactions.
- Diagnosis: Oct 24 pacing fixes lift retention but not distribution. FB views follow topic breadth: an everyone-has-an-opinion debate got 3x the views of a better-held Reel. Binary pick has drawn 0 comments so far.
- Fix (FB topic proposals/builds from 2026-10-28): prefer broad debate X-vs-Y topics a beginner already has a side on, framed "which side are you on?"; frame 0 shows both options side by side plus the stakes so debate Reels also hold. Keep Oct 24 pacing + Oct 25 binary pick; judge the pick at the Oct 28 review.
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261027_48h.

## 2026-10-28 — 48h review (Oct 26 Reels)
- Data: FB Tabs vs spaces 202 views (2.0x recent FB median 101, n=11 Oct 18-26), reach 201, 3s hold 11.9% (median 14.6%), avg watch 1.8s, 0 interactions, frozen since ~25h. IG Java char + char 129 grid views (1.04x IG median ~124.5). Context: FB AWS vs Azure (~25h) 39 views, hold 23.1%, avg watch 6.8s (best yet), 0 comments.
- Diagnosis: broad debate topics win FB distribution but the Tabs vs spaces opening lost viewers; FB views settle by ~24h. The binary "type 1 or 2 below" pick got 0 comments on all 3 FB Reels that used it.
- Fix (builds from 2026-10-29): DROP the on-screen "type 1 or 2 below" tile. End on one short spoken verdict that takes a side (e.g. "Spaces win. Fight me.") and loops back to frame 0; the one-word comment question lives in the caption only. Keep FB broad-debate topics and the Oct 27 frame-0 clash rule (both options side by side + stakes at 0s).
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261028_48h.


## Frame 0 + ending rules (tech expert YouTube data, 2026-10-28)
- ALL Reels incl. X-vs-Y: frame 0 shows the concrete pain or result in big text (e.g. Git vs GitHub "first git push fails"), NEVER just the two names side by side (Monolith vs Microservices: 65% swipe-away vs ~46-50% for others).
- Ending (from Oct 29): NO on-screen "Type 1/2" tile; end on a short spoken verdict that takes a side and loops back to frame 0; one-word question in the caption only.

## 2026-10-29 — 48h review (Oct 27 Reels)
- Data: FB AWS vs Azure 40 views (0.40x FB median 101), 3s hold 22.5% (median 14.6%), avg watch 6.7s (best yet), 0 interactions, flat since ~25h. IG CI/CD 109 grid views (0.84x IG median ~129.5). Context: IG Linux folders (Oct 28, ~26h) 448 views (~3.5x median, recent best); FB 5 ways devs use AI (~25h) 47 views, hold 17%, avg 1.7s.
- Diagnosis: on FB, retention is not buying distribution; topic breadth is. A niche vendor comparison held best and reached least. On IG, the "tour of something everyone sees" format (each part a numbered tile, one line each) broke out.
- Fix (topic proposals from 2026-10-29 18:00 and builds after): rank "Every X explained / tour" topics taken from Cloud X Berry's 100k+ long videos first for IG (e.g. whole backend in one map, every chip CPU/GPU/TPU/NPU, Unix vs Linux) and reuse the Linux-folders structure (city-map analogy, numbered building per part). FB keeps broad everyone-has-a-side debates; avoid niche vendor-vs-vendor topics. From Oct 31 track FB Viewers (Meta drops Reach).
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261029_48h.

## 2026-10-31 — 48h review (Oct 29 Reels)
- Data: FB Skills hired faster 21 views (0.39x FB median 54.5), 3s hold 19%, avg watch 2.9s, 0 interactions. IG Languages easiest to hardest 112 grid views (0.86x IG median 129.5). Context: FB 10:30 Reels Oct 30/31 at 15 and 16 views, while the EXTRA 13:55 Remotion pilot "What happens when you click a link" got 184 views (hold 8%, avg 1.5s).
- Diagnosis: FB 10:30 distribution has collapsed regardless of hold; an everyday-action topic posted in the afternoon got ~12x. Career/role listicles (skills, junior vs senior) reach least on FB. IG languages opened on a side C-crash gotcha instead of the ranked list (already fixed by the Oct 30 list-preview rule).
- Fix (FB topic proposals/builds from 2026-11-01): rank "things every phone/computer user does or sees, explained" first for FB (click a link, Wi-Fi, passwords, Linux folders, why apps update); frame 0 names that everyday action. Career/role listicles go to IG/YouTube, not FB. Slot: watch today's 14:00 FB Linux-folders re-post; if it again beats 10:30, propose moving the FB slot to ~14:00 to Waqas (do not change the schedule without his OK).
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261031_48h.

## 2026-11-01 — 48h review (Oct 30 Reels)
- FB junior/mid/senior 16 views (0.29x median, 12.5% 3s hold); FB extra click-a-link 184 (3.4x, 8% hold, 1.5s avg watch); IG backend one-map 129 (1.0x).
- Slot test result: FB 14:00 Linux-folders re-post 25 views at ~22h vs 65 for the same day's 10:30 CPU/GPU Reel. The slot is NOT the lever: keep FB at 10:30 and drop the ~14:00 slot proposal. Topic breadth (everyday actions) is what drives FB reach (keep the 2026-10-31 FB topic rule).
- Do not re-post IG Reels to FB as extras: the 465-view IG Linux Reel got 25 on FB. FB extras, if any, must be fresh builds.
- FB 3s hold on Remotion openers is 8-14% vs 18% median: the frame-0 question + struck-out wrong idea (2026-10-31 presentation rules) is mandatory; the next review checks whether Nov 1+ builds lift FB 3s hold above 18%.

## 2026-11-02 — 48h review (Oct 31 Reels)
- FB CPU vs GPU vs TPU vs NPU 65 views (1.19x FB median 54.5), 3s hold 13.8%, avg watch 2.4s, 0 interactions. FB Linux re-post 25 views (hold 24%, avg 5.0s). IG 6 CS ideas map 136 grid views (1.04x IG median 130.5).
- Early signal: FB VPN (Nov 1, first build with the frame-0 question + struck-out wrong idea) at ~25h has 70 views, 3s hold 18.6%, avg watch 4.7s, the best Remotion FB hold so far. Keep that hook mandatory; confirm at the Nov 3 review.
- No new rule or code change. FB interactions are still 0 on every Reel; IG stays at ~130 baseline (UUID Nov 2 at 151 after ~2h).
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261102_48h.

## 2026-11-03 — 48h review (Nov 1 Reels)
- FB VPN 73 views (1.34x FB median), 3s hold 20.5%, avg watch 4.6s, 0 interactions: the frame-0 question + struck-out wrong idea hook is confirmed. Keep it mandatory.
- IG senior code rules (DRY/KISS/YAGNI) 118 grid views (0.90x IG median 131). IG UUID vs auto-increment (Nov 2) hit 1,309 at ~26h, about 10x median.
- Rule (IG topic proposals and builds from 2026-11-04): rank concrete "X vs Y, which one?" developer decisions first, with the verdict on the cover (e.g. "AUTO-INC vs UUID - Use UUID v7."). Abstract principle listicles go to YouTube or get reframed as one concrete before/after decision.
- Watch: FB laptop specs (Nov 2) has 31% hold and 7.2s avg watch but only 13 views at ~25h; check at its Nov 4 review.
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261103_48h.

## LATEST OVERRIDE 2026-11-03 13:43 PKT: cross-posting allowed (Waqas, via tech expert)
- This supersedes the earlier "no IG-to-FB re-posts" rule. A Reel posted on one platform may be posted on the other on a LATER day. It is never posted on both platforms on the same day.
- Slots are unchanged: 1 IG Reel at 10:00 and 1 FB Reel at 10:30 PKT. Mix it up, with no fixed pattern in how often or which direction.
- Prioritise proven winners from the 48h metrics. The first candidate is UUID vs auto-increment (1,309 IG views) for an FB slot.
- The same day's two Reels must still look different, so the theme must pass the deltaE check against the other platform's Reel that day.
- An approved file goes out as-is only if its sha matches APPROVE.json. Any change needs re-approval.
- Planning and records:
  - A cross-post slot in topics/<date>.json has type "crosspost", with source_dir, source_platform, source_date and sha.
  - When it's posted, write out/PUBLISHED_<platform>.json in the source folder.
  - Log each cross-post in the section below.

### Cross-post log (date | slot | Reel | original date + platform | URL)

## CROSS-POST GUARDRAILS (Waqas, 2026-11-03 13:45 PKT, via tech expert). Every routine must follow these.
1. Cap: at most 2 cross-posts per platform per rolling 7 days. New Reels stay the default. A cross-post fills a slot only when it makes sense, never to skip making a new one.
2. Only proven winners qualify: at least 1.5x the source platform's median, measured at 48h or later.
3. Gap: at least 1 day after the original. Never the same day, and never the same Reel on both platforms within 24h.
4. Instagram originality:
   - Before any FB-to-IG cross-post, check that the upload file has no Facebook watermark or link-back.
   - Use a fresh caption and fresh cover text.
   - Never re-upload a file that's already on that same platform.
   - If IG flags a post as reposted or unoriginal, stop IG cross-posts and tell tech expert.
5. Upload natively only. Never use IG's "share to Facebook" toggle, or the reverse.
6. Each cross-post gets a new caption, hook line and hashtags written for the target platform: caption_ig.txt or caption_fb.txt in the source out/. The video stays byte-identical to the approved sha. No "repost" wording.
7. Same-day look clash: the theme deltaE check against the other slot's Reel that day still applies.
8. Health stop:
   - Pause cross-posts on a platform and report to tech expert with the numbers if either of these happens:
     - A cross-post gets 0.5x median or less at 24h.
     - The account's views dip in the days after a cross-post.
   - Record the pause in metrics/CROSSPOST_STATUS.json as {"instagram":"active|paused","facebook":"active|paused"}.
   - While a platform is paused, no cross-posts go to it.
9. Every cross-post goes to tech expert for APPROVE or SWAP, like any topic.
10. (tech expert, 2026-11-03 18:20 PKT) Cross-posts are an extra and never replace the daily new Reel in the IG 10:00 or FB 10:30 slot (both new Reels feed YouTube 15:00). A cross-post runs at a separate time.

## 48h review 2026-11-04 (Nov 2 Reels)
- Data: IG Auto-increment vs UUID 1,312 grid views at 48h (10.0x IG median 131), plateaued after ~26h; cross-post candidate (FB paused until >= Nov 8). FB laptop specs 13 views (0.24x FB median ~48-54.5), 3s hold 30.8%, avg watch 7.2s (best FB hold yet) but no distribution. FB Nov 3 tech jobs 206 views at ~25h but 10.7% hold, 2.1s avg watch.
- Rule (FB topics): skip gear/buying-advice topics on FB (they hold viewers but FB does not distribute them; send them to YouTube instead). Favour broad career topics and concrete 'X vs Y, which one?' dev decisions, which FB distributes.
- Rule (FB hook on wide-reach topics): career/news Reels must still open with the frame-0 question + struck-out wrong idea and show the first payoff before 3s, to lift hold from ~10% toward the 18% median.

## 48h review 2026-11-05 (Nov 3 Reels)
- Data: FB fastest-growing tech jobs 207 views (4.76x FB median 43.5), 3s hold 11.1% (below 18% median), avg watch 2.3s, 0 interactions, flat since ~25h. Already had frame-0 question + MYTH stamp + payoff at 2.4s. IG Hugging Face plain English 107 grid views (0.83x IG median 129.5), frozen since ~26h. Context: IG UUID 1,314; IG URL vs URI 187 at ~26h; FB password ~25h 17 views / 17.6% hold; FB laptop 15 views / 26.7% hold.
- Cross-post: FB tech jobs is an IG candidate (4.76x); UUID remains the top FB candidate once FB resumes (>= Nov 8). No cross-posts in the last 1–3 days; FB stays paused (last 3 new FB 48h: 73 / 15 / 207 — not all >= median).
- Rule (FB topic form, from 2026-11-06 builds): prefer concrete "X vs Y, which one?" over multi-stat career/BLS listicles. Career listicles get FB reach but hold stays ~11% even with the myth-stamp hook. If a career Reel is used, put the surprising winning number on frame 0 (e.g. "+35% data scientists"), not only a myth stamp on a soft claim. Gear/buying-advice still skipped on FB.
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261105_48h.

## 48h review 2026-11-07 (Nov 4 + Nov 5 Reels, final IG/FB reviews)
- Data: FB AI engineer path (Nov 5) 85 views (1.77x FB median 48), 3s hold 15.3%, avg watch 2.4s, 1 save. FB password leaked (Nov 4, ~72h) 17 views (0.35x), hold 17.6%, avg 4.3s. IG Port already in use (Nov 5) 119 (0.91x IG median 131). IG URL vs URI vs URN (Nov 4, ~72h) 187 (1.43x).
- Diagnosis: FB career topics get reach but lose 85%+ in the first 3s (hook weak); IG comparisons with a verdict beat how-tos and explainers.
- Carry-over for YouTube Shorts (IG/FB posting stopped after Nov 5): career/roadmap topics need the payoff number on frame 0 and a faster first 3s; prefer X-vs-Y with the verdict on the cover.
- Cross-post: none in last 1-3 days; no status change. Candidates are archival only since posting ended.
- Backup: MASTER_REEL_INSTRUCTIONS.md.bak_20261107_48h.
- Format spec: /workspace/research/shorts_redesign_2026-11-07/REDESIGN.md (+samples/01-05); backups in tech expert store store-f28d36d8.../shorts_redesign_2026-11-07/ and this store research/.

## CHANNEL STUDY RULES (Waqas via tech expert, 2026-11-11 12:53 PKT), apply to every future IG/FB Reel
Source: /workspace/research/channel_study_2026-11-11/LEARNINGS.md (backup: /cursor/stores/store-f28d36d8-c5ed-451f-b0f1-c34fcb0e5124/channel_study_2026-11-11/). Read it before planning a Reel.
IG/FB POSTING IS STILL PAUSED. These rules only shape the next builds once Waqas resumes.
Recipes (add to the format rotation alongside editor/whiteboard/terminal/split/quiz):
- A "I don't want [failure], so please..." checklist: hook word + hero >=45% width at 0-1s; 20-35 checkable actions at 2-3s each, each with its own prop; n/N counter inside safe area; crossfades, not hard cuts.
- B numbered "five things": hook must show the problem, never a bare "Five".
- C 3D "Let's build X" walkthrough.
- D scrolling meme (the "Who's gonna tell VibCoders about..." style): fixed high-contrast hook box at top, 40-100 real tech topics scrolling up INSIDE y 285-1635, music only, 45-60s, end on logo.
Rules:
- One typography system: the headline IS the caption, 70-90px cap, no second caption track (supersedes the separate top-caption + bottom word captions for these recipes).
- Layout/typography change at least every 4s; the hold gate counts these changes, not ffmpeg scene cuts.
- IG/FB length 45-90s (supersedes 35-55s).
- Voice 2.2-2.8 words/sec on list Reels.
- Optional "Comment WORD" card ONLY if a real resource will be delivered; placed before the logo + subscribe end card, never instead of it.
House rules still win: safe area x 40-940 / y 285-1635; frame 0 readable at 180px; topic palette, no two adjacent Reels alike; icon-in-a-box banned; checkable facts only (no income claims); never copy @breakingbreach's mascot or exact CTA words.
