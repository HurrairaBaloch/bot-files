# Reference Reels study — 15 Nov 2026 (PKT)

Study folder: `/workspace/research/ref_reels_2026-11-15/`
Combined 10-frame strip: `COMPARE.png`
Per-reel 16-frame sheets: `<shortcode>/sheet.png`
Higher-res stills: `<shortcode>/keyframes/`
Project copies: `/workspace/video_project/ai-yotube/01_references/instagram/17_…` through `24_…`

Topic ideas across **all 13** references (yesterday’s five + these eight) live in `/workspace/research/TOPIC_BANK.md`.

Waqas’s instruction stands: the current ByteCode look is already “too good.” These notes add **optional** representation styles only. Captions, themes, the Save/Share/Follow `@bytecodemedia` end-card, and the x 60–1020 safe area are unchanged.

## How the videos were collected

All eight given Reels downloaded with `yt-dlp --write-info-json --write-thumbnail` (no login). Nothing was blocked on the given URLs. Instagram info JSON has **no view counts**; likes and comments are the engagement proxy. Times are Asia/Karachi (PKT, UTC+5).

No extra channel scrape was requested this time. Profile listing is still blocked without login (same as 14 Nov).

---

## Per-reel notes

### 1. Dfn_xDwt0XH — How ZIP files work  (`17_`)

- URL: https://www.instagram.com/reel/Dfn_xDwt0XH/
- Handle: **@namitkumardev** (Namit Kumar, uploader_id `79651487166`)
- Uploaded: 12 Nov 2026, 07:36 PKT · 87.4 s · 1080×1920 · 60 fps
- 719 likes, 24 comments
- Caption: “Zip Files Working #interviewtips #systemdesign”

**What’s on screen.** Warm cream/peach paper field, almost no chrome. Hook is a giant “?” then a **1 GB vs 400 MB** size pair: “zip file 1 GB ko wapas 400 MB kaise ho jaati hai?” The meat is a character row `ABCABCABCABC`, a sliding window around a repeated span, then the span collapses to a pointer chip `ABC + (3, 9)` (LZ77). A compact dictionary and a “missing characters reconstruct” step; a lone “O” makes the point that the original data is not lost. Close: “Simple” with a green check vs a Huffman card with a red mark — lossless first, then the contrast.

**Style takeaway.** Algorithm as a **string window + pointer**, plus a before/after size pair. Light paper typography (we already have `theme: "paper"`). Interview-adjacent “how does this everyday file format work?”

### 2. DftOsaWsrmC — Four “secret” GitHub repos  (`18_`)

- URL: https://www.instagram.com/reel/DftOsaWsrmC/
- Handle: **@codewithlemon1** (Code With Lemon, uploader_id `64338205612`)
- Uploaded: 14 Nov 2026, 08:23 PKT · 46.8 s · 1080×1920 · 30 fps
- 228 likes, 153 comments
- Caption: follow, comment “Video”, link in DM. Tags: #claude #repo #links #antigravity #voice

