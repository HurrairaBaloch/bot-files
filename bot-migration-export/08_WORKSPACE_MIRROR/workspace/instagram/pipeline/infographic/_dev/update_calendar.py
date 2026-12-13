import json, copy
P = "/workspace/instagram/calendar-v2-progress.json"
d = json.load(open(P)); sr = d["style_rotation"]; S = sr["schedule"]
NOW = "2026-10-09 ~21:30 PKT"
CMD = "/workspace/.venv-ig/bin/python pipeline/build_reel_infographic.py --script reels/<slug>/script.json --out reels/<slug> --platform instagram|facebook"
sr["styles"]["infographic"] = {
    "reference": "/workspace/youtube/bytecodemedia_yt/longform/system-design-mistakes (READ-ONLY; copied to pipeline/infographic/info_ref_16x9.py)",
    "builder": "pipeline/build_reel_infographic.py (renderer pipeline/infographic/info_v.py)",
    "cmd": CMD,
    "check_first": CMD.replace(" --platform instagram|facebook", " --platform instagram|facebook --plan") + "   (then --preview 1.0,10,25 to eyeball frames)",
    "spec": "pipeline/infographic/SPEC.md",
    "template": "pipeline/templates/style_infographic_example/script.json",
}
sr["samples"]["infographic"] = "reels/_style_tests/infographic-sample (retry storm: backoff + jitter; QA PASS 53.7 s; NOT for publishing)"
sr["override_2026-10-09_infographic"] = {
    "set_at": NOW, "source": "user via the ByteCode YouTube agent, 2026-10-09 20:18 PKT",
    "rule": "ALL new IG + FB Reels use the INFOGRAPHIC style until the user says otherwise. Temporarily REPLACES the 3-style rotation (whiteboard/quiz/robot) - those builders stay, but are not used.",
    "look": "dark navy gradient bg, gradient headline, numbered point cards, glowing self-drawn icons popping in, dashed glowing arrows with flowing packets synced to the voice, WRONG design first in red (flames/red X/503) then the FIX in green, colored callouts, kinetic captions (active word in gradient pill), few elements + constant motion, cheat-sheet recap at the end. Self-drawn icons only, NEVER vendor logos.",
    "unchanged": "IG 10:00 + DIFFERENT FB 12:00 PKT daily; Kokoro af_heart 0.82; voice-first timing; 1 s hook naming a concrete mistake/bug/interview question; 30-60 s; safe zone + caption band; cover <=3 words; caption_seo.txt (search phrase line 1, @bytecodemedia, ONE CTA, exactly 5 hashtags); PREBUILT_READY.md with PLATFORM; build_summary.json qa_pass + viral_ok; run/assert shown code; verified facts.",
    "cmd": CMD,
    "topic_rule": "topic must be drawable as a wrong design -> fixed design diagram; no pure syntax 'X vs Y' trivia. Swapped slots keep previous values in *_before_infographic.",
}
sr["rule_before_infographic"] = sr.get("rule")
sr["rule"] = "INFOGRAPHIC ONLY from 2026-10-10 (user 2026-10-09 20:18 PKT) until the user says otherwise; 3-style rotation suspended. " + str(sr.get("rule", ""))[:300]

VR = "2026-10-06 viral playbook (LATEST OVERRIDE) + 2026-10-09 infographic override; checked by pipeline/viral_checks.py --plan"
def swap(date, slot, new):
    e = S[date][slot]
    keep = {k: copy.deepcopy(e[k]) for k in ["topic","stack","style","hook_spoken","hook_onscreen","hook_options","cover_text","search_phrase","caption_line1","caption_cta","hashtags","loop_line","fact_flags","cover_visual","reason"] if k in e}
    e["before_infographic"] = keep
    e.update(new); e["viral_rules"] = VR; e["swapped_at"] = NOW

def plan(date, slot, wrong, fix):
    e = S[date][slot]
    e.setdefault("style_before_infographic", e.get("style"))
    e["style"] = "infographic"
    e["infographic_plan"] = {"wrong": wrong, "fix": fix}
    e["cover_visual"] = "infographic cover: mini glowing diagram with the failing node in red + green fix badge, cover_text in Jakarta 800, @bytecodemedia; no vendor logos"

