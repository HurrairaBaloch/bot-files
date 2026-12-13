# REVIEW PACK: YouTube Short #69 (as-is repost of approved fb-in Reel), 2026-11-05
Status: NOT UPLOADED. YouTube metadata is waiting for tech expert APPROVE/REVISE. Planned slot: 2026-11-07 15:00 PKT (picker (GMT+0500) Local Time).

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/69-remotion-ai-engineer-path-2026/reel.mp4
- sha256: cc3c1178ce782586865a4364557f91606d696e1a0c8c19599a8eb8672efb6358. Byte-identical to /workspace/instagram/reels/remotion-ai-engineer-path-2026/out/reel.mp4 (cmp exit 0). Matches out/APPROVE.json (tech expert APPROVE 88, 2026-11-04), PUBLISHED.json and the brief. See evidence/sha256.txt.
- Live: FB 2026-11-05 10:30 PKT, https://www.facebook.com/reel/1631803812015486 (published_at 10:30:00 PKT, caption_verified true, not shared to IG).
- ffprobe: 52.60s, 1080x1920 h264 60 fps yuv420p + aac 48 kHz stereo
- Loudness (ebur128): -14.0 LUFS, true peak -1.4 dBFS, LRA 2.1 LU
- blackdetect (d=0.5 pix_th=0.10): none
- freezedetect (n=0.003 d=2): 1 hold: 17.37s for 2.52s. Under 3s. fb-in's soft gate says the longest static stretch is 3.25s from 17.25s, and tech expert's Reel APPROVE says 'my hold scan max 0.77s (soft-gate 3.25s at 17.25s is not a real hold)'. It's the approved file, as-is.
- Scene cuts (scene>0.3): none
- Word match (fb-in words.json): 0.81. The captions are the rendered on-screen word captions; captions.srt is built from the same word timestamps.
- tech expert Reel note: "sha verified; my hold scan max 0.77s (soft-gate 3.25s at 17.25s is not a real hold); captions spoken-only; no numbers/salary claims; career-moss clear of graphite/navy/copper/coral/purple. Becomes YT Short Nov 7 15:00."
- Sources and code:
  - No numbers, salaries or market claims in the video (tech expert: 'no numbers/salary claims'). The 6 steps are a learning path, not a factual claim that needs a source.
  - Code on screen (step1.py): def total(prices): return sum(prices); print(total([3, 4])). Sandbox (evidence/code_run_output.txt): python3 prints 7, which matches the on-screen output '7'. C1 passes.
  - The evals table (refund question / login question / typo in query, old vs new prompt) is an illustrative example and is not presented as data.

## Key frames (frames/; sheet.png = 0, 1, 3s, last)
- 0s: dark career-moss canvas. Top caption 'No maths PhD needed'. A dark green card with a graduation-cap icon reads 'You need a maths PhD', already struck through in red with a red x badge.
- 1s: same card. 'maths PhD' is lit lime in the top caption. Word captions 'No maths PhD'.
- 2s/3s: the struck card dims, and a lime-check card '6 skills, in order' appears with the note 'skills and steps, not degrees' (payoff at 2.6s).
- last: shared ByteCode logo + SUBSCRIBED end card.
- On-screen labels (onscreen.json): No maths PhD needed / You need a maths PhD / 6 skills, in order / Build products on models / 6 steps one path / Step 1: Python that works / def total(prices): / Step 2: call model APIs / prompt → model → reply / Step 3: learn LLM basics / Tokens / Context windows / Why models make things up / Step 4: RAG your docs / your docs / prompt / model / Step 5: evals prove it / Step 6: deploy and watch / Ship it / log calls / watch cost / Python / Model APIs / LLM basics / RAG / Evals / Deploy / Which step? Comment the number / Build on top of models / products, not new maths

## Transcript (transcript.txt; captions.srt from fb-in word timestamps)
No maths PhD needed to become an AI engineer.
The job is building products on top of models. Here's the path in six steps.
Step one: Python, well enough to write and debug real scripts.
Step two: call model APIs. Send a prompt, read the reply, handle errors and cost.
Step three: LLM basics. Tokens, context windows, and why models make things up.
Step four: RAG. Pull the right pieces of your own docs into the prompt.
Step five: evals. Test outputs on real examples, so you know a change actually helped.
Step six: deploy it behind an API, log every call, and watch speed and cost.
Six steps, in order. Which step are you on? Comment the number.

## Similarity (evidence/similarity_framehash.txt)
```
# dHash 256-bit Hamming, #69 vs recent (#49-#67 incl. #64 Qz4lGJZ0vIw and #65 Ke4oiNdXfew, + the other Nov 5 fb-in Short); <40 = near-duplicate
49-neon-tabs-vs-spaces frame0 84 | last 87
50-neon-aws-vs-azure frame0 79 | last 83
51-neon-cicd-plain-english frame0 92 | last 86
52-neon-linux-folders-plain-english frame0 81 | last 85
53-neon-5-ways-devs-use-ai frame0 97 | last 85
54-neon-languages-easiest-to-hardest frame0 93 | last 96
55-neon-skills-hired-faster frame0 95 | last 78
56-remotion-backend-one-map frame0 80 | last 75
57-remotion-junior-mid-senior frame0 72 | last 64
58-remotion-cs-concepts-map frame0 73 | last 33
59-remotion-cpu-gpu-tpu-npu frame0 61 | last 32
60-remotion-senior-code-rules frame0 78 | last 36
61-remotion-vpn-how-it-works frame0 67 | last 30
62-remotion-uuid-vs-autoincrement frame0 57 | last 7
63-remotion-hugging-face-plain-english frame0 39 | last 8
64-remotion-laptop-specs-coding frame0 57 | last 8
65-remotion-fastest-growing-tech-jobs frame0 59 | last 10
66-remotion-url-vs-uri-vs-urn frame0 73 | last 29
67-remotion-password-already-leaked frame0 48 | last 8
68-remotion-port-already-in-use frame0 79 | last 20
```
Frame 0 is 39 bits from #63 Hugging Face (just under the 40 near-duplicate line). Both use the same struck-card layout at the same position, and dHash is greyscale structure only. The colours are ai-purple vs moss, the text and icon differ, and #63 was Nov 4 15:00 (5 slots earlier). Every other recent Short is 48 or more bits away (closest are #67 at 48 and #62/#64 at 57). The last frame is under 40 vs #58-#68 only because of the shared end card.

