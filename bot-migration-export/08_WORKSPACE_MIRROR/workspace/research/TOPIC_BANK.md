# ByteCode topic bank

Built 15 Nov 2026 (PKT) from **14 reference Reels** (five from 14 Nov, eight from 15 Nov, one from 15 Nov b).

Use this when picking the next Instagram / Facebook Reel. The current ByteCode look stays as it is; the “device” column is only a suggestion for which *optional* template in `src/shared/styles.tsx` (or the existing kit) fits the idea. One device per Reel, two at most. Narration stays English, `en-US-AndrewNeural` at +8%.

Sources: `/workspace/research/ref_reels_2026-11-14/LEARNINGS.md`, `/workspace/research/ref_reels_2026-11-15/LEARNINGS.md`, and `/workspace/research/ref_reels_2026-11-15b/LEARNINGS.md`.

---

## 1. System-design interview explainers

**Creators we’ve seen:** @sys.design.101, @engineeringwithmohit, @namitkumardev, @kodekloud (load-balancer Reel).

**What they choose.** Interview classics and “how does this thing you already use actually work?” Concurrency, everyday pipelines (fingerprint unlock, ZIP), load balancing, one named concept per video. Not tool round-ups.

**Hook angles.**
- Everyday high-stakes moment, then the question (“1 item, 2 people, who gets it?”).
- “The interviewer asked: explain X as a pipeline.”
- Junior / naive answer fails, then the senior one-liner (the 15 LPA vs 45 LPA frame, without us needing those numbers).
- Before/after of a familiar file or system (“how does 1 GB become 400 MB?”).
- Two algorithms on the same board (round robin vs least connections).

**ByteCode ideas**

| Idea | Why it fits | Device |
|---|---|---|
| Idempotent payments — double-tap Pay, two charges | Same race-story spine as the iPhone stock Reel | `DualActorRace` + `WrongRightSplit` |
| Optimistic locking — two tabs edit one profile | Last-write-wins vs a version column | `DualActorRace` + `InterviewSayThis` |
| Dirty read — two tellers, one balance | Isolation levels as the named concept | `TitleSlam` + `WrongRightSplit` |
| Unique constraint vs check-then-insert | Two users grab the same username | `DualActorRace` |
| Deadlock — transfer A→B and B→A | Two actors, crossed locks | `DualActorRace` |
| Outbox pattern — order saved, charge event never leaves | “Where did the payment go?” | `LayerStack` (app → DB → bus) + `InterviewSayThis` |
| Cursor vs offset pagination — items vanish while you scroll | Everyday feed glitch | `InterviewHook` + `WrongRightSplit` |
| Read-your-own-writes — you post, pull-to-refresh, it’s gone | Replica lag | `InterviewHook` + `TitleSlam` |
| How a ZIP file actually shrinks (LZ77 window, then Huffman) | Same vein as @namitkumardev, don’t copy ABC+(3,9) blindly — use a fresh string / log file | `WindowEncode` |
| How HTTPS lands on a padlock (handshake as a short pipeline) | Everyday tech, interview-ready recap | `InterviewHook` + `LayerStack` |
| Round robin vs least connections | Same board, one title flip | `LoadBalancerBoard` |
| Consistent hashing — one server dies, keys reshuffle | “Why didn’t everyone move?” | `LoadBalancerBoard` + `InterviewSayThis` |
| Compare-and-swap vs “just put a lock on it” | Junior vs senior | `WrongRightSplit` |
| How a fingerprint / Face ID decides yes or no | Pipeline + threshold (don’t copy Mohit’s exact 5 stages) | `InterviewHook` + `TradeoffSlider` |
| Lease / fencing token — a worker dies holding the lock | Ghost worker vs the new leader | `TitleSlam` + `WrongRightSplit` |

---

## 2. DevOps, SRE, and layered infra

**Creators we’ve seen:** @_devoops (7 levels of DevOps; OSI 7 layers). High engagement on both (≈20k and ≈31k likes).

**What they choose.** A numbered ladder where each level fixes a problem the last one can’t. Or a payload that travels through named layers, and “when it breaks, the layer tells you where to look.” Tools shown as dashboards, not logos on a slide.

