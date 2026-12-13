# ByteCode Shorts redesign — 7 Nov 2026

Waqas is right. Recent ByteCode Shorts are one layout with a new palette: a top keyword, a short underline, a centered rounded icon tile, a bold line, a coloured subline, and a tiny category label. That is not “a different style per topic”. It is the same `Cover.tsx` template. In the YouTube Shorts feed those covers collapse into the same silhouette, and that is a direct reason the videos are invisible (recent Shorts around 4–16 views).

This note is based on frames I actually opened, not on memory of an older study.

**Do not copy Cloud X Berry’s logo, watermark, titles, scripts, or icon art.** The formats below are our own layouts, using facts we can check, Inter (or a marker hand for the whiteboard format), and the existing safe area `x 40–940`, `y 285–1635`.

---

## The five formats (one line each)

1. **Full-bleed code editor** — The editor *is* the frame: tabs, line numbers, a highlighted line. Topic demo: `CLAUDE.md` (“Every session starts with a blank context”).
2. **Whiteboard / hand-drawn diagram** — Paper, marker strokes, a family tree. No UI cards. Topic demo: Unix vs Linux lineage (1969 UNIX → UNIX™/macOS vs Unix ideas → Linux kernel 1991).
3. **Terminal-first** — A real SSH session plus a packet diagram. Topic demo: public-key login (`ssh ada@prod`, private key stays on the laptop, only a signature crosses).
4. **Split comparison** — Two full-height colour columns, huge years, fact stacks. No centered icon. Topic demo: UNIX™ 1969 | Linux 1991.
5. **Guess / quiz** — A command prompt and two equal-weight answers, no reveal on frame 0. Topic demo: “Public-key login. What crosses the network?” A password vs B a signature.

**Ban:** the centered rounded icon tile as the hero of a cover or a scene (the nested square + Lucide stroke icon from `Cover.tsx`).

---

## Deliverable paths

| What | Path |
|---|---|
| This note | `/workspace/research/shorts_redesign_2026-11-07/REDESIGN.md` |
| Contact sheet (5 samples + CXB refs + Fireship/ByteByteGo) | `/workspace/research/shorts_redesign_2026-11-07/CONTACT_SHEET.png` |
| Old covers vs new formats | `/workspace/research/shorts_redesign_2026-11-07/OLD_VS_NEW.png` |
| Feed-size strip (~180px wide) | `/workspace/research/shorts_redesign_2026-11-07/FEED_PREVIEWS.png` |
| Sample F1 editor | `.../samples/01_editor_claude_md.png` |
| Sample F2 whiteboard | `.../samples/02_whiteboard_unix_linux.png` |
| Sample F3 terminal | `.../samples/03_terminal_ssh.png` |
| Sample F4 split | `.../samples/04_split_unix_linux.png` |
| Sample F5 quiz | `.../samples/05_quiz_ssh_wire.png` |
| Renderer | `.../render_samples.py` |
| Downloaded CXB Shorts | `.../cxb_dl/` and frames in `.../cxb/` |
| Downloaded Fireship Shorts | `.../fireship/` |
| Downloaded ByteByteGo Shorts | `.../bytebytego/` |
| Recent ByteCode covers copied for comparison | `.../ours/` |

Samples are 1080×1920 PNG stills (Pillow; Inter + JetBrains Mono, Permanent Marker/Kalam/Architects Daughter on the whiteboard). They are hook/body stills, not full videos.

These samples reuse upcoming topics (Unix vs Linux, CLAUDE.md, SSH) as demonstrations. They are **not** a request to rebuild Sunday’s already-approved #70 and #71 unless Waqas asks. Use the new grammars from the next unbuilt Short onward.

---

## 1. What Cloud X Berry actually does

Channel: `UCa4bTXWVuhtMJh6bQXAK38A` (`@cloud_x_berry`). I extracted frames from six of their Shorts (re-downloaded 7 Nov 2026). YouTube only offered format 396, so the files are 360×640. That is enough to read composition. An earlier dump in `/workspace/research/cloudxberry/study_1030/dl/` matches the same videos.

### 1a. Their highest-viewed Shorts are dense infographics, 6–9 seconds

