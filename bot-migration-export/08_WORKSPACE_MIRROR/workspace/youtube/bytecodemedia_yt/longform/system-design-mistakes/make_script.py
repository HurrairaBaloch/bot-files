"""Script + infographic spec for '5 System Design Mistakes'. Run once; writes script_scenes.json.
Every scene: narration (voice-first) + "ig" spec consumed by pipeline/v5/info.py. Cues are spoken words."""
import json

def N(id, icon, x, y, label, sub="", col="blue", cue=None, lab="below"):
    return {"id": id, "icon": icon, "x": x, "y": y, "label": label, "sub": sub, "col": col, "cue": cue, "lab": lab}

def E(a, b, cue=None, flow=3, col="cyan", **kw):
    return dict(a=a, b=b, cue=cue, flow=flow, col=col, **kw)

S = []
# 0 HOOK ---------------------------------------------------------------
S.append({"chapter": "Why apps go down on launch day", "ig": {
    "kind": "diagram", "tag": "LAUNCH DAY", "tagcol": "red", "head": "Traffic spike. Then 503.", "grad": "fire",
    "nodes": [N("u", "users", 330, 470, "Visitors", "traffic spike", "cyan"),
              N("a", "server", 900, 470, "App server", "", "blue"),
              N("d", "db", 1470, 470, "Database", "Postgres", "amber")],
    "edges": [E("u", "a", None, 2, ramp=[0.3, "down"], to=14), E("a", "d", None, 2, ramp=[0.3, "down"], to=16)],
    "events": [{"type": "clock", "x": 330, "y": 285, "from": 0.0, "until": "down", "max": 240},
               {"type": "meter", "node": "d", "label": "DB load", "t0": 0.2, "until": "down"},
               {"type": "fail", "node": "d", "style": "melt", "cue": "down"},
               {"type": "callout", "node": "u", "text": "503 Service Unavailable", "col": "red", "cue": "down", "dx": 0, "dy": 230},
               {"type": "callout", "node": "d", "text": "the real culprit", "col": "red", "cue": "design", "dx": 0, "dy": 235},
               {"type": "chip", "x": 1470, "y": 250, "text": "MISTAKE 1 OF 5", "col": "amber", "cue": "first"}]},
  "narration": "Your app hits the front page, and four minutes later, it's down. No bug. Just one design mistake, and it's the first of five."})
# 1 TURN ---------------------------------------------------------------
S.append({"ig": {"kind": "title", "kicker": "SYSTEM DESIGN", "head": "5 mistakes. 5 fixes.", "sub": "Break it on purpose. Watch it fail. Fix it like a senior.",
    "items": [{"n": 1, "t": "One database", "icon": "db", "col": "amber"},
              {"n": 2, "t": "Cache stampede", "icon": "cache", "col": "pink"},
              {"n": 3, "t": "All synchronous", "icon": "clock", "col": "violet"},
              {"n": 4, "t": "Unsafe retries", "icon": "card", "col": "red", "cue": "four"},
              {"n": 5, "t": "Single point of failure", "icon": "bell", "col": "teal"}],
    "hot": {"n": 4, "cue": "four", "text": "costs real money"}},
  "narration": "In this video, we break five common designs on purpose, watch each one fail, then fix it the way a system design interviewer wants to hear. Number four costs real money."})

def card(n, title, sub, icon, col, narr, chapter):
    return {"chapter": chapter, "ig": {"kind": "card", "n": n, "head": title, "sub": sub, "icon": icon, "col": col},
            "narration": narr}

# MISTAKE 1 ------------------------------------------------------------
S.append(card(1, "One database doing every job", "reads, writes, sessions, reports: all on one box", "db", "amber",
              "Mistake one. One database doing every single job.", "Mistake 1: One database for everything"))
