# Reference Reels study, 10 Nov 2026

**Goal:** work out what makes these reference Reels and Shorts look high quality, so ByteCode's one-a-day YouTube Short can match them. Instagram and Facebook are paused.

**Method:**
- I downloaded every file with yt-dlp. The Instagram files came down anonymously, with no cookies.
- I took 1 frame per second (`frames/<id>/`), plus scene-change frames (`scenes/<id>/`) and a full-res frame 0.
- Each video has a contact sheet at `sheets/<id>_sheet.jpg` and keyframe strips at `strips/`.
- Transcripts come from faster-whisper small.en with word timestamps (`transcripts/`). YouTube captions hit HTTP 429.
- I also measured beats, the hold scan, content fill, caption and text placement, and audio (`metrics/`).

I treated our approved #72 (`9ce2137c…`, terminal) and #73 (`c2815b4f…`, quiz) the same way, as `ours72` and `ours73` (symlinks to `shorts_queue/7x-*/reel.mp4`).

> Do not copy anyone's logo, watermark, script, or art. The point is to copy the *craft rules* below.

---

## 0. The files

| key | source | who | posted | length | fps | engagement at download |
|---|---|---|---|---|---|---|
| ig_DfUdU6fset_ | instagram.com/reel/DfUdU6fset_ | s4.codes (Asfar Ali) | 4 Nov 2026 | 138.0s | 60 | 5,271 likes, 90 comments |
| ig_DfbpMf_KPQv | instagram.com/reel/DfbpMf_KPQv | DevTrace @devtracez | 7 Nov 2026 | 136.4s | 30 | 131 likes, 19 comments |
| ig_DfaMjLtzbO7 | instagram.com/reel/DfaMjLtzbO7 | therefundapp ("Trim", an app promo) | 6 Nov 2026 | 30.1s | 60 | 550 likes, 423 comments (comment-keyword CTA) |
| cxb_RHZZKfprsdk | youtube.com/shorts/RHZZKfprsdk | Cloud X Berry: What Exactly is Agentic Harness? | 28 Sep 2026 | 37.1s | 60 | 2,062 views |
| cxb_NTTiQPWZyGo | youtube.com/shorts/NTTiQPWZyGo | Cloud X Berry: Jev Explained in Plain English | 27 Sep 2026 | 50.9s | 60 | 2,715 views |
| cxb_igSntN7qHBs | youtube.com/shorts/igSntN7qHBs | Cloud X Berry: LangGraph Explained in 60 Seconds | 21 Aug 2026 | 57.1s | 60 | 1,402 views |
| cxb_exnQoXafISc | youtube.com/shorts/exnQoXafISc | Cloud X Berry: Kimi AI beats Claude AI | 20 Aug 2026 | 42.9s | 60 | 1,157 views |
| cxb_o6jMTKO23KM | youtube.com/shorts/o6jMTKO23KM | Cloud X Berry: NGINX Explained in Plain English | 20 Aug 2026 | 42.9s | 60 | 4,097 views |
| ours72 | shorts_queue/72-remotion-ssh-public-key-login | ByteCode #72 SSH (terminal) | not uploaded | 40.7s | 60 | – |
| ours73 | shorts_queue/73-remotion-json-vs-jsonl | ByteCode #73 JSON vs JSONL (quiz) | not uploaded | 34.5s | 60 | – |

The Cloud X Berry channel is `@TheCloudXBerry` (UCa4bTXWVuhtMJh6bQXAK38A). Its 5 newest items on the Shorts tab are the five above. The channel has posted no newer Shorts since 28 Sep. These Shorts get 1–4k views each, so treat Cloud X Berry as a *craft* reference, not proof of views.

## 1. Measurements

