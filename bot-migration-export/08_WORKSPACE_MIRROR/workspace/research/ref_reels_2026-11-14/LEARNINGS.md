# Reference Reels study — 14 Nov 2026 (PKT)

Study folder: `/workspace/research/ref_reels_2026-11-14/`
Combined 10-frame strip: `COMPARE.png`
Per-reel 16-frame sheets: `<shortcode>/sheet.png`
Higher-res narrative stills: `<shortcode>/keyframes/`
Project copies: `/workspace/video_project/ai-yotube/01_references/instagram/12_…` through `16_…`

Waqas’s instruction: the current ByteCode look is already “perfect / too good.” These notes add **more optional representation styles and topic angles**. They do **not** replace captions, themes, the Save/Share/Follow `@bytecodemedia` end-card, or the x 60–1020 safe area.

## How the videos were collected

All five given Reels downloaded with `yt-dlp --write-info-json --write-thumbnail` (no login). Instagram info JSON has **no view counts**; likes and comments are the engagement proxy. Times below are Asia/Karachi (PKT, UTC+5).

### Channel listing — blocked without login

Waqas asked specifically to look at the channel behind reel 5 (`DewUkjOJsL0`, **@sys.design.101**) and, if feasible, the others: recent Reels, captions, topic mix, and presentation style.

What was tried, all without cookies or stolen sessions:

1. `yt-dlp` on `https://www.instagram.com/sys.design.101/` — extractor is marked **broken** and fails: “Unable to extract data.”
2. `yt-dlp` on `https://www.instagram.com/sys.design.101/reels/` — unsupported URL.
3. Public curl of the Reel page, the `/embed/` page, and the profile page — Instagram returns a JS shell with SSR disabled (`fail_ssr_disabled`). No “more from this user” grid, no shortcodes, no captions list.
4. `__a=1&__d=dis` — HTTP 404, not-logged-in page.
5. Public mirrors (imginn, picuki/tikvib, greatfon, dumpor.io, Threads, a few other viewers) — Cloudflare “just a moment” bot wall, or an empty profile shell that itself asks for a human check. No Reel list in the HTML.

So: **no additional @sys.design.101 (or other) Reels could be listed or downloaded.** Topic-pattern notes for that channel are inferred from the one given Reel, its caption, on-screen typography, and comments in the info JSON. If a logged-in export of the profile grid is provided later, this study can be extended.

---

## Per-reel notes

### 1. Dfrt7K9hlZK — Oracle always-free tier  (`12_`)

- URL: https://www.instagram.com/reel/Dfrt7K9hlZK/
- Handle: **@techbase.io** (TechBase, uploader_id `19177773890`)
- Uploaded: 13 Nov 2026, 18:18 PKT · 57.0 s · 1440×2560 · 30 fps
- Engagement in info.json: 3 likes, 840 comments (the like figure looks unreliable next to the comment count)
- Caption: none in the metadata

**What’s on screen.** Dark charcoal with terracotta/cream tiles. Hindi/Hinglish headline, English keyword in the accent colour (“Bada *server*”, “Do chhote *server*”). Hook is a **stat triad**: three cream tiles `3 SERVER` / `2 DATABASE` / `10 TB BANDWIDTH`, then a wide terracotta slam badge “BILKUL FREE.” Later: two rounded server cards (Websites / Bots, “24/7 host”), two 20 GB database cylinders, a 10 TB gauge, a 24/7 phone UI, a one-line caveat (“Bas ek baat dhyan rakhna”), and a CTA “Comment mein ‘server’ likho” with a Setup-guide card. Background quietly alternates cream wash and dark.

**Style takeaway.** Lead with three hard numbers and a badge, not a paragraph. Alternate light tiles on a dark field. CTA is a **keyword to comment**, not only Save/Share/Follow.

### 2. Dfsw3CjsvwG — Three ways to make money with Claude video  (`13_`)

- URL: https://www.instagram.com/reel/Dfsw3CjsvwG/
- Handle: **@reelfactory.dev** (ReelFactory | AI Marketing, uploader_id `31896925958`)
- Uploaded: 14 Nov 2026, 04:28 PKT · 61.8 s · 1080×1920 · 30 fps
- 153 likes, 99 comments
- Caption hook: “Comment APP and I’ll send you my setup…” then three business angles (SaaS lead-magnets, build an audience, run a content agency).

**What’s on screen.** Completely different from our dark neon look: **white graph-paper**, thin blue/coral line-art, lots of air. Metaphor icons do the talking — a Claude starburst, a magnet pulling people, a 10× growth chart, a shop-front, a grid of phones, headphones plugged into the starburst, and a message bubble “APP.” Type is small, mid-weight, almost editorial.

