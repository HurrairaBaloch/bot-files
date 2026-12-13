# ByteCode Media — Shorts + long-video plan (YouTube-only era)
Updated: 2026-11-05 PKT. Waqas via tech expert: IG/FB stop after Nov 5; YouTube only.
Cadence: Shorts 2/day at 11:00 and 15:00 PKT; long videos Mon/Wed/Fri at 18:00 PKT.
Topics: software engineering, AI engineering, programming-language concepts.
Quality: Cloud X Berry / Remotion smooth bar; tech expert APPROVE (sha match) before upload.
Evidence used: UUID IG Reel ~10x median; AI/LLM Shorts/longs hold well; CXB TOPIC_BANK ranks broad maps/VS over narrow gotchas. YouTube autocomplete fetch was unavailable (500) this turn, so searchability leans on CXB mirrors + our own hits (UUID, URL, Linux folders).

## Related routing (existing longs)
| Area | Video id | Title hint |
|---|---|---|
| networking/browser | EQ4_VQ7Ktyc | What happens when you type a URL |
| SQL/database | TFPWzC7DbWU | UUID vs Auto-Increment (live Nov 5 18:00) |
| SQL/database (older) | sdnCkl7NwlM | Database Indexing |
| AI/LLM software | 52Esovl-QW4 | How ChatGPT Actually Works |
| AI hardware | 58znTaYTDqE | CPU vs GPU vs TPU vs NPU |
| Linux/DevOps/terminal | jYN2qNkGYO0 | Linux Folders Finally Make Sense |
| career / senior AI | t_uXaF6orNk | How Senior Devs Use AI |
| security | j757KujtgXM | JWT vs Session |
| MCP / AI coding | EpeMZ5GYpXI | MCP Server Tutorial |
| backend map | _VLi0aG-BO4 | Backend Ecosystem map |
| Git vs GitHub | NlDQ3zAqyzw | Git vs GitHub |

When a new long goes live, switch the listed Shorts' Related video to that id and log the old value in docs/upload_log.md.

## Palette rotation rules
Never reuse a palette on the same day or on adjacent slots. Nov 7 neighbours: #67 password = code-graphite (dark); #69 AI engineer = career-moss (dark). Prefer light/tinted/gradient for early Nov 8, then alternate dark/light.

Theme ids from engine themes.json: security-navy, network-teal, ai-purple, db-green, career-amber, cloud-sky, code-graphite, hardware-copper, web-coral, systems-slate, career-moss, terminal-green.

