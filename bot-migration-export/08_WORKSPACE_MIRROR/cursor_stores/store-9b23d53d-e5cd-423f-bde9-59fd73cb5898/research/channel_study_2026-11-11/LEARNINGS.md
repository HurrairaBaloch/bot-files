# BreakingBreach Reels study — 11 Nov 2026 (PKT)

Study folder: `/workspace/research/channel_study_2026-11-11/`
Backup: `/cursor/stores/store-f28d36d8-c5ed-451f-b0f1-c34fcb0e5124/channel_study_2026-11-11/`
Contact sheet: `COMPARE.png` (one row per video, 10 sampled frames).
Per-video 1/2-fps sheets: `sheets/`.

These notes are for the ByteCode Instagram/Facebook Reels bot. They do **not** silently override YouTube Shorts house rules.

## How the videos were collected

Handle: **@breakingbreach** (display name BreakingBreach, uploader_id `16806064688`). Niche: vibe-coding / Claude / app security, performance, and shipping.

1. The given Reel `https://www.instagram.com/reel/DfMYnLZyQOE/` downloaded with `yt-dlp --write-info-json` (no login).
2. `yt-dlp` on `https://www.instagram.com/breakingbreach/` failed: Instagram user-profile extraction is marked broken and needs login.
3. Public search and profile mirrors (imginn, dumpor, greatfon, Threads) did not list Reels (bot walls or empty JS shells).
4. The given Reel’s public webpage dump contained a “more from this user” grid. From that, 11 further shortcodes were identified, all under `/breakingbreach/reel/…`. The 8 most recent of those were downloaded successfully. Three older grid items (`De_Un5zycDL`, `De-6dDfynG_`, `De9PKK_yYzX`, dated 27 Oct 2026 and earlier) were left undownloaded on purpose.

**Got: 9/9 attempted BreakingBreach Reels (the given one + 8 more).** Instagram info JSON has **no view counts**; likes and comments are the engagement proxy.

Also studied, as the format Waqas already liked: `ig_DfkN13cNOZ2` from **@hussam.qamar** (Hussam Qamar | Software Eng), not from BreakingBreach.

All files are 1080×1920. BreakingBreach is mostly 60 fps (one is 30 fps). The meme is 30 fps.

---

## Per-video notes

Engagement and dates are from each Reel’s `info.json`. Times are Asia/Karachi (PKT, UTC+5).

### 1. DfMYnLZyQOE — App performance toolkit (GIVEN)
- URL: https://www.instagram.com/reel/DfMYnLZyQOE/
- Published: 1 Nov 2026, 14:26 PKT. **11,153 likes, 5,945 comments.** 85.99s, 60 fps.
- Format: **Claude-prompt checklist** (winning format).
- Hook (0.00s): the word “Claude!” in rounded extra-bold orange (cap height ~62 px, y 316–377) plus a 3D orange Space-Invader mascot hanging on a string, 51% of frame width. At 1.00s the line is “I don’t”, the mascot is 55% wide, and a fake product UI (`trailmate.app`) slides in.
- Body: 31 items in ~80s (~2.5s each). Each item is a large headline (e.g. “Fix **N+1** queries.”, white 83 px cap height, accent on the key term) over a 3D prop (image format, Server vs Browser windows, cloud vs origin). A circular counter `09 / 31` sits lower-right (x ~787–943, y ~1310–1458 — 3 px past the x=940 safe edge). Previous typography ghosts out as the next word flies in. **0 hard cuts** at scene 0.15 and 0.3.
- Voice: starts at 0.00s, 198 words, 2.31 wps, almost no gaps. Script template: “Claude, I don’t want my vibe-coded app to feel slow and lose users, so please [item]…”
- Ending (from ~82s): “Comment "APP"” title, tablet mockup of the toolkit, orange pill button “Comment APP” (button y 1400–1489, inside safe area). Caption also leads with `Comment “APP” and I’ll DM you…`.
- Why it spreads: the first word names the tool the audience already uses; the list is practical and countable; the comment-keyword CTA is a direct engagement hook (nearly 6k comments).