S.append({"ig": {"kind": "diagram", "state": "bad", "tag": "MISTAKE 1 · THE WRONG WAY", "head": "Every request hits one database",
    "nodes": [N("u", "users", 190, 460, "Visitors", "", "cyan"),
              N("lb", "lb", 540, 460, "Load balancer", "", "violet", cue="launch"),
              N("a1", "server", 900, 290, "App server 1", "", "blue", cue="three app"),
              N("a2", "server", 900, 460, "App server 2", "", "blue", cue="three app"),
              N("a3", "server", 900, 630, "App server 3", "", "blue", cue="three app"),
              N("d", "db", 1420, 460, "Postgres", "the only database", "amber", cue="one postgres")],
    "edges": [E("u", "lb", "launch", 4), E("lb", "a1", "three app", 2), E("lb", "a2", "three app", 2), E("lb", "a3", "three app", 2),
              E("a1", "d", "one postgres", 2, ramp=["every page", "wall"], to=7), E("a2", "d", "one postgres", 2, ramp=["every page", "wall"], to=7),
              E("a3", "d", "one postgres", 2, ramp=["every page", "wall"], to=7)],
    "events": [{"type": "callout", "node": "u", "text": "2,000 visitors / s", "col": "cyan", "cue": "two thousand", "dx": 0, "dy": -215},
               {"type": "callout", "node": "a3", "text": "3 queries per page view", "col": "blue", "cue": "three queries", "dx": 0, "dy": 205},
               {"type": "callout", "node": "d", "text": "6,000 queries / s", "col": "red", "cue": "six thousand", "dx": 0, "dy": -240},
               {"type": "chip", "x": 900, "y": 200, "text": "+ more app servers? still stuck", "col": "gray", "cue": "add app"},
               {"type": "meter", "node": "d", "label": "DB load", "t0": "six thousand", "until": "wall"},
               {"type": "fail", "node": "d", "style": "melt", "cue": "wall"},
               {"type": "waiting", "nodes": ["a1", "a2", "a3"], "cue": "waits"}]},
  "narration": "Here's the launch day design. Three app servers, one Postgres database. Every page view runs three queries. At two thousand visitors a second, that's six thousand queries a second, all landing on one machine. You can add app servers all day. The database is the wall, and when it slows down, every server waits on it."})
S.append({"ig": {"kind": "diagram", "state": "good", "tag": "MISTAKE 1 · THE FIX", "head": "Cache hot reads. Replicate the rest.",
    "nodes": [N("u", "users", 170, 440, "Visitors", "", "cyan"),
              N("lb", "lb", 450, 440, "Load balancer", "", "violet"),
              N("a", "server", 760, 440, "App servers", "x3", "blue"),
              N("c", "cache", 1200, 260, "Redis cache", "hot data in memory", "pink", cue="cache like", lab="right"),
              N("r", "db", 1200, 450, "Read replicas", "x2, read-only copies", "teal", cue="replicas", lab="right"),
              N("p", "db", 1200, 640, "Primary", "all writes", "amber", cue="writes", lab="right")],
    "edges": [E("u", "lb", None, 4), E("lb", "a", None, 4),
              E("a", "c", "cache like", 6, col="green"),
              E("a", "r", "replicas", 3, col="teal"), E("a", "p", "writes", 1, col="amber"),
              E("p", "r", "lag", 2, col="amber", dash=True)],
    "events": [{"type": "steps", "x": 1600, "y": 215, "cue": "cache aside", "col": "pink",
                "lines": ["1. check the cache", "2. miss? query the DB", "3. store the result"], "cues": ["check the", "miss", "store"]},
               {"type": "callout", "node": "r", "text": "replicas can lag", "col": "amber", "cue": "lag", "dx": 440, "dy": 120},
               {"type": "tip", "text": "Interview tip: say the trade-off out loud (replica lag)", "cue": "interview"}]},
  "narration": "The fix: most of that traffic is reads of the same hot data. Put a cache like Redis in front, using cache aside: check the cache, and only on a miss, query the database and store the result. Send the remaining reads to read replicas, and keep writes on the primary. In the interview, say the trade-off out loud: replicas can lag, so a user might not see their own write right away."})
# MISTAKE 2 ------------------------------------------------------------
S.append(card(2, "A cache with no expiry plan", "one hot key expires, everyone misses at once", "cache", "pink",
              "Mistake two. A cache with no plan for expiry.", "Mistake 2: Cache stampede"))