**What’s on screen.** Peach field, the creator’s face pinned in the corner. Hook: “Ye *chhupi hui* GitHub repos” + a “4 SECRET” lock card. Then a numbered tool parade (#1 Bang Motion, Vox Explainer, Huashu Art Motion, Claude Drawing) as tilted poster/UI cards. Close: face in a ring, “Follow @CodeWithLemon”, Following button.

**Style takeaway.** Topic angle (a short list of hidden tools) is useful. The talking-head + screenshot-carousel is **not** a ByteCode device — we stay motion-graphics, no face. Comment-keyword CTA already exists (`CtaScene`). No new component.

### 3. DdY10CMEZ1X — What is a DDoS attack?  (`19_`)

- URL: https://www.instagram.com/reel/DdY10CMEZ1X/
- Handle: **@kodekloud** (KodeKloud | DevOps Learning Platform, uploader_id `23282220284`)
- Uploaded: 17 Sep 2026, 17:18 PKT · 104.6 s · 1080×1920 · 30 fps
- 23,550 likes, 71 comments
- Caption: DoS vs DDoS, why blocking one IP isn’t enough, “Could a firewall alone stop a DDoS, or do you need Cloudflare?”

**What’s on screen.** Dark, persistence of one canvas. Fan of clients into one “ONLINE STORE” server; a **capacity bar** fills from teal to red and the title flips to **SERVER OVERLOADED**. Then the same bar as a single-source DoS (one laptop, easy to block) vs a **world map** of many sources (DDoS). A SYN-packet heatmap fills cell by cell. Close: a Cloudflare-coloured shield in front of the map. “DDoS PROTECTION.”

**Style takeaway.** Many-to-one flood + a bar that can go past capacity. Distinct from `DualActorRace` (two users, one stock item). New component: `FloodOverload`.

### 4. DfeGi1ghjXG — How China’s Great Firewall works  (`20_`)

- URL: https://www.instagram.com/reel/DfeGi1ghjXG/
- Handle: **@app.engineering** (App Engineering, uploader_id `60528431535`)
- Uploaded: 8 Nov 2026, 11:23 PKT · 85.6 s · 1080×1920 · 30 fps
- 13,935 likes, 191 comments
- Caption: “How China’s great Firewall works?”

**What’s on screen.** Dark teal isometric city of phones and servers, cyan beams for connections. Hook: in China, Google / YouTube / Instagram / WhatsApp. A Beijing phone joins Wi-Fi; Instagram won’t refresh. Title slam: “Great Firewall.” Beams hit an **inspection** box; some are dropped, some pass by address. Homegrown replacements (WeChat, Weibo, Douyin) light up as the bypass; TikTok itself is a different app, on a “separate Internet.” Close: a Friend-in-China phone card.

**Style takeaway.** The full isometric city is too heavy to copy as a default. The reusable device is a **gate on a path**: pass / block / bypass. New component: `FilterGate`. Don’t build a political explainer; use the device for WAF, DNS filtering, API gateways, allow-lists.

### 5. DfE_gkKJakB — Motion-design self-promo  (`21_`)

- URL: https://www.instagram.com/reel/DfE_gkKJakB/
- Handle: **@divyansh.fx_** (Divyansh | Motion Designer, uploader_id `58396043042`)
- Uploaded: 29 Oct 2026, 17:26 PKT · 26.7 s · 1080×1920 · 60 fps
- 3 likes, 62 comments (like count looks unreliable)
- Caption: “Less revealed. More anticipated.” / DM for motion design work.

**What’s on screen.** White/gold editorial typography, photography, a signpost (“Same Narrative / New Narrative”), “Build curiosity,” “Let people wonder.” A self-promo showreel, not a CS explainer.

**Style takeaway.** Pacing and kinetic type are pretty, but adopting this look would pull ByteCode off its current (already “perfect”) language. **No new component.** Noted only as craft reference.

### 6. DePIBZHsWId — OSI 7 layers, one photo  (`22_`)

- URL: https://www.instagram.com/reel/DePIBZHsWId/
- Handle: **@_devoops** (Devoops, uploader_id `25542012387`) — same channel as yesterday’s 7 levels of DevOps
- Uploaded: 8 Oct 2026, 19:16 PKT · 149.1 s · 1080×1920 · 30 fps
- 30,627 likes, 177 comments — the engagement peak of this batch
- Caption: Lena sends a cat photo; in one second it crosses seven layers; encapsulation; “when the photo never arrives, the layers tell you where to look.”

**What’s on screen.** Persistent isometric stack of slabs. A phone + the cat photo ride down: Application 7 → Presentation 6 (compress/lock) → Session 5 → Transport 4 (cut into numbered pieces, TCP vs UDP) → Network 3 (IP) → Data link 2 (MAC, next hop) → Physical 1 (radio, copper, fibre under the ocean to Tokyo). Then “WHEN IT BREAKS”: a red phone, and the stack with the failing layer lit. Recap of all seven, DEVOOPS logo, Save/Share/Follow.

**Style takeaway.** We already talk about “isometric stacked layers” in the style guide, but there was no reusable component. `LevelMetric` is a dashboard/level *rail*, not a payload travelling through a stack. New component: `LayerStack`. 149 s is long for a daily Reel — keep the device, keep our usual 35–60 s.

### 7. Dd88ILaDC_e — Designing a load balancer  (`23_`)

- URL: https://www.instagram.com/reel/Dd88ILaDC_e/
- Handle: **@kodekloud** (same as the DDoS Reel)
- Uploaded: 1 Oct 2026, 17:47 PKT · 170.7 s · 1080×1920 · 30 fps — longest in the set
- 8,328 likes, 46 comments
- Caption: round robin vs least connections, passive vs active health checks, NGINX defaults, “Round robin or least connections for your setup?”

**What’s on screen.** One persistent board. Clients along the top, a **LOAD BALANCER** node, four servers A B C D. Round-robin pointer walks a list `[A, B, C, D]`; request dots stack in each column; one server hangs on a slow payment and the counts go uneven. Title flips to **LEAST CONNECTIONS** and the next request goes to the emptiest column. Then a server marked **DOWN** (red zigzag), active health checks, NGINX config snippet, a “slow start” rebuild of the counts. Close: the four columns healthy again.

**Style takeaway.** One dispatcher, many backends — not two actors fighting over one item. New component: `LoadBalancerBoard`. Trim the 171 s runtime if we use it.

### 8. Dd6U-v6MMiY — How Qwen / a small model is trained  (`24_`)

- URL: https://www.instagram.com/reel/Dd6U-v6MMiY/
- Handle: **@speedy_devv** (speedy_devv, uploader_id `75209581759`)
- Uploaded: 30 Sep 2026, 17:25 PKT · 110.7 s · 1080×1920 · 30 fps
- 14,690 likes, 245 comments
- Caption: “Video edited by myself, DM me ‘Visual’ to get the link” (no topic line)

**What’s on screen.** Mixed light and dark. Hook: a starburst, then a news-like card about Alibaba collecting data, Claude vs Qwen logos, a training UI (“the model cuts,” “it multiplies those,” Qwen3 0.6B). A teacher/student beat (“During training, the teacher’s answer”). A 3D block of “the numbers in between,” a lock on weights, “closest thing,” “it can learn,” a transfer-to-useful-apps card. Close: follow profile.

**Style takeaway.** Topic (how a small LLM is trained / distilled) is a strong AI-systems idea for ByteCode. Visuals lean on UI screenshots and a number matrix; we already have code cards and `WrongRightSplit`. A full tensor-field component would be a one-off. **No new component** this round; use existing cards + `TitleSlam` / `InterviewHook` if we make a training Reel.

---

## What’s already covered (don’t redo)

From `src/shared/styles.tsx` (14 Nov) and the kit: `InterviewHook`, `TitleSlam`, `DualActorRace`, `WrongRightSplit`, `LevelMetric`, `TradeoffSlider`, `StatTiles`, `InterviewSayThis`, plus `Headline`, `RecapRows`, `RealCards`, `CtaScene`. Ease-out, never `scale(0)`, enter from 0.94. The `paper` theme already covers cream typography like @namitkumardev and @codewithlemon1.

## New style recipes (only the genuinely new ones)

All added to the same file: `04_projects/remotion-studio/src/shared/styles.tsx`.
Demo composition: `StyleDemos15` in `src/videos/style-demos/Video.tsx` (the original `StyleDemos` of eight shots is unchanged).
Renders: `/workspace/research/ref_reels_2026-11-15/demos/` — `style-demos.mp4` (15 s), clips `09_LayerStack.mp4` … `13_WindowEncode.mp4`, sheet `DEMOS_SHEET.png`.

```ts
import { LayerStack, LoadBalancerBoard, FloodOverload, FilterGate, WindowEncode } from "../../shared/styles";
```

Existing Reels import nothing from this file. Pick one new device per Reel, two at most.

1. **Layer stack / encapsulation** — `LayerStack`  
   Labeled slabs; a payload rides down (or a broken layer lights up red). OSI, compiler passes, request middleware, storage engines.

2. **Load-balancer board** — `LoadBalancerBoard`  
   Dispatcher + backends A/B/C/D, connection dots, health (`up` / `slow` / `down`), an algorithm title (round robin vs least connections).

3. **Traffic flood + overload bar** — `FloodOverload`  
   Many clients, a capacity bar that can go past 1, title flips to SERVER OVERLOADED, the box becomes TIMEOUT. DDoS, thundering herd, rate limits, cache stampedes.

4. **Inspection gate** — `FilterGate`  
   A source, a gate, destinations marked PASS or BLOCKED, optional bypass label. WAF, API gateway, DNS filter, allow-lists — not a political documentary.

5. **Sliding-window encode** — `WindowEncode`  
   A token row, a later span is boxed and replaced by a pointer chip, optional before/after sizes. ZIP/LZ77, dedup, rolling hashes, string algorithms.

Not built, on purpose: talking-head tool listicles, luxury editorial typography, a full isometric city, a 3D weight-tensor.

Motion still follows the house rule: ease-out, scale from 0.94, fade, safe x 60–1020.

Preview:

```bash
cd /workspace/video_project/ai-yotube/04_projects/remotion-studio
npx remotion render src/index.ts StyleDemos15 /tmp/style-demos-15.mp4 --concurrency 3
```

---

## Files touched

Backups (timestamp `20261115_0012`):

- `04_projects/remotion-studio/src/Root.tsx.bak_20261115_0012`
- `04_projects/remotion-studio/src/shared/styles.tsx.bak_20261115_0012`
- `04_projects/remotion-studio/src/videos/style-demos/Video.tsx.bak_20261115_0012`
- `01_references/instagram/urls.txt.bak_20261115_0012`
- `01_references/README.md.bak_20261115_0012`

Added or appended, without changing existing Reels:

- Five new exports in `src/shared/styles.tsx`
- `StyleDemos15` in `src/videos/style-demos/Video.tsx`; original `StyleDemos` duration unchanged
- `Root.tsx` registers `StyleDemos15` only as an extra composition
- `01_references/instagram/17_*` … `24_*` and eight URLs appended to `urls.txt`
- `01_references/README.md` — count updated to 24

**Not touched:** `ui.tsx`, `brand.ts`, `Kit.tsx`, `VideoShell.tsx`, any existing `src/videos/<topic>/` Reel.

`npx tsc --noEmit` in `remotion-studio`: **clean (exit 0).**


---

## Later the same night — @doagenticly (DfL_i9Nz-y5)

Waqas sent one more Reel after this study. Notes, animation breakdown, and four new optional templates (`DropGraph`, `StampSlam`, `AccentFlash`, `FilmStrip`) are in `/workspace/research/ref_reels_2026-11-15b/LEARNINGS.md`. Project copy: `01_references/instagram/25_DfL_i9Nz-y5`. Topic-bank rows were added to `/workspace/research/TOPIC_BANK.md`. The current ByteCode look is still unchanged.