### 2. Dfhb_pOynzZ — Five things for reliable apps (newest)
- URL: https://www.instagram.com/reel/Dfhb_pOynzZ/
- Published: 9 Nov 2026, 18:36 PKT. **98 likes, 24 comments.** 93.79s, 60 fps.
- Format: **Numbered five-lesson explainer.**
- Hook: only the word “Five” on a dark dotted grid. No mascot, no problem, weak at 180 px.
- Body: chapters “Number one is structuring your data…” through five, with a small `04 Debugging` progress chip, a lesson headline (“Otherwise, every fix is a guess.”), and one 3D prop. Continuous 3D, 0 hard cuts.
- Voice: 2.73 wps. Ending: “Grab the checklist from the link in my bio and follow for more.” No comment keyword.
- Why it under-performs (also only two days old, but the hook is soft): frame 0 does not state a problem; CTA is a bio link, not a one-word comment.

### 3. DfehgUPvc5a — Building an AI data center
- URL: https://www.instagram.com/reel/DfehgUPvc5a/
- Published: 8 Nov 2026, 15:21 PKT. **330 likes, 1 comment.** 114.31s, 60 fps.
- Format: **3D documentary walkthrough.**
- Hook: “Let’s build an AI data center” over a wide 3D hall. Readable at 180 px.
- Body: camera moves through racks, GPUs, NVLink, cooling, fibre, generators. **18 hard cuts** at scene 0.3 (1.57 cuts / 10s); 28 at 0.15. This is the only video in the set that is genuinely cut-based.
- Voice: 306 words, 2.68 wps, narrated facts (e.g. a rack over 100 kW). No comment CTA, no mascot.
- Why it is quieter: beautiful but long (114s), no list, no comment bait, 1 comment. Useful as a “how it works” recipe, not as the engagement template.

### 4. DfUSgLdyC2L — DATA / backups
- URL: https://www.instagram.com/reel/DfUSgLdyC2L/
- Published: 4 Nov 2026, 16:05 PKT. **222 likes, 188 comments.** 75.35s, 60 fps.
- Format: Claude-prompt checklist, dark navy + orange mascot. 0 hard cuts.
- Hook: “Claude!” again. Voice: “Claude! I don’t want one wrong command to wipe out my app’s data, so please…” 213 words, 2.83 wps.
- Ending: “Comment data and grab the full checklist from the link in my bio.”
- Same machine as the winners, much lower reach — likely mid-series fatigue after several nearly identical checklists in a row, and a slightly softer stakes line. Still a valid recipe.

### 5. DfPWAoNS0AL — API spend controls
- URL: https://www.instagram.com/reel/DfPWAoNS0AL/
- Published: 2 Nov 2026, 17:54 PKT. **206 likes, 53 comments.** 88.03s, 60 fps.
- Format: Claude-prompt checklist on a **light** pastel stage, orange mascot, 35 items, counter `35 / 35` at the bottom. 0 hard cuts.
- Hook: “Claude, I don’t want attackers abusing my API credits and costing me thousands of dollars.” 200 words, 2.27 wps.
- **No comment-keyword end card.** The last frame is still the final item (“Test”) with the mascot. Caption also starts with the lesson, not `Comment “…”`.
- This is the control case: same format, missing the comment CTA, and comments collapse from thousands to 53.

### 6. DfKH360zRG4 — SAFE launch / legal checklist
- URL: https://www.instagram.com/reel/DfKH360zRG4/
- Published: 31 Oct 2026, 17:13 PKT. **6,380 likes, 3,564 comments.** 92.49s, 60 fps.
- Format: Claude-prompt checklist, light pastel, 0 hard cuts.
- Hook: “Claude, I don’t want my vibe coded app getting me in legal trouble, so please add a privacy policy…” 203 words, 2.16 wps (the slowest list — longer legal phrases).
- Ending: “Comment safe and I’ll send you the complete checklist. This is not legal advice. Have a qualified lawyer review your app.” They flag the limit of the advice — we should do the same on legal/security topics.
- Why it spreads: high-stakes hook + long checklist + comment keyword + a disclaimer that actually builds trust.