S.append({"ig": {"kind": "diagram", "state": "bad", "tag": "MISTAKE 2 · THE WRONG WAY", "head": "One key expires. 400 queries.",
    "nodes": [N("u", "users", 190, 470, "Visitors", "2,000 reads / s", "cyan"),
              N("a", "server", 560, 470, "App servers", "", "blue"),
              N("c", "cache", 1000, 330, "Cache", "key: homepage", "pink"),
              N("d", "db", 1460, 520, "Database", "", "amber")],
    "edges": [E("u", "a", None, 6), E("a", "c", None, 6, col="green", stop="expires"),
              E("a", "d", None, 0, col="red", burst="every request", until=None)],
    "events": [{"type": "ttl", "node": "c", "t0": "homepage", "cue": "expires", "secs": 60},
               {"type": "callout", "node": "c", "text": "rebuild takes 200 ms", "col": "violet", "cue": "rebuilding", "dx": 430, "dy": -10},
               {"type": "chip", "x": 1000, "y": 205, "text": "EXPIRED · every read misses", "col": "red", "cue": "expires"},
               {"type": "math", "x": 1000, "y": 700, "text": "2,000 / s  ×  0.2 s  ≈  400 identical queries", "cue": "four hundred"},
               {"type": "fail", "node": "d", "style": "overload", "cue": "four hundred"},
               {"type": "stamp", "x": 1460, "y": 290, "text": "CACHE STAMPEDE", "cue": "stampede"}]},
  "narration": "Now the cache works, until it doesn't. Your homepage lives under one key with a sixty second expiry. It's read two thousand times a second, and rebuilding it takes two hundred milliseconds. So the moment it expires, every request in that window misses. That's around four hundred identical, expensive queries hitting the database at once. This is a cache stampede."})
S.append({"ig": {"kind": "diagram", "state": "good", "tag": "MISTAKE 2 · THE FIX", "head": "One rebuild. Everyone else gets stale.",
    "nodes": [N("u", "users", 190, 470, "Visitors", "2,000 reads / s", "cyan"),
              N("a", "server", 560, 470, "App servers", "", "blue"),
              N("c", "cache", 1000, 290, "Cache", "last good copy", "pink"),
              N("d", "db", 1460, 520, "Database", "", "amber"),
              N("w", "edit", 1700, 300, "Content update", "", "violet", cue="changes")],
    "edges": [E("u", "a", None, 6), E("a", "c", "stale", 6, col="green"),
              E("a", "d", "only one", 1, col="green"),
              E("w", "c", "changes", 1, col="violet")],
    "events": [{"type": "lockbadge", "edge": 2, "text": "1 rebuild (lock)", "cue": "only one"},
               {"type": "callout", "node": "c", "text": "everyone else: serve the stale copy", "col": "green", "cue": "stale", "dx": -400, "dy": -60},
               {"type": "math", "x": 1000, "y": 700, "text": "expiry = 60 s + random 0-10 s jitter", "cue": "jitter"},
               {"type": "callout", "node": "w", "text": "on write: delete the key", "col": "violet", "cue": "invalidated", "dx": 0, "dy": 175}]},
  "narration": "The fix: let only one request rebuild the key, with a short lock, while everyone else gets the last good copy, even if it's a little stale. Add random jitter to expiry times, so keys don't all expire together. And decide how data gets invalidated when it changes, not just when it times out."})
# MISTAKE 3 ------------------------------------------------------------
S.append(card(3, "Making every call synchronous", "the user waits for work they don't need", "clock", "violet",
              "Mistake three. Making every single call synchronous.", "Mistake 3: Synchronous calls everywhere"))
S.append({"ig": {"kind": "diagram", "state": "bad", "tag": "MISTAKE 3 · THE WRONG WAY", "head": "Checkout waits for everything",
    "nodes": [N("u", "phone", 150, 330, "Customer", "", "cyan"),
              N("k", "server", 440, 330, "Checkout", "", "blue"),
              N("p", "card", 730, 330, "Payment", "300 ms", "green", cue="payment"),
              N("e", "mail", 1020, 330, "Email", "800 ms", "violet", cue="then email"),
              N("i", "doc", 1310, 330, "PDF invoice", "1,200 ms", "amber", cue="pdf"),
              N("an", "chart", 1600, 330, "Analytics", "200 ms", "teal", cue="analytics")],
    "edges": [E("u", "k", None, 2), E("k", "p", "payment", 1), E("p", "e", "then email", 1), E("e", "i", "pdf", 1), E("i", "an", "analytics", 1)],
    "events": [{"type": "gantt", "x0": 360, "x1": 1700, "y": 545, "total": 2.5,
                "bars": [["payment", 0.3, "green", "say those"], ["email", 0.8, "violet", "three hundred"],
                         ["invoice", 1.2, "amber", "eight hundred"], ["analytics", 0.2, "teal", "twelve hundred"]],
                "sum_cue": "two and a half", "sum": "user waits 2.5 s"},
               {"type": "fail", "node": "e", "style": "down", "cue": "is down"},
               {"type": "check", "node": "p", "cue": "payment worked"},
               {"type": "callout", "node": "u", "text": "checkout failed", "col": "red", "cue": "whole checkout", "dx": 0, "dy": 150}]},
  "narration": "Checkout calls payment, then email, then the PDF invoice, then analytics, one after another. Say those take three hundred, eight hundred, twelve hundred and two hundred milliseconds. The user waits two and a half seconds. Worse, if the email provider is down, the whole checkout fails, even though the payment worked."})