| video | words/s (speech span) | first word at | silence in gaps | max static hold (official mpdecimate crop) | new-visual beats per 10s* | frame 0 mean luma | headline text height |
|---|---|---|---|---|---|---|---|
| CXB Harness | 3.01 | 0.00s | 5.9s / 37s | 1.20s | 2.2 | 0.1 (black) | ~74px line, y 130–204 |
| CXB Jev | 2.95 | 0.00s | 3.1s / 51s | 1.22s | 6.3 | 3.5 (black) | none early, big emblem |
| CXB LangGraph | 3.40 | 0.00s | 5.4s / 57s | 1.22s | 3.7 | 2.6 (headline only) | ~60px, y 102–148 |
| CXB Kimi | 3.28 | 0.00s | 3.0s / 43s | 0.97s | 4.2 | 12 (logo only) | – (object-only) |
| CXB NGINX | 2.90 | 0.00s | 8.4s / 43s | 1.23s | 4.9 | 0.2 (black) | – (object-only) |
| s4.codes LSP | 2.88 | 0.00s | 20.5s / 138s | 2.03s | 1.7 | 38 (one tile + 1 code line) | bottom subtitle ~46px, y 1484–1530 |
| DevTrace JWT | 2.86 | 0.00s | 19.2s / 136s | 1.97s | 1.2 (dark, under-counted) | 14 (near black) | 3-line paragraph ~44px, y 206–309 |
| Trim | 2.56 | 0.00s | 7.0s / 30s | 0.38s | 5.3 | 145 (word + phone) | 90–110px kinetic type, y 299–477 |
| **ours72** | **2.29** | 0.00s | **8.5s / 41s** | 0.98s | **1.5** | 21 | top ~46px y 343–389, plus bottom word chips |
| **ours73** | **2.55** | 0.00s | 4.8s / 34s | 0.88s | **1.8** | 208 (pastel) | top ~46px, plus bottom word chips |

\*A "new-visual beat" is a 1-second step in which more than 6% of pixels change by more than 30 levels (`metrics/beats.txt`). This is a proxy for "the picture is now a different picture". It undercounts very dark videos (DevTrace, s4).

**Manual layout count from the contact sheets.** I counted distinct compositions, where a new hero object, a new layout, or a new background counts as one:

| video | compositions | rate |
|---|---|---|
| CXB NGINX | ~14 in 43s | ~3.3 per 10s |
| CXB Harness | 8 in 37s | |
| CXB Jev | ~13 in 51s | |
| s4 | ~11 in 138s | the diagram rebuilds instead of being replaced |
| DevTrace | ~12 chapters in 136s | each chapter is 8–12s with 3–5 internal object swaps |
| **ours72** | **4 in 41s** | the terminal composition holds from 0–27s; only lines append and word chips change |
| **ours73** | **3 in 34s** | the quiz card holds 0–20s, then a checklist, then the end card |

**Audio.**
- Every reference has a music and/or SFX bed: gap RMS is −22 to −37 dBFS, never silent.
- Cloud X Berry is mastered quieter (−18.7 to −24.4 LUFS integrated). The IG Reels and ours sit at −14.2.
- See `metrics/audio.txt`.

---

## 2. Per video

### s4.codes: Liskov Substitution (IG, 138s, the most-liked reference)

- **Hook (0–2s):** "A square is a rectangle, so extending rectangle should be safe, right?" It plants a plausible wrong idea and asks the viewer to agree.
- **Frame 0:** one orange "Square" tile and `class Square {}` on dark navy, with a lot of empty space. It is weak at 180px, and that doesn't hurt on IG because the audio hook carries it.
- **Layout:**
  - Minimal diagram-plus-code. The diagram (Rectangle/Square blocks, unit grids) sits in the upper middle.
  - Live code goes underneath (JetBrains-style mono with syntax colours).
  - Bracketed subtitles at the bottom (`[ So The Area Is 4 ]`), with the spoken word highlighted in lilac.
- **Grammar changes:**
  - Slow. Roughly every 5–10s a new scene builds (class → test → fail → principle → bird/penguin → fix hierarchy).
  - Inside each scene something always moves: a dimension label animates, grid cells fill, a code line highlights, a ✓ or ✗ pops.
