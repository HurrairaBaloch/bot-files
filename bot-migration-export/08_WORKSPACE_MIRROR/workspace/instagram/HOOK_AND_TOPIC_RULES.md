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

> ## CURRENT RULES (user, 2026-10-02) — READ FIRST, override everything below
> - **Schedule:** 2 Reels/day, **FACEBOOK ONLY**, **11:00 and 21:30 PKT** from 2026-10-03 (2026-10-02 only: ASAP + 20:00, and the 21:30 run SKIPS). **11:00 is Facebook only — never Instagram — until the user says otherwise.** 15:00/18:00 PAUSED.
> - **Builder:** `pipeline/build_reel_v4.py` mandatory; `build_reel_v2.py` legacy/forbidden.
> - **Voice FIXED: en-US-AndrewNeural (+6%), never rotate.** Format, music bed, SFX set and cover style rotate (each ≠ previous Reel, enforced in code, logged in `rotation-log.md`). Light and dark backgrounds both rotate.
> - **Topic mix:** mostly broad, well-known interview/fundamental topics (what people already search and stay for: 401 vs 403, TCP vs UDP, SQL injection, scaling, API auth…), alternating with an occasional advanced one. **One idea per Reel.** Topic row = `BYTECODEMEDIA_CALENDAR_V2.md` → "WEEK PLAN 2026-10-03 → 2026-10-09".
>   Evidence (FB Insights, 14 days to 09-29): 9,486 views, ~12% past 3 s, 99% non-followers; broad topics won (API auth 1,998 · scaling 1,041 · embeddings 474 · RAG 465 · idempotency 337) while narrow advanced ones got 20–150.
> - **3-second retention:** proof/result on screen in the first 1.5 s; the first frame is readable with sound off (giant payoff text, ≤ 6 words); the first spoken line = the on-screen hook, first word ≤ 0.20 s; a new visual every 1–3 s; never cover code with text; end card shows the working result.
> - **Hashtags:** exactly 5, **ALL topic-matched**; no generic #coding/#programming/#tech/#developer/#programmingtips fillers (use the calendar's tags via `ReelSpec.hashtags`; `seo_tags.py` enforces this).

# HOOK_AND_TOPIC_RULES.md — @bytecodemedia (LOCKED 2026-09-25, user request)

Permanent rules for every Reel from **Sat 2026-09-26** on. They apply on top of MASTER_REEL_INSTRUCTIONS.md,
pipeline/QUALITY_BAR.md and BYTECODEMEDIA_REEL_PLAYBOOK.md. Where an older rule conflicts (fixed "0–3s / 45–60s"
timeline, "2–5s: say what they'll learn", 6 posts a day, 3 posts a day, long captions), **this file wins**. Updated 2026-09-26 20:08–20:17 PKT: 4 Reels/day, 3 programming + 1 AI topic mix, HOT-TOPIC GATE, short caption.
Calendar: BYTECODEMEDIA_CALENDAR_V2.md + calendar-v2-progress.json.
**2026-09-29 (voice part updated 2026-10-02): build with `pipeline/build_reel_v4.py` (multi-format rotation). NEVER reuse the same layout, format, music or cover style back to back (voice is FIXED: en-US-AndrewNeural); covers must look different on the grid. See "V4 MULTI-FORMAT ROTATION" in MASTER_REEL_INSTRUCTIONS.md (it overrides palette / dark-BG / v2 / progress-dock lines anywhere).**