S.append({"ig": {"kind": "diagram", "state": "good", "tag": "MISTAKE 3 · THE FIX", "head": "Pay now. Everything else: a queue.",
    "nodes": [N("u", "phone", 160, 470, "Customer", "", "cyan"),
              N("k", "server", 450, 470, "Checkout", "", "blue"),
              N("p", "card", 760, 260, "Payment", "the only sync call", "green", cue="payment on"),
              N("q", "queue", 830, 560, "Queue", "order.placed", "teal", cue="publish"),
              N("e", "mail", 1250, 300, "Email worker", "", "violet", cue="workers"),
              N("i", "doc", 1250, 470, "Invoice worker", "", "amber", cue="workers"),
              N("an", "chart", 1250, 640, "Analytics worker", "", "teal", cue="workers"),
              N("dl", "inbox", 1660, 640, "Dead-letter queue", "failed after retries", "red", cue="dead letter")],
    "edges": [E("u", "k", None, 2), E("k", "p", "payment on", 2, col="green"), E("k", "q", "publish", 3, col="teal"),
              E("q", "e", "workers", 2, col="violet"), E("q", "i", "workers", 2, col="amber"), E("q", "an", "workers", 2, col="teal"),
              E("an", "dl", "dead letter", 1, col="red", dash=True)],
    "events": [{"type": "callout", "node": "k", "text": "respond right away", "col": "green", "cue": "respond", "dx": 0, "dy": -190},
               {"type": "callout", "node": "e", "text": "retries in the background", "col": "violet", "cue": "with retries", "dx": 400, "dy": -10},
               {"type": "tip", "text": "Interview tip: say which steps must be synchronous, and why", "cue": "the user waits"}]},
  "narration": "The fix: keep only the payment on the critical path. Then publish one order placed event to a queue, and respond right away. Workers send the email, build the invoice and record analytics in the background, with retries, and a dead letter queue for messages that keep failing. The user waits for the payment, not for your email provider."})
# MISTAKE 4 ------------------------------------------------------------
S.append(card(4, "Retries with no idempotency key", "a timeout + a retry = a second charge", "card", "red",
              "Mistake four. Retries with no idempotency key.", "Mistake 4: Retries without idempotency"))
S.append({"ig": {"kind": "diagram", "state": "bad", "tag": "MISTAKE 4 · THE WRONG WAY", "head": "Same order. Charged twice.",
    "nodes": [N("u", "phone", 260, 460, "Mobile app", "taps Pay", "cyan"),
              N("a", "server", 860, 460, "Payments API", "", "blue"),
              N("p", "card", 1460, 460, "Card charged", "", "green")],
    "edges": [E("u", "a", "taps", 0, seq=[["taps", 1.2, "cyan"], ["retries", 1.2, "red"]]),
              E("a", "p", "succeeds", 0, seq=[["succeeds", 1.0, "green"], ["charges", 1.0, "red"]]),
              E("a", "u", "response", 0, seq=[["response", 1.4, "amber"]], cut="times out", offset=26),
              E("u", "a", "thousands", 0, burst="thousands", col="red")],
    "events": [{"type": "callout", "node": "u", "text": "timeout on a bad connection", "col": "amber", "cue": "times out", "dx": 300, "dy": -215},
               {"type": "callout", "node": "u", "text": "app retries", "col": "red", "cue": "retries", "dx": 0, "dy": 210},
               {"type": "counter", "node": "p", "prefix": "charges: ", "steps": [["succeeds", 1], ["charges", 2]], "dy": -210},
               {"type": "stamp", "x": 1460, "y": 700, "text": "DOUBLE CHARGE", "cue": "two charges"},
               {"type": "fail", "node": "a", "style": "overload", "cue": "flatten"}]},
  "narration": "The user taps pay. The payment succeeds, but the response times out on a bad mobile connection. The app retries, and your server charges the card again. Same order, two charges. And when thousands of clients retry at once, they can flatten a server that was only slow."})