- **Typography:** bold Title-Case bottom subtitle (~46px), with the key word in an accent colour. The code is ~35px mono and the diagram labels are tiny.
- **Colour:** #1E1D2B navy, pastel orange (child) and pastel blue (parent). Green ✓ and red ✗ are the only saturated colours.
- **Motion shows the concept literally:**
  - The rectangle grid resizes to 5×2 = 10. The square forces 2×2 = **4**, and a red ✗ appears.
  - The bird flies and the penguin can't.
  - At the end the class tree literally re-parents (Shape → Rectangle/Square; Bird → FlyingBird/Penguin).
- **Pacing:** 2.88 words/s, calm and continuous narration.
- **Length:** 138s.
- **Ending:**
  - The final hierarchy diagram stays up.
  - Then the line "More engineering principles **coming next.**"
  - Then a SOLID roadmap ("Up next: Interface segregation, Then: Dependency inversion") and the URL. It's a **series hook**, not a subscribe button.

### DevTrace: Where should your JWT live? (IG, 136s)

- **Hook:** "Where should your JWT live? localStorage or a cookie? Pick wrong, and one bad script can walk away with your login." It's a question, two named options and a stake.
- **Frame 0:** near-black with a warm radial glow and the series chrome. Content arrives by 1.5s: a huge yellow "JWT", three coloured token segments, and two neon option cards.
- **Layout:**
  - Persistent series chrome: "DEVTRACE", "THE TOKEN SERIES • PART 2", and a thin progress bar at the top.
  - A chapter kicker: `01 / THE QUESTION`, `02 / LOCALSTORAGE`, `03 / XSS`, …
  - A 2–3-line top paragraph with karaoke word-lighting.
  - One neon-outlined hero object in the middle.
- **Grammar changes:** about 12 chapters. Inside each one the hero object swaps 3–5 times (code card → hacker avatar → evil-site/bank pair → "CSRF" pill → memory/cookie slots → quiz).
- **Typography:** a Space-Grotesk-like bold grotesque, ~44px, in a white paragraph. Upcoming words are dimmed and keywords take semantic colours: yellow for the token, red for the attack, green for the fix.
- **Colour:** near-black with a coloured vignette per chapter: amber for the token, red for the attack, teal for the fix. Neon outline glow on every card.
- **Motion shows the concept literally:**
  - A malicious `<script>` card reads the token.
  - `document.cookie` returns nothing behind an HttpOnly lock.
  - A hidden form from the evil site attaches `Cookie: token...` "(added by the browser)".
  - Access-token "in memory" and refresh-token "HttpOnly cookie" slots fill.
- **Pacing:** 2.86 words/s.
- **Length:** 136s.
- **Ending:**
  - A **quiz card** ("Can JavaScript read an HttpOnly cookie? YES / NO").
  - Then "Comment TOKEN for the cheat sheet".
  - Then a "NEXT • PART 3" teaser card.

### Trim (therefundapp): Delete Reels, not Instagram (IG, 30s)

- **Hook:** "Delete Reels, not Instagram!" A contradiction of the obvious move, arriving as kinetic type word by word ("Delete" → "REELS,").
- **Frame 0:** warm beige paper, the word "Delete", and a 3D phone. It's the brightest and most readable frame 0 in the set.
- **Layout:**
  - Top-left kinetic headline, 90–110px heavy sans.
  - A huge tilted 3D phone mockup fills the lower 60%.
  - The UI is real-looking: a lock screen at 9:41, DM notifications, a settings toggle, a feed.
- **Grammar changes:** 5.3 per 10s. The phone tilts and rotates, the UI inside it changes, and headlines blur and slide in.
- **Typography:**
  - Two weights: a heavy black headline and a lighter grey subline.
  - A yellow highlighter bar on the key phrase ("just the part").
  - A small mono kicker label ("TRIM SETTINGS").
- **Colour:** beige paper, black type, yellow highlight. The only colour inside the phone UI is a purple accent.
- **Motion shows the concept literally:** Reels and suggested-post cards fly *out* of the phone. The "Only DMs" toggle flips. The bottom nav bar pops forward in 3D.
- **Pacing:** 2.56 words/s, short punchy sentences.
- **Length:** 30s.
- **Ending:** a brand lockup, then "Comment **TRIM** for the link" in a giant highlighted word. That is why it has 423 comments.