## Why (diagnosis + sources)
Views stuck at 200–400 on ~40 Reels = each Reel is shown to a small non-follower test group, and the group skips
early / doesn't finish / doesn't send it, so Instagram stops. Tags are not the problem.
- Instagram tests every Reel on a small non-follower audience first, then widens only if that group responds (Instagram for Creators, Feb 2025; Apr 2024 originality post).
- Top 3 ranking signals: watch time, likes per reach, sends per reach; sends matter more for reaching non-followers (Adam Mosseri, Jan 2025).
- Skip rate = % of viewers who skip in the first 3 seconds; Instagram now shows it plus a Retention chart (Instagram, Aug 2025).
- "Start with a compelling hook in the first 3 seconds"; content must stand on its own for people who don't know you (Instagram for Creators, Feb 2025).
- Longer Reels aren't penalised: Instagram counts seconds watched as well as % watched (Mosseri). Reels over 3 minutes aren't recommended to non-followers.
- Original content gets recommended; reposts and watermarked copies lose reach (Instagram, Apr 2024; Mosseri's 5 eligibility rules, 2025).
- Quality over quantity; post as often as you can keep quality consistent (Mosseri via Inman, Mar 2025).

## 1. Cadence — [SUPERSEDED 2026-10-02: now 2/day, FACEBOOK ONLY, 11:00 + 21:30 PKT; table below is history] 4 Reels/day from Sun 2026-09-27
| Slot | PKT | Platforms | Role |
|---|---|---|---|
| 1 | **11:00** | ~~Instagram +~~ Facebook ONLY (2026-10-02) | Programming: practical / save-worthy (mistakes, tips, "stop doing X", interview question) |
| 2 | **15:00** (PAUSED) | Facebook only | Programming: "guess the output" / gotcha puzzle / interview trap |
| 3 | **18:00** (PAUSED) | Facebook only | **AI slot**: new model explained for devs (≤ 72 h old) / AI agents / LLM concept with a dev angle. Flexible: can be swapped for a bigger model or agent-framework release that scores higher. |
| 4 | **21:30** | Facebook only | Programming: relatable dev pain, big-company-style story / post-mortem, classic interview question |
Sat 2026-09-26 (Day 1) kept its old 3 slots (11:00, 18:00, 21:30). **Topic mix: 3 programming + 1 AI per day.** Programming = advanced, dev-focused topics from ANY popular language/tech with a hot topic or a common interview question (JS, TS, React, Next.js, Angular, Node/Express, NestJS, Python, Java/Spring Boot, C#/.NET, Go, Rust, C++, Kotlin, PHP, SQL, Docker/Kubernetes, Git, system design, clean-code refactors, useful trending open-source repos). Rotate stacks so the same language is never back to back (also across days). **No job-market stories.**
Each Reel is held to a higher bar than the old 6-a-day Reels. Spend the saved time on script, hook and pacing.
If a Reel fails QA, fix it and publish late. Never publish a Reel that fails the checklist.

## 2. Topic selection — score every candidate (write it in out/topic_score.txt)
Score each 1–5:
| Criterion | 5 = |
|---|---|
| **B** Broad interest | Any developer or AI user cares (bugs everyone hits, interviews, ChatGPT/agents) |
| **T** Trending now | Passes the HOT-TOPIC GATE (below): current dev search/social interest, or a release from the last 48–72 h for new-model topics |
| **E** Easy to understand | A beginner gets it with one diagram and plain words |
| **S** Shareable/saveable | People will send it to a friend or save it (checklist, comparison, trap, concrete tip) |
| **F** Fits dev + AI niche | Core @bytecodemedia audience |
- Total /25. **Publish only topics scoring ≥ 19 with no criterion below 3.** 17–18 = reframe and re-score. ≤ 16 = drop.
- **HOT-TOPIC GATE (LOCKED 2026-09-26, before EVERY build):** the topic must be tied to strong CURRENT interest. Programming: high search/social interest among developers right now (popular Stack Overflow / interview questions, viral dev posts on X, Reddit, Hacker News, dev.to, YouTube, Google Trends, GitHub Trending, or a fresh language/tool release as the hook). AI "new model/tool" topics: news from the last 48–72 hours. Evergreen topics with no current hook (e.g. a plain "N+1 queries" or "Docker vs VM") must be reframed around a current hook or interview framing, or swapped. If it fails, swap to a hotter topic of the same slot type that still scores ≥ 19/25 (no item < 3) and was **never posted before** (check `rotation-log.md`, `calendar-v2-progress.json`, `reels/`, older calendars). Write the trend evidence in `out/sources.txt` and note any swap in the progress `note`.
- Prefer popular framings: **new AI model/tool explained**, **"X vs Y"**, **"Stop doing X"**, **"N mistakes"**, **"I tested"** (only if you really ran the test; never fake results), **interview trap / guess the output**, **"How ChatGPT actually…"**, **"Asked in every <language> interview"**. ~~career/salary~~ (removed 2026-09-26: no job-market stories).
- Backend/system-design topics (idempotency, CAP, sharding, circuit breakers…) only when framed around a **relatable pain** ("this loop sent 101 queries", "why your bank never loses half a transfer") or a **sourced big-company story**. Never "What is X?" framing.
- New models/tools/news: verify every fact on the official page on build day (name, date, price, availability). Say "the company says" for vendor benchmark claims. Never invent versions, prices, benchmarks or dates.
- One idea per Reel. If it needs two, make two Reels.

## 3. Hook — first 1 second, mandatory
1. **Frame 0 = a bold visual that's already moving**: a big number, a crossed-out wrong answer, the result/output, a split "X vs Y" screen, code with a highlighted bug. Main hook visual fully visible at **full opacity on frame 0** (don't fade in from nothing). Motion starts immediately (counter ticking, strike-through drawing, zoom, arrow).
2. **Never** a static title card, a logo intro, a badge-only frame, or a "What is X?" question.
3. **Spoken line starts at 0.0 s**: first audible word ≤ 0.20 s (no lead silence, no "Hey guys", no "In this video").
4. Use a proven formula (tag it in hook.txt):
   - **SC** surprising claim: "This AI model can't write a sentence. On purpose."
   - **MC** mistake callout: "Stop awaiting inside loops."
   - **RF** result first: "This one loop sent 101 database queries."
   - **CG** curiosity gap: "Guess the output before I show you."
   - **RP** relatable pain: "Your app works locally and dies in production?"
   - **NUM** number/cost reveal (sourced only): "OpenAI and Anthropic launched new models 90 minutes apart."
5. **On-screen hook text ≤ 6 words**, huge, inside safe zones, readable in under 1 s. The frame-0 badge/chip and headline must sit at y ≥ 400 / 420 (see the safe-zone rule in §6).
6. Be specific: "You're putting examples after instructions" beats "You're prompting wrong".
7. **Write 3 hook options per Reel**, score each (stop power / clarity / honesty / payoff match, 1–5), pick the strongest, and save to `out/hook.txt`:
```
TOPIC: <topic>   SCORE: B4 T5 E4 S5 F5 = 23
HOOK A [SC] spoken: "..." | screen: "..." | 17/20
HOOK B [MC] spoken: "..." | screen: "..." | 15/20
HOOK C [CG] spoken: "..." | screen: "..." | 18/20
CHOSEN: C — reason: <why it stops the scroll and matches the payoff>
OPEN LOOP: <what the hook promises> -> PAYOFF at ~<sec>s
```
8. The hook must be honest. The Reel must deliver exactly what the hook promises (clickbait increases skips and kills sends).

## 4. Retention and length
**LENGTH RULE (LOCKED 2026-09-25, Waqas): the Reel runs as long as it takes to COMPLETE the topic properly (30 s, 60 s, whatever the topic needs), with ZERO filler or padding, and never cut the explanation short.** There is no fixed target length. Every sentence must teach, show, or move toward the payoff. If a line can be deleted without losing understanding, delete it. Stay under 3 minutes (the limit for recommendation to non-followers).
- **Visual change every 2–3 s**: new element, highlight, arrow, zoom, counter, code line, or scene. No frame static for more than 3 s (checked by pacing_check.py).
- **No dead air**: no pause over 0.8 s inside the voice, no silent logo tail over 0.8 s.
- **Cut filler**: no "In this video", no "You'll learn…" agenda scene, no "Hey guys", no repeated restating. Go from the hook straight to the problem.
- **Open loop**: the hook raises a question; pay it off near the end (e.g. show the puzzle answer last).
- **Loopable ending**: the last line/visual connects back to frame 0 (for example, end on the same number or question), with no long logo card. Logo max 0.5 s, or put the brand in the corner instead.
- **One idea per Reel. Plain words** a beginner understands. Define any term in 5 words or fewer the first time it's used.
- Keep clarity: **WHAT, then HOW** (what it is/why it matters in one line, then how it works).

## 5. Shareability
- Every Reel ends with a **save/send-worthy payoff**: a 3-item checklist, a side-by-side comparison, the puzzle answer plus the rule behind it, or one concrete tip they can use today.
- CTA (spoken or on screen, ≤ 1 line): "Send this to a dev friend who…", "Save this for your next interview", "Tag someone who still does this". Rotate CTAs. Sends are the #1 signal for non-follower reach.
- **SHORT CAPTION (UPDATED 2026-09-26, replaces the long caption + "Keywords:" line):** line 1 = keyword-first hook (one short sentence), line 2 = one short share/save/follow CTA (rotate wording), blank line, **exactly 5 hashtags, ALL topic-matched** (UPDATED 2026-10-02: no generic fillers; correctly spelled, lowercase), then `@bytecodemedia` if not already in line 2. Generated by `pipeline/seo_tags.py` into `out/caption_seo.txt` (build_reel_v4 does this automatically). No WHAT/HOW/Takeaway body, no Keywords line.
- **Do NOT use "comment KEYWORD for a DM" CTAs** (no DM automation). Visual style: "V4 MULTI-FORMAT ROTATION" in MASTER_REEL_INSTRUCTIONS.md (no progress dock / step bar).

## 6. Kept rules (still mandatory)
SHORT `out/caption_seo.txt` via `pipeline/seo_tags.py` with exactly 5 correctly spelled, ALL topic-matched tags · duplicate check on the FB Page Reels tab before upload (IG paused) · one publish attempt per slot · live caption verify after publish on every platform the slot uses: short caption (2 lines) + exactly 5 hashtags visible (paste via clipboard/native entry) · FIXED voice en-US-AndrewNeural + ROTATING format/music/SFX/cover via `pipeline/v4/rotation.py` (never the same back to back, `out/rotation_used.json`) · per-format Pillow cover (`Format.cover`), huge 2–4 word title = primary keyword · sparse purposeful on-screen text (no karaoke walls) · What-then-How clarity · 1080x1920, safe zones · verified facts only · custom cover on Facebook (every slot FB only since 2026-10-02).

**Font per video (user, 2026-09-25): each Reel picks a topic-matched font pair via pipeline/fonts.py; video and cover share it; consecutive Reels differ; JetBrains Mono for code. Voice sync: every visual beat lands on its spoken word (±0.1s), checked by the build.** (Beats in `R.Segment(beats=[...])` must name their spoken word; bare time offsets fail the plan. The build measures the real visual onset on the rendered frames for every word beat and writes `out/sync_report.json`.)

**Safe zone (user, 2026-09-26, top heading was cut off): all text inside SAFE_TOP/SAFE_BOTTOM/SAFE_SIDE, enforced by the build's safe-zone check.** Values (shared by `pipeline/build_reel_v4.py`, defined in build_reel_v2.py): `SAFE_TOP=400` (nothing above y=400: IG/FB header UI; 4:5 feed crop starts at 285), `SAFE_BOTTOM=380` (nothing below y=1540: caption/buttons), `SAFE_SIDE=70`, `SAFE_RIGHT_LOWER=140` (below y=960 keep x ≤ 940: like/comment/share column), headings (`c.title`) inside y 420..1500. Helpers place text on `TEXT_TOP=420` (badge), `TITLE_Y=510` (headline), `CONTENT_TOP=640` (first content) .. `TEXT_BOTTOM=1520`, x inset `SAFE_X=90`, lower-half right edge `TEXT_RIGHT_LOWER=920` (20 px pad so the 3% beat punch-in can't push text out). The build tracks every `c.draw.text` bbox and every chip/badge/title box on EVERY rendered frame (after the punch-in), writes `out/safe_zone_report.json` and exits 1 on any violation (`build.py --safe-check` = check only, no mp4). The cover (`thumbnail.make_cover`) must keep all text inside the 4:5 (y 285..1635) and 3:4 (y 240..1680) centre crops with 60 px margin, 70 px from the sides, or it raises.

