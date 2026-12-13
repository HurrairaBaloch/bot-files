# CloudXBerry presentation study — 2026-10-30
New material (not in the 10-21/10-26 study). **Long:** qvjRcZcW8CY Linux File Directories (most viewed, 1.1M, 7.8 min), 7yNvsFrwpp0 MCP vs API (582k, 6.7 min), JcYMtYbNUhU 7 Coding Laws (424k, 5.6 min), GwYx0-7o_vg DevOps (newest, 16.5 min), 29napblOuz0 Partition vs Sharding (newer, 7.1 min).
**Shorts:** RHZZKfprsdk Agentic Harness, NTTiQPWZyGo Jev, exnQoXafISc Kimi vs Claude, l9c2z745LL0 API Auth, iElvUqfqjAw AI Race, YbSVdwZyNew Database Race, 0lhEORfdXBo Deployment Race, QA_5v_SheqU, plus 6 meme clips of 5–10s.
The files are in study_1030/dl/: 360p mp4 (the format ladder only gave 360p for longs and 640p for Shorts) and *.txt transcripts. YouTube auto-subs returned HTTP 429, so the transcripts are local faster-whisper base.en.
Sheets: study_1030/sheets/ (raw, timestamped) and study_1030/sheet1-3_*.jpg (annotated).

