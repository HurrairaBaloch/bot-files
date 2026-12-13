# REVIEW PACK: YouTube Short #71 (YouTube-first), 2026-11-06 PKT
Status: NOT UPLOADED. Waiting on tech expert APPROVE for this exact sha. Planned slot: 2026-11-08 15:00 PKT (picker (GMT+0500) Local Time).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/71-remotion-claude-md-agents/out/reel.mp4
- Also copied to: /workspace/youtube/bytecodemedia_yt/shorts_queue/71-remotion-claude-md-agents/reel.mp4 (same bytes)
- sha256: e2bf1064b51dcd8dab789a0f01de6d22dd4bd315868e5c4d4870085f17231fe9
- ffprobe: 42.60s, 1080x1920 h264 60 fps yuv420p + aac 48 kHz stereo
- Loudness (ebur128): -14.04 LUFS, true peak -1.48 dBFS, LRA 1.8 LU
- blackdetect (d=0.5 pix_th=0.10): none
- freezedetect (n=0.003 d=2): several holds under 3s, plus 3.02s from 37.72s to 40.73s (checklist finishing before the end card). Official content-area hold scan (soft_max_hold_3s): PASS, longest static stretch 3.00s from 37.50s (at the 3.0s limit, not over it). The extra 0.02s on freezedetect is the known whole-frame sensitivity; captions are excluded from the official scan.
- Word match (faster-whisper vs script): 0.894. captions.srt is built from work/words.json. The CLAUDE.md / AGENTS.md TTS spell-out ("Claude M D", "Agents M D") makes a few tokens interpolate; the on-screen words stay CLAUDE.md and AGENTS.md.
- End card: ByteCode logo + SUBSCRIBE (out/end_card.png) on the light sky background.
- Pipeline ALL_GATES: FAIL only because caption_bounds.py raised IndexError: index 0 is out of bounds for axis 0 with size 0 (empty column mask on a gradient-theme false-positive row). Every other hard gate passed, including first-frame, empty-frame, safe_zone_4x5_icons (max_outside_px=0), end card, and bottom_caption_no_unspoken_preview. Independent measurement that skips empty xs (out/caption_bounds_safe.json): top_min_y=326 (limit 285), bottom_max_y=1588 (limit 1635), pass=True. Please eyeball frames/f_0s.png through last.png; captions sit in the usual band, same engine as #70 (which passed caption_box_in_safe at top 334 / bottom 1583).
- Soft WARN: motion set ['springwords', 'typing'] matches remotion-port-already-in-use (#68, Nov 6 15:00), which is four slots away and not the same day. Patterns (code / equation / rail / checklist) and the light sky theme are different.

## Key frames (frames/; sheet.png = 0, 1, 3s, last)
- 0s: light cloud-sky canvas. Top caption "Just prompt the AI harder?". Guess-the-output code card in BAD state: no project rules file, "You: explain my repo again", output "> forgets your repo". No struck icon card and no red x. Content is on frame 0.
- 1-2s: same BAD card while the hook is spoken. Word captions appear only when spoken.
- 3s: card swaps to GOOD: "CLAUDE.md at repo root", "Agent: reads rules first", output "> loads project rules" (payoff at 3.0s).
- 3.6-4.8s: session-start GOOD card stays on screen (CLAUDE.md / loads project rules), paired with the spoken "Wrong." See frames/t3p6.png and frames/t4p8.png. Not a lone giant word.
- 5.13s+: springwords "Every / session / starts / fresh" in a 900px-tall box at size 108. All four words, including "fresh", are fully visible (frames/t7p8.png, frames/t8p6.png). Top caption is the one-line 4-word "Every session starts fresh" (was the wrapping 5-word "Fresh context every new session").
- 10s: typing terminal `cat CLAUDE.md`.
- 16s: equation "No CLAUDE.md" then "AGENTS.md" = "Rules still load".
- 22s: rail of build commands / folder layout / hard don'ts.
- 28s: second guess-the-output card, vague CLAUDE.md vs concrete pnpm / test / no main push rules.
- 36s: recap checklist ticking through the four points.
- last: ByteCode logo + SUBSCRIBED end card on the light sky background.
- Cover (out/cover.png): light sky, "CLAUDE.md / Make AI agents remember / AGENTS.md works too". Clearly different from #70's slate/purple cover.

## Transcript (transcript.txt; captions.srt from word timestamps)
Just prompt harder. The AI agent will remember your repo. Wrong.
Every Claude Code session starts with a fresh context window.
Put the rules in a CLAUDE.md file at the project root. Claude reads it at session start.
No CLAUDE.md? Claude Code can load AGENTS.md instead.
Write build commands, folder layout, and hard don'ts. Keep it short and concrete.
Example: always use pnpm, run pnpm test before commit, never push straight to main.
Stop re-explaining the repo. Write CLAUDE.md once. Which rule first? Comment it.

## Facts (checked 2026-11-06 PKT against https://code.claude.com/docs/en/memory)
- "Each Claude Code session begins with a fresh context window." Direct from the docs.
- CLAUDE.md files "give Claude persistent instructions" and "Claude reads them at the start of every session."
- Project file: ./CLAUDE.md or ./.claude/CLAUDE.md.
- AGENTS.md: Claude Code can read AGENTS.md as project instructions when there is no CLAUDE.md or CLAUDE.local.md in the working directory or above it. If both exist, it reads CLAUDE.md only (unless the Project instructions setting is changed). Direct AGENTS.md support requires Claude Code v2.1.277 or later. The Short says "can load AGENTS.md instead", which matches the default fallback.
- Suggested contents (commands, layout, don'ts) match the docs' examples: project architecture, coding standards, common workflows. The pnpm / test / no-main-push lines are an example scenario, not a quoted Anthropic snippet.
- MCP (EpeMZ5GYpXI) is a different topic (tool protocol). Related is therefore 52Esovl-QW4, not the MCP long.

## C1 sandbox
- No executed program with a claimed numeric or stdout result. The session-start card and the CLAUDE.md example are illustrated file/session text, not compiled code. C1 is N/A.

## Similarity (evidence/similarity_framehash.txt)
```
# dHash 256-bit Hamming vs recent Shorts; <40 = near-duplicate
42-neon-every-api-style-explained frame0 107 | last 103
46-neon-env-file-plain-english frame0 99 | last 81
47-neon-git-vs-github frame0 99 | last 89
48-neon-java-char-plus-char frame0 96 | last 84
49-neon-tabs-vs-spaces frame0 78 | last 82
50-neon-aws-vs-azure frame0 89 | last 83
51-neon-cicd-plain-english frame0 94 | last 82
52-neon-linux-folders-plain-english frame0 97 | last 77
53-neon-5-ways-devs-use-ai frame0 107 | last 91
54-neon-languages-easiest-to-hardest frame0 99 | last 95
55-neon-skills-hired-faster frame0 97 | last 83
56-remotion-backend-one-map frame0 72 | last 70
57-remotion-junior-mid-senior frame0 72 | last 58
58-remotion-cs-concepts-map frame0 85 | last 55
59-remotion-cpu-gpu-tpu-npu frame0 91 | last 65
60-remotion-senior-code-rules frame0 68 | last 54
61-remotion-vpn-how-it-works frame0 85 | last 65
62-remotion-uuid-vs-autoincrement frame0 87 | last 57
63-remotion-hugging-face-plain-english frame0 93 | last 67
64-remotion-laptop-specs-coding frame0 89 | last 69
65-remotion-fastest-growing-tech-jobs frame0 99 | last 63
66-remotion-url-vs-uri-vs-urn frame0 85 | last 71
67-remotion-password-already-leaked frame0 96 | last 70
68-remotion-port-already-in-use frame0 79 | last 77
69-remotion-ai-engineer-path-2026 frame0 86 | last 62
70-remotion-unix-vs-linux frame0 74 | last 5
```
Frame 0 closest recent Short is 60-remotion-senior-code-rules at 68 bits (threshold 40). Not a near-duplicate. Hamming vs #70 frame 0 is 74 bits.

## Look vs neighbouring slots
- Nov 8 11:00 #70 Unix vs Linux (systems-slate, light gray, purple/cyan): this Short is cloud-sky (light blue, blue/orange). Same day, both light, but different hues and different hook templates (number reveal vs guess-the-output).
- Nov 7 15:00 #69 AI engineer (career-moss, dark): light vs dark.
- Next planned neighbour Nov 9 11:00 #72 SSH is network-teal (dark) in the topic plan, so not a light-sky twin.

## Fixes made this turn (do not upload the first render)
The interrupted 13:22 pack rendered dark ai-purple with the banned struck icon card + red x, ran 46.8s (over the 45s YouTube-first cap), and had a 10.5s hold. Re-rendered so that:
1. Theme is cloud-sky (light/bright), as required for both Nov 8 Shorts.
2. Hook is a guess-the-output code card (BAD "> forgets your repo" → GOOD "> loads project rules"), not a struck card.
3. VO was shortened (AGENTS.md sentence and the last ask) so the file is 42.60s including the 1.8s end card.
4. Overlapping rail+typing and code+springwords at the same timestamp were separated. A visual now covers the "write commands / layout / don'ts" section.
5. Official hold scan is 3.00s (was 3.75s / 10.5s on earlier cuts).
6. Cover rebuilt in cloud-sky so it matches the video, not the old dark purple cover.
7. Final loudnorm to -14.0 LUFS.

## REVISE (tech expert, score 78, 2026-11-06 PKT)
Notes asked for three layout fixes. This file is the re-render. Do not upload the previous sha 77ee5106d2f8e74741a04429167ff013cdcc5f6311bd05ea5b765497b7a42cf5.

1. Clipped "fresh" (~6-9s): the springwords box was only 400px tall, so a 170px four-word stack overflowed and "fresh" never fully appeared. It is now height 900, size 108. At ~7.8-8.6s every word reads fully, with the sub "new context window" under it.
2. Top caption wrap: "Fresh context every new session" (5 words) wrapped. It is now "Every session starts fresh" (4 words, matches the spoken line) and stays on one line.
3. ~3.5-5s lone giant word: springwords used to start at 4.29s ("Wrong"), which faded the session card and then clipped "Every" as well, leaving a near-empty screen. Springwords now start at 5.13s ("Every Claude"), so 3.5-5.0s keeps the session GOOD card on screen.

Gates after re-render: official max hold still 3.00s from 37.50s (at the limit, PASS). Pipeline caption_box_in_safe still fails with the same caption_bounds.py IndexError on a gradient false-positive row; independent measure PASS (top_min_y=326, bottom_max_y=1588). Soft WARN unchanged: motion set ['springwords', 'typing'] matches #68 Port (four slots away). empty_frame min_lit improved to 96.58%.
Loudness after loudnorm: -14.04 LUFS, true peak -1.48 dBFS.

## Metadata
- Title (49 chars): CLAUDE.md: The File That Makes AI Agents Remember
```
92 | CLAUDE.md: The File That Makes AI Agents Remember | search phrase first, matches the cover and the plan title
87 | CLAUDE.md: Stop Re-Explaining Your Repo Every Session | spoken payoff, weaker on AGENTS.md
84 | Why Your AI Agent Forgets the Repo (Use CLAUDE.md) | problem-first, longer
78 | CLAUDE.md vs AGENTS.md: Make Coding Agents Remember | useful secondary keywords
```
- Description (0 angle brackets, no Instagram or Facebook line): see description.txt
- Tags (14, 218 chars): claude.md, claude code, agents.md, ai coding agents, claude code memory, project instructions, anthropic claude, llm agents, coding with ai, ai for developers, software engineering, programming, coding, developer tools
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment (post once public): Every Claude Code session starts fresh. Put concrete rules in CLAUDE.md at the repo root, or use AGENTS.md if you have no CLAUDE.md. Which rule would you add first? How ChatGPT actually works: https://youtu.be/52Esovl-QW4
- Comment question: Which rule would you add first? Comment it. Matches the spoken end line.
- Playlist: AI for Developers: LLMs, RAG & Agents
- Related video: 52Esovl-QW4 (oEmbed 200, title "How ChatGPT Actually Works (It Finally Makes Sense)", author ByteCode Media). AI/LLM software routing. MCP long EpeMZ5GYpXI is the runner-up (tool protocol, less direct). After the planned Wed Nov 11 CLAUDE.md long is public, switch Related to that id and log the old value.
- Thumbnail: out/cover.png (and cover.png). Not made for kids. Altered content: No. Science & Technology, English.
- Slot: 2026-11-08 15:00 PKT. Read the (GMT+0500) picker label before saving.
- Do not upload until tech expert writes APPROVE.json for sha e2bf1064b51dcd8dab789a0f01de6d22dd4bd315868e5c4d4870085f17231fe9.