## 7. PRE-PUBLISH QA CHECKLIST (any NO = FAIL, do not publish; fix, re-render, re-check)
Save answers to `out/qa_checklist.txt`.
**Topic**
- [ ] out/topic_score.txt exists; total ≥ 19, no criterion < 3
- [ ] HOT-TOPIC GATE passed: current dev interest (or release ≤ 72 h for new-model topics) with the evidence in out/sources.txt; never posted before; stack differs from the previous slot
- [ ] Popular framing used (not "What is X?"); one idea only
- [ ] Every fact/number/date/price verified on an official or reputable source (listed in out/sources.txt)
**Hook**
- [ ] out/hook.txt has 3 scored options + CHOSEN + reason + open loop
- [ ] Frame 0 shows the bold hook visual at full opacity (check out/qa/frame0.png), not a title card/logo/question
- [ ] Visible motion within the first 1 s
- [ ] First spoken word ≤ 0.20 s
- [ ] On-screen hook text ≤ 6 words
**Retention / length**
- [ ] Topic fully explained: nothing important cut, no unanswered "why"
- [ ] Zero filler: no "in this video", no agenda scene, no repeated lines; every sentence earns its place
- [ ] No static stretch > 3 s; no voice pause > 0.8 s; silent tail ≤ 0.8 s
- [ ] Duration < 180 s (length otherwise = whatever the topic needs)
- [ ] Open loop paid off near the end; ending loops back to the start
- [ ] Plain words; each term defined at first use; What then How
**Shareability**
- [ ] Clear save/send payoff (checklist / comparison / answer / tip)
- [ ] Send/save CTA present (screen or voice) and as caption line 2 (no "comment KEYWORD" DM CTAs)
**Automated**
- [ ] `python3 pipeline/pacing_check.py reels/<folder>/out/reel.mp4 --json reels/<folder>/out/pacing_report.json` → RESULT: PASS
- [ ] Build printed `SYNC RESULT: PASS` (out/sync_report.json: every word beat has a visible change, max |offset| ≤ 0.15 s, goal ≤ 0.1 s)
- [ ] Build printed `SAFE ZONE RESULT: PASS` + `COVER SAFE ZONE: PASS` (out/safe_zone_report.json: no text above y=400, below y=1540, within 70 px of the sides, or right of x=940 in the lower half; headings in y 420..1500)
**Kept rules**
- [ ] caption_seo.txt = SHORT format (hook line + CTA line + exactly 5 correct tags + @bytecodemedia), format/music/SFX/cover each ≠ previous Reel, voice = en-US-AndrewNeural (out/rotation_used.json, build printed ROTATION chosen), topic-matched font pair ≠ previous Reel's (out/fonts.json) and cover in the same fonts, per-format cover with a huge 2–4 word title, sparse text, full video watched first frame to last, duplicate check done, live short caption + 5 tags verified after publish on every platform the slot uses