# ---- 10-10 (drafts written + plan-checked)
swap("2026-10-10", "ig_10:00", {
    "topic": "Logged out after adding a 2nd server (sticky sessions vs shared session store)", "stack": "System design / backend",
    "reason": "useEffect-twice is a React lifecycle quirk, not a drawable architecture -> swapped for a load-balancer session bug (wrong: session in server memory; fix: shared session store)",
    "hook_spoken": "Your users log in, refresh once, and get logged out, but only after you added a second server. Why?",
    "hook_onscreen": "LOGIN BUG Server 1 knows you. Server 2 doesn't.",
    "hook_options": ["Your users log in, refresh once, and get logged out, but only after you added a second server. Why?", "You add a second server for scale, and suddenly half your users get logged out at random. What broke?", "Your login works on localhost every time, then fails in production behind a load balancer. Where did the session go?", "You store sessions in server memory, and your next deploy logs out every single user. Why?", "Your interviewer asks where session data lives when you run five servers. What's your answer?"],
    "hook_chosen": 1, "cover_text": "Who are you?", "search_phrase": "Sticky sessions",
    "caption_line1": "Sticky sessions vs a shared session store: why users get logged out behind a load balancer",
    "caption_cta": "Send this to your backend team.",
    "hashtags": ["#systemdesign", "#loadbalancing", "#backenddevelopment", "#webdevelopment", "#scalability"],
    "loop_line": "Logged out again? Check where the session lives.",
    "fact_flags": "express-session MemoryStore not for production; nginx round-robin default, ip_hash persistence; AWS ALB sticky cookie (sources in script.json).",
    "script_draft": "reels/reel-sessions-load-balancer/script.json (PLAN PASS 54.2 s, sync max gap 3.06 s; previews zone OK)",
})
plan("2026-10-10", "ig_10:00", "LB round-robins user to Server 2, session only in Server 1 memory -> 401 (red)", "both servers read one shared session store (Redis) -> green; sticky sessions = band-aid")
S["2026-10-10"]["fb_12:00"].update({"hook_onscreen": "AI SUPPLY CHAIN Invented. Then weaponized.", "cover_text": "Install a trap?",
    "loop_line": "Because next time, the package your AI suggests might not exist.",
    "fact_flags": "VERIFIED 2026-10-09: Spracklen et al. USENIX Security 2025 - 16 models, 576,000 samples, 2.23M suggestions, 440,445 (19.7%) hallucinated, 205,474 unique names.",
    "script_draft": "reels/reel-slopsquatting/script.json (PLAN PASS 54.75 s, sync max gap 3.16 s; previews zone OK)"})
plan("2026-10-10", "fb_12:00", "AI invents package -> attacker registers name -> npm install runs their code on your laptop (red)", "look it up, check age/downloads/repo, pin in a lockfile (green)")

# ---- swaps
swap("2026-10-11", "ig_10:00", {
    "topic": "Read replica lag: user saves, refreshes, sees old data (read-your-writes)", "stack": "System design / databases",
    "reason": "interface vs abstract class is OOP trivia, not a diagram -> swapped for a replica-lag bug (wrong: read from lagging replica; fix: read-your-writes from primary)",
    "hook_spoken": "Your user edits their profile, hits refresh, and the old name is back. The save worked. So what happened?",
    "hook_onscreen": "STALE READ The save worked. The read lied.",
    "hook_options": ["Your user edits their profile, hits refresh, and the old name is back. The save worked. So what happened?", "You add read replicas to scale your database, and users start seeing their own changes disappear. Why?", "Your write goes to the primary, your read goes to a replica that is two seconds behind. What does the user see?", "Your interviewer asks how users can always see their own writes with read replicas. What's your answer?", "You scaled reads with replicas, and now support tickets say saving is broken. Is it?"],
    "hook_chosen": 1, "cover_text": "Where's my edit?", "search_phrase": "read replica lag",
    "caption_line1": "Read replica lag: why users see stale data right after saving (read-your-writes consistency)",
    "caption_cta": "Save this for your next system design interview.",
    "hashtags": ["#systemdesign", "#databases", "#postgresql", "#scalability", "#backenddevelopment"],
    "loop_line": "So next time the old name comes back after a refresh, check which database answered.",
    "fact_flags": "PostgreSQL streaming replication is asynchronous by default (docs: high-availability / warm standby); quote no lag numbers without a source.",
})
plan("2026-10-11", "ig_10:00", "app writes to primary, reads from replica still applying the WAL -> stale profile (red)", "read-your-writes: route a user's reads to primary for a few seconds after a write / track LSN (green)")
plan("2026-10-11", "fb_12:00", "browser -> API on another origin, no Access-Control-Allow-Origin -> blocked (red); Postman has no CORS so it works", "server returns the allow-origin header for the real frontend origin (green), never '*' with credentials")
plan("2026-10-12", "ig_10:00", "huge reasoning budget on every trivial request -> slow + hidden thinking tokens billed (red)", "route: small/no reasoning for easy prompts, thinking only where it pays (green)")
plan("2026-10-12", "fb_12:00", "hash mod N: add one cache server -> almost every key moves -> cache misses hammer the DB (red)", "hash ring: only ~1/N of keys move (green)")
plan("2026-10-13", "ig_10:00", "4 threads on CPU work, GIL lets one run at a time -> no speedup (red)", "multiprocessing / process pool: 4 cores busy (green); threads fine for I/O")

