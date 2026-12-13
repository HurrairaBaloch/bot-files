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

## LATEST OVERRIDE 2026-10-15 00:45 (user): CLARITY FIRST. The 31s deadlock Reel was too compressed and the user couldn't follow it.
- Length is 35-55s, always UNDER 60s (Facebook says Reels under 1 min get far more views). Never cut the explanation to hit a short target.
- Build every Reel as: (1) the question, (2) a real-life analogy in plain words, (3) what goes wrong, shown step by step, (4) the fix in one simple sentence, (5) a recap line.
- Use plain words, define every term the first time it appears, and keep one idea per scene with enough time on screen to read it.
- Test: would a beginner understand it with no prior knowledge? If not, rewrite it.

## LATEST OVERRIDE 2026-10-14 10:12 (user, STRICT): Grok Bot OWNS content quality and style. Supersedes the fixed doodle 2-week lock.
- For each Reel, choose the best style for the topic (doodle/whiteboard, split-screen quiz, infographic, code terminal, etc.). Default to doodle when it fits, but switch when another style explains the topic better. Don't use the same layout twice in a row.
- Fix any view problem you find without waiting to be asked: weak first frame, too much text, too long, niche topic, no CTA. Apply the 2026-10-14 plan (20-35s, bug in first frame in 6 words or fewer, searchable beginner/interview topics, send-to-friend line, one-word question, Interview Question #N).
- Each week, review the metrics and change things based on what the data shows.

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

## Style: INFOGRAPHIC (ONLY style from 2026-10-10 until the user says otherwise; rotation suspended)

- Builder: `pipeline/build_reel_infographic.py` · renderer `pipeline/infographic/info_v.py` (9:16 port of the read-only reference `info.py`; untouched copy in `pipeline/infographic/info_ref_16x9.py`).
- Exact command (full build, writes `reels/<slug>/out/`: reel.mp4, cover.png, caption_seo.txt, PREBUILT_READY.md, build_summary.json, sources.txt, qa/contact_sheet.png):

```
cd /workspace/instagram
/workspace/.venv-ig/bin/python pipeline/build_reel_infographic.py --script reels/<slug>/script.json --out reels/<slug> --platform instagram|facebook
```
- `--plan` : TTS + alignment + timing/cue-sync check only (no render). `--preview 1.0,10,25` : PNG frames + safe-zone check. `--sample` : throwaway build (writes SAMPLE_PREBUILT_READY.md, no rotation-log line). `--force-tts` : re-voice.
- Script spec: `pipeline/infographic/SPEC.md` · template: `pipeline/templates/style_infographic_example/script.json` · sample: `reels/_style_tests/infographic-sample/` (NOT for publishing).
- Scene kinds: diagram (nodes + dashed packet edges + events: callout, chip, xmark/check, stamp 401/503, flames, meter, code…), card (numbered point), panels, recap (cheat sheet, last). Wrong design (red) must come before the fix (green) — validated.
- Self-drawn icons only; never vendor logos.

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

## LATEST OVERRIDE 2026-10-16 (Creative Director fixes, apply from the next build)
1. **Loudness:** every final reel.mp4 goes through `pipeline/final_audio.py` `final_loudnorm()` (two-pass loudnorm, video copied): **-14 LUFS integrated (±1), true peak ≤ -1 dBTP**. This is wired into build_reel_v4.py and build_reel_infographic.py, and the build fails if the target is missed. Check by hand with `python pipeline/final_audio.py <mp4>`.
2. **Covers:** never use logo-like mascots or brand marks (PostgreSQL elephant, Docker whale, Go gopher, Tux, etc.). `thumbnail.LOGO_LIKE` maps them to generic Lucide icons (database / container / code / terminal). For a DB topic, use a generic database icon.
3. **C4 variety:** keep the teaching order (question → analogy → step-by-step problem → fix → recap → send line → one-word question → loop), but change the wording and the opening pattern on EVERY Reel. Banned stock phrases: "Your X says", "This is the classic X interview", "Picture...", "Step one/Step two", "Recap". `python pipeline/growth.py variety <script.txt>` flags stock phrases and >30% trigram overlap with the last 5 scripts, and build_reel_v4 style mode fails on it.
4. **C7 audio license:** all SFX and music are self-synthesised with numpy (pipeline/assets/make_audio_assets*.py, infographic/sfx_gen.py), CC0 1.0, no third-party samples. See pipeline/assets/LICENSES.md.