S.append({"ig": {"kind": "diagram", "state": "good", "tag": "MISTAKE 4 · THE FIX", "head": "Idempotency keys + rate limits",
    "nodes": [N("u", "phone", 170, 470, "Mobile app", "", "cyan"),
              N("g", "shield", 560, 470, "API gateway", "token bucket / user", "violet", cue="gateway"),
              N("a", "server", 950, 470, "Payments API", "", "blue"),
              N("k", "key", 1340, 270, "Idempotency store", "key → saved result", "amber", cue="saves", lab="right"),
              N("p", "card", 1340, 640, "Card charged", "exactly once", "green", lab="right")],
    "edges": [E("u", "g", None, 2, col="cyan"), E("g", "a", None, 2, col="cyan"),
              E("a", "k", "saves", 1, col="amber"), E("a", "p", None, 1, col="green", once=True)],
    "events": [{"type": "chip", "x": 365, "y": 330, "text": "Idempotency-Key: order_8412", "col": "amber", "cue": "idempotency key", "mono": True},
               {"type": "callout", "node": "a", "text": "same key → same response, no 2nd charge", "col": "green", "cue": "a retry", "dx": 0, "dy": 215},
               {"type": "chip", "x": 1340, "y": 160, "text": "Stripe's API works this way", "col": "gray", "cue": "stripe"},
               {"type": "callout", "node": "g", "text": "429 Too Many Requests + Retry-After", "col": "red", "cue": "four twenty", "dx": 0, "dy": -205},
               {"type": "callout", "node": "u", "text": "exponential backoff + jitter", "col": "cyan", "cue": "back off", "dx": 0, "dy": 215}]},
  "narration": "The fix: the client sends an idempotency key, one unique ID per order. The server saves the key with the result, so a retry with the same key gets the saved response instead of a second charge. Stripe's API works exactly this way. Then add rate limiting at the gateway, with a token bucket per user, and answer with status four twenty nine and a retry after header. Clients should back off exponentially, with jitter."})
# MISTAKE 5 ------------------------------------------------------------
S.append(card(5, "One of everything, nobody watching", "single point of failure + no alerts", "bell", "teal",
              "Mistake five. One of everything, and nobody watching.", "Mistake 5: Single point of failure"))
S.append({"ig": {"kind": "diagram", "state": "bad", "tag": "MISTAKE 5 · THE WRONG WAY", "head": "One disk fills. Everything stops.",
    "nodes": [N("u", "users", 190, 450, "Users", "", "cyan"),
              N("lb", "lb", 600, 450, "Load balancer", "x1", "violet", cue="one load"),
              N("a", "server", 1010, 450, "App server", "x1", "blue", cue="one app"),
              N("d", "db", 1420, 450, "Database", "x1", "amber", cue="one database"),
              N("m", "bell", 1700, 220, "Alerts", "none", "gray", cue="no alerts")],
    "edges": [E("u", "lb", "one load", 3), E("lb", "a", "one app", 3), E("a", "d", "one database", 3, stop="stops")],
    "events": [{"type": "xmark", "node": "m", "cue": "no alerts"},
               {"type": "clock", "x": 1010, "y": 230, "label": "2:00 AM", "cue": "two a"},
               {"type": "meter", "node": "a", "label": "disk", "t0": "two a", "until": "stops"},
               {"type": "fail", "node": "a", "style": "down", "cue": "stops"},
               {"type": "callout", "node": "u", "text": "users find out first (9:00 AM)", "col": "red", "cue": "find out", "dx": 60, "dy": 220},
               {"type": "spof", "nodes": ["lb", "a", "d"], "cue": "single point"}]},
  "narration": "One load balancer, one app server, one database, and no alerts. At two a.m., the server's disk fills up and it stops responding. Nothing pages you. You find out at nine, from angry users. A single point of failure means one broken part takes the whole product down."})