## Look vs neighbouring slots (theme colours from engine themes.json, deltaE76)
- Nov 7 11:00 #67 QwjzLk8taHo password (code-graphite, dark, same day): bg dE 38.0, min accent dE 41.0. Passes the dE 20 bar, but both are dark canvases (moss green vs near-black). They are distinguishable but less contrast than a light vs dark pair.
- FLAG (template): #69 directly follows #67 on the same day, and both open on the struck icon card + red x. With #68 at Nov 6 15:00 that's 3 struck-card hooks in a row.
- Nov 6 15:00 #68 port (terminal-green, light): bg dE 69.9, min accent dE 36.1.
- Nov 6 11:00 #65 tech jobs (security-navy): bg dE 53.3, 3 slots away. #65 is also a career topic (Related t_uXaF6orNk, same as #69), but the colours and hook (MYTH stamp) differ.
- Nov 8 11:00 / 15:00: not planned yet. Avoid another dark-graphite, navy or copper theme there (career-moss vs hardware-copper is bg dE 38.3 but min accent dE 14.0).
- fb-in's soft theme gate (evidence/theme_diff.json) passed: career-moss differs from the 3 previous Reels (dE 20 or more).

## Metadata
- Title: AI Engineer in 2026? No PhD Needed, Just These 6 Skills (55 chars)
```
90 | AI Engineer in 2026? No PhD Needed, Just These 6 Skills | "AI engineer" first, year + number, curiosity (myth busted); honest: the video gives 6 skills in order
88 | AI Engineer Roadmap 2026: 6 Skills, No PhD Needed | strong search phrase "ai engineer roadmap", slightly flatter
84 | How to Become an AI Engineer in 2026 (6 Steps) | exact search phrase, but opens on a bare "How to"
80 | Python, APIs, RAG, Evals: The AI Engineer Path | keyword list, weak curiosity
```
- Description (0 angle brackets):
```
AI engineer in 2026? You don't need a maths PhD. The job is building products on top of AI models. Here is the AI engineer roadmap in 6 skills, in order:
1. Python: write and debug real scripts.
2. Model APIs: send a prompt, read the reply, handle errors and cost.
3. LLM basics: tokens, context windows, and why models make things up.
4. RAG: pull the right pieces of your own docs into the prompt.
5. Evals: test outputs on real examples, so you know a change actually helped.
6. Deploy: ship it behind an API, log every call, and watch speed and cost.

Watch next: How to Use AI as a Developer: 7 Senior Dev Rules: https://youtu.be/t_uXaF6orNk

Follow: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336
Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Which step are you on? Comment the number.
```
- Tags (15, 215 chars): ai engineer, ai engineer roadmap, how to become an ai engineer, ai engineer 2026, ai engineering, llm basics, rag, model apis, llm evals, python for ai, ai career, tech career, coding, programming, software engineer
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Pinned comment (post once public): No maths PhD needed. The path: 1 Python, 2 model APIs, 3 LLM basics, 4 RAG, 5 evals, 6 deploy. Which step are you on? Comment the number. How senior devs use AI day to day: https://youtu.be/t_uXaF6orNk
- Comment question: Which step are you on? Comment the number. It matches the spoken end line 'Which step are you on? Comment the number.' and the final top caption 'Which step? Comment the number'.
- Playlist: Coding Interview Prep. Career Shorts in uploaded.json: #55 '6 Developer Skills That Get You Hired Faster' and #57 'Junior vs Mid vs Senior Developer' used Coding Interview Prep, and #65 'Tech Jobs Are Shrinking' used ByteCode Shorts: Coding Tips & Gotchas. Coding Interview Prep is the majority career pick. Alternative: AI for Developers: LLMs, RAG & Agents, since the content is all AI skills.
- Related video: t_uXaF6orNk (How to Use AI as a Developer: 7 Senior Dev Rules)
  - Why: Career long video. It is the same Related used by the other career Shorts #57 (Junior vs Mid vs Senior) and #65 (tech jobs), and fb-in's approved FB caption already links it as the deep dive. No AI-engineer roadmap long video exists. The alternative is 52Esovl-QW4 (How ChatGPT Works), which matches the LLM-basics step, but the rule for AI/LLM software Shorts is about explainers, and this is a career Short.
- Thumbnail: cover.png (fb-in approved). Not made for kids. Altered content: No. Science & Technology, English.
- Slot: 2026-11-07 15:00 PKT. Studio: picker (GMT+0500) Local Time, 15:00; read zone label before saving.
- vidIQ: not checked (no browser for this build).