**Hook angles.**
- “Each level fixes a problem the last one can’t.”
- A tiny everyday action (tap Send) that secretly crosses seven layers.
- A hero metric (99.9%, error budget) that drains to FREEZE.
- “Which level are you on?” / “Which layer has bitten you in production?”

**ByteCode ideas**

| Idea | Why it fits | Device |
|---|---|---|
| 7 levels of caching (browser → CDN → Redis → row → …) | Ladder format, our usual CS beat | `LevelMetric` + recap |
| 7 levels of auth (password → MFA → session → token → …) | Same ladder | `LevelMetric` |
| 7 levels of reliability (retry → timeout → circuit breaker → …) | Ends on an error budget | `LevelMetric` |
| A request through an API gateway, four middleware layers | Encapsulation without saying “OSI” | `LayerStack` |
| What happens after you `git push` (hook → CI → image → cluster) | DevOps pipeline as a stack | `LayerStack` |
| Error budgets: 99.9% is 43 minutes a month | The hero number *is* the point | `LevelMetric` |
| Why “it works on my machine” is a Docker problem | Level that fixes the previous one | `LevelMetric` |
| Health checks: passive vs active, then take a node out | Pairs with load balancing | `LoadBalancerBoard` |
| Rolling deploy vs the old instance still serving | One box marked SLOW / DOWN | `LoadBalancerBoard` |
| A database request through connection pool → query → WAL → disk | Layers, and “when it breaks” | `LayerStack` |
| SLI / SLO / SLA in one diagram | Metric typography | `LevelMetric` + `InterviewSayThis` |
| Sidecar vs in-process: where does the mesh sit? | A layer you can point at | `LayerStack` |

---

## 3. Networking, traffic, and security

**Creators we’ve seen:** @kodekloud (DDoS; load balancer), @app.engineering (Great Firewall), @_devoops (OSI / the photo under the ocean).

**What they choose.** A named network problem, drawn as traffic (flood, bar, map, gate) rather than a bullet list. DoS vs DDoS, filters that pass or drop, a packet’s path, a balancer in front of four servers.

**Hook angles.**
- “What actually happens when the site goes down?”
- Single source you can block vs a thousand you can’t.
- A phone on a network, some destinations blocked, a bypass exists.
- “Could a firewall alone stop this?”

Stay explanatory and technical. Don’t turn a Reel into a political documentary; if we use a filter/gate, the example should be a WAF, an API allow-list, DNS filtering, or a corporate proxy.

**ByteCode ideas**

| Idea | Why it fits | Device |
|---|---|---|
| DoS vs DDoS — one laptop vs a botnet | Directly in this vein; don’t clone their store + Cloudflare ending | `FloodOverload` |
| SYN flood and why the backlog fills | Packet/connection pressure | `FloodOverload` + `TitleSlam` |
| Thundering herd — the app comes back, every client retries | Same flood device, different story | `FloodOverload` |
| Cache stampede — sale opens, every request misses | Flood + a cache layer | `FloodOverload` + `LayerStack` |
| Rate limiting vs a burst (token bucket we already taught — show the *overflow*) | Capacity bar past 1 | `FloodOverload` |
| How a WAF decides allow / block / challenge | Gate on a path | `FilterGate` |
| DNS filtering — why a name resolves to a sinkhole | Gate + bypass | `FilterGate` |
| API gateway allow-list vs a public route | Pass / blocked destinations | `FilterGate` |
| TLS termination — who unwraps the packet, and where | Layers + a gate | `LayerStack` |
| How a packet crosses NAT | Path + a rewritten label | `FilterGate` or `LayerStack` |
| CDN: why the first byte comes from the edge, not origin | Path with an intercept | `FilterGate` |
| Slowloris / holding connections open | Capacity of the server, not bandwidth | `FloodOverload` |
| Why you need more than “block this IP” | Single vs many sources | `FloodOverload` + `InterviewSayThis` |

---

## 4. Free-tools and cloud tips

**Creators we’ve seen:** @techbase.io (Oracle always-free: 3 servers, 2 databases, 10 TB).

**What they choose.** Practical “you can have this, here is the catch.” Led by three hard numbers and a badge, not a paragraph. A keyword-to-comment CTA at the end.

**Hook angles.**
- Three numbers, then a slam badge (FREE / O(1) / ALWAYS ON).
- “It stays up 24/7 — one thing you have to watch.”
- Comment a word, get the setup guide.