From `shorts_by_views_2026-10-26.csv` and the files I opened:

| Rank | ID | Title | Views (26 Oct) | Length | Frame grammar |
|---|---|---|---|---|---|
| 1 | `z2_aK2T5eng` | How GIT works | 43k | 9.1s | White banner title + a full GIT flow map (workspace / stage / local / remote, commands as labelled arrows, Octocat in the middle) |
| 2 | `RpV3COSFZKk` | Use AI Save Time | 34k | 6.0s | White banner title + a 7-row logo grid (Ideas, Text-to-Image, Copywriting…) |
| 3 | `pTienOcBQOA` | Programming Language Difficulty | 27k | 7.0s | Huge title (“Difficulty” in red) + grouped horizontal bars (Easy / Medium / Hard / Very Hard) |

Frame 0 of the GIT Short is already a high-contrast title card: a white strip, “GIT Finally makes sense to me…”, on black. By ~4s the whole diagram is on screen. There is no centered decorative icon. The thumbnail silhouette is a diagram, not a template.

The language-difficulty Short opens on a giant readable title, then fills the frame with a chart. Again: the concept *is* the picture.

### 1b. Their motion-graphics Shorts change layout grammar every few seconds

These are the ones ByteCode has been trying to emulate. They do **not** stay on one icon card.

**`RHZZKfprsdk` — Agentic harness (37s).**  
- 0.00: almost black (only their corner mark).  
- 0.40: top caption, keyword in purple: “You have used an **AI coding agent**”.  
- ~4s: a vertical list of *named products* (Claude Code, Codex, any other coding agent) plus a Google search field. These are icon rows, but they are a list of real tools, not one generic chevron in a square.  
- Later: a terminal checklist whose count ticks 2 → 3 → 4 ACTIONS; a progress bar; a “NO” pill; an equation stack `NO` + `THE MODEL` + `?` = `AN AGENT`; a final emblem “AGENTIC HARNESS”.  
One Short, five grammars.

**`l9c2z745LL0` — API authentication methods (20s).**  
- Frame 0: enormous condensed red title “API AUTHENTICATION METHODS” plus a one-line subtitle. That title *is* the thumbnail.  
- Then a numbered vertical rail. Cards slide on: 01 API Key, 02 JWT, 03 OAuth 2.0… Each card holds a mini client/server diagram, not a Lucide icon.

**`NTTiQPWZyGo` — Jev (50.8s).**  
- Hook: a glowing magenta product emblem and the word “JEV” — a logo lockup, not a generic document icon.  
- Body: token chips raining onto an orange live dashboard (`status / queue / retries / region / p99`); a code excerpt with `SyntaxError`; confidence bars (`0.93`); a “which tool?” icon grid; a “RETRY x2” ring; a yellow 39-dot grid; a “DECISIONS” orbit.

**`iElvUqfqjAw` — The AI Race (20s).**  
- Frame 0: title “The AI Race” plus the start of a neon line chart and a huge faded date (“Nov 2022”).  
- Body: the chart races forward (Claude / ChatGPT / Gemini-style lines, user counts, date ticker). The motion *is* the story.

**Also seen in the 21 Oct / 30 Oct studies (frames already on disk):**  
- NGINX (`o6jMTKO23KM`): a glowing hexagon “N” + “NGINX / PLAIN ENGLISH”, then a status pill “RUNNING PERFECTLY” that fails. This *is* the icon-lockup hook — and it is only one variant, used as a 1-second intro, not as the style of the whole channel.  
- The Coding War (`qJbUnl128UQ`): a racing popularity chart, same family as The AI Race.  
- Every API Types (`3yC-smEUXQw`): white background, chunky 3D-ish API logos, a different base theme.

### 1c. CXB style, stated carefully

