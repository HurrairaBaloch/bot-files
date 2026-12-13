# ByteCode Media Growth Plan (researched 2026-10-11, 4 PM PKT)

> Kept short to save usage. Reddit/Discord rules come from known community norms. **Check each sidebar or #rules channel before the first post**, because rules change.

## PART 1: Long video for Mon Oct 12

### Evidence of what's hot (Oct 2026)
- Dev Barometer Q3 2026: 42% of devs say AI writes ≥50% of their code; **52% spend more time debugging bugs AI introduced**; 67% spend more time reviewing AI code. https://www.bairesdev.com/files/Exec_Summary_DevBarometer_Q3_2026.pdf
- Stack Overflow 2026 Survey (Oct 6): 66% use coding agents; Claude Code is used by 66% and Copilot by 59%; AI is kept away from prod. https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here
- JetBrains: 90% of devs use agents weekly; terminal agents are overtaking IDE plugins. https://blog.jetbrains.com/research/2026/08/ai-coding-agent-adoption-2026/
- HN front page today: "Five months treating bugs like patients and coding agents like a medical team" (CockroachLabs, 139 pts); "3rd Yandex Cloud Data Center Was Hit" (226 pts, 293 comments); "Talorys: self-hosted AI agent on Cloudflare free tier" (297 pts); "500B tokens: AI agents decompile an FPS"; "Deterministic Simulation Testing". https://news.ycombinator.com/

### 5 candidates
1. **"5 Bugs AI Coding Agents Ship to Production (and How Seniors Catch Them)"**. Source: Barometer 52% stat, HN CockroachLabs post. It's a concrete-mistake hook and fits the AI + mistakes formula that worked. ★ PICK
2. **"Your Data Center Just Burned Down: 5 Resilience Mistakes"** (multi-region, backups, failover). Source: HN Yandex thread. It's news-driven and reuses the system-design audience, but stays relevant for less time.
3. **"5 API Design Mistakes Senior Backend Devs Never Make"**. Source: the user's reference video ("8 API Laws"). Search demand is evergreen.
4. **"How AI Agents Actually Work (Build One on the Free Tier)"**. Source: HN Talorys (297 pts). It's hot, but it's a tutorial and doesn't open on a mistake.
5. **"Claude Code vs Copilot vs Codex in 2026"**. Source: market-share data. This is an X-vs-Y format, which flopped for us, so I'd **avoid it**.

### Pick and format
- **Title (55 chars):** `5 Bugs AI Coding Agents Ship to Production (Seniors Catch)`. Alt: `AI Wrote This Bug: 5 Mistakes Senior Devs Catch` (47).
- **Target searches:** "AI generated code bugs", "AI code review checklist", "Claude Code / Cursor mistakes".
- **Hook (first 5s):** "This pull request passed every test. The AI wrote it. It leaked every user's password in prod." Show a green ✅ CI badge that turns into a red breach alert.
- **Structure (~5:00):** hook 0:00–0:20, then 5 bugs at about 50s each, each as broken (red) then fix (green) with a one-line "senior check". Bugs: (1) hallucinated/slopsquatted package, (2) missing auth check on a new endpoint, (3) N+1 query/unbounded loop, (4) silently swallowed errors (try/catch → return null), (5) secrets or PII in logs/prompts. Then a 20s cheat sheet and a CTA pointing to the senior-dev AI video.
- **Style:** **Keep the infographic style.** The user loves it, the Reels use it, and a consistent look builds channel recognition. Vary it inside the style: add code-diff cards (PR-review look) inside the navy diagrams so it doesn't feel identical to the system-design video.
- **Thumbnail:** the faceless glowing-diagram style the user picked (option 1 look). Show a robot icon pushing code into a burning server, with text "AI SHIPPED THIS".
- **Tags/hashtags:** topic tags plus the user's standing viral hashtags (#coding #programming #developer #softwareengineer #tech).

## PART 2: Distribution plan

**Reddit 9:1 / 10% rule:** keep self-promo to ≤10% of your activity. New accounts with low karma get auto-removed by AutoModerator in most dev subs. Spend 1–2 weeks commenting helpfully first. Best format everywhere: a **text post that teaches the content (key points / code)**, with the video link at the end, disclosed as "I made this".