**Style takeaway.** Useful as an optional *light / metaphor* register (we already have a `paper` theme). Do **not** make this the ByteCode default. The motion idea worth stealing is “one simple icon does the job of a paragraph.”

### 3. Dfts9p6yn6U — How fingerprint unlock works  (`14_`)

- URL: https://www.instagram.com/reel/Dfts9p6yn6U/
- Handle: **@engineeringwithmohit** (Engineering With Mohit, uploader_id `58224068655`)
- Uploaded: 14 Nov 2026, 12:49 PKT · 97.2 s · 1080×1920 · 30 fps
- 66 likes, 1 comment
- Caption is a full 5-stage pipeline (Capture → Cleanup/Thinning → Minutiae → Matching → Security / Secure Enclave), written in Hinglish, ending with a ready-made English interview paragraph and “Save karlo / Follow @engineeringwithmohit.”

**What’s on screen.** Dark purple, star-field, a **named stage rail** across the top (HOOK · CAPTURE · CLEANUP · MINUTIAE · MATCH · SECURE · ANSWER) plus a handle pill. Hook is typographic: “? INTERVIEW QUESTION” then “Fingerprint unlock ka *poora pipeline* samjhao,” with a particle fingerprint. Then giant stage titles (“01 CAPTURE”, “THINNING”), a capacitor grid becoming a print, minutiae points, a **threshold slider** (false accept vs false reject) with a lock, a Secure Enclave/TEE card, and a bilingual recap: English “say this” script + a 5-item checklist.

**Style takeaway.** Interview-question hook; the concept is *drawn* (not just boxed); a slider for any two-sided trade-off; close on a memorisable interview script.

### 4. DezcE_BMmrJ — The 7 levels of DevOps  (`15_`)

- URL: https://www.instagram.com/reel/DezcE_BMmrJ/
- Handle: **@_devoops** (Devoops, uploader_id `25542012387`)
- Uploaded: 22 Oct 2026, 21:44 PKT · 128.0 s · 1080×1920 · 30 fps
- 19,929 likes, 87 comments — the clear engagement outlier of this set
- Caption: seven levels, each “fixes a problem the last one can’t” (Git → CI/CD → Docker → Terraform → Kubernetes → Metrics → Error budgets). Ends “Which level are you on?”

**What’s on screen.** Dark teal dashboard language. Persistent `LEVEL n / 7` plus a row of level icons. Each level is a **mini product UI**, not a bullet: a Git graph, a CI Actions panel, a laptop vs a server, Terraform/code, a Kubernetes replica counter, a CPU chart against a “normal” band, then a hero **99.9% / 100%** metric and an error-budget bar that drains to `0:00` and slams **FREEZE**. A small square mascot sits on a shelf labelled with the level name. End-card: all seven chips + Save / Share / Follow + a DEVOOPS logo.

**Style takeaway.** Numbered levels we already use; what’s new is the *dashboard widget* per level and the typographic metric + draining budget. Length (128 s) is long for our daily Reel — keep the device, keep our usual 35–60 s runtime.

### 5. DewUkjOJsL0 — Race condition vs atomic update  (`16_`)  ★ channel Waqas flagged

- URL: https://www.instagram.com/reel/DewUkjOJsL0/
- Handle: **@sys.design.101** (System Design 101, uploader_id `62285858272`)
- Uploaded: 21 Oct 2026, 16:40 PKT · 58.6 s · 1080×1920 · 30 fps
- 10,506 likes, 51 comments
- Caption spine (Hinglish): everyday hook (“1 iPhone. 2 log. Same second. Order kisko milega?” + Big Billion Days) → ❌ 15 LPA answer (check, then order → two orders for one phone = **Race Condition**) → ✅ 45 LPA answer (**Atomic Update**, the SQL `UPDATE … WHERE stock > 0`) → “Interview mein bolo: …” one-liner → Save / share with the friend who still writes `if (stock > 0)`.

**What’s on screen.** Series chrome: `ALGO REELS` + `SYSTEM DESIGN · 04` + a segment bar. Opens on a chat-like “INTERVIEWER NE POOCHA” bubble. Then a full-bleed typographic slam, first **ATOMIC UPDATE** (green, lock icon), later **RACE CONDITION** (red, lightning, “CLASSIC INTERVIEW PROBLEM”) over dimmed phones. The meat is a **two-actor race**: Aman and Riya as phone cards, both “Buy Now,” dashed lines into one database cylinder `stock: 1`, a “slow-motion replay” clock, then the failure (“1 iPhone = 2 orders”). Solution is a code card (“45 LPA ANSWER · 1 ATOMIC QUERY”) and a replay where one booking confirms and the other is sold out. Close: an “INTERVIEW TIP” glass card — two ticks and a queue of dots — “Interview mein bas ye bolo.”