S.append({"ig": {"kind": "diagram", "state": "good", "tag": "MISTAKE 5 · THE FIX", "head": "Two of everything. Watch the signals.",
    "nodes": [N("u", "users", 150, 450, "Users", "", "cyan"),
              N("lb", "lb", 440, 450, "Load balancers", "x2 + health checks", "violet", cue="health"),
              N("a1", "server", 820, 320, "App · zone A", "", "blue", cue="two of"),
              N("a2", "server", 820, 600, "App · zone B", "", "blue", cue="two of"),
              N("d1", "db", 1190, 320, "Primary · A", "", "amber", cue="replicate"),
              N("d2", "db", 1190, 600, "Standby · B", "auto failover", "amber", cue="replicate"),
              N("m", "monitor", 1600, 450, "Monitoring", "", "green", cue="monitor")],
    "edges": [E("u", "lb", None, 3), E("lb", "a1", "two of", 2), E("lb", "a2", "two of", 2),
              E("a1", "d1", "replicate", 2), E("a2", "d1", "replicate", 2), E("d1", "d2", "failover", 1, col="amber", dash=True),
              E("d1", "m", "monitor", 1, col="green", dash=True), E("a2", "m", "monitor", 1, col="green", dash=True)],
    "events": [{"type": "zones", "boxes": [[680, 215, 1340, 420, "Zone A"], [680, 495, 1340, 700, "Zone B"]], "cue": "zones"},
               {"type": "signals", "x": 1600, "y": 235, "items": ["latency", "traffic", "errors", "saturation"], "cue": "latency"},
               {"type": "callout", "node": "m", "text": "disk > 80% → page someone", "col": "red", "cue": "eighty percent", "dx": 0, "dy": 220},
               {"type": "tip", "text": "Interview tip: name the four golden signals", "cue": "golden"}]},
  "narration": "The fix: run at least two of everything that matters, across availability zones, with health checks, so the load balancer stops sending traffic to a dead instance. Replicate the database with automatic failover. Then monitor the four golden signals from Google's SRE book: latency, traffic, errors and saturation. A disk alert at eighty percent would have paged you hours earlier."})
# CAVEAT ---------------------------------------------------------------
S.append({"chapter": "Don't scale too early", "ig": {"kind": "panels", "tag": "BONUS MISTAKE", "head": "Don't build it all on day one",
    "left": {"title": "Day one", "col": "blue", "icon": "server", "cue": "start simple",
             "lines": ["1 app server + Postgres", "Measure latency + errors", "Ship features"]},
    "right": {"title": "When the metrics say so", "col": "violet", "icon": "chart", "cue": "add each",
              "lines": ["Reads hurt → cache + replicas", "Slow side work → queue", "Retries → idempotency keys", "Uptime matters → two of everything"]},
    "foot": {"text": "Scaling too early is its own mistake", "cue": "scaling too"}},
  "narration": "One warning before the recap. Don't build all of this on day one. Scaling too early is its own mistake. Start simple, measure, and add each fix when the metrics say you need it. That's exactly the reasoning interviewers want to hear."})
# RECAP ----------------------------------------------------------------
S.append({"chapter": "System design cheat sheet", "ig": {"kind": "recap", "head": "System design cheat sheet",
    "items": [{"n": 1, "bad": "One database for everything", "fix": "Cache hot reads + read replicas", "icon": "db", "col": "amber", "cue": "cache hot"},
              {"n": 2, "bad": "Cache stampede", "fix": "Lock, serve stale, add jitter", "icon": "cache", "col": "pink", "cue": "stampedes"},
              {"n": 3, "bad": "Everything synchronous", "fix": "Slow side work → a queue", "icon": "queue", "col": "violet", "cue": "slow side"},
              {"n": 4, "bad": "Unsafe retries", "fix": "Idempotency keys + rate limits", "icon": "key", "col": "red", "cue": "idempotency"},
              {"n": 5, "bad": "Single point of failure", "fix": "Two of everything + golden signals", "icon": "monitor", "col": "teal", "cue": "no single"}]},
  "narration": "Here's the cheat sheet. One: cache hot reads and add replicas. Two: stop stampedes with a lock, stale data and jitter. Three: move slow side work to a queue. Four: idempotency keys and rate limits. Five: no single points of failure, and watch the golden signals."})
# END ------------------------------------------------------------------
S.append({"chapter": "Which mistake bit you?", "tail": 5.5, "ig": {"kind": "end", "head": "Which one bit you?", "sub": "Comment the number",
    "next": "Watch next: 7 rules for coding with AI"},
  "narration": "Which of these five has bitten you in production? Tell me the number in the comments. And if you use AI to write your backend code, the next video shows the seven rules senior developers follow. It's right here."})

for s in S:
    s["type"] = "ig"
script = {"title": "5 System Design Mistakes That Fail Interviews", "topic": "System design", "scenes": S}
json.dump(script, open("script_scenes.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "scenes,", sum(len(s["narration"].split()) for s in S), "words")