Use sparingly on ByteCode; our channel is concepts, not affiliate cloud tiers. The *format* (stat triad + one caveat + comment keyword) can carry a CS fact just as well as a free-tier pitch.

**ByteCode ideas**

| Idea | Why it fits | Device |
|---|---|---|
| Three numbers that matter on a hash table (load factor, chain length, grow-at) | Stat triad we already demoed | `StatTiles` + existing CTA |
| Three numbers on an SLA (99.9, 99.99, 43 min) | Number-led, then the catch | `StatTiles` + `LevelMetric` |
| “Free” public APIs and the catch (rate limits, keys, ToS) | Tip + caveat | `StatTiles` + `CtaScene` |
| Object storage classes: three tiers, three access times | Number tiles | `StatTiles` |
| Postgres vs SQLite vs Redis — when each is the free-and-enough choice | Three tiles, one caveat | `StatTiles` |
| A $0 local stack that still teaches production ideas (caddy, sqlite, redis) | Tip format | `StatTiles` + `CtaScene` |
| Bandwidth vs requests vs storage — which quota actually bites | Three meters | `StatTiles` or `LevelMetric` |
| Why “unlimited” always has a hidden cap | Badge, then the caveat card | `StatTiles` + `TitleSlam` |
| Connection limits on a free Postgres (and how pooling fixes it) | Number + the fix | `StatTiles` + `InterviewSayThis` |
| CDN egress is the bill people forget | One surprising number | `StatTiles` |
| Autoscaling: the number that should trigger a new box | Threshold as the tip | `TradeoffSlider` |
| Cold start vs always-on: the 24/7 caveat | Tip + one thing to watch | `StatTiles` |

---

## 5. AI tools, models, and creator workflows

**Creators we’ve seen:** @reelfactory.dev (three ways to make money with Claude video), @codewithlemon1 (four “secret” GitHub repos), @speedy_devv (how a small Qwen-style model is trained / distilled).

**What they choose.** Two sub-types: (a) a short list of tools or workflows, often with a comment-to-get-the-link CTA; (b) a systems look at how a model is actually trained, with a teacher/student or data-pipeline story. White/paper or mixed light-dark canvases.

**Hook angles.**
- “N hidden repos / tools I actually use.”
- A news-like claim (“Alibaba collected…”) that opens a model-training explanation.
- Teacher vs student, “the model cuts, then multiplies.”
- Comment a keyword, get the list.

ByteCode should lean on **(b) the systems side** — how inference, context, distillation, or tool-use actually work — not on “secret repo” listicles or talking-head tool showcases. We can still do a tight “three ideas about X” with `StatTiles`, without screenshots of other people’s UIs.

**ByteCode ideas**

| Idea | Why it fits | Device |
|---|---|---|
| What “context window” actually limits (tokens in, tokens out, the middle you forget) | Everyday AI term, systems angle | `InterviewHook` + `LayerStack` |
| Why a 7B model can look like a 70B one (distillation, teacher/student) | Same vein as the Qwen Reel, in our voice | `WrongRightSplit` + `TitleSlam` |
| Temperature, top-k, top-p — three knobs, one sentence each | Tight list, not a tool ad | `StatTiles` |
| Prompt vs weights vs RAG — where the answer really comes from | Three layers | `LayerStack` |
| Why the model repeats itself (penalty, context overflow) | A failure you can show | `TitleSlam` + `InterviewSayThis` |
| Speculative decoding we already made — a sibling: how *rejection sampling* works | Same family | existing scenes or `WrongRightSplit` |
| Function calling: the model doesn’t run the tool, the host does | A gate between model and world | `FilterGate` |
| Safety / policy filter as an inspection gate on the output | Pass / block / rewrite | `FilterGate` |
| Batching inference — why your token waits behind someone else’s | Capacity + queue | `FloodOverload` or `LoadBalancerBoard` |
| KV cache: why the second question is cheaper than the first | One surprising number | `StatTiles` + `InterviewHook` |
| Quantization we already made — a sibling: why 4-bit isn’t “just smaller,” it’s a trade-off | Trade-off language | `TradeoffSlider` |
| Training vs fine-tune vs RAG — which one do you actually need? | Junior “just fine-tune it” vs senior answer | `WrongRightSplit` |
| Eval: how do you know the new model didn’t get worse? | Interview close | `InterviewSayThis` |
| Rate limits on an LLM API — burst, queue, or shed load | Traffic, not a product pitch | `FloodOverload` |

