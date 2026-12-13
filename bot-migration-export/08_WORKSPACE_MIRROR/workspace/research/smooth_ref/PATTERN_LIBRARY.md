# ByteCode Visual Pattern Library (studied from Cloud X Berry, our own visuals only)
Source: 12 videos in /workspace/research/cloudxberry/patterns/ (contact sheets in sheets/, grabs in grabs/). Studied 2026-10-30.
Long: TR0RU2pmMeA (networking), RXhU9-oQCjY (10 CLI tools), b4IlyJSIlL0 (backend design patterns), 3zFOJz9zi0Q (JSON vs JSONL).
Shorts: zRoLx4D5cX0 (every DB type), QA_5v_SheqU (every ML algo), qJbUnl128UQ (coding war), BTU6vUh5lZY (language personalities),
gJOZA9dUCME (salary skills), Z5uWlDfzv1s (top-20 layoffs), hEguG6t1e8k (top-10 engines), gla5bBo04os (language use cases).

## House look (what makes it "Cloud X Berry")
- Off-white/white canvas. Heading top-left, 2–4 words, bold, with ONE keyword in accent purple ("Shared **resources**"). Changes every scene, i.e. every 4–8s.
- Icons: **filled rounded-square tiles** (radius ~25%), saturated colour (blue, orange, teal, magenta, red), **white line glyph** inside. Brand logos are used as-is. Hubs are dark circles.
- Cards: white, 10–14px radius, soft drop shadow, no borders. Labels in UPPERCASE bold small caps under the icon. Mono font for code and CLI names.
- Palette: 1 accent (purple) for text, 4–6 category colours for icon tiles, red for bad and green for good.
- Motion: elements fade and scale up in place, with a stagger. Connectors draw on. The active item gets a ring or colour, and the rest dim. There are almost no hard cuts: scenes reuse the previous elements and slide them aside.
- Each long-video scene uses a DIFFERENT layout. The arrows-and-boxes flow is only one of ~15.

## Patterns
| # | Name | Looks like | Suits | Motion recipe | Ref (id @ t) | Grab |
|---|---|---|---|---|---|---|
| 1 | Layered stack | Horizontal cards stacked top→bottom, icon tile left | Layers, OSI, tech stack, ecosystem levels | Drop in bottom-up with a 0.18s stagger, then the active layer gets an outline ring and grows | b4IlyJSIlL0 @0:18 (checklist variant), TR0RU2pmMeA | /workspace/research/cloudxberry/patterns/grabs/checklist.jpg |
| 2 | Card shuffle/deck | Big centred card with a deck behind it, the front card flies off | Top-N tools, "one by one", personalities | The deck fades in, the front card slides right and rotates 10° every 0.7s, and the deck advances with ease-out | BTU6vUh5lZY @0:05 (hero card swap) | /workspace/research/cloudxberry/patterns/grabs/hero_spotlight.jpg |
| 3 | Split VS | Two header cards + VS badge, paired rows | X vs Y, junior vs senior, SQL vs NoSQL | Headers rise, VS scales in, rows reveal left then right (0.09s apart) | TR0RU2pmMeA @2:58 (IPv4 vs IPv6), 3zFOJz9zi0Q | /workspace/research/cloudxberry/patterns/grabs/split_compare.jpg |
| 4 | Tile grid + highlight | Grid of round filled tiles, one changes colour and rings | "Many vs one", scale, factory/singleton, data points | Diagonal wave pop-in (0.06s per diagonal), then the target scales 1.25 with a halo while the others dim to 45% | b4IlyJSIlL0 @3:06 | /workspace/research/cloudxberry/patterns/grabs/tile_grid_highlight.jpg |
| 5 | Rank ladder / bars | Rows: rank, icon, label, progress bar, value | Rankings, easiest→hardest, salary skills, benchmarks | Rows slide in from the left with a stagger, bars fill over 0.9s and the number counts up | RXhU9-oQCjY @4:18, gJOZA9dUCME @0:05 | /workspace/research/cloudxberry/patterns/grabs/ranked_bars.jpg, /workspace/research/cloudxberry/patterns/grabs/meter_tiers.jpg |
| 6 | Hub / orbit | Dark centre hub, ring, satellites with spokes | One tool and its ecosystem, "everything talks to X", gateways | Hub pops, ring draws (1.2s), spokes extend and satellites pop at 0.12s intervals | RXhU9-oQCjY @0:09, b4IlyJSIlL0 @0:01 | /workspace/research/cloudxberry/patterns/grabs/hub_orbit.jpg, /workspace/research/cloudxberry/patterns/grabs/ring_hub.jpg |
| 7 | Icon card row | 3–5 white cards, each with a filled tile and an UPPERCASE label | "N things that…", components, roles | Cards rise left→right with a 0.09s stagger | b4IlyJSIlL0 @3:22 | /workspace/research/cloudxberry/patterns/grabs/icon_card_row.jpg |
| 8 | Terminal / code window | Dark rounded window, mono text typing, output rows | CLI, commands, code smell, config | The window scales in, lines type at ~30 chars/s and the key line highlights | RXhU9-oQCjY @1:29 | /workspace/research/cloudxberry/patterns/grabs/terminal.jpg |
| 9 | Document window | White doc card with header bar, highlighted lines | File formats, JSON, configs, logs | Lines stagger in, then one record "streams" out as a pill along a track | 3zFOJz9zi0Q @3:22 | /workspace/research/cloudxberry/patterns/grabs/doc_window.jpg |
| 10 | Gauge / donut | Ring percentage with a big number | Savings, usage, success rate | The arc sweeps with ease-out and the number counts | RXhU9-oQCjY @0:58 | /workspace/research/cloudxberry/patterns/grabs/gauge.jpg |
| 11 | Dot grid | Hundreds of small dots / commit squares | "Thousands of…", volume, history | A fast raster fill, then one dot lights up | RXhU9-oQCjY @1:22 | /workspace/research/cloudxberry/patterns/grabs/dot_grid.jpg |
| 12 | Branch tree | A root node with elbow connectors to 3–5 leaves | Category → types, decision, "where it's used" | Root, then connectors draw, then leaves pop | b4IlyJSIlL0 @1:30, RXhU9-oQCjY @6:18, zRoLx4D5cX0 @0:03 | /workspace/research/cloudxberry/patterns/grabs/tree_branch.jpg, /workspace/research/cloudxberry/patterns/grabs/tree_regex.jpg, /workspace/research/cloudxberry/patterns/grabs/category_branch.jpg |
| 13 | Segmented pipeline | A horizontal bar of segments with labels below | Process steps, growth, "requirements keep changing" | Segments fill left→right | b4IlyJSIlL0 @0:26 | /workspace/research/cloudxberry/patterns/grabs/segmented_pipeline.jpg |
| 14 | Scene container | A house or phone outline containing devices | Private/public, inside vs outside, scopes | The container draws, then the items drop in | TR0RU2pmMeA @4:18 | /workspace/research/cloudxberry/patterns/grabs/scene_container.jpg |
| 15 | Timeline race (line chart) | Year counter + lines racing | History, "the X war", popularity over time | The year ticks, the lines draw, and the leader's label follows | qJbUnl128UQ @0:16 | /workspace/research/cloudxberry/patterns/grabs/timeline_race.jpg |
| 16 | Ranking table / tier bands | A table with coloured rows, or tier bands (green/yellow/red) | Top-20 lists, tier lists, layoffs | Rows wipe in top→bottom, then the tier colour floods | Z5uWlDfzv1s, hEguG6t1e8k | /workspace/research/cloudxberry/patterns/grabs/ranking_table.jpg, /workspace/research/cloudxberry/patterns/grabs/tier_bands.jpg |
| 17 | Row banners | A full-width coloured bordered row per item: logo plus use-case icons | Language use cases, "X is used for" | Rows slide in and their icons stagger within the row | gla5bBo04os | /workspace/research/cloudxberry/patterns/grabs/row_banners.jpg |
| 18 | Flow (arrows & boxes) | Our current map | How X works / a request journey ONLY | (existing pilot) | mZ27vUoOEB0 | — |