swap("2026-10-13", "fb_12:00", {
    "topic": "DB connection pool exhaustion: 'too many connections' after scaling up", "stack": "Backend / databases",
    "reason": "TS type vs interface is syntax trivia -> swapped for a drawable outage (wrong: every instance opens big pools straight to Postgres; fix: right-size pools + pooler)",
    "hook_spoken": "You scale your API from two to twenty instances, and the database starts refusing connections. What did you just do?",
    "hook_onscreen": "TOO MANY CONNECTIONS More servers. Less uptime.",
    "hook_options": ["You scale your API from two to twenty instances, and the database starts refusing connections. What did you just do?", "Your app works fine until traffic spikes, then every request waits on a database connection. Why?", "You add more servers to fix slow requests, and your database falls over instead. What happened?", "Your serverless functions each open their own database connection. What happens at a thousand requests?", "Your interviewer asks why adding app servers can take down the database. What's your answer?"],
    "hook_chosen": 1, "cover_text": "Too many connections", "search_phrase": "connection pool exhaustion",
    "caption_line1": "Connection pool exhaustion: why scaling your API can take down your database",
    "caption_cta": "Send this to the dev who just scaled to 20 instances.",
    "hashtags": ["#postgresql", "#systemdesign", "#backenddevelopment", "#databases", "#scalability"],
    "loop_line": "So before you scale to twenty instances again, count the connections.",
    "fact_flags": "PostgreSQL max_connections default is 100 (docs runtime-config-connection); 20 instances x pool 10 = 200 > 100 - assert the arithmetic in a code card; PgBouncer transaction pooling (pgbouncer.org).",
})
plan("2026-10-13", "fb_12:00", "20 instances x pool 10 = 200 connections > Postgres max_connections 100 -> 'too many clients' (red)", "right-size pools + PgBouncer in front -> few real DB connections (green)")
plan("2026-10-14", "ig_10:00", "service keeps calling a dead dependency, threads pile up, failure cascades upstream (red)", "circuit breaker opens, fails fast with fallback, half-open probe (green)")
plan("2026-10-14", "fb_12:00", "fine-tune first to add knowledge -> costly + stale (red)", "prompt -> RAG for knowledge -> fine-tune only for behavior/format (green)")

swap("2026-10-15", "ig_10:00", {
    "topic": "Dual write bug: DB saved, event lost (transactional outbox)", "stack": "System design / microservices",
    "reason": "var vs let is JS syntax trivia -> swapped for a drawable microservices bug (wrong: write DB then publish to broker; fix: outbox table + relay)",
    "hook_spoken": "Your order saves to the database, then the app crashes before the event is sent. Who ships the order?",
    "hook_onscreen": "DUAL WRITE Saved. Never announced.",
    "hook_options": ["Your order saves to the database, then the app crashes before the event is sent. Who ships the order?", "You write to the database and publish to Kafka in the same request. What if only one succeeds?", "Your payment is recorded, but the email service never hears about it. Where did the event go?", "Your interviewer asks how to update a database and send an event without losing either. What's your answer?", "You wrap the database write and the message publish in try/catch. Is that enough?"],
    "hook_chosen": 1, "cover_text": "Event lost", "search_phrase": "outbox pattern",
    "caption_line1": "Transactional outbox pattern: fix the dual write problem in microservices",
    "caption_cta": "Save this for your next system design interview.",
    "hashtags": ["#microservices", "#systemdesign", "#eventdrivenarchitecture", "#kafka", "#distributedsystems"],
    "loop_line": "So next time your order saves but nothing ships, look for the dual write.",
    "fact_flags": "Pattern ref: microservices.io/patterns/data/transactional-outbox.html; draw the broker as a generic queue icon (no Kafka logo).",
})
plan("2026-10-15", "ig_10:00", "service commits DB, crashes before publishing to broker -> order never shipped (red)", "write order + outbox row in ONE transaction; relay publishes outbox rows (green, at-least-once -> idempotent consumer)")

