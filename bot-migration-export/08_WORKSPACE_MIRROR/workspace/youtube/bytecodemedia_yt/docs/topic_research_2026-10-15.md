# Long-video topic research, 2026-10-15
Tools: /workspace/youtube/tools/ytsuggest (README). Sources: YT autocomplete (US), YT search result view counts (yt-dlp metadata), our analytics_2026-10-14.md.
Not done: Google Trends and Reddit (skipped this pass, so autocomplete plus competitor views stand in for demand).

## Key findings
1. Our winning Shorts' topics are evergreen and have big long-form demand. Competitor long videos: "type a URL" 478K (ByteByteGo), 150K, 108K, 69K. HTTP status codes 160K / 133K. Session vs JWT 690K / 1.46M. OAuth 886K.
2. Small channels that copy the exact generic title get **2–7 views** (AlgoRung "What Happens When You Type a URL", SkillRecall/Code Proof "async forEach"). ByteByteGo owns the generic titles. **So we need the proven topic plus a specific, curiosity or interview angle in the title, not the generic title.**
3. "401 vs 403" on YouTube autocomplete pulls up 401k/403b retirement videos, so a 401-vs-403-only long video is a weak search play. Fold it into the HTTP status codes video.
4. Autocomplete keeps surfacing "interview questions" variants (sql injection, rest api, event loop, system design). That matches our Interview Question Shorts series.
5. Winning length for this niche is 5–10 min (ByteByteGo 3–7 min explainers win massively). Doodle/whiteboard animation matches the ByteByteGo style that dominates.

## Ranked topics
| # | Title (<60) | Why it wins (evidence) | First-10s hook | Style | Length |
|---|---|---|---|---|---|
| 1 | What Happens When You Type a URL? (Interview Answer) | Our #1 Short (555 views). Competitors 478K/150K/108K. In autocomplete. The interview angle sets it apart from ByteByteGo's generic title. | "This is the most-asked web interview question, and most answers skip 3 of the 8 steps. Here's the full answer in order." Show the 8-step timeline instantly. | Doodle whiteboard, one continuous request-journey diagram (browser→DNS→TCP→TLS→HTTP→server→render) with a timer counting ms | 7–9 min |
| 2 | HTTP Status Codes Every Backend Dev Must Know | 401 vs 403 Short 277 views. Competitors 160K/133K. Autocomplete "with examples". | "401 or 403? 500 or 502? Get these wrong and your API lies to every client. Here are the 12 that matter." | Doodle, code-card per status with real request/response | 6–8 min |
| 3 | Session vs JWT: Which Auth Should You Actually Use? | Biggest demand found: 690K/1.46M. Autocomplete jwt vs oauth2. Natural follow-up to the 401/403 audience. | "JWTs can't be logged out. That's the bug nobody tells you about." | Doodle, split-screen flows | 7–8 min |
| 4 | SQL Injection: How One Quote Logs You In as Admin | Short 202 views, 79% viewed (our best retention). Competitors 2.1M/304K. Autocomplete "interview questions", "prevention". | Live demo: type `' OR 1=1--` → logged in as admin in 3 seconds. | Screen-recorded terminal/browser demo + doodle overlay | 6–8 min |
| 5 | async/await in Loops: Why forEach Never Waits | Short 292 views (89% feed). Dave Gray 74K. Small clones fail, so the hook has to be a visible bug. | Console prints "done" before the data. "Your code isn't broken, forEach is." | VS Code screen + event-loop doodle | 6–7 min |
| 6 | JavaScript Event Loop Explained (Interview Question) | Autocomplete has "interview questions". Ties to the async Short. | "Guess the output order: 4 lines, most devs get it wrong." | Animated call stack/queue doodle | 7–9 min |
| 7 | Database Indexing: Why Your Query Takes 10 Seconds | Competitors 320K/272K/189K. Autocomplete "b tree", "system design". | Same query 10s→20ms after one line. | Doodle B-tree + SQL screen | 8–10 min |
| 8 | OAuth 2.0 Explained: Login with Google, Step by Step | 886K/2M/1.27M. A specific "Login with Google" anchor. | "Google never gives the app your password. Here's what it gives instead." | Doodle sequence diagram | 7–9 min |
| 9 | How HTTPS Works: What Really Happens in the Handshake | 1.3M x2, 204K. Pairs with #1 (playlist chain). | "Someone on your café Wi-Fi sees this... unless HTTPS does 3 things." | Doodle lock/handshake | 6–8 min |
| 10 | Design a Rate Limiter: System Design Interview | 300K/343K/326K. Interview series fit. Links to 0YzZpwNnViw. | "Stop 1 user from taking down your API with 4 lines of logic." | Whiteboard system-design | 9–12 min |

Lower priority: Load Balancer vs API Gateway (ByteByteGo 236K, crowded). 401 vs 403 standalone (search is polluted by retirement-plan results).

## Recommendation: build #1 next
"What Happens When You Type a URL? (Interview Answer)". It's our proven Short, has 100K–478K competitor demand, an evergreen interview angle, and gives a chain to #9 HTTPS and #2 status codes. Related Short: EXup8RlJbHQ. Open with the payoff (the full 8-step timeline) in the first 10s. Add chapters per step, an end screen to #2/#9, and pin it in the Interview Questions playlist.

## Rerun
cd /workspace/youtube/tools/ytsuggest; python3 ytsuggest.py "seed" -x; ./ytcompete.sh "query" 8