## Hook template rules (tech expert 2026-11-05 13:31 PKT)
- Ban the struck-out icon card + red x for at least the next 4 Short slots (#70–#73).
- Allowed openers: **number reveal** (bignum), **guess-the-output** (code BAD→GOOD), **split compare** (equation / side-by-side table).
- Vary the template between same-day slots. Suggested HookTpl is in the table.
- Nov 8 both Shorts: LIGHT or BRIGHT themes only (systems-slate, cloud-sky, db-green, career-amber, web-coral, terminal-green).
- Descriptions: subscribe link only — **no Instagram or Facebook follow lines** (IG/FB stopped).

## Already used (do not re-plan as new Shorts)
From shorts_queue titles + uploaded.json + TOPIC_BANK USED: 401 vs 403, SQL injection login, HashMap, type a URL, SQL NULL NOT IN, TCP vs UDP, async await forEach, SQL vs NoSQL, React stale closure, N+1, prompt injection, Nest race, Go defer, structured outputs, process vs thread, sessions LB, Docker vs VM, slopsquatting, CORS, reasoning tokens, finetune vs RAG vs prompt, Python GIL, poison DLQ, deadlock, circuit breaker, mutable default, JS == vs ===, setTimeout 0, LEFT JOIN WHERE, PUT vs PATCH, HashMap mutable key, COUNT(*) vs column, PK vs UNIQUE, Integer cache 128, every API style, .env, Git vs GitHub, Java char+char, tabs vs spaces, AWS vs Azure, CI/CD, Linux folders, 5 ways devs use AI, languages easiest-hardest (pulled), skills hired faster, backend one map, junior/mid/senior, CS concepts map, CPU/GPU/TPU/NPU, senior code rules, VPN, UUID vs autoincrement, Hugging Face, laptop specs, fastest-growing tech jobs, URL vs URI vs URN, password leaked, port already in use, AI engineer path 2026. Also bank USED / dropped: Kubernetes family, MCP vs API Reel family, hashing vs encryption, transformers/LLM basics Reels, internet/OSI, Kafka/NGINX/monolith, agent series, etc.

---

## (a) Shorts topic list — Nov 8–21 (28 slots)

Mark `[x]` when a pack is built in shorts_queue. Area tags: SE = software engineering, AI = AI engineering, LANG = programming-language concepts.

| # | Date | Slot | Working title | Area | Hook (wrong idea) | HookTpl | One-line concept | Palette | Related | Used |
|---|---|---|---|---|---|---|---|---|---|---|
| 70 | Nov 8 | 11:00 | Unix vs Linux: Same Family, Different Story | SE | "Linux is just free Unix" | number reveal | Unix is a certified family/trademark; Linux is a separate 1991 kernel that is Unix-like | systems-slate | jYN2qNkGYO0 | [x] |
| 71 | Nov 8 | 15:00 | CLAUDE.md: The File That Makes AI Agents Remember | AI | "Just prompt harder; the agent will remember your repo" | guess-the-output | Each session starts fresh; CLAUDE.md / AGENTS.md loads project rules at start | cloud-sky | 52Esovl-QW4 | [x] |
| 72 | Nov 9 | 11:00 | How SSH Logs You In Without a Password | SE | "SSH emails your password to the server" | terminal (F3) | Key pair: server challenges, client signs, private key never leaves the laptop | network-teal | j757KujtgXM | [x] |
| 73 | Nov 9 | 15:00 | JSON vs JSONL: Why AI Datasets Prefer One Object Per Line | AI | "A giant JSON array is fine for fine-tunes" | quiz (F5) | One object per line streams, appends, and fails safe; arrays must load whole | db-green | 52Esovl-QW4 | [x] |
| 74 | Nov 10 | 11:00 | Design Patterns in Plain English (5 You Actually Use) | SE | "Design patterns are academic fluff" | split compare | Singleton, Factory, Observer, Strategy, Adapter as everyday product analogies | career-amber | _VLi0aG-BO4 | [x] |
| 75 | Nov 10 | 15:00 | What Every Top Language Is Actually Used For | LANG | "One language does every job equally well" | guess-the-output | Python→AI/data, JS→web, Go→cloud tools, C++→engines, SQL→data, Swift/Kotlin→mobile | web-coral | t_uXaF6orNk | [ ] |
| 76 | Nov 11 | 11:00 | LangChain: When You Need It (and When You Don't) | AI | "Every LLM app must start with LangChain" | number reveal | Chains/tools/retrievers help; plain API calls win for simple prompts | hardware-copper | 52Esovl-QW4 | [ ] |
| 77 | Nov 11 | 15:00 | Is Java Dead? Where It Still Runs the World | LANG | "Java is outdated, skip it" | split compare | Banks, Android, Spring backends, Minecraft; still TIOBE top-tier | cloud-sky | t_uXaF6orNk | [ ] |
| 78 | Nov 12 | 11:00 | 10 Terminal Tools That Make You Faster | SE | "The default shell tools are enough forever" | guess-the-output | ripgrep, fzf, bat, jq, zoxide, htop… old cmd vs new tool | terminal-green | jYN2qNkGYO0 | [ ] |
| 79 | Nov 12 | 15:00 | Books That Turn You Into an AI Engineer | AI | "You only need YouTube tutorials" | number reveal | Chip Huyen AI Engineering, Hands-On ML, Designing ML Systems — checkable titles | security-navy | 52Esovl-QW4 | [ ] |
| 80 | Nov 13 | 11:00 | What Really Happens When You Run `python app.py` | LANG | "Python reads your file and runs it line by line forever" | split compare | Source → bytecode (.pyc) → CPython VM; venv + interpreter on one map | systems-slate | 52Esovl-QW4 | [ ] |
| 81 | Nov 13 | 15:00 | Underrated Skills That Quietly Raise Your Salary | SE | "Only leetcode and a fancy title raise pay" | number reveal | SQL, Linux, writing, system design, cloud basics (cite SO Survey / BLS at build) | career-amber | t_uXaF6orNk | [ ] |
| 82 | Nov 14 | 11:00 | MCP Explained: How AI Tools Plug Into Your App | AI | "MCP is just another REST API with a new name" | guess-the-output | Host/client/server + tools/resources/prompts; compare to our MCP long | ai-purple | EpeMZ5GYpXI | [ ] |
| 83 | Nov 14 | 15:00 | Why One Language Deep Beats Five Shallow | LANG | "Collect languages like trading cards" | split compare | Concepts transfer; depth wins interviews and ownership | code-graphite | t_uXaF6orNk | [ ] |
| 84 | Nov 15 | 11:00 | Every Auth Method on One Map | SE | "API keys and OAuth are basically the same" | split compare | API key, basic, session cookie, JWT, OAuth2 — who holds the secret | network-teal | j757KujtgXM | [ ] |
| 85 | Nov 15 | 15:00 | Free Courses from Google, Harvard, Microsoft | AI | "Paid bootcamps are the only real path" | number reveal | CS50, Google ML Crash Course, Microsoft Learn — verify links at build | db-green | 52Esovl-QW4 | [ ] |
| 86 | Nov 16 | 11:00 | Developer Tools You'll Use Every Day | SE | "Your IDE alone is the whole toolbox" | guess-the-output | Editor, Git, API tester, DB GUI, terminal, AI assistant | web-coral | _VLi0aG-BO4 | [ ] |
| 87 | Nov 16 | 15:00 | Python Libraries by Job Type | LANG | "Just learn Django and you're done" | split compare | pandas/NumPy, FastAPI/Django, PyTorch/transformers, requests/Playwright | career-moss | 52Esovl-QW4 | [ ] |
| 88 | Nov 17 | 11:00 | How Netflix Streams Without Buffering | SE | "Netflix just has 'really fast servers'" | number reveal | Open Connect boxes in ISPs + adaptive bitrate ladders | cloud-sky | EQ4_VQ7Ktyc | [ ] |
| 89 | Nov 17 | 15:00 | RAG vs Fine-Tune vs Prompt: Pick the Right Lever | AI | "Fine-tune first whenever answers are wrong" | guess-the-output | Prompt → RAG → fine-tune as cost/control ladder | ai-purple | 52Esovl-QW4 | [ ] |
| 90 | Nov 18 | 11:00 | Languages That Will Rule 2026 (by Job Demand) | LANG | "Hype on Twitter = hiring demand" | number reveal | Rank from SO Survey + TIOBE at build time; Python/JS/TS/Java/Go/Rust/C# | hardware-copper | t_uXaF6orNk | [ ] |
| 91 | Nov 18 | 15:00 | Highest-Paying Tech Roles and the Skill Behind Each | SE | "Title alone sets the paycheck" | split compare | Role + median pay from BLS OOH only; skill that unlocks each | career-amber | t_uXaF6orNk | [ ] |
| 92 | Nov 19 | 11:00 | Context Windows Explained: Why Long Chats Get Dumb | AI | "Bigger context means the model remembers everything perfectly" | number reveal | Tokens are budget; middle of long context gets ignored first | systems-slate | 52Esovl-QW4 | [ ] |
| 93 | Nov 19 | 15:00 | Semaphores vs Mutexes in One Picture | LANG | "They're just fancy locks with different names" | split compare | Mutex = one owner; semaphore = counter of permits | terminal-green | _VLi0aG-BO4 | [ ] |
| 94 | Nov 20 | 11:00 | HTTP Status Codes You'll Actually Debug | SE | "Anything not 200 means the server is down" | guess-the-output | 2xx/3xx/4xx/5xx map with the one line each status means | web-coral | EQ4_VQ7Ktyc | [ ] |
| 95 | Nov 20 | 15:00 | Eval Harness: How You Know an LLM Change Helped | AI | "If the demo looked good, ship it" | number reveal | Fixed examples + scores before/after; stop vibe-shipping | security-navy | 52Esovl-QW4 | [ ] |
| 96 | Nov 21 | 11:00 | Garbage Collection vs Manual Memory | LANG | "GC means you never think about memory" | split compare | GC pauses vs malloc/free ownership; when each wins | code-graphite | 58znTaYTDqE | [ ] |
| 97 | Nov 21 | 15:00 | Vector Databases in Plain English | AI | "A vector DB is just Postgres with vibes" | guess-the-output | Embeddings + nearest-neighbour search for RAG | db-green | 52Esovl-QW4 | [ ] |

### Area counts (28 Shorts)
- Software engineering (SE): 10
- AI engineering (AI): 10
- Programming-language concepts (LANG): 8

### Palette check (adjacent + same-day)
Nov 8 slate→sky (both light); 9 teal→green; 10 amber→coral; 11 copper→sky; 12 terminal-green→navy; 13 slate→amber; 14 purple→graphite; 15 teal→green; 16 coral→moss; 17 sky→purple; 18 copper→amber; 19 slate→terminal-green; 20 coral→navy; 21 graphite→green. No same-day or back-to-back twins.

---

## (b) Long videos — next 6 (Mon/Wed/Fri 18:00 PKT)

### Fri Nov 6 — Port Already in Use (LOCKED, being built)
- Running scenario: deploy ShopLane API on a fresh Ubuntu box; `uvicorn` dies with EADDRINUSE on :80 while apache2 still listens.
- Chapters (draft): 1) The error 2) What "listening" means 3) `ss -ltnp` flags 4) Why sudo 5) Stop vs move port 6) `lsof` fallback 7) Recap table.
- End screen pair: jYN2qNkGYO0 + TFPWzC7DbWU (Linux + UUID).
- Shorts to repoint after live: #68 xqu? wait — #68 Port Short already Related jYN2; keep. Add any later port/debug Shorts.

