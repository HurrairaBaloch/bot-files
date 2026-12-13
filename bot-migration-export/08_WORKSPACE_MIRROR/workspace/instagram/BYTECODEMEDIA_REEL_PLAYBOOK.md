> ## CURRENT RULES (user, 2026-10-02) — READ FIRST, override everything below (full block: top of MASTER_REEL_INSTRUCTIONS.md)
> - 2 Reels/day, **FACEBOOK ONLY**, **11:00 + 21:30 PKT** from 2026-10-03 (**11:00 = Facebook only, never Instagram**, until the user says otherwise). 2026-10-02 only: ASAP + 20:00, the 21:30 run SKIPS. 15:00/18:00 PAUSED.
> - `pipeline/build_reel_v4.py` mandatory; `build_reel_v2.py` legacy/FORBIDDEN.
> - **Voice FIXED: en-US-AndrewNeural (+6%), never rotate.** Format, music, SFX set and cover style each differ from the previous Reel (enforced; logged in rotation-log.md). Light + dark backgrounds both rotate (no dark-only rule).
> - Topics from `BYTECODEMEDIA_CALENDAR_V2.md` → "WEEK PLAN 2026-10-03 → 2026-10-09": mostly broad interview/fundamental topics with strong hooks, occasional advanced; one idea per Reel.
> - Proof/result in the first 1.5 s, first frame readable with sound off, first spoken line = on-screen hook, new visual every 1–3 s, never cover code with text.
> - Exactly 5 hashtags, ALL topic-matched (no #coding/#programming/#tech/#developer fillers).

# Bytecodemedia Reel Playbook (LOCKED 2026-09-20)

## Retention structure — EVERY video

- **0–2 sec hook:** Question, wrong assumption, or bold claim  
  ("Most devs get rate limiting wrong" / "This is why your RAG app hallucinates")
- **2–5 sec:** State exactly what they'll learn/see in one sentence (topic crystal clear)
- **5–45 sec:** The actual explanation — show it, don't just say it  
  (code appearing as mentioned, diagram animating the flow, before/after)
- **Last 5–10 sec:** One clear takeaway line + soft CTA  
  ("Follow for more backend deep-dives")
- **Rule:** One concept per video, no exceptions. If it needs more → series.

Also: same cover on every platform; FIXED Andrew voice + rotating format + music + cover (v4, never back to back); clear What/How; best animations; no gimmick text. **2026-09-29: build with `pipeline/build_reel_v4.py`; see "V4 MULTI-FORMAT ROTATION" in MASTER_REEL_INSTRUCTIONS.md (overrides this file).**

## Topic bank — rotate, no repeats within 2 weeks

### Backend & System Design
1. Load balancing algorithms explained
2. Caching strategies (cache-aside, write-through, write-back)
3. Database indexing — why queries get slow
4. Horizontal vs vertical scaling
5. Message queues (Kafka/RabbitMQ) — why you need one
6. CAP theorem in plain terms
7. Idempotency in APIs — why it matters
8. Connection pooling explained
9. Database sharding basics
10. Circuit breaker pattern

### Rate Limiting (series — 4 parts, in order)
11. Part 1: Why rate limiting exists (the problem)
12. Part 2: Token bucket algorithm explained
13. Part 3: Sliding window vs fixed window
14. Part 4: Distributed rate limiting across servers

### API Design
15. REST vs GraphQL — real tradeoffs
16. API versioning strategies
17. Pagination done right (cursor vs offset)
18. Webhooks explained simply
19. API authentication: API keys vs OAuth vs JWT

### LLM & RAG (series — 5 parts, in order)
20. Part 1: What RAG actually is (the problem it solves)
21. Part 2: Chunking strategies for RAG
22. Part 3: Embeddings explained simply
23. Part 4: Vector databases — how retrieval works
24. Part 5: Why your RAG app is hallucinating (and fixes)

### Tokens & LLM Economics
25. How tokenization actually works
26. Context window explained — why bigger isn't always better
27. Token costs compared across providers (GPT/Claude/Gemini/Grok)
28. Why your LLM API bill is high (and how to cut it)
29. Prompt caching — how it saves money

### Agentic AI & MCP (series — 4 parts, in order)
30. Part 1: What is an AI agent, really (not hype)
31. Part 2: How MCP (Model Context Protocol) works
32. Part 3: Building a simple agent with tool-calling
33. Part 4: Multi-agent systems — when one agent isn't enough
34. Common agent failure modes (infinite loops, bad tool choice)

### Prompt Engineering
35. Few-shot vs zero-shot prompting
36. Chain-of-thought prompting explained
37. System prompts vs user prompts — the difference
38. Structured output from LLMs (JSON mode)

### LLM Integration Patterns
39. Streaming responses — why and how
40. Function calling / tool use explained
41. Handling LLM rate limits gracefully in your app
42. Fallback strategies when an LLM API fails
43. Fine-tuning vs RAG vs prompting — when to use which

### Java
44. Java garbage collection explained simply
45. Java concurrency: threads vs virtual threads (Project Loom)
46. Common Java memory leak causes
47. Spring Boot: what dependency injection actually does
48. Java Streams API — practical examples

## Series order rule
Within Rate Limiting, RAG, and Agentic/MCP series: never skip ahead — Part N only after Part N-1 is published. Prefer Part 1 foundational "what/why" before deeper parts. Track last 14 days of topics in rotation-log — no repeat within 2 weeks.


## Day calendar
See `/workspace/instagram/BYTECODEMEDIA_DAY_CALENDAR.md` and `calendar-progress.json`. Prefer calendar order over free rotation.


## Visual themes — DYNAMIC (LOCKED 2026-09-23)

User feedback: every Reel looked the same (navy/blue BG + blue thumbnail). That is banned.

**Rules (every Reel, no exceptions):**
1. Video frames AND the custom cover/thumbnail MUST share one theme for that Reel.
2. Consecutive Reels MUST look different: v4 rotates format, variant, music, SFX and cover (voice FIXED: en-US-AndrewNeural) (`pipeline/v4/rotation.py`). `palettes.py` is v2-legacy.
3. Do NOT hardcode `#0B1220` / navy as the default for every build.
4. (v2 legacy) `palettes.pick_next_theme()`; in v4 the format variant is the theme and video + cover share it automatically.
5. Write `out/theme.json` with the chosen theme id.
6. Keep text readable: strong text/background contrast, light or dark per v4 format (old dark-BG mandate revoked 2026-09-29). Professional only — no neon chaos.
7. Series parts may keep a related accent family but MUST still change the background between parts.

Theme bank (rotate): charcoal violet, ink emerald, slate amber, graphite orange, deep rose, forest mint, wine coral, plum lilac, obsidian lime, midnight cyan (use cyan sparingly after the navy streak).

## SEO + NO-DUPLICATE STANDARD (LOCKED 2026-09-24, user request — applies to EVERY Reel; Facebook only since 2026-10-02)
**Caption SEO (Instagram search indexes caption keywords, not just hashtags):**
1. Line 1 = the exact searchable topic phrase people type (e.g. "CAP theorem explained simply", "What is a message queue?"). Primary keyword in the first 5–8 words. No emoji at the start.
2. Line 2 = one plain sentence of value that repeats the primary keyword naturally plus 1–2 related search terms (e.g. "distributed systems", "system design interview").
3. Keep the WHAT / HOW / Takeaway body, written in plain words people would search (no invented jargon).
4. A short keyword line near the end, e.g. "Keywords: CAP theorem, distributed systems, consistency vs availability, system design interview".
5. Hashtags: **exactly up to 5** (Instagram hard cap since Dec 2025 — extras are stripped/blocked; first-comment tags count toward the same 5). ALL spelled correctly (spell-check every tag; e.g. #distributedsystems, never #distributedystems). Mix: 1 broad + 1–2 mid + 2–3 niche/exact-topic. No banned/spammy tags, no #viral/#fyp/#explore/#reels as primary tags, no repeated identical tag block every post.
6. **REQUIRED tooling:** build every Reel's SEO block with `pipeline/seo_tags.py` + `pipeline/hashtag_bank.json` (`seo_for(topic_title)` → line1, Keywords line, 5 topic-matched hashtags). Do not hand-invent hashtag sets. Prefer `python3 pipeline/seo_tags.py --full "Topic title"` or write `out/caption_seo.txt`. Refresh `hashtag_bank.json` weekly (volumes + calendar topics drift).
7. End with a soft CTA ("Save this for your next system design interview" / "Follow @bytecodemedia for more") — save/share CTAs help reach.
8. Instagram: set Advanced settings → Accessibility → Alt text to a one-sentence description with the primary keyword when the upload flow offers it. Facebook: same caption (2–5 relevant tags is enough on FB; do not expand past IG's 5); add the topic as the reel title/description if a title field exists.
9. Cover title on the thumbnail should match the primary keyword (grid-searchable).

**No duplicate posts (LOCKED):**
- Before uploading on EITHER platform, open the profile Reels tab (IG https://www.instagram.com/bytecodemedia/reels/ , FB Page reels tab) and confirm this topic is not already posted in the last few hours. If it is, do NOT post again — capture that URL.
- Only one publishing attempt may be in flight per slot. If a publish run was started and its result is unknown, the takeover MUST check both profiles first and wait/refresh for 2–3 minutes (IG processing can delay a post appearing) before uploading.
- Never post twice. If a duplicate is found later, report it to the parent immediately.


## VIRAL-QUALITY STANDARD (LOCKED 2026-09-25, user request): 3 Reels/day
Full rules + builder notes: `/workspace/instagram/HOOK_AND_TOPIC_RULES.md` (read it before every build). Calendar from 2026-09-26: `BYTECODEMEDIA_CALENDAR_V2.md` + `calendar-v2-progress.json`.
Why: views stuck at 200–400 because the small non-follower test group skips early and doesn't finish or send. Top signals are watch time, likes per reach and sends per reach (Mosseri, Jan 2025); Instagram shows Skip rate (first 3 s) + Retention (Aug 2025). Tags are not the fix.
**Supersedes** any older fixed timeline ("0–3s hook / 45–60s…", "2–5s: say what they'll learn") and any 6-a-day cadence.

1. **Cadence [SUPERSEDED 2026-10-02: 2/day FB only, 11:00 + 21:30]:** only 3 Reels/day at **11:00, 18:00, 21:30 PKT**, each held to a higher bar than before. If QA fails, fix and post late. Never post a failing Reel.
2. **Topic selection:** score every candidate 1–5 on Broad interest / Trending now / Easy to understand / Shareable-saveable / Fits dev+AI niche → `out/topic_score.txt`. Publish only if total ≥ 19/25 and no criterion < 3. Prefer popular framings: new AI model/tool explained, "X vs Y", "Stop doing X", "N mistakes", "I tested" (real tests only), interview trap / guess the output, "How ChatGPT actually…", career/salary (sourced). Backend/system-design only when framed around a relatable pain or a sourced big-company story. Never "What is X?". Verify news facts on official pages on build day.
3. **Hook (first 1 s, mandatory):** frame 0 = bold visual at full opacity with motion starting immediately (never a static title card, logo intro or "What is X?" question). Spoken line starts at 0.0 s (first word ≤ 0.20 s). Use a proven formula: surprising claim / mistake callout / result first / curiosity gap / relatable pain / sourced number. On-screen hook text ≤ 6 words. Write 3 hook options, score them, pick the strongest and note the reason in `out/hook.txt`. Hook must be honest and paid off.
4. **Retention and length:** **LENGTH RULE: the Reel runs as long as it takes to COMPLETE the topic properly (30 s, 60 s, whatever it needs), with ZERO filler or padding, and never cut the explanation short.** No fixed target length; stay under 3 min (the recommendation limit). A visual change every 2–3 s; no dead air (no voice pause > 0.8 s, silent tail ≤ 0.8 s); no "in this video" / "you'll learn" / "hey guys"; an open loop paid off near the end; a loopable ending (logo ≤ 0.5 s or corner handle); one idea per Reel; plain words a beginner understands; What then How.
5. **Shareability:** end on a save/send-worthy payoff (checklist, comparison, puzzle answer, concrete tip) + a CTA like "Send this to a dev friend who…" / "Save this for your next interview" (also in the caption body).
6. **Pre-publish QA (any miss = FAIL):** topic score ≥ 19 · hook.txt with 3 options + reason · frame 0 bold visual (out/qa/frame0.png), motion < 1 s, first word ≤ 0.20 s, hook text ≤ 6 words · topic fully explained with zero filler · no static stretch > 3 s, no dead air · open loop paid off, loopable end · save/send payoff + CTA · `python3 pipeline/pacing_check.py <reel.mp4> --json out/pacing_report.json` = PASS · all kept rules below. Full checklist in HOOK_AND_TOPIC_RULES.md §7 → save as `out/qa_checklist.txt`.
7. **Kept rules (unchanged):** SEO `caption_seo.txt` via `seo_tags.py` with ≤ 5 correctly spelled tags · duplicate check on the FB Page before upload (IG paused), one publish attempt per slot · live caption verify on the FB Page after publish (clipboard/native paste) · FIXED Andrew voice + rotating format/music/SFX/cover (v4) · per-format cover, huge 2–4 word title = keyword · sparse purposeful on-screen text · What-then-How clarity · verified facts only · Facebook only with the custom cover (IG paused 2026-10-02).
8. **Builder changes for new build scripts:** `LEAD = 0.0` + trim edge-tts lead silence; silent logo tail ≤ 0.5 s; hook visual fully visible on frame 0; an internal beat every 2–3 s; drop the "learn" scene; generate QA sample frames from scene boundaries. Details in HOOK_AND_TOPIC_RULES.md §8.

> Note (2026-09-25): from 2026-09-26 the day calendar is `BYTECODEMEDIA_CALENDAR_V2.md` (3 slots/day). The old `BYTECODEMEDIA_DAY_CALENDAR.md` stays as history.