swap("2026-10-15", "fb_12:00", {
    "topic": "Load balancer sends traffic to a booting server (readiness health checks)", "stack": "System design / DevOps",
    "reason": "Rust ownership is a language concept, hard to draw as wrong->fix architecture -> swapped for health checks (wrong: no/shallow check; fix: readiness endpoint + drain)",
    "hook_spoken": "You deploy a new server, and for thirty seconds every user it gets sees an error page. Why is it getting traffic?",
    "hook_onscreen": "502 ON DEPLOY Not ready. Still getting traffic.",
    "hook_options": ["You deploy a new server, and for thirty seconds every user it gets sees an error page. Why is it getting traffic?", "Your load balancer keeps sending requests to a server that already crashed. What check is missing?", "Your health check returns 200 while the database connection is down. Is the server healthy?", "Your interviewer asks the difference between liveness and readiness checks. What's your answer?", "You restart one server, and users see 502s even though the others are fine. Why?"],
    "hook_chosen": 1, "cover_text": "502 on deploy", "search_phrase": "load balancer health check",
    "caption_line1": "Load balancer health checks: liveness vs readiness and why deploys throw 502s",
    "caption_cta": "Send this to whoever owns your deploys.",
    "hashtags": ["#devops", "#kubernetes", "#loadbalancing", "#systemdesign", "#sitereliabilityengineering"],
    "loop_line": "So next time a deploy throws 502s, ask if the server was ready.",
    "fact_flags": "Kubernetes docs: readiness probe failing removes the Pod from Service endpoints; liveness failing restarts the container. Draw generic icons, no k8s logo.",
})
plan("2026-10-15", "fb_12:00", "LB routes to a server still booting / dead -> 502s (red)", "readiness endpoint checks deps, LB only routes to ready servers, drain before shutdown (green)")
plan("2026-10-16", "ig_10:00", "two users read v1, both write -> one update silently lost (red)", "version column: second write fails WHERE version=1 -> retry (optimistic, green); or SELECT FOR UPDATE (pessimistic)")

swap("2026-10-16", "fb_12:00", {
    "topic": "Poison message blocks the queue (retries forever -> dead-letter queue)", "stack": "System design / messaging",
    "reason": "KV cache overlaps the already-published prompt-caching Reel and is not a wrong->fix design -> swapped for poison message + DLQ",
    "hook_spoken": "One bad message hits your queue, and your worker retries it forever while every other order waits. What's missing?",
    "hook_onscreen": "QUEUE STUCK One bad message. Zero orders.",
    "hook_options": ["One bad message hits your queue, and your worker retries it forever while every other order waits. What's missing?", "Your queue has ten thousand messages waiting, and your workers are all busy failing the same one. Why?", "You retry failed messages forever so nothing gets lost. What could go wrong?", "Your interviewer asks what happens to a message that can never be processed. What's your answer?", "Your consumer crashes on one malformed event, restarts, and crashes again. How do you break the loop?"],
    "hook_chosen": 1, "cover_text": "Queue stuck", "search_phrase": "dead letter queue",
    "caption_line1": "Poison messages and dead-letter queues: why one bad message can stall your whole queue",
    "caption_cta": "Save this for your next system design interview.",
    "hashtags": ["#systemdesign", "#messagequeue", "#distributedsystems", "#backenddevelopment", "#microservices"],
    "loop_line": "So next time one bad message stalls your queue, give it a dead letter.",
    "fact_flags": "Amazon SQS docs: redrive policy maxReceiveCount moves a message to the DLQ; RabbitMQ dead-letter exchanges. Generic queue icons only.",
})
plan("2026-10-16", "fb_12:00", "malformed message fails, gets redelivered forever, worker loops, queue backs up (red)", "max retries with backoff, then move to dead-letter queue + alert; queue drains (green)")