### Mon Nov 9 — How SSH Really Logs You In (no password on the wire)
- Running scenario: Dev Mira SSHs into the ShopLane staging box from a café laptop using an ed25519 key.
- Chapters: 1) Password myth struck 2) Key pair created 3) `authorized_keys` 4) Challenge / signed reply 5) Session keys 6) What SSH does not hide 7) Agent / passphrase 8) Recap table.
- End screen: j757KujtgXM + jYN2qNkGYO0.
- Shorts Related switch after live: #72 (SSH Short), optionally #61 VPN zvW9ymy_h04 if traffic warrants (else keep EQ4).

### Wed Nov 11 — CLAUDE.md / AGENTS.md: Make AI Coding Agents Remember Your Repo
- Running scenario: ByteCart monorepo; Claude Code keeps relearning "use pnpm, never push to main".
- Chapters: 1) Fresh context every session 2) CLAUDE.md vs AGENTS.md 3) What to put in (commands, layout, don'ts) 4) `/init` bootstrap 5) Path-scoped rules 6) Auto memory vs instructions 7) Team sharing via git 8) Recap checklist.
- End screen: 52Esovl-QW4 + EpeMZ5GYpXI.
- Shorts Related switch: #71 CLAUDE.md Short, #82 MCP Short (keep or dual), #53 AI-use Short if still on t_uXaF6orNk only for career angle.

### Fri Nov 13 — Unix vs Linux: Same Ideas, Different Lineage
- Running scenario: new hire opens a MacBook and an Ubuntu VM and asks why commands "feel the same".
- Chapters: 1) Wrong idea struck 2) Bell Labs Unix 1969 3) Linux kernel 1991 4) UNIX trademark / Open Group 5) Android = Linux kernel 6) macOS = Darwin/XNU (Unix-family, not Linux) 7) POSIX vs trademark 8) Recap table.
- End screen: jYN2qNkGYO0 + _VLi0aG-BO4.
- Shorts Related switch: #70 Unix vs Linux Short (from jYN2 → this id once public).