## Topic → pattern picker
| Topic type | Primary | Secondary (pick 1–3) |
|---|---|---|
| Every X explained (DB types, ML algos) | Branch tree (12) | Card shuffle (2), Icon card row (7), Rank ladder (5) |
| How X works (request, DNS, CI/CD) | Flow (18) | Stack (1), Scene container (14), Terminal (8) |
| X vs Y | Split VS (3) | Gauge (10), Doc window (9), Tile grid (4) |
| Career / skills / Top-N | Rank ladder (5) | Card shuffle (2), Icon card row (7), Segmented pipeline (13) |
| Language rankings / personalities | Rank ladder (5) | Card shuffle (2), Row banners (17), Timeline race (15) |
| Tools (CLI, devtools) | Card shuffle (2) | Terminal (8), Hub (6), Gauge (10) |
| Architecture / design patterns | Hub/orbit (6) | Tile grid (4), Tree (12), Stack (1) |
| History / "war" / trends | Timeline race (15) | Rank ladder (5), Tier bands (16) |
| Scale / volume | Dot grid (11) | Tile grid (4), Gauge (10) |

## Rules
1. **Every Reel uses 2–4 different patterns. The arrows-and-boxes flow may be at most one of them, and only for "how X works" journeys.** Change the pattern or heading every 4–8s, and change the visual every 2–3s.
2. Use only filled rounded icon tiles from Tabler (@tabler/icons-react, installed) or an equivalent proper set. No hand-drawn SVG icons. Brand marks come from Tabler's brand set.
3. Keep exactly the pilot.mp4 system: Inter at the same sizes and weights (headline 58–62/800, labels 36–44/700, sub 26–34/500), 60fps, Easing.bezier(0.22,1,0.36,1) with no bounce, a 0.09s stagger, and the camera glide bezier(0.45,0,0.2,1) over 1.1s with no cuts.
4. All content stays inside the safe box x 40–940, y 285–1635. End with the logo and SUBSCRIBE/bell end card (1.8s, nothing spoken).
5. Use our own palette per topic (theme tokens) and never their assets or logo.

## Implemented components (Remotion)
/workspace/research/smooth_ref/pilot/app/src/patterns/: common.tsx (motion, Tile, Heading, SAFE), Stack.tsx, CardShuffle.tsx, SplitVS.tsx, TileGrid.tsx, RankLadder.tsx, HubOrbit.tsx, EndCard.tsx, index.ts.
Demo: src/PatternsDemo.tsx, composition "PatternsDemo", rendering to /workspace/research/smooth_ref/patterns_demo.mp4 (contact sheet: patterns_demo_contact.jpg).
Usage: `<RankLadder t={localSeconds} T={theme} title={['Easiest','to hardest']} items={[{label,v,I:IconBrandPython}]}/>` placed in a 900x1350 box at SAFE.x0/y0.