swap("2026-10-17", "ig_10:00", {
    "topic": "File uploads through your API server vs presigned URLs", "stack": "System design / cloud",
    "reason": "git reset vs revert is a CLI comparison -> swapped for a drawable architecture fix (wrong: big uploads stream through API; fix: presigned URL direct to object storage)",
    "hook_spoken": "Your users upload two gigabyte videos straight through your API server, and everything else times out. Is there a better path?",
    "hook_onscreen": "API MELTDOWN Every byte through one server.",
    "hook_options": ["Your users upload two gigabyte videos straight through your API server, and everything else times out. Is there a better path?", "You stream every file upload through your backend, and your memory graph looks like a cliff. Why?", "Your API handles logins and uploads on the same servers. What happens when ten users upload videos at once?", "Your interviewer asks how to design file uploads for millions of users. Where do the bytes go?", "You pay for bandwidth twice on every upload. Do you know why?"],
    "hook_chosen": 1, "cover_text": "Upload meltdown", "search_phrase": "presigned URL upload",
    "caption_line1": "Presigned URL uploads: stop sending big files through your API server",
    "caption_cta": "Send this to your backend team.",
    "hashtags": ["#systemdesign", "#cloudcomputing", "#backenddevelopment", "#aws", "#fileupload"],
    "loop_line": "So before the next big upload melts your API, hand out a presigned URL.",
    "fact_flags": "AWS S3 docs: presigned URLs grant time-limited upload without credentials; default expiry examples per docs; generic bucket icon, no AWS logo.",
})
plan("2026-10-17", "ig_10:00", "big files stream client -> API -> storage, API memory/threads exhausted, other requests time out (red)", "API returns a short-lived presigned URL; client uploads directly to object storage (green)")

swap("2026-10-17", "fb_12:00", {
    "topic": "Serving images from your origin server vs a CDN", "stack": "System design / web performance",
    "reason": "try/catch missing await is a code-trace topic, not an architecture diagram -> swapped for origin vs CDN",
    "hook_spoken": "Your site loads fast in your city, but users on another continent wait five seconds for every image. Why?",
    "hook_onscreen": "SLOW ABROAD One origin. The whole planet.",
    "hook_options": ["Your site loads fast in your city, but users on another continent wait five seconds for every image. Why?", "Your server serves every image and video itself, and one viral post takes it down. What's missing?", "You pay for a bigger server to fix slow images, and users abroad still wait. Why didn't it help?", "Your interviewer asks how to serve static files to millions of users. What's your answer?", "Your users in Asia hit a server in Virginia for every single image. Should they?"],
    "hook_chosen": 1, "cover_text": "Slow abroad?", "search_phrase": "what is a CDN",
    "caption_line1": "What is a CDN: why serving images from your origin server is slow worldwide",
    "caption_cta": "Save this for your next system design interview.",
    "hashtags": ["#cdn", "#webperformance", "#systemdesign", "#webdevelopment", "#cloudcomputing"],
    "loop_line": "So next time your images are slow abroad, check how far they travel.",
    "fact_flags": "Latency claim qualitative only (distance -> RTT); cache hit/miss + Cache-Control per MDN; generic globe/edge icons, no Cloudflare/Akamai logos.",
})
plan("2026-10-17", "fb_12:00", "every user worldwide fetches images from one origin -> long round trips, origin overloaded on spikes (red)", "CDN edge caches near users, origin only on cache miss (green)")
plan("2026-10-18", "ig_10:00", "prompt change shipped with no tests -> silent regressions in prod (red)", "eval set of inputs + expected checks runs on every prompt change (green)")
plan("2026-10-18", "fb_12:00", "thread A holds lock 1 wants 2, thread B holds 2 wants 1 -> stuck forever (red)", "always acquire locks in the same order / timeout (green)")

json.dump(d, open(P, "w"), indent=2, ensure_ascii=False)
for date in sorted(S):
    if date >= "2026-10-10":
        for s, e in S[date].items(): print(date, s, e["style"], e["topic"][:60])