### Mon Nov 16 — Design Patterns You Actually Ship
- Running scenario: ShopLane checkout grows from one script to services; five patterns appear as refactors.
- Chapters: 1) Hook 2) Singleton (config) 3) Factory (payments) 4) Observer (order events) 5) Strategy (shipping) 6) Adapter (legacy ERP) 7) When not to use a pattern 8) Recap.
- End screen: _VLi0aG-BO4 + t_uXaF6orNk.
- Shorts Related switch: #74 Design Patterns Short.

### Wed Nov 18 — JSON vs JSONL for AI Datasets and Logs
- Running scenario: fine-tune export of 200k ShopLane support chats; JSON array OOM vs JSONL stream.
- Chapters: 1) Hook 2) JSON array shape 3) JSONL / NDJSON 4) Streaming & append 5) Failure isolation 6) Fine-tune file norms 7) Validation tips 8) Recap.
- End screen: 52Esovl-QW4 + TFPWzC7DbWU.
- Shorts Related switch: #73 JSON vs JSONL Short.

### Fri Nov 20 — What Happens When You Run `python app.py`
- Running scenario: first day on ShopLane; run the API entrypoint and follow the process.
- Chapters: 1) Hook 2) Find the interpreter 3) Parse → bytecode 4) `.pyc` / `__pycache__` 5) CPython VM eval loop 6) imports & sys.path 7) venv why 8) Recap.
- End screen: 52Esovl-QW4 + jYN2qNkGYO0.
- Shorts Related switch: #80 python app.py Short.

---

## Routine / process notes (for tech expert)
- Shorts are now YouTube-first (no IG/FB handoff after Nov 5 leftovers #68/#69).
- Build with Remotion engine (copy under /workspace/scratch/yt_shorts_engine); do not write into /workspace/instagram.
- Gate: tech expert APPROVE.json sha match before Studio upload; picker (GMT+0500); Related set; hashtags locked; no `<>` in descriptions; subscribe link required.
- Long-video packs for Nov 6/9/11 are the priority build order after this plan.