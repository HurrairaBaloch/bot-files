# Load Balancers Explained: How Your Request Picks a Server

- Composition: `LoadBalancersLong` (entry `src/videos/load-balancers-long/entry.ts`, 1920x1080, 30 fps)
- Voice: edge-tts en-US-AndrewNeural, rate +8%, scene gap 0.3 s (ai-yotube make_voiceover.py)
- Voice length 233.018 s; final mp4 7039 frames = 3:54.7 (234.7 s), sha256 bee06798994f35302db4edc932f72b32bdcbcd6f6402be6f20c983e88b1495b3
- Script source: `/workspace/video_project/ai-yotube/05_scripts/load-balancers-long.script.json` (`*word*` = accent word in captions)

## Chapters (YouTube rules: starts 0:00, 11 chapters, shortest 11 s)

0:00 One server, one outage
0:16 What a load balancer does
0:31 Round robin and weights
0:54 Least connections
1:17 Power of two choices
1:48 Health checks: passive vs active
2:14 Layer 4 vs Layer 7
2:41 Sticky sessions vs stateless servers
3:05 Draining servers on deploy
3:16 The balancer as a single point of failure
3:29 The interview answer

- No runtime is mentioned in the narration. The top bar shows the real runtime (3:55).

## hook  (0:00.00 - 0:15.69)

**Narration:** Your app runs on one server. Launch day comes, traffic triples, and that one box falls over. Your whole site is down. The fix every big site uses is a load balancer. Let's see how it works, how it picks a server, and the mistakes that still take sites down.

**Visual (one device):** One server card (CPU meter 38% -> 100% as traffic x3), laptops streaming requests, card flips to 503, crimson strike "SITE DOWN" (dark label); "THE FIX: a load balancer".

## what  (0:15.69 - 0:30.60)

**Narration:** A load balancer is one front door. Clients only ever see one address. Behind it sits a pool of identical servers, and the balancer forwards each request to one of them. Traffic grows? Add a server. One server dies? The others keep serving.

**Visual (one device):** Clients -> LOAD BALANCER (203.0.113.10, "the only address clients see") -> pool of app servers; 4th server added on "add"; app-02 turns red DOWN on "dies", traffic skips it.

## rr  (0:30.60 - 0:43.12)

**Narration:** The simplest way to choose is round robin. Server one, two, three, then back to one. It's the default in NGINX. Write an upstream block with three servers and nothing else, and round robin is what you get.

**Visual (one device):** Board: LB + S1/S2/S3, pointer steps 1,2,3,1 on the spoken words, then keeps cycling; "NGINX DEFAULT" pill + upstream block.

**Fact source:** NGINX load_balancing.html (round robin default)

## weighted  (0:43.12 - 0:53.91)

**Narration:** But not every machine is equal, so you add weights. In the NGINX docs, server one gets weight three. Out of every five requests, three go to it, and one to each of the others.

**Visual (one device):** S1 weight=3, S2/S3 weight=1; five requests drop in (3 to S1, 1 each); "3 of 5 / 1 of 5".

**Fact source:** NGINX load_balancing.html (weight=3 -> 3 of 5)

## flaw  (0:53.91 - 1:05.25)

**Narration:** Round robin has a blind spot. It counts requests, not work. One request is a quick page. The next is a ten second report export. Round robin keeps feeding the server that's already stuck.

**Visual (one device):** Two-lane timeline (0-12 s): round robin alternates; S2 gets a 10 s report export, quick requests queue behind it (red "N WAITING"); "S2 IS STUCK" pill.

## least  (1:05.25 - 1:16.49)

**Narration:** So use least connections. The balancer tracks how many requests each server is still working on, and sends the next one to the server with the fewest. Slow requests stop piling up in one place.

**Visual (one device):** Board with active-connection counts (S2 busy 7); each new request goes to the current minimum; "NEXT REQUEST" marks the fewest.

**Fact source:** NGINX load_balancing.html (least_conn)

## herd  (1:16.49 - 1:27.61)

**Narration:** At big scale, you run many balancers, and each one has a slightly stale view. They all spot the same emptiest server, and they all rush it at once. NGINX calls this herd behavior.

**Visual (one device):** 4 LBs with "view: 2 s old" (amber), 6 servers; all LBs rush S4 ("looks emptiest") -> OVERLOADED; "ALL BALANCERS PICK THE SAME BEST SERVER".

**Fact source:** F5/NGINX power-of-two-choices blog ("herd behavior")

## two  (1:27.61 - 1:37.42)

**Narration:** The fix sounds lazy. Pick two servers at random, and send the request to the less busy one. That's the power of two choices. NGINX ships it as random two.

**Visual (one device):** 8 servers with load bars; two random ones ringed, the less busy gets PICK, the other BUSIER; second round; "upstream app { random two; }".

**Fact source:** F5/NGINX blog; ngx_http_upstream_module (random two)

## proof  (1:37.42 - 1:47.99)

**Narration:** Michael Mitzenmacher proved why it works. Going from one random choice to two gives an exponential improvement in waiting time. Going to three is only a constant factor better.