**Style takeaway (highest value for ByteCode).** Everyday scene + junior vs senior answer + name the concept with a slam + two users / one resource + the actual one-line fix + a sentence the viewer can repeat in an interview. ~59 s, which already matches our length.

---

## Channel topic patterns

### @sys.design.101 (from the one Reel we could get)

Because the profile could not be listed, this is a pattern read from *this* video, not a catalogue of the whole channel.

They pick **system-design interview classics**, but never start with the textbook name. The recipe:

1. A concrete, usually Indian, high-stakes moment (a flash sale, two people, one unit of stock).
2. A sharp hook question (“order kisko milega?”).
3. The **wrong answer first**, labelled as what a 15 LPA / junior candidate would say, shown failing.
4. The concept name slammed as a poster (RACE CONDITION / ATOMIC UPDATE).
5. The **45 LPA / senior** fix, as real code or one SQL line, then a correct replay of the same two actors.
6. A 15-second “say this in the interview” card the viewer can screenshot.
7. Caption repeats the same spine and invites a share to “the friend who still writes the naive code.”

Topic types that fit this mould: concurrency, consistency, idempotency, locking, queues under load, “why the obvious if-statement is wrong.” Not tool round-ups, not “7 VS Code extensions,” not career pep talks.

On-screen language can be Hinglish; ByteCode should keep **English** narration (AndrewNeural +8%) and only borrow the *structure* and the diagrams.

### The other four, in brief

- **@engineeringwithmohit** — “how does this everyday tech actually work, as a pipeline you can recap in an interview?” (biometrics, sensors, infra you already touch on your phone). Same interview-script close.
- **@_devoops** — “N levels of X, each level fixes the previous level’s leftover problem.” DevOps / SRE tools as dashboards. The 7-level ladder is a format, not only a DevOps idea (7 levels of caching, 7 levels of auth, etc.).
- **@techbase.io** — practical “you can have this for free / this is the catch” resource explainers. Number-led. Comment-keyword CTA.
- **@reelfactory.dev** — creator-business / tool marketing, not a CS syllabus. Steal metaphors and whitespace, not the topics.

---

## What’s already in our house style (don’t redo)

From `/workspace/research/channel_study_2026-11-11/LEARNINGS.md`, `/workspace/research/animate_skills_2026-11-13/FINDINGS.md`, and the current Remotion kit:

- Dark field, one accent per Reel, word-synced caption pills, `@bytecodemedia` Save/Share/Follow close.
- Headline + kicker, recap rows, production-code cards, comment-to-unlock CTA (`Kit.tsx`: `Headline`, `RecapRows`, `RealCards`, `CtaScene`).
- Ease-out entrances, never `scale(0)`, enter from ~0.94 + fade.
- Numbered steps / levels as a script device (already in the style guide).
- A light `paper` theme already exists in `brand.ts` for calm/editorial topics.

Only **new** representation devices were turned into components.

---

## New style recipes and the components that implement them

All live in `/workspace/video_project/ai-yotube/04_projects/remotion-studio/src/shared/styles.tsx`.
Demo composition: `StyleDemos` (registered in `Root.tsx`, **not** in the main `videos` registry, no voice-over).
Renders: `/workspace/research/ref_reels_2026-11-14/demos/` (combined `style-demos.mp4` 24 s, plus `01_…`–`08_…` 3 s clips, contact sheet `DEMOS_SHEET.png`).

Use from a future Reel’s scene file:

```ts
import { TitleSlam, DualActorRace, WrongRightSplit } from "../../shared/styles";
```

Pass word-timed `phase` / `value` props when you have a timeline; if you omit them, each component plays a short built-in animation (what the demos use). Existing videos import nothing from this file.

The five to reach for first:

1. **Interview-question hook** — `InterviewHook`  
   Small “? INTERVIEW QUESTION” kicker, then the question with one serif-italic accent phrase. Use in the first 3–5 s.

2. **Concept title slam** — `TitleSlam`  
   Huge two-line name, red / green / accent glow, a mono sub (“CLASSIC INTERVIEW PROBLEM”). Slam the *wrong* concept when it fails, the *right* one when you reveal the fix.

3. **Two actors, one resource** — `DualActorRace`  
   Two named cards, a shared cylinder, a conflict banner (“1 seat · 2 bookings”) or a resolved replay. The signature device of @sys.design.101.

4. **Junior vs senior answer** — `WrongRightSplit`  
   A red “check, then write” card, then a green “one atomic query” card with syntax-coloured lines. Maps to the 15 LPA / 45 LPA frame without needing those salary numbers (we can say Junior / Senior).