### Cloud X Berry: Agentic harness (37s)

- **Hook:** "Have you ever used Claude Code, Codex, or another AI coding agent and wondered how it actually does all of this?" It names tools the viewer already uses.
- **Frame 0:** black. By 0.4–1.5s there is a 2-line headline, "You have used an **AI coding agent**", and stacked product cards.
- **Layout:**
  - A top headline (bold geometric sans, ~74px line height, white, 1–3 words in purple).
  - One centred object stack underneath.
  - Their mark sits in the top-right corner.
- **Grammar changes:** product stack → Google search bar → terminal checklist whose counter goes 1→4 ACTIONS with a progress bar → GPT/Claude pair → "DIRECT ACCESS?" gold bar with three "NO ACCESS" red pills → giant red "NO" → equation THE MODEL + ? = AN AGENT → white dash → "AGENTIC HARNESS" emblem.
- **Colour:** pure black. One accent (purple) for headline keywords, plus semantic red, cyan, green and gold on the objects. Soft glows.
- **Motion shows the concept literally:** a counter and progress bar for "it does many things"; red NO ACCESS stamps; the equation assembling the answer.
- **Pacing:** 3.01 words/s.
- **Ending:** it ends on the named answer (the emblem). There is no subscribe card. The last frame is the payoff.

### Cloud X Berry: Jev (51s)

- **Hook:** "Jev explained in plain English", the channel's title formula. Then a contrast: "most AI models generate text… what if your software just needs a decision?"
- **Frame 0:** black. A magenta emblem with "JEV / PLAIN ENGLISH" arrives at 0.5–2s.
- **Grammar changes:** the fastest in the set, 6.3 per 10s. Text-line tiles, then a sentence chopped literally into token chips ("mo|st|AI|mod|els"), a Jev card slamming over the tiles, a "which tool?" icon grid with one cell lighting, a bar list of decisions, a 70-dot yellow grid with "**70** MILLISECONDS", an orbit of decision chips, and a final table of typed values (true / "billing" / 0.94).
- **Motion shows the concept literally:** "generates text" becomes chopped tokens. "Returns typed decisions" becomes a table of booleans and probabilities. "70 ms" becomes a big number with a dot grid.
- **Ending:** a JEV banner over the decision table, with "DECISIONS". That's the payoff.

### Cloud X Berry: NGINX (43s)

- **Hook:** "NGINX explained in plain English, your app is running perfectly, then suddenly thousands of users show up". A line chart spikes red under "THEN SUDDENLY".
- **Frame 0:** black, with a glowing hex logo at 0.1s.
- **Grammar changes:** ~14 compositions:
  - logo → spiking chart → app-server box swarmed by red dots → OVERWHELMED red box
  - vertical pipe with NGINX in the middle → traffic-light crossroads ("SMART TRAFFIC CONTROLLER")
  - browser → NGINX first → IMAGE/STATIC FILE served directly → APPLICATION forwarded
  - three server bars filling (load balancing) → white/green split "users direct vs NGINX in front"
  - a routing grid → the final 3-role stack (WEB SERVER / REVERSE PROXY / LOAD BALANCER)
- **Motion shows the concept literally:** requests are dots that literally travel and queue. Load balancing shows as bars filling evenly.
- **Pacing:** 2.90 words/s.
- **Ending:** the three-role summary stack builds one line at a time, in sync with the final sentence.

### Cloud X Berry: Kimi vs Claude (43s)

- **Hook:** "This is why Kimi AI could beat Claude." A contrarian claim.
- **Frame 0:** the Claude logo tile on black, small.
- **Grammar:** logos, then an orbit of eyes ("developers paying attention"), a code card, reasoning/coding bars, "SMARTEST?" vs "INTELLIGENCE" per dollar, and Kimi = Claude "REAL COMPETITOR".
- **Ending:** the equation that sums up the argument.
- **Weakness:** a lot of black space and few words on screen. It has the lowest views in the set.

### Cloud X Berry: LangGraph (57s)