### 7. DfEpwT9SRHe — Vibe pre-launch security toolkit
- URL: https://www.instagram.com/reel/DfEpwT9SRHe/
- Published: 29 Oct 2026, 14:12 PKT. **7,048 likes, 7,365 comments** (highest comment count). 63.04s, **30 fps**.
- Format: Claude-prompt checklist, light pastel, blue typography, 27 items, bottom bar `25/27 SECURITY PASS`. 0 hard cuts.
- Hook: “Claude!” in red-orange (cap height ~69 px) over the mascot and a `plantly.app` UI.
- Voice: 139 words, 2.27 wps, one long “please set up…” list (auth, API keys, HTTPS, hashing, XSS, CSRF, rate limits, …).
- Ending: “pre-launch security toolkit.” plus a big **VIBE** input field, three preview cards (checklist / Claude prompt cards / report), and “Comment Vibe and I’ll send you the complete pre-launch security toolkit.”
- Why it spreads: 27 concrete security checks, a visible “pass” bar, and the most aggressive one-word CTA. This is the engagement ceiling in the set.

### 8. DfIHU6NT8jj — ChatGPT + Spline 3D
- URL: https://www.instagram.com/reel/DfIHU6NT8jj/
- Published: 30 Oct 2026, 22:27 PKT. **69 likes, 80 comments.** 55.29s, 60 fps.
- Format: **Product-demo 3D showcase.** Hook: “ChatGPT” wordmark on a dark purple field, then “can now build an entire 3D design with just one prompt.”
- Body: hard-ish cuts (4 at 0.3, 7 at 0.15) through a car, plants, a record player, a gift, an interactive site. 141 words, 2.65 wps.
- Ending: “Comment, guide, and I’ll send you the complete setup guide and prompts.”
- Quiet despite a comment CTA: it is a tool launch, not a fear/stakes checklist, and frame 0 is a small logo rather than a huge problem word.

### 9. DfCb3XDSo8J — Instagram “Features” / 100 video ideas
- URL: https://www.instagram.com/reel/DfCb3XDSo8J/
- Published: 28 Oct 2026, 17:35 PKT. **163 likes, 179 comments.** 69.13s, 60 fps.
- Format: **Opportunity hook + category list.** “If you think YouTube’s too crowded, Instagram just opened a new door.” Then Features / 90-minute videos, niche ideas (tech, how-it-works, history). 0 hard cuts, 193 words, 2.80 wps.
- Ending: “Comment high and I’ll send you the full list of channel niches…”
- **Do not copy** the line “you could earn thousands of dollars a month” — it is not a checkable fact.

### 10. DfkN13cNOZ2 — “Who’s gonna tell VibCoders about…” (reference meme, @hussam.qamar)
- URL: https://www.instagram.com/reel/DfkN13cNOZ2/
- Published: 10 Nov 2026, 20:29 PKT. **3,614 likes, 124 comments.** 53.34s, 30 fps.
- Format: **Fixed-hook scrolling list, music only.**
- Hook (already complete at frame 0): a yellow box, x 198–881, y 300–497, black extra-bold text “Who’s gonna tell VibCoders about …”. A black-and-white shot of a man at a laptop fills the frame. The topic list is already moving at the bottom.
- Body: ~100 backend, DevOps, and security topics scroll upward, one or two at a time, for the full 53s. **0 hard cuts** (one 0.15 blip at the very end). No voice (whisper caught a single spurious “You”). Music only.
- The scrolling list lives at y 1842–1919 — **fully below the y=1635 safe edge**, in the Instagram caption/UI zone. That is why it feels “stuck to the bottom” and also why we cannot copy the placement as-is.
- Why it works as a reusable format: the hook is a complete sentence in a high-contrast sticker; the joke is “there is so much you don’t know” and the length of the list *is* the punchline; no voice means it works on mute; people screenshot or comment the one term that stung. Engagement here is likes, not a comment-keyword harvest.

