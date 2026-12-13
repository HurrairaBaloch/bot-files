---
name: yt-shorts
description: >-
  Find the Shorts hiding inside a long video and write them, using the
  transcript to pick self-contained moments. Use for cutting a video into
  Shorts, clipping, or repurposing.
---
# yt-shorts

From github.com/Jakeschincariol/youtube-agent-skill. A Short cut from a long video is not the best moment; it is a moment that **survives without the video around it**.

## Picking
Find spans of 20-55 seconds where all three hold:
1. It opens on a complete thought (no dependence on the previous minute).
2. There is a turn: a claim, then something that complicates or proves it.
3. It ends on a line, not a trail-off.
Rank candidates and show the top five with timecodes and first line.

## Writing each one
- **A NEW first line.** Score it with `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-script\hookscore.py --hook "..."`.
- **On-screen text for the first two seconds**, different words from the spoken line.
- **A loop point**: what the last line sets up so the first line answers it.
- Vertical framing note: what a 16:9 to 9:16 crop loses and whether it matters.

## The gate
Nothing publishes by itself. End with: ship it, or change it?
