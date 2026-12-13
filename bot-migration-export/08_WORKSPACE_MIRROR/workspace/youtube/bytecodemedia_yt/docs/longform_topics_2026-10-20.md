# Long-video topic candidates, 2026-10-20 (publish today)
Method: YouTube autocomplete (suggestqueries ds=yt, fetched today), yt-dlp public flat search with the top 6 per query re-checked today, and the outlier data in topic_research_2026-10-16.md (views ÷ channel median). Long-video evidence only. None of our own videos were opened. vidIQ and X trend checks were not run within the time limit (no browser).
Excluded: type a URL, DB indexing, system design mistakes. Also N+1 and CORS, which earlier work already covered.

## 1. JWT vs Session: Why Logout Doesn't Log You Out ✅ RECOMMENDED
- Demand: autocomplete today lists "jwt vs session", "…authentication", "…cookie", "…token" and "…in hindi". Top results: ByteByteGo 692k (7 min) https://youtu.be/fyTxwIa-1U0 and Fireship 1.46M https://youtu.be/UBUNrFtufWo.
- Small-channel outliers (from 10-16): SoftsWeb (15k subs) 641k, 225x https://www.youtube.com/watch?v=GcVtElYa17s; Ariel Weinberger (14k) 147k, 28x https://www.youtube.com/watch?v=Y2H3DXDeS3Q; LearnThatStack (112k) 336k, 41x https://www.youtube.com/watch?v=I747kI_y9eQ. New results are all "which is better" comparisons (Nutshell 10k, Turtle Code 673, Akash Ingole 340). Nobody leads with the bug, which leaves room for a problem-first angle.
- Length: 7 min.
- Thumbnail: one padlock, or one token card with a red 200 OK stamp. Text **STILL LOGGED IN** (3 words). Calm dark navy background.
- First 15s: click Logout, replay the old JWT with curl, and get **200 OK**. Then the same steps against the session server give **401**.
- Feasible today: YES. Demo is a ~60-line Node/Express app (JWT route + express-session route), runs locally with real curl output. Diagrams cover the token flow, the server-side session store, revocation, a denylist, and short expiry plus refresh. Kokoro af_heart narration. Same structure as database-index-slow-query.

## 2. Idempotency Explained: Why Users Got Charged Twice
- Demand is low, but so is competition. Search results today: Alex Hyett 84k (8 min) https://youtu.be/XAccGbtl3Z8, Arpit Bhayani 81k https://youtu.be/m6DtqSb1BDM. Small channels are posting in this angle now: "Stop Double Charges (2026)" 147 https://youtu.be/rl9Hrw3WOLI. Outlier: Arkynate (815 subs) 26k, 55x https://www.youtube.com/watch?v=dZTkBeB_dmg.
- Length: 6-7 min. Thumbnail: a credit card with two receipts, text **CHARGED TWICE**.
- First 15s: a double-click on Pay leaves 2 rows of $49 in SQLite. With an Idempotency-Key, it leaves 1 row.
- Feasible today: YES. Python/Flask + SQLite demo with a retry script. It's also strong interview material.

## 3. Race Condition Explained: Two Requests, One Item Left
- Demand: autocomplete includes "race condition", "race conditions explained" and "race condition in java". Long-video results today: Spanning Tree 251k (6.9 min) https://youtu.be/MqnpIwN7dz0, Core Dumped 164k https://youtu.be/bhpzTWtee2A, CodeVault 123k https://youtu.be/FY9livorrJI. These are mid-size channels, but the evergreen numbers are strong.
- Note: our NestJS race-condition Short exists, but that was a Short, and this would be a broader long video.
- Length: 7 min. Thumbnail: one shopping cart with "STOCK: -1", text **RACE CONDITION**.
- First 15s: 100 parallel buy requests leave stock at **-7**. Fixed with an atomic UPDATE or a lock, stock stays at **0**.
- Feasible today: YES (Python threads, or Node + SQLite).

## 4. Rate Limiting Explained: Why Your API Returns 429
- Demand: autocomplete includes "rate limiting api", "rate limiting vs throttling" and "rate limiting in spring boot". Outliers (10-16): Redis 3.0M https://www.youtube.com/watch?v=YV4ePyW3DO8 (brand channel, possibly promoted), Hello Byte (21k) 56k, 19x.
- Length: 7 min. Thumbnail: a red wall/stop sign, text **429 BLOCKED**.
- Feasible today: YES, with a token-bucket demo in Express. The evidence is weaker and depends on one brand outlier.

## 5. JavaScript Memory Leak: Why Your App Gets Slower
- Results today: Theo 67k https://youtu.be/JtSzruPmQHE, Software Developer Diaries 45k https://youtu.be/IkoGmbNJolo, Level Up Lab 13k (2 min) https://youtu.be/nKjadmYY09c. Autocomplete is thin ("memory leak javascript", "memory leak in js").
- Feasible: PARTLY. A heap graph that climbs is a good visual, but the DevTools capture needs a browser. Not recommended for today.

## Dropped
SQL Joins: highest demand, but Short #34 (LEFT JOIN) just went out, and the field is full of tutorial giants.

## Ranking
1 JWT vs Session > 2 Idempotency > 3 Race Condition > 4 Rate Limiting > 5 Memory Leak.
**Recommendation: JWT vs Session.** It has the strongest small-channel outliers (225x and 28x on channels under 20k subscribers), steady search demand, and a bug that's easy to see in the first second (logged out, still 200 OK). The demo is fully runnable in one afternoon. Backup if tech expert wants lower competition: Idempotency.