---

## Repeatable formats (recipes)

### Recipe A — “Claude, I don’t want X, so please…” checklist (use this most)

The BreakingBreach winning machine. Likes in this set: 11.2k, 7.0k, 6.4k when the comment CTA is present; 206 and 222 when it is weak or missing.

1. **0.00–2.5s hook.** First spoken word on screen as one huge word (cap height ≥ 60 px). A hero object (mascot, device, or product UI) is ≥ 45% of frame width by 1.0s. The first sentence names a specific failure: slowness, a hack, legal trouble, wiped data, burned API credits.
2. **The ask.** “So please:” then 20–35 concrete, checkable actions, 2–3s each.
3. **Each beat** gets a new headline (2–8 words, cap height ~70–90 px, accent colour on the key term), a new 3D/UI prop that *acts out* the line, and a progress mark `n / N` kept inside the safe area. Previous typography crossfades; do not hard-cut.
4. **One typography system.** The headline *is* the caption. No second subtitle track.
5. **Persistent character** (theirs is an orange invader; ours must be a ByteCode character or prop, never their mascot) stays on stage, usually smaller and in a lower corner during the list.
6. **Palette** is topic-specific: dark navy + orange for performance/reliability; light pastel + blue/coral for security or legal. Adjacent videos must not share both mode and accent.
7. **Length for IG/FB:** 60–90s. Voice 2.2–2.8 wps, starting at 0.00s, no dead gaps, over a quiet music/SFX bed.
8. **Payoff, 3–5s:** a “Comment **WORD**” card and a mock of the resource, only if that resource is real and will be fulfilled. Then the ByteCode logo + subscribe end (house rule).
9. Caption may open with the same comment keyword. Do not promise a DM toolkit that does not exist.

Script skeleton (do not present ByteCode as Claude, and do not copy their mascot):

> I don’t want [specific production failure], so before you ship, do this: [item 1], [item 2], … Comment [WORD] and the checklist is in the description. Then logo + subscribe.

### Recipe B — Numbered “Five things to remember”

A slower, chaptered version of A. Five lessons, 15–20s each, one 3D prop and one punchy takeaway line per chapter (`Otherwise, every fix is a guess.`). Hook must still be a problem or a big number-plus-noun, not a bare “Five”. 70–95s on IG/FB. Bio-link CTAs in this set performed worse than comment keywords.

### Recipe C — 3D “Let’s build…” walkthrough

One system, built step by step on camera (data centre, handshake, request path). 45–90s. Cuts are allowed here; they used ~1.5 hard cuts / 10s. Hook is “Let’s build [X]” in large type over the wide shot. Facts must be checkable. End on the completed system, then the logo. Do not use income claims.

### Recipe D — Fixed-hook scrolling topic list (the meme Waqas liked)

1. A high-contrast hook box is **fixed** in the upper safe area (their yellow box: ~684×198 px, y 300–497). The sentence is complete on frame 0 and readable at 180 px.
2. A long list of 40–100 specific technical topics scrolls up **inside** y 285–1635, not in the bottom 285 px.
3. Optional black-and-white talking-head or laptop plate behind. No voice. Music only. 45–60s. 0 hard cuts.
4. The length of the list is the joke. End on the logo + subscribe, not a mid-scroll cut-off.
5. Good when the audience should feel “I still have gaps” and share or screenshot a line.

---

## Checkable rules for the IG/FB Reels bot

House rules that still win if a new learning disagrees with them are marked **KEEP**. Conflicts are expanded in the next section.