5. **Level rail + hero metric** — `LevelMetric`  
   `LEVEL n / m` chips, a giant 99.9%-style number, a budget bar that can drain to a FREEZE badge. Use for SLA, error budgets, load, or any “the number is the point” beat.

Also in the same file, for when the script needs them:

6. **Trade-off slider** — `TradeoffSlider` (false accept vs false reject, consistency vs latency, etc.).
7. **Stat triad + slam badge** — `StatTiles` (three numbers, then a “FAST” / “FREE” / “O(1)” badge).
8. **“Say this in the interview” card** — `InterviewSayThis` (screenshotable close; pair with, don’t replace, the existing Save/Share/Follow outro).

Not built as a component, on purpose: @reelfactory.dev’s white graph-paper / line-art look. We already have `theme: "paper"`. Keep it optional; don’t migrate the channel onto a light grid.

Motion in every new component follows the existing rule: ease-out, scale from 0.94, fade, safe x 60–1020.

---

## 16 topic ideas in this vein for ByteCode

Keep our usual CS/system-design beat. Frame each like @sys.design.101: everyday scene → naive answer fails → named concept slam → one-line fix → interview sentence. Do not copy their iPhone / Big Billion Days example.

1. **Idempotent payments** — double-tap Pay, two charges. Fix: idempotency key.
2. **Optimistic locking** — two tabs edit the same profile; last write wins. Fix: version column.
3. **Dirty read** — teller A reads a balance teller B is mid-update. Fix: isolation level.
4. **Unique constraint vs check-then-insert** — two users grab the same username.
5. **Deadlock** — transfer A→B and B→A at the same second.
6. **At-least-once delivery** — the SMS / webhook is sent twice. Fix: exactly-once / inbox table.
7. **Outbox pattern** — order is saved, the “charge card” event never leaves the box.
8. **Cache stampede** — sale opens, every request misses, the DB falls over.
9. **Thundering herd** — the app comes back after a blip and every client retries together.
10. **Split-brain / fencing token** — two workers both think they are the leader and process the same job.
11. **Lost update on seats / tickets** — same DualActorRace device, a concert seat instead of stock.
12. **Offset pagination glitch** — items vanish while you scroll a feed. Fix: cursor pagination.
13. **Read-your-own-writes** — you post, pull-to-refresh, the post isn’t there (replica lag).
14. **Circuit breaker** — checkout while the restaurant API is dead; fail fast vs hang.
15. **Compare-and-swap vs mutex** — “just put a lock on it” vs a single atomic compare.
16. **Lease expiry** — a worker dies holding a lock; who is allowed to take over, and how do you stop the ghost worker?

Format variants, not new topics: a **7 levels of caching** (or auth, or reliability) Reel using `LevelMetric`; a **how HTTPS / UPI / a message actually travels** pipeline Reel using `InterviewHook` + stage titles + `InterviewSayThis`; a **three numbers that matter** hook using `StatTiles` (e.g. load factor, hit rate, p99).

---

## How to use this in a build

- Pick one device per Reel, two at most (hook + one diagram). Don’t stack TitleSlam, DualActorRace, StatTiles, and LevelMetric in the same 45 s video.
- Keep `ui.tsx` captions, `VideoShell`, themes, and the existing outro as they are.
- Drive `DualActorRace`’s `phase` (`idle` | `checking` | `conflict` | `resolved`) and `TradeoffSlider`’s `value` from word timings in that video’s `timeline.ts`.
- Preview the templates with:

```bash
cd /workspace/video_project/ai-yotube/04_projects/remotion-studio
npx remotion render src/index.ts StyleDemos /tmp/style-demos.mp4 --concurrency 3
```

---

## Files touched

Backups (same timestamp `20261114_2209`):

- `04_projects/remotion-studio/src/Root.tsx.bak_20261114_2209`
- `01_references/instagram/urls.txt.bak_20261114_2209`
- `01_references/README.md.bak_20261114_2209`

Added, not modifying existing videos:

- `04_projects/remotion-studio/src/shared/styles.tsx` — the optional templates
- `04_projects/remotion-studio/src/videos/style-demos/Video.tsx` — silent 24 s demo composition
- `Root.tsx` — registers composition `StyleDemos` only; the `videos.map` loop is unchanged
- `01_references/instagram/12_*` … `16_*` plus five URLs appended to `urls.txt`
- `01_references/README.md` — count updated to 16, with a short addition note

**Not touched:** `ui.tsx`, `brand.ts`, `Kit.tsx`, `VideoShell.tsx`, any existing `src/videos/<topic>/` Reel.

`npx tsc --noEmit` in `remotion-studio`: **clean (exit 0).**
