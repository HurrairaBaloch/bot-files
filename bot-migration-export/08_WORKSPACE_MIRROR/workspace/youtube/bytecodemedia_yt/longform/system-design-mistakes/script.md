# 5 System Design Mistakes That Fail Interviews

**Duration:** 299.75s (4:59) | **Voice:** Kokoro-82M af_heart @ 0.98 | **Format:** 1920x1080 30fps H.264/AAC | **Style:** tech infographic / animated architecture diagrams

## Target searches
- system design mistakes
- system design interview
- system design interview mistakes

## Hooks (5 written, 2 kept)
- **H1 (chosen):** "Your app hits the front page, and four minutes later, it's down. No bug. Just one design mistake, and it's the first of five." (24 words; 'Your' is word 1; specific (front page, 4 minutes); stakes (app down); curiosity (which mistake?) left open; artifact = live diagram melting from frame 1)
- **H2 (kept):** "You add more servers, and your app still dies on launch day. The problem isn't the servers. It's one of five design mistakes." (strong 'you' + stakes; slightly less specific (no number for time))
- **H3:** "Your checkout just charged a customer twice, and the code has no bug. Five system design mistakes cause failures like that." (great stakes, but it's mistake 4, so the payoff comes late)
- **H4:** "System design interviews fail on the same five mistakes. Here's each one, broken and then fixed." (no 'you' in first 6 words; reads like a summary)
- **H5:** "One expired cache key can send four hundred identical queries to your database at once. That's mistake two of five." (specific, but opens mid-list and the number needs setup to be true)

On-screen text 0-2s: tag "LAUNCH DAY" + headline "Traffic spike. Then 503." (differs from the spoken line).

Turn (0:08): "In this video, we break five common designs on purpose, watch each one fail, then fix it the way a system design interviewer wants to hear."

CTA (one, at close): "Tell me the number in the comments." End-screen-friendly last 18s.

## Chapters
- 00:00 Why apps go down on launch day
- 00:18 Mistake 1: One database for everything
- 01:06 Mistake 2: Cache stampede
- 01:52 Mistake 3: Synchronous calls everywhere
- 02:35 Mistake 4: Retries without idempotency
- 03:22 Mistake 5: Single point of failure
- 04:08 Bonus: Don't scale too early
- 04:22 System design cheat sheet
- 04:41 Which mistake bit you?

## Scenes

### 1. [00:00-00:07] `diagram`: Traffic spike. Then 503.

[ON SCREEN] nodes: Visitors, App server, Database; callouts: 503 Service Unavailable; the real culprit; MISTAKE 1 OF 5

> Your app hits the front page, and four minutes later, it's down. No bug. Just one design mistake, and it's the first of five.

### 2. [00:07-00:18] `title`: 5 mistakes. 5 fixes.

> In this video, we break five common designs on purpose, watch each one fail, then fix it the way a system design interviewer wants to hear. Number four costs real money.

### 3. [00:18-00:22] `card`: One database doing every job

> Mistake one. One database doing every single job.

### 4. [00:22-00:43] `diagram` / bad: Every request hits one database

[ON SCREEN] nodes: Visitors, Load balancer, App server 1, App server 2, App server 3, Postgres; callouts: 2,000 visitors / s; 3 queries per page view; 6,000 queries / s; + more app servers? still stuck

> Here's the launch day design. Three app servers, one Postgres database. Every page view runs three queries. At two thousand visitors a second, that's six thousand queries a second, all landing on one machine. You can add app servers all day. The database is the wall, and when it slows down, every server waits on it.

### 5. [00:43-01:06] `diagram` / good: Cache hot reads. Replicate the rest.

[ON SCREEN] nodes: Visitors, Load balancer, App servers, Redis cache, Read replicas, Primary; callouts: replicas can lag; Interview tip: say the trade-off out loud (replica lag)

> The fix: most of that traffic is reads of the same hot data. Put a cache like Redis in front, using cache aside: check the cache, and only on a miss, query the database and store the result. Send the remaining reads to read replicas, and keep writes on the primary. In the interview, say the trade-off out loud: replicas can lag, so a user might not see their own write right away.

### 6. [01:06-01:10] `card`: A cache with no expiry plan

> Mistake two. A cache with no plan for expiry.

### 7. [01:10-01:32] `diagram` / bad: One key expires. 400 queries.

[ON SCREEN] nodes: Visitors, App servers, Cache, Database; callouts: rebuild takes 200 ms; EXPIRED · every read misses; 2,000 / s  ×  0.2 s  ≈  400 identical queries; CACHE STAMPEDE

> Now the cache works, until it doesn't. Your homepage lives under one key with a sixty second expiry. It's read two thousand times a second, and rebuilding it takes two hundred milliseconds. So the moment it expires, every request in that window misses. That's around four hundred identical, expensive queries hitting the database at once. This is a cache stampede.

### 8. [01:32-01:52] `diagram` / good: One rebuild. Everyone else gets stale.

[ON SCREEN] nodes: Visitors, App servers, Cache, Database, Content update; callouts: everyone else: serve the stale copy; expiry = 60 s + random 0-10 s jitter; on write: delete the key

> The fix: let only one request rebuild the key, with a short lock, while everyone else gets the last good copy, even if it's a little stale. Add random jitter to expiry times, so keys don't all expire together. And decide how data gets invalidated when it changes, not just when it times out.

### 9. [01:52-01:55] `card`: Making every call synchronous

> Mistake three. Making every single call synchronous.

### 10. [01:55-02:14] `diagram` / bad: Checkout waits for everything

[ON SCREEN] nodes: Customer, Checkout, Payment, Email, PDF invoice, Analytics; callouts: checkout failed

> Checkout calls payment, then email, then the PDF invoice, then analytics, one after another. Say those take three hundred, eight hundred, twelve hundred and two hundred milliseconds. The user waits two and a half seconds. Worse, if the email provider is down, the whole checkout fails, even though the payment worked.

### 11. [02:14-02:35] `diagram` / good: Pay now. Everything else: a queue.

[ON SCREEN] nodes: Customer, Checkout, Payment, Queue, Email worker, Invoice worker, Analytics worker, Dead-letter queue; callouts: respond right away; retries in the background; Interview tip: say which steps must be synchronous, and why

> The fix: keep only the payment on the critical path. Then publish one order placed event to a queue, and respond right away. Workers send the email, build the invoice and record analytics in the background, with retries, and a dead letter queue for messages that keep failing. The user waits for the payment, not for your email provider.

### 12. [02:35-02:39] `card`: Retries with no idempotency key

> Mistake four. Retries with no idempotency key.

### 13. [02:39-02:56] `diagram` / bad: Same order. Charged twice.

[ON SCREEN] nodes: Mobile app, Payments API, Card charged; callouts: timeout on a bad connection; app retries; DOUBLE CHARGE

> The user taps pay. The payment succeeds, but the response times out on a bad mobile connection. The app retries, and your server charges the card again. Same order, two charges. And when thousands of clients retry at once, they can flatten a server that was only slow.

### 14. [02:56-03:22] `diagram` / good: Idempotency keys + rate limits

[ON SCREEN] nodes: Mobile app, API gateway, Payments API, Idempotency store, Card charged; callouts: Idempotency-Key: order_8412; same key → same response, no 2nd charge; Stripe's API works this way; 429 Too Many Requests + Retry-After; exponential backoff + jitter

> The fix: the client sends an idempotency key, one unique ID per order. The server saves the key with the result, so a retry with the same key gets the saved response instead of a second charge. Stripe's API works exactly this way. Then add rate limiting at the gateway, with a token bucket per user, and answer with status four twenty nine and a retry after header. Clients should back off exponentially, with jitter.

### 15. [03:22-03:26] `card`: One of everything, nobody watching

> Mistake five. One of everything, and nobody watching.

### 16. [03:26-03:44] `diagram` / bad: One disk fills. Everything stops.

[ON SCREEN] nodes: Users, Load balancer, App server, Database, Alerts; callouts: users find out first (9:00 AM)

> One load balancer, one app server, one database, and no alerts. At two a.m., the server's disk fills up and it stops responding. Nothing pages you. You find out at nine, from angry users. A single point of failure means one broken part takes the whole product down.

### 17. [03:44-04:08] `diagram` / good: Two of everything. Watch the signals.

[ON SCREEN] nodes: Users, Load balancers, App · zone A, App · zone B, Primary · A, Standby · B, Monitoring; callouts: disk > 80% → page someone; Interview tip: name the four golden signals

> The fix: run at least two of everything that matters, across availability zones, with health checks, so the load balancer stops sending traffic to a dead instance. Replicate the database with automatic failover. Then monitor the four golden signals from Google's SRE book: latency, traffic, errors and saturation. A disk alert at eighty percent would have paged you hours earlier.

### 18. [04:08-04:22] `panels`: Don't build it all on day one

> One warning before the recap. Don't build all of this on day one. Scaling too early is its own mistake. Start simple, measure, and add each fix when the metrics say you need it. That's exactly the reasoning interviewers want to hear.

### 19. [04:22-04:41] `recap`: System design cheat sheet

> Here's the cheat sheet. One: cache hot reads and add replicas. Two: stop stampedes with a lock, stale data and jitter. Three: move slow side work to a queue. Four: idempotency keys and rate limits. Five: no single points of failure, and watch the golden signals.

### 20. [04:41-04:59] `end`: Which one bit you?

> Which of these five has bitten you in production? Tell me the number in the comments. And if you use AI to write your backend code, the next video shows the seven rules senior developers follow. It's right here.