### Subreddits (approx. sizes; check sidebars)
| Sub | Size | Self-promo rule (summary) | Format |
|---|---|---|---|
| r/programming | ~6M | Direct links allowed. No "I made this" low-effort content; blogspam and AI-related posts are heavily filtered, and vids often get downvoted. | Rarely, best-quality pieces only, via a blog-post link |
| r/webdev | ~3M | Self-promo only on **Showoff Saturday**. Otherwise it's removed. | Saturday text post plus link |
| r/learnprogramming | ~4M | No self-promo/resources posts outside allowed threads. | Answer questions; link only when it directly helps |
| r/cscareerquestions | ~1.5M | No self-promotion. | Comments only, no links |
| r/ExperiencedDevs | ~250k | No self-promo or content marketing. | Don't post links |
| r/SideProject | ~500k | Self-promo allowed. | "I'm building a dev channel" story post |
| r/coolgithubprojects / r/Python / r/javascript / r/node / r/golang | 100k–1.3M | Most allow original content with flair. Many have weekly "show off" threads. | Topic-specific text post plus link |
| r/systemdesign | ~100k+ | Educational content usually allowed. | Diagram image plus summary plus link (good fit) |
| r/YouTubers, r/SmallYTChannel, r/NewTubers | 100k–600k | Self-promo threads exist (NewTubers: only in specific threads/days). | Feedback requests, not audience growth |

### Discord (verify invites; they rotate)
- The Programmer's Hangout: discord.gg/programming. Has a #showcase/self-promo channel with level requirements.
- Reactiflux: discord.gg/reactiflux. Has a #i-made-this channel (React/JS content only).
- Python Discord: discord.gg/python. Strict no-advertising rule; only help, no links.
- Others: Theo/t3.gg, Fireship, Web Dev & Web Design, and CS Career Hub servers. Most have #self-promo channels, often gated by account age.
- Cadence: 1–2 posts/week total. Be active in chat first.

### Blogs (high value, low ban risk) ★
- **DEV.to**: free; embed with `{% youtube ID %}`, write a 600–1000 word summary with code, use 4 tags (#ai #programming #webdev #beginners). Set **canonical_url** to the original if hosted elsewhere.
- **Hashnode**: free blog on a subdomain; supports the canonical URL field; embed the video.
- **Medium**: import via "Import a story" (sets the canonical automatically); submit to publications like Level Up Coding and Better Programming.
- Strategy: write once (DEV.to as the original, or a free Hashnode blog), cross-post with the canonical pointing to the original. Each post links to the video and is SEO-indexed for months.
- Cadence: 1 article per long video (1/week).

### Others
- **Hacker News**: Show HN is for things people can try (not videos). Self-promo videos usually flop or get flagged. New accounts are rate-limited. Skip, or submit only a strong written blog post occasionally.
- **X/Twitter**: post a short clip natively plus a thread; use #buildinpublic #100DaysOfCode #DEVCommunity #SystemDesign. 1/day. No ban risk; slow growth.
- **LinkedIn**: native video plus a 5-bullet post (the "senior dev" angle performs well). 2–3/week. Use the user's personal profile (it beats a company page).
- **daily.dev**: submit articles (DEV.to/Hashnode links) via its squads; you can create a ByteCode squad. 1–2/week.
- **Quora / Stack Overflow**: SO forbids link-only or self-promo answers (requires disclosure plus a full answer). Use it only rarely, where genuinely helpful. Quora Spaces tolerate links better.
- **Facebook groups**: search "JavaScript developers", "System Design", "Python programmers". Many allow posts on promo days; admins ban link spam. 2–3 groups/week.
- **Telegram**: dev channels/groups (e.g. programming news groups) often ban links. Better to create a ByteCode Telegram channel later.

### Account setup and risks
- Reddit: aged account, ~100+ comment karma before linking. Risks: shadowban, auto-removal, domain ban on youtube.com links from spammy accounts.
- Discord: phone-verified account; server level/age gates.
- DEV/Hashnode/Medium: email signup; minimal risk.
- Never post the same link to many places in one day (spam filters).

### Starter plan (this week)
1. **DEV.to + Hashnode article** for "5 System Design Mistakes" (canonical on DEV.to). Low risk, indexed.
2. **r/webdev Showoff Saturday** plus **r/systemdesign** text post with a diagram.
3. **LinkedIn**: native clip plus bullets (2 posts).
4. **X**: daily Short clip plus a hashtag thread.
5. **Discord**: join the Programmer's Hangout and Reactiflux, chat for a few days, then post once in the showcase channel.

**User does himself:** create and own the Reddit/LinkedIn/X/Discord/DEV accounts, phone verification, build Reddit karma, approve every post.
**We can prepare (no auto-posting):** write the articles, Reddit text posts, LinkedIn/X copy, clips and image diagrams, ready to paste. Any posting from his accounts happens only with his explicit approval for each post.
