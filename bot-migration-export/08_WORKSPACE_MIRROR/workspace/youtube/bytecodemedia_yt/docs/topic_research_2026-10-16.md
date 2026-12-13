# Long-video topic research, 2026-10-16 (ByteCode YouTube)
Method: ytsuggest autocomplete (US/en) + 3-query yt-seo test per topic (yt-dlp public flat search, top 6/query) + yt-viral ratio = video views ÷ that channel's median of last 20 uploads (≥4 videos/channel, public flat metadata only; none of our own videos opened). Raw data: `topic_research_2026-10-16/raw.json`, `autocomplete.txt`, `run.py`.

## Excluded (already covered by a Short or long video)
401 vs 403, SQL injection, Java HashMap, type a URL (Short + long), SQL NULL/NOT IN, TCP vs UDP, async/await forEach, SQL vs NoSQL, React stale closure, Go defer, structured outputs, **N+1 query (Short _fYhFnz0ht0 + section of 5 Bugs long)**, prompt injection, NestJS race condition, process vs thread, sessions + load balancer, Docker vs VM, slopsquatting, CORS, reasoning tokens, fine-tune vs RAG vs prompt, Python GIL, poison message/DLQ, deadlock, circuit breaker, Python mutable default, JS == vs ===, AI agent bugs, Claude Code vs Cursor, senior dev AI, system design mistakes, Jev AI.

## Compared (12): N+1 (excluded), database indexing, JWT vs session, git merge vs rebase, REST vs GraphQL, rate limiting, JS event loop, OAuth 2.0, SQL joins, idempotency, Big O, Redis caching.
Dropped: Big O (big channels only, one small/mid hit); REST/GraphQL, event loop, OAuth, Redis, git rebase (outliers are big channels or brand channels like JSConf, OktaDev and Redis; hard for us to beat).

## Ranked top 5
### 1. Database indexing ✅ #1 PICK (tech expert's proposal; it beats the rest)
- Demand: autocomplete has "database indexing explained / b tree / system design", "sql indexes explained", "sql indexing best practices" and "sql indexes interview questions". Median top-result views are about 112k.
- Small/mid outliers: CockroachDB (14.4k subs) "SQL indexing best practices" got 321k views, 1987x its median, 4 min https://www.youtube.com/watch?v=BIlFTFrEFOI. Cody Baldwin (94k subs) "SQL Query Optimization" got 100k, 179x, 3.3 min https://www.youtube.com/watch?v=GA8SaXDLdsY. Arpit Bhayani (220k subs) got 247k, 76x https://www.youtube.com/watch?v=3G293is403I. Database Star (100k subs) got 112k, 24x https://www.youtube.com/watch?v=NZgfYbAmge8. The big-channel check is kudvenkat (845k subs) with 752k, 279x.
- yt-viral on 4 channels (Hussein Nasser, ByteMonk, ByteByteGo, CockroachDB): the biggest outliers are database internals ("how postgres works" 47x, "Inside SQLite" 7.9x).
- Why it wins: the strongest outliers from small channels at our 3-4 min length, a beginner and interview topic in the SQL family that already won on our Shorts (SQL injection, NULL/NOT IN), a real failure we can show on screen, and no existing Short or long video.
- Title: **SQL Index Explained: Same Query, 10s to 20ms** (43 chars, search phrase first). Alternates: "Database Indexing Explained: Why Your Query Is Slow" / "Missing SQL Index: 10 Seconds to 20ms With One Line". Tech expert's "Missing Index: Same SQL Query 10s to 20ms" works, but "missing index" isn't in autocomplete, so the search phrase should lead.
- Thumbnail: **10s → 20ms** (or "ONE LINE FIX").
- 1-second open: a spinner, then a query log showing `Seq Scan on orders … 10,412 ms` in red. Then `CREATE INDEX` is typed and the same query shows `Index Scan … 20 ms` in green. The 10s and 20ms numbers must come from a real EXPLAIN ANALYZE run in the sandbox, not invented.

### 2. JWT vs session
- Demand: "jwt vs session / authentication / cookie / token". Median about 182k.
- Outliers: SoftsWeb (15k subs) got 641k, 225x https://www.youtube.com/watch?v=GcVtElYa17s. Ariel Weinberger (14k) got 147k, 28x https://www.youtube.com/watch?v=Y2H3DXDeS3Q. LearnThatStack (112k) got 336k, 41x https://www.youtube.com/watch?v=I747kI_y9eQ. Fireship and ByteByteGo also cover it (1.46M / 691k), so the field is crowded at the top.
- Title: **JWT vs Session: Why Logout Doesn't Log You Out**. Thumb: **STILL LOGGED IN**. Open: the user clicks Logout, then a stolen JWT still returns 200 OK.
### 3. SQL joins
- Demand: the largest (median about 251k). "inner join vs left join" and "sql joins interview questions".
- Outliers: JomaClass (61k) got 294k, 2245x https://www.youtube.com/watch?v=zGSv0VaOtR0. Questpond (242k) got 1.79M, 137x. Bro Code's 5-min video got 1.0M.
- Crowded with tutorial giants, and harder to frame as a failure.
- Title: **SQL Joins Explained: Why LEFT JOIN Lost Your Rows**. Thumb: **ROWS VANISHED**. Open: a report shows 0 customers after a WHERE on the right table.
### 4. Rate limiting / 429 Too Many Requests
- Outliers: Redis (34k subs) got 3.0M, 6647x https://www.youtube.com/watch?v=YV4ePyW3DO8 (brand channel, possibly promoted). 429-fix videos from small channels got 29k (366x) and 1k (20x). Hello Byte (21k) got 56k, 19x.
- Title: **Rate Limiting Explained: Why Your API Returns 429**. Thumb: **429 BLOCKED**. Open: a login form gets hammered, then a wall of 429s.
### 5. Idempotency (double payment bug)
- Lowest demand, but also the least competition. Arkynate (815 subs) got 26k, 55x https://www.youtube.com/watch?v=dZTkBeB_dmg. Software Developer Diaries (75k) got 57k, 8x.
- Title: **Idempotency Explained: Why Users Got Charged Twice**. Thumb: **CHARGED TWICE**. Open: a double-click on Pay, then two $49 charges.