1. **Hook at 0.00s.** The first spoken word (or, in Recipe D, the hook box) is on screen immediately. A hero object is ≥ 45% of frame width by 1.0s. Frame 0 must stay readable when scaled to 180 px wide.
2. **One typography system.** The current idea is the headline: 2–8 words, cap height 70–90 px (their measured range is 62–83 px), accent colour on the key term. Do not add a second caption track underneath.
3. **Checklist density.** Recipe A uses 20–35 checkable actions, 2–3s each, each with a unique prop, plus an `n / N` counter placed at x ≤ 940 and y ≤ 1635 (bottom-centre or lower-left, not the right rail).
4. **Motion, not empty holds.** Prefer continuous 3D / typography crossfades over hard cuts. Layout or hero typography must still change at least every 4s. Count those typography/prop changes as layout changes; do not rely on `ffmpeg scene>0.3` (most of these videos score 0 cuts and would be wrongly failed).
5. **Topic palette.** Each Reel gets a 3-colour palette (background, type, accent) and a light or dark stage. No two adjacent Reels may share both stage and accent. The centered icon-in-a-box card layout stays banned. A persistent 3D character or device is allowed if it is ours.
6. **Safe area, always.** All type, counters, hook boxes, and CTAs stay in x 40–940, y 285–1635 on 1080×1920. Scrolling lists may not sit below y 1635. Hook words may not start above y 285 (a few of their light-background titles overflowed by 11–23 px — do not copy that).
7. **IG/FB length.** Recipe A/B/C: 45–90s. Recipe D: 45–60s. This length is for Instagram and Facebook Reels only. **YouTube Shorts stay 35–55s.**
8. **End on the payoff, then our end card.** The last 3–5s show the completed list or a single clear instruction. After that, the animated ByteCode logo and subscribe button still play. A comment-keyword card may appear immediately before the logo, and only if the promised resource exists and will be fulfilled.
9. **Checkable facts only.** Every list item is a technical action or a fact that can be verified. No income promises. Legal and security checklists should carry a one-line “this is not legal/security advice” where relevant, as they did on the SAFE video.
10. **Voice and audio.** Voice (Recipes A–C) starts at 0.00s, 2.2–2.8 words/s on IG list videos, continuous over music/SFX, no dead gaps. Recipe D is music-only. Do not invent a voice hook for the meme format.
11. **Comment keywords are optional, not decorative.** Use “Comment WORD” only with a real, ready resource. Otherwise end on the payoff and the logo. In this set, dropping the keyword cut comments from thousands to tens.
12. **Do not copy their brand.** Do not use their orange invader mascot, their “Comment APP/VIBE/SAFE” exact words, or a script that pretends ByteCode is talking to Claude as a character unless the topic is genuinely about using that tool.

---

## Conflicts with existing house rules (flagged, not overridden)