## 8. Builder notes — pipeline pacing check (Task D, 2026-09-25)
**BUILD TEMPLATE + PREBUILT REUSE (UPDATED 2026-09-29):** builders MUST build every new Reel with the v4 multi-format builder `pipeline/build_reel_v4.py` (copy `pipeline/templates/reel_v4_example/`, see its README.md). `build_reel_v2.py` and old per-reel scripts are legacy. If the slot's reel folder already contains `out/PREBUILT_READY.md` and `python3 pipeline/pacing_check.py <folder>/out/reel.mp4` passes, REUSE it: re-verify (pacing_check + review out/qa frames, caption_seo.txt, cover.png, FB Page duplicate check), then publish to Facebook only. Do NOT rebuild it. The per-script fixes below are built into v2/v4 already; they're kept for reference.

Scene timing in the per-Reel `reels/<folder>/build_reel.py` scripts is **voice-driven** (scene boundaries `T_*` come
from the voice word timings; frame count = padded audio length × 30 fps), so any length works with **no code change**.
The script decides the length. What must change is pacing. `pipeline/pacing_check.py` (new, read-only) run on
recent Reels found these issues:

| Reel | first word | longest static stretch | silent tail |
|---|---|---|---|
| Jev vs LLM | 0.61 s | 4.7 s | 1.63 s |
| Few-shot vs zero-shot | 0.61 s | 5.4 s | 1.63 s |
| CAP theorem | 0.62 s | 8.0 s | 1.62 s |
| Idempotency | 0.62 s | 6.4 s | 1.62 s |