- **Hook:** "What if your AI agent needs to make decisions, call different tools, remember what happened, and even pause for human approval?" A vertical node rail grows one node per spoken need (MAKE DECISIONS / CALL DIFFERENT TOOLS / REMEMBER / HUMAN APPROVAL).
- **Grammar:** rail → an "open source framework" logo with dots → "LANG GRAPH / mental model" split → a chat-app mockup (ORDER ASSISTANT, "Where is my order?") feeding a yellow AI AGENT box → a branching request → a coloured node graph.
- **Ending:** "Connected steps form **your graph**" over the finished graph.

### Ours: #72 SSH public-key login (terminal, 40.7s)

- **Hook:** "With SSH public-key login, no password goes to the server. Watch what actually happens." Good, but it's a statement, not a question or a stake.
- **Frame 0:** dense and readable. It has "0 passwords sent", the `ssh ada@prod` prompt, and three step bars, and it passes our 180px rule.
- **Layout:** a top caption (~46px), one terminal window (body lines ~26–28px tall), and **bottom word-by-word chips**, which make a second caption system.
- **Grammar changes:**
  - The same terminal composition holds from **0 to 27s**. Only log lines append and the chips swap.
  - The concept diagram (LAPTOP → signature → PROD) appears at 22s at about 300px wide with tiny labels.
  - Then a small password-auth terminal, a "3/4 SSH steps" checklist, "Keys or passwords?", and the end card.
- **Colour:** dark teal-black, green, amber. That's good.
- **Motion shows the concept:** only partly. The *signature crossing the network* is the whole idea, but it never travels big across the screen.
- **Pacing:** 2.29 words/s, and 8.5s of the 41s is gaps.
- **Ending:** speech ends at 37.6s. Then about 3s of logo and subscribe card.

### Ours: #73 JSON vs JSONL (quiz, 34.5s)

- **Hook:** "AI fine-tune files. Which format streams one record at a time? Pick A or B." A good quiz hook.
- **Frame 0:** a light-mint pastel stage with the prompt and the A/B bars. It reads at 180px, but it's the only pastel-light frame in the comparison and it looks timid next to the dark references.
- **Layout:** the quiz card holds from 0 to about 20s. Then a counter-checklist "1 → 4 / 4 JSONL wins", which is good and Cloud X Berry-like. Then the end card.
- **Motion shows the concept:** the A/B reveal and the ticks. But "load the whole file" versus "stream one line" is never *shown* as rows flowing.
- **Pacing:** 2.55 words/s.
- **Ending:** the logo card for about 3s after the speech.

---

## 3. Common patterns (what "high quality" means here)

1. **The voice hook starts at 0.00s, in every reference.** The first 2s are a question, a contradiction or a stake:
   - "Where should your JWT live?"
   - "A square is a rectangle, so … right?"
   - "Delete Reels, not Instagram!"
   - "X explained in plain English"
   - "This is why Kimi could beat Claude"

   They name a thing the viewer already uses (Claude Code, Instagram, a JWT).
2. **Frame 0 is NOT where they win.**
   - 5 of the 8 references start black or near-black.
   - The quality shows up as **one big hero object by 0.5–1.5s**, not as a dense frame 0.
   - Our "frame 0 readable at 180px" rule is still right for the YouTube grid and search. But we have been satisfying it by cramming a miniature UI with small text, which then holds for 20+ seconds.
3. **One hero object per beat, drawn big.** A tile stack, a red NO, a 70-dot grid, a phone, a hacker avatar. Each fills 50–70% of the width with large labels.
   - Our safe area is *full* (90% bbox height), but it's full of **small** things: 26px terminal lines and 3–4 small cards.
   - The references have fewer, bigger things.
4. **The picture changes every 2–4 seconds.**
   - Cloud X Berry swaps the whole composition about 3 times per 10s, measured at 2.2–6.3 beats per 10s.
   - Even the long IG Reels swap the hero object inside a stable chapter frame every few seconds.
   - Ours swap about 1.5 times per 10s, with one composition holding 20–27s.
   - Our mpdecimate hold gate (≤3s) passes because caption chips change every 0.5s. **The gate measures pixels, not grammar.**