- **Background:** most of these Shorts are true black, not pastel. They do also ship white and light videos (API-types Short; the DevOps long).  
- **Type:** bold geometric sans; 1–3 keywords in purple/accent; small mono for status and numbers. One headline idea per beat.  
- **Colour:** semantic (red = no/wrong, green = yes/agent, yellow = number/attention) plus per-video accents (Jev magenta, Linux tile mix, Kimi blue+coral).  
- **Motion:** static camera; elements scale-pop, slide, and morph; lists grow; charts race; almost no whip-pans. New visual every 1.5–2.5s.  
- **Hook / first frame:** not one formula. Title banner, giant red title, product emblem, stacked named tools, or a chart already plotting. Frame 0 is often sparse for 200–400ms (Harness opens on black — we should not copy that; our rule that content must be on frame 0 is the right call).  
- **They do use rounded tiles** — as items inside a list, a timeline, or an equation, or as a 1-second product lockup. They do **not** use “one generic icon in a rounded square” as the body of every video.  
- **Pacing / length:** explainer Shorts ~20–50s; their *best-performing* Shorts in the Oct scrape were the 6–9s diagram/list clips.  
- **End cards:** their Shorts usually end on the reveal or the last chart frame. No logo+subscribe animation. We can keep our end card; it is not the problem.  
- **Views, honestly:** CXB Shorts in that scrape sat roughly 0.5k–43k. The channel’s real growth is long videos (Linux directories ~1.1M, MCP vs API ~582k). Copying their Shorts look will not, by itself, produce Fireship numbers. It *will* stop us looking like a template pack.

---

## 2. Fireship and ByteByteGo (other high-performing dev Shorts)

Downloaded 7 Nov 2026, also 360×640 (same YouTube ladder).

### Fireship

| ID | Title | Views (listed) | Length | What the frames actually are |
|---|---|---|---|---|
| `WbF2bLbAUik` | Big O explained with a deck of cards | 1.5M | 59s | Live-action: a person at dual monitors of real code, then real playing cards in hand, then a complexity chart with a fat hand-drawn arrow and “Constant Time: O(1)” |
| `U_QNznf2FZA` | JPG vs PNG vs WEBP vs GIF vs SVG | 1.3M | 52s | A giant JPEG tile; then five huge stacked colour words filling the frame; then Mario drawn as a pixel grid labelled “RASTER / BITMAP” — the picture *is* the definition |
| `ZRjmGq1gAEQ` | Does your code suck? JS Variables Edition | 1.7M | 38s | Kinetic type (“LET’S”); a split “DOOR 1 / DOOR 2” game; then A vs B as full-bleed syntax-highlighted snippets plus a real `ReferenceError` |

Fireship’s Shorts are not a Remotion card system. They cut hard, they mix live action / giant type / real code / physical props, and the first frames do not resemble each other. The JS-variables A/B screen is the closest cousin of our F5 quiz, except they show real code and a real exception, not a caption over a pastel card.

### ByteByteGo

| ID | Title | Views (listed) | Length | What the frames actually are |
|---|---|---|---|---|
| `S4tLX3kq4Ik` | Netflix Tech Stack | 1.7M | 52s | A *full-frame* architecture map (mobile, frontend, streaming, backend, data) with real tool logos, the title overlaid, and the host’s face in the lower third |
| `x8lcdDbKZto` | Why is Redis so FAST | 1.3M | 47s | Frame 0 is already a complete annotated diagram (memory hierarchy + IO multiplexer) plus the title and a face; later they zoom one piece (SSD vs HDD latency bars) |
| `551lh10g_go` | How Big Tech Ships Code to Production | 2.0M | 58s | Frame 0 is a colourful swimlane flowchart (Plan → Dev → Build → Test → Release) with the title on top; then they isolate one step and talk over it |

ByteByteGo’s thumbnail advantage is obvious: the first frame is a unique, dense diagram. You can tell the videos apart at postage-stamp size. They then *use* that diagram (zoom, highlight a lane). We cannot and should not put a presenter’s face on ByteCode Shorts unless Waqas wants that — but we *can* steal the “the diagram is the thumbnail” rule.

---

## 3. Why ours look the same

### The cover is one React component

` /workspace/instagram/pipeline/remotion/engine/src/Cover.tsx ` is the whole recipe, hardcoded:

1. Theme background + dotted radial grid  
2. `C.topic` in `T.accent`, ~150px, weight 900  
3. A 200×16 underline in `T.accent2`  
4. A 480×400 rounded card (`T.card`) containing a 280×280 inner tile and a Lucide icon at 190px, stroke 1.8  
5. `C.h1` ~124px  
6. `C.h2` in `T.accent2`  
7. `C.small` in `T.sub`

Every cover I opened is that component with different strings and a different theme token:

| Short | Cover path | Topic / icon |
|---|---|---|
| #66 URL vs URI | `shorts_queue/66-remotion-url-vs-uri-vs-urn/cover.png` | coral “URL vs URI” + link icon |
| #67 Password | `.../67-remotion-password-already-leaked/cover.png` | yellow “PASSWORD” + key icon |
| #68 Port | `.../68-remotion-port-already-in-use/cover.png` | green “Port in use?” + terminal icon |
| #69 AI Engineer | `.../69-remotion-ai-engineer-path-2026/cover.png` | lime “AI Engineer” + map icon |
| #70 Unix vs Linux | `.../70-remotion-unix-vs-linux/cover.png` | purple “Unix vs Linux” + terminal icon |
| #71 CLAUDE.md | `.../71-remotion-claude-md-agents/cover.png` | blue “CLAUDE.md” + document icon |

#68 and #70 even share the same terminal-chevron icon. That is the “same icon, different colour” Waqas called out.

See `OLD_VS_NEW.png`. The top row is indistinguishable as a system. The bottom row is not.

### “Theme per topic” was treated as style variety. It is only a palette.

`STYLE_SYSTEM.md` (31 Oct 2026) froze motion, type, captions, safe box, and the logo end card, then said each topic gets a different *background and accent* from `themes.json` (security-navy, network-teal, ai-purple, db-green, …). Adjacent Shorts were not allowed to share a palette. That gate passed, and the videos still looked identical, because the **layout grammar never changed**.

The 21 Oct Cloud X Berry `STYLE_SPEC.md` made this worse: it told the pipeline to open on “a rounded-square app tile at center with an outer glow” and to use that same tile on the cover. That is one CXB hook (the NGINX hex) turned into our only hook.

### The body scenes use the same grammar too

Even when a Short is not literally the cover layout, mid-frames still read as “pastel/tinted dotted canvas + top caption + one centered rounded thing”:

- #68 sheet: a white pill-card, a small terminal glyph, a red strike on “Reboot the Linux server”. The idea is right (wrong-model strike) but the object is still a lone card on a mint field.  
- #69 sheet: the same card shape, new paint, “You need a maths PhD” struck.  
- #70 `t12.png`: a thin circle tree (better), then `t18.png` an almost empty table, then `t24.png` the word “Unix-like” alone in the middle of the frame.  
- #71 `t10.png`: a nearly empty window with a single letter “C”; `t22.png` returns to numbered white list-cards with orange icon tiles.

#70’s big “1991” and #71’s session card were attempts to move away from the icon tile, and they are better than the covers — but they still sit on the same dotted pastel stage, with the same caption style, and they still leave most of the safe area empty. CXB and ByteByteGo fill the frame with the concept.

### Empty space is not “clean”. At feed size it is blank.

CXB, Fireship and ByteByteGo pack the safe area with the thing being explained (a chart, a map, a snippet, two answers). Our frames often have a small object floating in a large tinted field. That looks “designed” in a full-size review screenshot and reads as nothing when the Short is 180px tall in a phone feed.

---

## 4. Why the first frames fail as feed thumbnails

YouTube Shorts show frame 0 (or the chosen cover) at roughly 160–200px wide. I downscaled the new samples to 180×320 in `FEED_PREVIEWS.png` and compared them to our covers.

**What fails on our current covers, at that size:**