Fix these in each NEW build script (copy a recent script as a template and change only these; don't edit old
Reels' scripts):
1. **`LEAD = 0.40` → `LEAD = 0.0`**, and trim edge-tts's own ~0.16 s lead silence from `voice.mp3` before taking word timings, e.g. `ffmpeg -i voice.mp3 -af silenceremove=start_periods=1:start_threshold=-45dB voice_trim.mp3`, then take the whisper/VTT timings from the trimmed file (or subtract the trimmed offset from every `T_*`). Target first word ≤ 0.20 s.
2. **`LOGO_DUR = 1.20` silent tail → ≤ 0.5 s**, or drop the logo scene and keep a small corner handle. End on a line/visual that loops back to the hook.
3. **Frame-0 visibility**: hook scenes use `prog(lt, 0.0, …)`, which starts at alpha 0 on frame 0. Draw the hook text and main visual at full opacity on frame 0; animate *secondary* motion (strike, counter, zoom from 1.06→1.0) instead of fading in from nothing.
4. **Beat every 2–3 s**: any scene longer than ~3 s needs an internal beat (chip, highlight, arrow draw, counter, code-line highlight, camera zoom). Plan beats from the word timings.
5. **Remove the "learn" / "You'll learn" scene** and badge-only intros; go from the hook straight to the problem.
6. **QA sample frames**: the `samples = {...}` dicts are hardcoded to ~60 s timestamps (missing ones are silently skipped). Generate samples from the scene boundaries instead, and always save `out/qa/frame0.png` (frame index 0).
7. Run `pipeline/pacing_check.py` after every render; keep `out/pacing_report.json`.
8. Voice (UPDATED 2026-10-02): ONE FIXED voice, en-US-AndrewNeural at +6%, on every Reel; never rotate (set by `pipeline/v4/rotation.py` FIXED_VOICE). Tighten the script rather than speeding up further.
9. Legacy Remotion template (`pipeline/src/Root.tsx`) has a fixed `durationInFrames={180}` (6 s) and hardcoded bg `#0a0816`. It isn't used by current builds. If anyone revives it, compute durationInFrames from the audio length and use the palette theme.

- **Publish timing + IG cover (LOCKED 2026-09-26):** never publish before the slot time (publish between slot and slot+3 min); IG must get the custom `out/cover.png` (web composer "Cover photo, Select from computer", or Meta Business Suite if missing). Never publish IG with a video-frame cover. See MASTER_REEL_INSTRUCTIONS.md item 11.
- **Platform routing (UPDATED 2026-10-02):** every slot (11:00 and 21:30) = Facebook Page ONLY; Instagram paused; 15:00/18:00 paused. See MASTER_REEL_INSTRUCTIONS.md item 12.

## LATEST OVERRIDE 2026-10-16 (Creative Director fixes, apply from the next build)
1. **Loudness:** every final reel.mp4 goes through `pipeline/final_audio.py` `final_loudnorm()` (two-pass loudnorm, video copied): **-14 LUFS integrated (±1), true peak ≤ -1 dBTP**. This is wired into build_reel_v4.py and build_reel_infographic.py, and the build fails if the target is missed. Check by hand with `python pipeline/final_audio.py <mp4>`.
2. **Covers:** never use logo-like mascots or brand marks (PostgreSQL elephant, Docker whale, Go gopher, Tux, etc.). `thumbnail.LOGO_LIKE` maps them to generic Lucide icons (database / container / code / terminal). For a DB topic, use a generic database icon.
3. **C4 variety:** keep the teaching order (question → analogy → step-by-step problem → fix → recap → send line → one-word question → loop), but change the wording and the opening pattern on EVERY Reel. Banned stock phrases: "Your X says", "This is the classic X interview", "Picture...", "Step one/Step two", "Recap". `python pipeline/growth.py variety <script.txt>` flags stock phrases and >30% trigram overlap with the last 5 scripts, and build_reel_v4 style mode fails on it.
4. **C7 audio license:** all SFX and music are self-synthesised with numpy (pipeline/assets/make_audio_assets*.py, infographic/sfx_gen.py), CC0 1.0, no third-party samples. See pipeline/assets/LICENSES.md.

## 2026-10-18 note (tech expert): frame-0 titles keep the original large size; wrap onto up to 3 lines instead of scaling the text down.

## 2026-10-18 note (tech expert): CTA/end screens need subtle motion (blinking cursor or pulse); no still stretch over 2s.

## 2026-11-03 (48h review): IG topic priority
- IG: rank concrete "X vs Y, which one?" developer decisions first, with the verdict written on the cover (UUID vs auto-increment hit 1,309 views, ~10x median). Abstract principle listicles (DRY/KISS/YAGNI-style, 0.9x) go to YouTube or are reframed as one concrete before/after decision.