5. **The motion IS the explanation:**
   - tokens chopped into chips
   - requests as dots that travel and queue
   - a grid resizing to show area 10 vs 4
   - an evil site attaching your cookie
   - counters and progress bars ticking 1 → 4
   - toggles flipping in a real UI

   The thing the sentence says happens on screen *as* it is said.
6. **Each reference uses one caption system:**
   - Cloud X Berry: top headline, 1–2 lines, ~70–76px bold geometric sans, white with 1–3 accent keywords. It's a rewrite of the spoken sentence, not a word-by-word transcript.
   - DevTrace: a top paragraph with karaoke dimming.
   - s4: a bottom bracketed subtitle.
   - Trim: kinetic headline type.

   **None uses a top caption *and* bottom word chips like we do.**
7. **Colour.**
   - Dark by default: pure black for Cloud X Berry, near-black with a vignette for DevTrace, navy for s4. The exception is Trim's warm paper, which is a deliberate brand look.
   - Colour is semantic: red is the attack or wrong answer, green the fix or yes, yellow a number or the token, cyan or blue neutral.
   - Neon glow outlines on cards.
   - Pastel light stages (our #73) don't appear anywhere in the set.
8. **Real-world props:** product logos used as nominative labels, a real-looking phone or browser or chat UI, a Google search bar, a hacker avatar, a bank-versus-evil-site pair. They make an abstract concept feel concrete.
9. **Story spine:**
   1. a hook question
   2. the common or wrong answer ("Most tutorials say localStorage")
   3. a failure demo
   4. the principle is named
   5. the fix
   6. a one-line rule
   7. a quiz, comment keyword, or next-part teaser
10. **Pacing:**
    - Cloud X Berry runs at 2.9–3.4 words/s and the IG Reels at 2.6–2.9.
    - Dead air is 7–16% of the runtime, and always under a music or SFX bed.
    - Ours runs at 2.3–2.55 words/s, and #72 has 21% gaps.
11. **Length:** Cloud X Berry is 37–57s; IG is 30s or 136–138s. 35–55s fits YouTube Shorts and the daily cadence.
12. **The ending is the payoff:** the summary stack, the named answer, an equation, or a quiz. Then a **series or next-part teaser**, or a **comment keyword**. Nobody ends on a 3-second logo and subscribe card, and none of the Cloud X Berry Shorts has one at all.
13. **Series framing** (DevTrace "THE TOKEN SERIES • PART 2", s4 "SOLID: up next"): a chapter kicker, a progress bar, and a next-part teaser. These give the viewer a reason to follow that a subscribe button doesn't.
14. **An audio bed** sits under every reference: music plus whoosh and pop SFX on beat changes.

---

## 4. Gap list against our approved redesign and #72/#73

| # | Gap | Where we are | Where the references are |
|---|---|---|---|
| G1 | Grammar changes too rarely | #72 holds one terminal for 0–27s; #73 holds one quiz card for 0–20s; 1.5–1.8 beats/10s; 3–4 compositions per Short | 2.2–6.3 beats/10s; 8–14 compositions per 40–50s |
| G2 | The hold gate is gamed | Word chips changing every 0.5s make mpdecimate pass at 0.9s | Layout changes, not only pixel changes |
| G3 | Things are too small | Terminal lines ~26px, diagram ~300px wide at 22s, top caption ~46px | Hero objects 50–70% of width; headline ~74px line height |
| G4 | Two caption systems | Top caption plus bottom single-word chips, which compete and both read small | One system per video |
| G5 | The concept is not enacted big | The SSH signature never travels across the screen; JSONL streaming rows never shown | The concept is the animation (dots travel, tokens chop, grids resize) |
| G6 | Pace and dead air | 2.29–2.55 words/s; #72 has 8.5s of gaps; about 3s of silent end card | 2.9–3.4 words/s; tight gaps under a bed |
| G7 | Hook is a statement | "With SSH public-key login, no password goes to the server." | Question, contradiction or stake that names a familiar thing ("Is your password sent when you SSH?") |
| G8 | Ending | A 3s logo and subscribe card after the payoff | Ends on the payoff, then a next-part teaser or comment keyword; loops cleanly |
| G9 | Light pastel stage (#73) | Mint pastel | Dark, semantic neon (or deliberate warm paper) |
| G10 | No series chrome | Standalone Shorts | "PART 2", chapter kickers, "up next" roadmap |
| G11 | No real-world props | Mostly abstract cards and terminals | Phones, browsers, chat UIs, hacker avatar, bank vs evil site |
| G12 | Format rotation is the wrong lever by itself | The 5 formats change the *first* composition, then each Short stays in that one format for the whole runtime | A Short is a *sequence* of 8–14 compositions; "format" is at most the opening and the chrome |
| G13 | Fact wording in REDESIGN.md | §F3 still says the client signs "challenge data" | Our agreed wording (RFC 4252 §7): the client signs session data including the session identifier. #72 itself uses the correct wording. Fix the doc so the next build doesn't regress. |

What is already right and should stay:
- 60fps
- the safe area
- real terminals and code
- the dark terminal palette in #72
- counter checklists in #72 and #73 (Cloud X Berry-like)
- the quiz hook in #73
- checkable facts
- the frame-0 thumbnail test

---

## 5. Rule changes for the Remotion pipeline

Specs: 60fps, 1080×1920, Inter (JetBrains Mono for code), safe area x 40–940, y 285–1635.

Items marked **[needs Waqas OK]** change a standing rule. I'm proposing those; I have not adopted them.

### R1 — Beat-based script (new spec field)
- `spec_src.json` gets `beats[]`. Each beat has:
  - `t_start`
  - `voice` (one sentence)
  - `hero` (one object type)
  - `motion` (the verb that enacts the sentence: travel / chop / fill / count / strike / flip / grow / split / stamp)
  - `headline`
- Beat length is 1.5–4.0s. 40s gives 10–16 beats.
- The `formatId` from the redesign becomes the **opening grammar plus chrome**, not the whole video.

### R2 — Layout-change gate (new, alongside the existing hold scan)
- Sample at 1 fps, at 108×192 grayscale.
- A "beat" is a step where more than 6% of pixels change by more than 30 levels. This is `metrics/beats.txt`, and it scored our Shorts at 1.5–1.8.
- **Fail if:**
  - fewer than 3.0 beats per 10s, or
  - any window of more than 5s has no beat, or
  - any single composition (same hero object) is on screen for more than 6s.
- Mask out the caption band when measuring, so chips can't game it.

### R3 — Minimum sizes
- Hero object at least 520px wide (about 58% of the safe width), or at least 300px tall.
- Body and label text at least 40px; mono code and terminal at least 36px.
- Big numbers at least 200px.
- Nothing readable under 32px.
- At most 6 terminal or code lines visible at once.

### R4 — One caption system
- Drop the bottom word chips. Use one top headline, placed y 300–480:
  - Inter ExtraBold or Black, 72–80px, white or ink.
  - 1–3 keywords in the accent colour.
  - It's a short rewrite of the spoken sentence, and it changes on every beat.
- **[needs Waqas OK]** Allow 2 lines, up to 8 words, at that size. The current rule of one line at 4–7 words is what forced the ~46px caption.
- If one line stays mandatory, keep the size at 64px or more, with a maximum of about 6 short words.
- Keep "captions only when spoken".

### R5 — Voice pace
- Target 2.9–3.3 words/s.
- Cut any silence over 0.35s.
- Total gaps at most 12% of the runtime.
- The first word at 0.00s.
- Run a whisper check in QC: `transcripts/*.json`-style word timing, then compute words/s and gaps.

### R6 — Hook formula (first 2s)
The hook is one of:
- a question naming a familiar thing ("Does SSH send your password?")
- the plausible-wrong-idea check ("A square is a rectangle… right?")
- "X explained in plain English"
- a contrarian claim

The hero object of beat 1 must be fully on screen by 0.5s.

**Frame-0 rule:** keep it (content on frame 0, distinct at 180px from the previous Short). Satisfy it with beat 1's **big hero plus headline**, not a miniature of the whole UI.

### R7 — Enact the concept
- Every beat's `motion` must be the literal verb of its sentence. Reviewers reject a beat whose only motion is "text appears".
- For SSH, the signature packet travels laptop → server across the full width, a password packet gets stamped "NOT SENT", and the server checks the `authorized_keys` row.
- For JSONL, rows stream one at a time into a consumer, while a JSON array has to load fully first, shown with a progress bar.

### R8 — Palette
- Dark is the default: #000–#0D1117 with a per-beat coloured radial vignette and neon outline glow (2–3px stroke plus a 24–40px blur).
- Semantic colour: red = wrong/attack, green = fix/yes, amber = key/token/number, cyan = neutral flow.
- Retire pastel-light stages except a deliberate "paper" whiteboard format.

### R9 — Props library
Build reusable Remotion components:
- phone mockup (lock screen, notification, toggle, feed)
- browser window with URL bar
- chat-app panel
- terminal
- editor
- server rack
- packet/dot traveller
- counter + progress bar
- equation stack (A + ? = B)
- NO/YES stamp
- dot-grid number
- node graph / rail
- attacker avatar

Use product names and logos only as labels.

### R10 — Ending **[needs Waqas OK]** (current rule: end card with animated logo and subscribe)
- End on the payoff composition: the summary stack, the named answer, or the equation.
- Last line: a quiz question, a comment keyword ("Comment SSH for the cheat sheet" — only if we actually deliver one), or "Next: …" for a series.
- Shrink the logo and subscribe to a ≤1.0s overlay *on* the payoff frame, or drop it, so the Short loops cleanly with no dead tail.

### R11 — Series chrome
- A small series kicker ("SSH SERIES • PART 1") in the top band, plus a thin progress bar. Both stay inside the safe area.
- A chapter kicker (`02 / THE SIGNATURE`) over each 3–4-beat section.
- Plan topics as 3-part series so every Short can tease the next.

### R12 — Audio bed
- A music bed at about −30 dBFS under the voice, ducked.
- A whoosh or pop SFX on each beat change (−24 dBFS peak).
- Keep −14 LUFS integrated.

### R13 — Length
35–55s for daily YouTube Shorts.

### R14 — QC additions to the review pack
- `beats.txt` (R2) and `wps.txt` (R5)
- the minimum text height found (R3)
- the caption count per beat (R4)
- the 180px frame-0 comparison (existing)
- a contact sheet at 1 fps (`sheet.py` here), so a reviewer can see the layout changes at a glance

### R15 — Fix REDESIGN.md §F3
Change "signing challenge data" to "signs session data including the session identifier (RFC 4252 §7)".

---

## 6. Honest caveats
- The two long IG references (136–138s) work on Instagram's watch-time model. For the YouTube Shorts daily slot, copy their *structure* (series chrome, chapter kickers, quiz endings) but run 35–55s.
- Cloud X Berry's recent Shorts get 1–4k views. Copying their craft fixes "looks like a template" but doesn't guarantee views. Topic choice still matters most.
- The beat metric undercounts very dark videos, so treat it as a floor. The manual composition counts in §1 were made from the contact sheets.
- The transcripts are whisper output. The last line of the Trim transcript ("Subs by …") is a whisper hallucination on the music tail.

## 7. Files
- `ANALYSIS.md` (this file)
- `COMPARE.png`: one representative frame from each reference next to #72 and #73, plus every frame 0 at 180px.
- `sheets/*_sheet.jpg`: 1 fps contact sheets for all 10 videos.
- `strips/*.jpg`: keyframe strips.
- `frames/`, `scenes/`
- `transcripts/` (.txt and word-level .json)
- `metrics/` (beats.txt, summary.txt, fill.txt, audio.txt)
- Scripts: `tr.py`, `frames.sh`, `sheet.py`, `strip.py`
- `*.info.json`: download metadata.