| House rule | What they do | What we do |
|---|---|---|
| End with animated ByteCode logo + subscribe button | End on a “Comment WORD and I’ll DM the toolkit” card. No logo. | **KEEP the logo + subscribe.** A comment card may come *immediately before* it, never instead of it. |
| YouTube Shorts length 35–55s | Their checklists run 63–92s; the data-centre piece is 114s. | **Do not extend YouTube Shorts.** Apply 45–90s only to the IG/FB bot. |
| Layout must change every 4s (hold check) | Almost no hard cuts. The list still changes typography and props every 2–3s. | **KEEP the 4s gate**, but count typography/prop changes, not only `ffmpeg` scene cuts. Otherwise Recipe A would fail a hold scan with a false “held for 90s”. |
| Safe area x 40–940, y 285–1635 | Hook type sometimes starts 11–23 px above y 285. Progress pills sometimes pass x 940 by a few px. The meme list is entirely below y 1635. | **KEEP the safe area.** Move hook type down, counters inboard, and the scrolling list up into the safe rectangle. |
| One caption system; headlines ~74 px | They use only the hero headline, at 62–83 px cap height, and no bottom captions. | Compatible, and slightly larger type is fine. **Do not** add our usual bottom captions on top of Recipe A/D typography — that would become two systems. |
| Frame 0 readable at 180 px | “Claude!” + mascot, and the yellow meme box, pass. The bare word “Five” is weak. | **KEEP.** Reject hooks that are a single vague word on a dark field. |
| Topic-specific palette; no two adjacent videos alike | They do alternate dark and light, but two light pastel checklists can sit on consecutive days. | **KEEP** the stricter adjacent-video rule. |
| Centered icon-in-a-box is banned | They use 3D props, devices, and a mascot, not icon tiles. | Compatible. Do not regress to icon tiles when imitating a “list item”. |
| Only checkable facts | Mostly clean. The Features Reel claims you “could earn thousands of dollars a month.” | **KEEP.** Drop income claims. Keep their style of legal disclaimer on legal topics. |
| Voice 2.8–3.2 wps (YT Shorts) | Their lists run 2.16–2.83 wps. | Leave the YT range alone. On IG/FB list Reels, 2.2–2.8 wps is the observed range and is allowed because items are short. |

---

## Five ByteCode Reel ideas in these formats

1. **Recipe A (dark, performance/ops).** Hook: “I don’t want one deploy to take production down.” 25 items: health checks, graceful shutdown, migrations on a copy first, feature flags, rollback plan, secrets out of the image, and so on. Counter `n / 25`. Comment word only if a real “ship checklist” is ready; otherwise end on item 25 and the logo. Accent: amber. Related-topic: DevOps / ports.
2. **Recipe A (light, security).** Hook: “I don’t want a vibe-coded login to leak the database.” 27 items: hash + salt, HTTPS, HttpOnly/Secure/SameSite cookies, server-side authz, parameterized queries, rate limits, CSRF, secret rotation. Disclaimer: not a pentest. Accent: red/green (wrong vs fix). Related-topic: security.
3. **Recipe D (meme scroll).** Fixed yellow or ByteCode-coloured box: “Who’s gonna tell new devs about …”. 80–100 real backend, Linux, Git, and security terms scrolling inside the safe area, over a dark or black-and-white laptop plate, music only, 50–55s, logo at the end. This is the format Waqas already liked.
4. **Recipe B (numbered five).** “Five things that make a Git mistake permanent.” Hook must show the problem (a force-push, a rewritten main, a leaked `.env` in history), not the bare word “Five.” One takeaway line and one prop per chapter. ~80s on IG/FB. Accent: a new colour, not amber or red if those were just used.
5. **Recipe C (walkthrough).** “Let’s build an SSH login, step by step.” Client hello, host key, user key, signed session data including the session identifier, shell. Checkable facts only, 50–70s, end on the established session, then the logo. Dark stage, teal or green accent. Related-topic: Linux / SSH.

---

## Production measurements (for typography and layout)

- Canvas: 1080×1920. Safe area: x 40–940, y 285–1635.
- Hook word “Claude!”: cap height 62–69 px, y ~316–399, width ~294–312 px.
- Mid-list headline “Fix N+1 queries.”: cap height 83 px, width 606 px, y 315–397.
- Hero mascot: 51% width at 0s, 55% at 1s on the given Reel (39% on the lighter Vibe hook, with a product UI under it).
- CTA button “Comment APP”: ~710×90 px, y 1400–1489, x 202–911.
- Meme hook box: 684×198 px, x 198–881, y 300–497 (in safe area). Meme list: y 1842–1919 (out of safe area).
- Scene cuts at 0.3: 0 on all checklist, numbered-five, meme, and Features videos. 18 on the data-centre walkthrough, 4 on the Spline demo.
- Voice start: energy in the first 0.3s is high on every BreakingBreach video; the meme ramps music instead.