**Visual (one device):** Three cards d=1 baseline / d=2 exponential improvement / d=3 only a constant factor better; "EXPECTED WAITING TIME"; paper citation line.

**Fact source:** Mitzenmacher, IEEE TPDS 2001 abstract

## passive  (1:47.99 - 1:59.76)

**Narration:** None of this helps if you send traffic to a dead server. That's what health checks are for. Passive checks watch real traffic. In NGINX, by default, one failed attempt marks a server unavailable for ten seconds.

**Visual (one device):** nginx LB -> S1, S2; live requests to S2: check, check, X -> S2 UNAVAILABLE; 10 s countdown ring; "max_fails=1 fail_timeout=10s".

**Fact source:** NGINX load_balancing.html + upstream module (max_fails=1, fail_timeout=10s defaults)

## active  (1:59.76 - 2:13.74)

**Narration:** Active checks probe each server on a timer. HAProxy's defaults check every two seconds, mark a server dead after three failures in a row, and bring it back after two successes. So a dead server leaves the pool in about six seconds.

**Visual (one device):** Probe timeline 0-14 s every 2 s: OK, OK, server crashes, X X X -> REMOVED FROM POOL, OK OK -> BACK IN POOL; "approx 6 s to detect"; pills inter 2s / fall 3 / rise 2.

**Fact source:** HAProxy 2.8 configuration manual (inter 2000 ms, fall 3, rise 2)

## l4  (2:13.74 - 2:27.84)

**Narration:** Next question: what does the balancer actually see? A layer four balancer works with IP addresses and ports. It forwards connections without reading them. AWS's Network Load Balancer works here, and handles millions of requests per second.

**Visual (one device):** Packet header card (198.51.100.7:51544 -> 203.0.113.10:443, payload not read) -> L4 BALANCER (TCP/UDP) -> S1-S3; "AWS NETWORK LOAD BALANCER" + "MILLIONS OF REQ/S".

**Fact source:** AWS NLB introduction (fourth layer of OSI; millions of requests per second)

## l7  (2:27.84 - 2:40.93)

**Narration:** A layer seven balancer reads the HTTP request itself. So it can route by path: slash API goes to one group of servers, slash images to another. That's AWS's Application Load Balancer.

**Visual (one device):** L7 BALANCER reads "GET /api/users" and "GET /images/logo.png"; path highlighted; routed to API servers vs Image servers groups; "AWS APPLICATION LOAD BALANCER".

**Fact source:** AWS ALB introduction (seventh layer, content-based routing); ALB rule conditions (path-pattern)

## sticky  (2:40.93 - 2:50.04)

**Narration:** Now the classic bug. A user logs in on server one, and their session lives in that server's memory. The next request lands on server two, and they're logged out.

**Visual (one device):** alice -> LB; POST /login to S1 (RAM: session: alice); GET /cart to S2 (RAM empty) -> 401 LOGGED OUT.

## stickyfix  (2:50.04 - 3:04.17)

**Narration:** One fix is sticky sessions. NGINX's IP hash sends each client to the same server. But if that server dies, those sessions die with it. The better fix: keep servers stateless, and put sessions in a shared store like Redis.

**Visual (one device):** ip_hash pins alice to S1; S1 dies -> crimson strike "SESSIONS LOST" (dark label); then all servers STATELESS with a shared Redis store holding the session.

**Fact source:** NGINX load_balancing.html (ip_hash; same server except when unavailable)

## drain  (3:04.17 - 3:15.72)

**Narration:** Deploying? Don't just kill a server. Drain it. Stop sending it new requests, and let the in-flight ones finish. On AWS, that deregistration delay defaults to 300 seconds.

**Visual (one device):** S2 DRAINING (amber, dashed wire): new requests go to S1/S3, its in-flight bars finish; "AWS DEREGISTRATION DELAY 300s default".

**Fact source:** AWS target group attributes (deregistration delay default 300 s)

## spof  (3:15.72 - 3:28.79)

**Narration:** Last trap: the balancer itself is now a single point of failure. So you run two. With VRRP, for example through keepalived, they share one virtual IP. If the active one dies, the backup takes over that address.

**Visual (one device):** Single LB flagged amber "single point of failure"; LB-A ACTIVE + LB-B BACKUP with VRRP adverts (keepalived), VIP 10.0.0.100; LB-A dies (crimson strike, dark label), VIP slides to LB-B.

**Fact source:** RFC 5798 (VRRP master/backup, virtual IP); keepalived.org (VRRP)

## interview  (3:28.79 - 3:46.37)

**Narration:** So in an interview, say this. A load balancer gives clients one address and spreads requests across a pool. Round robin for equal work, least connections for uneven work, two random choices at scale. Health checks drop dead servers. Keep servers stateless, and run the balancer as a pair.

**Visual (one device):** "Say this" card: 5 rows light up as spoken.

## cta  (3:46.37 - 3:54.62)

**Narration:** Which algorithm does your app use right now? Tell me in the comments, and subscribe for more system design, explained.

**Visual (one device):** Options round robin / least_conn / random two / ip_hash; Comment + Subscribe button; handle.