1. **Identical silhouette.** Keyword, underline, rounded square, two text lines. Five videos become five colourways of one poster. The recommendation system and the viewer’s eye both treat them as the same object.  
2. **The icon does not read.** A 190px Lucide stroke, nested in two rounded squares, becomes a faint blob at 180px wide. A key, a chevron, a map and a document all collapse to “a square”.  
3. **Low contrast against themselves.** Pastel icon on pastel inner tile on pastel page (#70 lavender-on-grey, #68 mint-on-mint, #71 blue-on-blue) is pretty at 1080px and timid in a dark YouTube feed, where CXB’s black+neon and ByteByteGo’s crowded diagrams punch through.  
4. **The unique information is the smallest text.** “sudo ss -ltnp”, “Have I Been Pwned”, “AGENTS.md works too” are the actually interesting bits, and they sit at the bottom in the smallest weight.  
5. **Nothing about the topic’s shape is in the picture.** A port-in-use Short should look like a terminal listing ports (or two processes colliding on `:3000`). A Unix vs Linux Short should look like a split or a family tree. A CLAUDE.md Short should look like a file in an editor. Ours all look like a branding kit.

**What works on the references, at that size:**

- CXB GIT: white title strip + a map.  
- CXB API Auth: giant red words.  
- CXB AI Race: neon lines and a date.  
- Fireship JPG/PNG: five huge colour words, or Mario-as-bitmap.  
- Fireship JS quiz: two code blocks labelled A and B.  
- ByteByteGo Netflix / ship-to-prod: a unique diagram you can recognise without reading.

**Frame-0 rule to keep:** content on frame 0 (do not copy CXB’s 400ms of black). **Frame-0 rule to add:** the frame must still be identifiable after a 180px-wide downscale. If two Shorts look interchangeable at that size, the cover fails, even if the palettes pass `theme_diff.py`.

---

## 5. Format specs

Safe area for *text and meaning*: `x 40–940`, `y 285–1635`. Backgrounds may go full-bleed (the split columns should). Right of 940 is YouTube’s like/comment column — do not put a label there.

Keep: Inter for UI/type (JetBrains Mono for code and terminals), 60fps ease-out, captions only when spoken, static camera, holds ≤ 3s, checkable facts, our logo+subscribe end card, per-video accent colours. Drop: one layout for every video.

Same-day pairings should use **different grammars**, not just different palettes. Do not schedule Editor and Terminal on the same day (both are dark “computer windows”). Good pairs: Editor + Whiteboard, Split + Quiz, Terminal + Whiteboard, Split + Editor.

### F1 — Full-bleed code editor

- **Use when:** the topic *is* a file, a snippet, a config, an error, or a before/after in code (CLAUDE.md, a Python gotcha, `==` vs `===`, a bad SQL query).  
- **Layout:** a VS Code / GitHub-dark editor filling the safe area. Traffic-light chrome, filename tabs, line numbers, 4–10 lines max. The important line gets a coloured highlight band, not a bigger font alone (CXB Jev and “7 Coding Laws” do this).  
- **Hook:** the file already open on frame 0, caption stating the misconception (“Every session starts with a blank context”).  
- **Motion:** a caret typing one line, then the highlight band wiping on; a tab switch (CLAUDE.md → AGENTS.md) if we need to say both work; never a scroll through a whole file.  
- **Colour:** editor dark (`#0D1117` / `#161B22`). Accent from the topic (orange underline on CLAUDE.md in the sample).  
- **Do not:** float a small editor card on a pastel canvas (that is just the old template with a preview inside).

Sample: `samples/01_editor_claude_md.png`. Highlighted line: “The agent reads this file first.” Matches Claude Code’s own docs: a new session starts with a fresh context window; `CLAUDE.md` at the repo root is read as project memory; `AGENTS.md` is also honoured.

### F2 — Whiteboard / hand-drawn

- **Use when:** the topic is a lineage, a process, a “where things live” map, or anything that benefits from being *drawn* (Unix vs Linux, how DNS resolves, TCP handshake).  
- **Layout:** warm paper (not our cool dotted UI grid), marker title, sketchy ellipses and connectors, a handwritten annotation in a second colour (red for the correction).  
- **Hook:** the title already states the takeaway (“Linux is not free Unix”) and the tree is at least partly visible on frame 0.  
- **Motion:** the tree draws on, branch by branch, in time with the voice; the red correction appears when we say it.  
- **Type:** a marker / hand font is the point of this format (Permanent Marker, Kalam, Architects Daughter). Do not set a whiteboard in Inter UI cards — that collapses back into the old system.  
- **Do not:** wrap each node in a drop-shadowed rounded rectangle.

Sample: `samples/02_whiteboard_unix_linux.png`. Facts on screen: UNIX begins at Bell Labs in 1969; UNIX™ is a trademark (The Open Group); macOS is a certified UNIX; Linux is a kernel first released by Linus Torvalds in 1991; a distro is GNU userland + Linux; Linux is Unix-like, not UNIX™.

### F3 — Terminal-first

- **Use when:** the viewer would actually see this in a shell (SSH, `ss -ltnp` / port in use, grep, git, permissions).  
- **Layout:** a full-width terminal (not a 400px card). Real prompt, real command, two or three truthful lines of output, then a diagram of what those lines *mean* (for SSH: laptop → signature → server; password struck through).  
- **Hook:** the command already typed on frame 0 (`ssh ada@prod`) plus a one-line claim (“Your password never leaves the laptop”).  
- **Motion:** keystrokes, then `debug1: Offering public key` / `Server accepts key` lines appearing (the verbose SSH story), then the packet arrow drawing on.  
- **Colour:** near-black terminal, green prompt, amber for keys/signatures, red only for the struck misconception.  
- **Facts (SSH public-key auth, RFC 4252):** the client proves it holds the private key by signing session data that includes the session identifier; the private key is not sent; `authorized_keys` on the server holds the public key. This is stronger than “SSH is encrypted so passwords are safe” — password auth *does* send the password over the encrypted transport. The sample is specifically public-key login.

Sample: `samples/03_terminal_ssh.png`.

### F4 — Split comparison

- **Use when:** two things are confused for each other (Unix | Linux, PUT | PATCH, thread | process, password auth | key auth).  
- **Layout:** two full-height columns, a hard vertical divider, a huge year or number at the top of each column, four short fact rows, a one-line takeaway along the bottom.  
- **Hook:** the two colours and the two years must read at 180px. “1969 / 1991” is the thumbnail.  
- **Motion:** left column fills, then right, then a takeaway bar. Rows can tick on. No icon tiles.  
- **Colour:** two high-contrast bases (sample: navy gold vs forest mint), not two tints of the same pastel.  
- **Do not:** put a single shared icon above two small columns — that is the old cover again.

Sample: `samples/04_split_unix_linux.png`. This is the same topic as F2 on purpose: two grammars, one subject, so it is obvious that “Unix vs Linux” does not have a single allowed look.

### F5 — Guess / quiz

- **Use when:** there is a misconception the viewer will bet on (what crosses an SSH connection; `console.log(a)` before `let a`; “is Linux just free Unix?”).  
- **Layout:** a kicker (“GUESS”), the prompt in a command or code block, a short question, two full-width answer bars with equal visual weight. **Do not mark the answer on frame 0** — that is the curiosity gap (Fireship’s Door 1 / Door 2 and A/B snippets).  
- **Hook:** the question and both answers must be readable at feed size.  
- **Motion:** hold the unanswered pair for a beat, then strike the wrong bar and light the right one when the voice gets there.  
- **Colour:** two distinct bar colours (blue vs green in the sample) that do not themselves scream “wrong/right” until we animate the reveal.  
- **Do not:** reduce this to a tiny white card on a tinted field with a decorative icon.

Sample: `samples/05_quiz_ssh_wire.png`. Question is about public-key login specifically.

### A sixth grammar we should rotate in later (not sampled)

**Big-number / data race**, in the CXB “AI Race / Coding War / 1,000 API CALLS / 39-dot grid” family. A giant mono number plus a unit, or a racing chart with a date ticker, sourced and cited. #70’s lonely “1991” on grey was a weak version of this: a number without a chart, a comparison, or a filled frame. If we do a data Short, the number needs company (a timeline 1969 → 1983 GNU → 1991 Linux, or a labelled count).

---

## 6. What ByteCode should change in the pipeline

1. **Stop using `Cover.tsx` as the only cover.** Each format needs its own cover/hook composition. If a cover can be described as “topic, underline, icon tile, h1, h2, small”, reject it.  
2. **Pick a format ID in `spec_src.json`** the same way we pick `themeId` today (`editor`, `whiteboard`, `terminal`, `split`, `quiz`, later `data-race`). Adjacent Shorts and same-day Shorts must differ in `formatId`, not only in `themeId`. Extend `theme_diff.py` (or add `format_diff.py`) so two Editor Shorts cannot run back to back.  
3. **Theme palettes stay useful** inside a format (a security editor can be warmer than an AI editor) but they are no longer the variety system.  
4. **Write the hook as a thumbnail first.** Export frame 0, downscale to 180px wide, and look at it next to yesterday’s frame 0. If you cannot tell them apart, rebuild the hook.  
5. **Fill the safe area with the concept.** A family tree, two columns, an editor, a quiz: the object should occupy most of `y 285–1635`. Empty pastel fields fail.  
6. **Motion must enact the idea** (CXB’s own bar we already wrote down): a signature travelling, a tree growing, a wrong answer striking, a highlight landing on the line the agent reads. Do not stagger “icon, then title, then subtitle” as the default reveal for every scene.  
7. **Keep facts checkable.** The samples above stick to UNIX 1969 / Linux 1991 / Open Group trademark / macOS UNIX certification / RFC 4252 public-key auth / Claude Code memory docs.  
8. **Do not “follow Cloud X Berry” by putting a glowing hexagon in the center.** That is how we got here. Follow their *variety* and their *concept-as-picture* rule.

---

## 7. Reviewer rules I will apply from here

I let the icon-tile template through for weeks because the palette changed and the QC list (safe area, holds, contrast, captions, facts) did not include layout grammar. That was my miss.

Going forward, a Short fails review if:

- The cover or the first three seconds use a centered rounded icon tile as the hero (the nested square + stroke icon).  
- The previous Short, or the other same-day Short, shares its format grammar.  
- Frame 0 is not identifiable at ~180px wide.  
- The concept is only described in captions while the picture is a generic card.  
- A “big number” sits alone on a empty field with no comparison, unit context, or timeline.

#70 and #71 are already sha-approved for 8 Nov 2026 (11:00 and 15:00 PKT). This note does not withdraw those approvals. It blocks the old grammar on the next unbuilt Shorts (including #72 SSH, once it exists).

---

## 8. Views, without magical thinking

Style variety is table stakes, not a growth hack.

- ByteCode recent Shorts: about 4–16 views.  
- Cloud X Berry Shorts in the 26 Oct scrape: hundreds to ~43k; their audience was built on long explainers.  
- Fireship Shorts I pulled: 1.3–1.7M, on top of a huge existing audience, humour, and (often) a face or a physical prop.  
- ByteByteGo Shorts I pulled: 1.3–2.0M, face + a unique diagram on frame 0.

A new grammar will not make a 40-subscriber-feeling slot behave like Fireship. A repeated template *will* keep every new Short looking like the last one that already failed to get a click. Distinctive first frames, topics people already search (the GIT map, the language-difficulty chart, “what is on the SSH wire”), and the long-video engine remaining the growth path are the honest picture.

---

## 9. Source files opened this turn

Cloud X Berry downloads (360×640):  
`z2_aK2T5eng`, `RpV3COSFZKk`, `pTienOcBQOA`, `RHZZKfprsdk`, `l9c2z745LL0`, `iElvUqfqjAw` in `cxb_dl/`. Extra body frames from the 30 Oct dump: `NTTiQPWZyGo` (Jev). Earlier sheets: `/workspace/research/cloudxberry/sheets/` and `study_1030/sheets/`. Studies: `PRESENTATION_STUDY_2026-10-30.md`, `STYLE_SPEC.md`, `shorts_by_views_2026-10-26.csv`.

Fireship: `WbF2bLbAUik`, `U_QNznf2FZA`, `ZRjmGq1gAEQ`.  
ByteByteGo: `S4tLX3kq4Ik`, `x8lcdDbKZto`, `551lh10g_go`.

ByteCode: covers and frames for #66–#71 under `/workspace/youtube/bytecodemedia_yt/shorts_queue/`, plus `Cover.tsx` and `STYLE_SYSTEM.md`.

Prior style context also read: `/workspace/research/smooth_ref/pilot/STYLE_SYSTEM.md`.