---

## 6. Motion-design craft (not a topic source)

**Creator:** @divyansh.fx_ — a 27 s gold-and-white self-promo about curiosity and reveal, not a programming lesson.

Keep it as a pacing/typography reference only. Do **not** pick ByteCode topics from this niche, and do not migrate the channel onto an editorial/photo look. The current motion-graphics language stays.

---


---

## 7. Metrics that fall, and script craft (delay / rehook / payoff)

**Creator we’ve seen:** @doagenticly (Do Agenticly | Growth & AI) — “retention doesn’t drop because of a bad hook; you answered too early.” 51 s, lime-on-black graph, stamps, a mid-video lime invert. Visual notes and animation breakdown: `/workspace/research/ref_reels_2026-11-15b/LEARNINGS.md`.

**What they choose.** A metric graph as the whole story: it starts healthy, it cliffs, the obvious causes are wrong, the real fault gets a stamp, then a corrected “flat” graph is the payoff. The Reel also *performs* its advice: delay the answer, rehook in the middle, end the moment the payoff lands, then one CTA.

**Hook angles.**
- “The drop at 3 seconds is not what you think.”
- Wrong causes crossed out, one real fault.
- A 100% line that suddenly is 12%.
- “Did you notice this video is built that way?”

**Two uses for ByteCode.** (A) Visual: any CS metric that falls, and why. (B) Script craft for *our* Reels: delay the definition, open one more question, end on the payoff, then Save/Share/Follow. Do not turn ByteCode into a “YouTube tips” channel; use (B) as structure, and (A) as a diagram.

**ByteCode ideas**

| Idea | Why it fits | Device |
|---|---|---|
| Why p99 latency cliffs after a deploy | Metric drop + the real fault isn’t “the hook” | `DropGraph` + `StampSlam` |
| Cache hit ratio falling at the start of a sale | Same graph, different story | `DropGraph` + `FloodOverload` |
| Error rate after a “small” config change | Wrong cause vs the one fault | `DropGraph` + `WrongRightSplit` |
| Connection pool exhaustion over 3 seconds | 100% healthy → timeout | `DropGraph` |
| The graph stays flat when you add a timeout / circuit breaker | Corrected curve + FLAT stamp | `DropGraph` (flat, ghostDrop, finishLine) + `StampSlam` |
| Disk fills, then the write path falls off | Cliff after a threshold | `DropGraph` + `LevelMetric` |
| QPS is fine, *tail* latency is not | The number you watch is the wrong one | `DropGraph` + `InterviewHook` |
| GC pause: the line is flat, then a spike, then people leave | Whip drop | `DropGraph` |
| “We already explained it” too early — a system-design Reel that withholds the name of the concept until the rehook | Script craft + a mid-video punch | `AccentFlash` + `FilmStrip` |
| End the explainer on the one-line fix, then CTA, nothing after | Film-strip of HOOK / DELAY / PAYOFF | `FilmStrip` + `InterviewSayThis` |
| Throughput vs tail latency: two graphs, one stays flat, one drops | Paired drop / flat | `DropGraph` |
| Why a queue looks healthy until it isn’t (hockey-stick wait time) | Cliff after slack is gone | `DropGraph` + `StampSlam` |
| Script the next CS Reel as delay → rehook → payoff (structure only) | How @doagenticly built this 51 s Reel | `FilmStrip` |

## How to pick from this bank

1. Choose the **group** that matches the week (interview classic, layered infra, traffic/security, a tight numbers tip, an AI-systems idea, or a metric that falls). For script shape, also steal the delay / rehook / end-on-payoff spine from group 7.
2. Pick one row. If the idea is too close to a reference we studied (iPhone stock, ABC+(3,9) ZIP, KodeKloud’s exact Cloudflare ending, Mohit’s fingerprint five stages), change the story and the example.
3. Use the suggested device; don’t stack four templates in a 45 s Reel.
4. Close with Save/Share/Follow `@bytecodemedia`, and only add a comment-keyword if the script really has something to send.