## 1. Hook (first 3 s)
- **Long:** the hook is always a spoken question stack in the viewer's own confusion.
  - Linux: "Have you ever opened a Linux terminal and wondered why is everything inside a single slash? Where is the C drive?" On screen, a terminal types `/`. At 0:04 the caption "Where is the C drive?" appears, a `C:\` chip gets struck out, and the `/bin /etc /usr /var` tiles pop.
  - MCP: "MCP is replacing APIs?", shown as a terminal-style headline card.
  - Partition: "Your database keeps growing…", with a table filling up.
  - DevOps: "Imagine an IT company has been hired to build a loan management system…", with a bank building, then a loan-app UI, then a bank.
- **Promise by 0:18–0:25:** "In the next few minutes you'll understand 1) … 2) … 3) …", drawn as a **numbered 3-item agenda** with coloured number badges (Linux 0:18–0:26).
- **Shorts:** the first frame already has a top caption question with the keyword in purple ("You have used an **AI coding agent**"), plus one icon card. Some Shorts open on a logo emblem ("JEV" in a glowing hexagon) or a logo-vs-logo pair (Kimi vs Claude).

## 2. Script structure and pacing
- **Words per minute:**
  - Longs: Linux 147, MCP 151, DevOps 161, Laws 168, Partition about 165.
  - Shorts: Jev 157, Harness 178, Kimi 194.
  - Ours is about 160, so we're in range.
- **Long structure:**
  1. Confusion questions
  2. Promise or agenda
  3. "Let's start from the very top"
  4. One **running concrete scenario** (e-commerce orders page in MCP, bank loan system in DevOps, growing DB in Partition)
  5. Concept by concept
  6. Recap of the whole map
  7. One-sentence moral ("First identify the bottleneck. Then choose the simplest solution…")
- **Beat length:**
  - The top-left/centre caption changes about every **8–12 s** in longs, and the diagram inside it mutates every 2–4 s.
  - Shorts change caption every 2–4 s, and visuals every 1.5–2 s.
- **Metaphor density:** Linux uses "Think of it as…" 6 times in 7.8 min: trunk of a tree, personal workspace, toolbox, main software library, shared building blocks, live dashboard. Each one gets **one icon**, never a cartoon scene.
- **Shorts length:** some are 37 s and end right on the reveal (Harness: "…is called an agentic harness", 0:36). That's a curiosity cliff with no wrap-up. There are also no-voice "race" Shorts (16–20 s) that run on music plus data only.

## 3. How concepts are represented (layout vocabulary seen)
- **Equation stack:** `NO` / `THE MODEL` + `?` = `AN AGENT` (Harness 0:28–0:32)
- **Counter plus progress bar:** a terminal checklist grows READ / UNDERSTAND / CREATE / EDIT / RUN while a big number goes 2→3→4 "ACTIONS" (Harness 0:08–0:12)
- **Token chips:** LLM output is shown as word-chips "mo st AI mod els…" (Jev 0:04)
- **Confidence rows:** label, value chip, cyan bar, score 0.96…, then "CONFIDENCE **0.93**" (Jev 0:22–0:24)
- **Ring with orbiting dots:** RETRY x2 (Jev 0:28)
- **Dot grid** for counts, with a big number 39 (Jev 0:38)
- **Icon grid 4x3:** "which tool?" (Jev 0:26)
- **Struck-out wrong model:** `C:\` with a red strike, and `/usr` with a "user" guess struck before "Unix System Resources" (Linux 0:08, 3:24)
- **Split compare:** Windows `C:\` | Linux `/` with a vertical divider (Linux 0:15)
- **Real data table** with the relevant column highlighted: partition by date (Partition 1:00)
- **3D-ish cylinders** for databases, racks for servers, cardboard boxes for packages or artifacts (Partition, DevOps)
- **Fake product UIs** (browser window, portal, order page), with our-brand-style names (DevOps "Loan project" portal, MCP orders page)
- **Named characters** (avatars Emily, Leo, Olivia, James) carried across the whole DevOps video, plus a **newspaper prop** "THE DEVOPS TIMES 2009" for the history beat
- **Timeline rail stack:** 5 auth-method cards slide onto a numbered vertical rail (API Auth Short)
- **Racing line chart:** neon lines with glowing end-dots, a value label and a huge faded date ticker in the background ("Jun 2025") (AI Race, Database Race)
- **Toggle "BOTH"** between two lists (Partition 6:36), and a **traffic-light decision** (6:48)

## 4. Text on screen
- **Longs:** a single caption line of 4–7 words at the top centre (dark videos) or top left (DevOps light), bold geometric sans, with **1–3 keywords in purple**. That's the only "headline" text. Inside diagrams, labels are tiny caps mono (about 1.5% of frame height). **No burned-in subtitles.**
- **Shorts:** the same top caption (2 lines max, keyword purple), plus small mono labels. Big numbers use a yellow/cyan mono font (1,000 / 0.93 / 39).
- Text never fills the frame. One idea of text per screen.

## 5. Colour and theme per video
- **Base:** black (#000 with a faint radial vignette) for most Shorts and longs.
- **Per-topic accent set:**
  - Linux: green/cyan/blue/yellow/orange tiles
  - Partition: cyan/teal plus red for problems
  - Jev: magenta (the product's colour)
  - Kimi: blue plus coral (the brand colours)
  - MCP: teal
- **Newest long (DevOps) switched to a LIGHT white theme** with purple keyword, illustrated people and props. There's also a lavender light "race" Short. So they rotate the base theme per topic too.
- **Semantic colours:** red = wrong/problem/NO, green = OK/agent, yellow = numbers/attention.

## 6. Icons and illustration
- Rounded-square tiles with glow on dark, **filled** glyphs, real brand logos for tools.
- Light videos use semi-3D "flat-plus-shading" objects: buildings, boxes, racks, laptops with people.
- Line icons (wrench, refresh) appear in neon stroke on dark in Harness.
- Mixed: filled tiles for things, stroke icons for actions.

## 7. Camera and transitions
- A static camera almost everywhere.
- Change happens by elements entering (scale-pop, slide-up, draw-on lines) and by **morphing**: a tile shrinks and moves to make room, and a list grows.
- Scene changes are a quick crossfade or a "clear to black then build". No whip-pans and no zoom tours across a big canvas.
- Racing charts auto-rescale their axes.

## 8. Code
- Code appears in a dark editor card (traffic-light dots and filename tab), 4–8 lines, with the important line **highlighted with a coloured background band** or a red error line (Jev: `JSON.parse` → `SyntaxError`).
- In 7 Laws, about 60% of frames are code cards: bad version, then good version in place, then the call-out label. Code is never scrolled, always a short excerpt.

## 9. Numbers and data
- Single huge mono numbers with a small caps unit underneath ("1,000 / API CALLS", "4 / ACTIONS").
- Bar rows with numeric labels.
- Animated racing line charts with a date ticker.
- Dot grids for counts.
- Kimi uses a cost curve (2 lines diverging) for "small price difference becomes huge".

## 10. Long-video specifics
- **No YouTube chapters needed visually in dark videos.** The caption is the chapter.
- **DevOps adds a chapter pill top-right** ("01 Infrastructure" with a mini progress bar), which acts as a progress map over a 16 min video.
- **One recurring scenario or diagram** carries across the video (Linux's tree of `/`, MCP's e-commerce app, DevOps's loan system).
- **Recaps:**
  - Linux 7:00–7:36: a colour-coded 2-column "What lives where" table that fills row by row.
  - Laws: the "Number one… number seven" speed-run recap.
  - Partition: "Different reasons to use each", a 2-column table.
- **CTA:**
  - Almost **none**. Only DevOps has one, as the last line: "If this helped you connect the pieces, consider subscribing."
  - There's no like/subscribe in Linux, MCP, Laws or Partition.
  - There's no mid-roll ask.

## 11. Endings and loops
- Longs end on a one-line moral, then a recap visual, then cut.
- Shorts end on the reveal term (Harness), the thesis ("LLMs generate language. Jev is built to generate decisions."), or the last chart frame. No end card and no subscribe animation.
- Loops are rare.

## 12. Differences vs ByteCode now
- They use **less text, a static camera, a caption-as-chapter and one running scenario.** Ours tends toward multi-card tours, end cards, and spoken CTAs in longs.
- They **strike out the wrong mental model** visually. We rarely show the misconception.
- They show **numbers as giant mono figures**, dot grids and racing charts. We mostly put numbers inside cards.
- Their longs alternate dark and light base per topic. Ours are always dark.
- They have **named recurring characters and props** (newspaper, building, boxes). We have none.
- Their Shorts sometimes stop on the reveal (cliffhanger). Ours always wrap up with a summary and an end card.

## TOP 10 to adopt (own visuals only), ranked by impact
1. **One running scenario per video.** Pick a concrete fake product (e.g. "a food-delivery app") and route every concept through it. This gives the biggest clarity gain in longs.
2. **Hook = 2–3 confusion questions plus an agenda card by 0:20.** Use a numbered 3-item "you'll understand" list with colour badges, and show the misconception struck out within 0–8 s.
3. **Caption-as-chapter.** Keep ONE top caption of 4–7 words with 1–2 accent keywords that changes every 8–12 s in longs and 2–4 s in Shorts. Drop the extra on-screen text.
4. **"Wrong-model strike" pattern:** show what people assume, red strike, then the correct model. Add it to PATTERN_LIBRARY.
5. **Big-number pattern:** a giant mono figure plus a small-caps unit, and dot grids for counts. Use it for every stat.
6. **Equation stack and counter-with-progress patterns** (A + ? = B; a checklist growing while a counter ticks).
7. **A light-theme variant** for some topics (white background, illustrated objects, a purple or topic keyword), chosen per topic in STYLE_SYSTEM. It keeps the same Inter font and motion.
8. **Chapter progress pill top-right** for longs over 8 min, plus a recap table that fills row by row at the end.
9. **Code cards:** a 4–8 line excerpt, bad version then good version in place, with a highlighted line band. Never a long scroll.
10. **A no-voice data "race" Short format** (an animated line or bar race with a date ticker), as a cheap rotation slot using public data we cite.

## 3 things we already do as well or better
1. **Audio:** our -14 LUFS master, steady voice and lofi bed are louder and more consistent than theirs (about -19 to -24 LUFS).
2. **Safe-zone discipline plus a branded end card** (logo plus subscribe animation). Their Shorts have no end card and sometimes crowd the top.
3. **60fps smooth ease-out motion, real per-topic themes and a gated QC pipeline** (sha-bound approvals, sourced facts). Their motion is similar, but we verify facts and layout per post.
