# @bytecodemedia Topic Bank, modelled on Cloud X Berry (built 2026-10-26, about 13:10 PKT)

**Data:** a fresh `yt-dlp --flat-playlist` pull on 2026-10-26 of channel UCa4bTXWVuhtMJh6bQXAK38A. It has 345 Shorts (median 1,100 views) and 144 long videos (median 8,400).
- Raw lists: `shorts_by_views_2026-10-26.csv` and `longs_by_views_2026-10-26.csv`, both sorted by views. Pipe-separated copies are in `raw26/`.
- Upload dates came back NA in flat mode. The `recency_pos` column (1 = newest) stands in for them.
- Our Shorts pulled at the same time are in `raw26/ours_shorts.txt` (40 public).

**Dup sources checked:**
- 120 `instagram/reels/` folders, plus `_fb_backfill` and `_archive`
- `instagram/used_topics.json` (185 items)
- `rotation-log.md`, including the Sept carousels/static posts and early Reels
- `calendar-v2-progress.json` topics
- `youtube/bytecodemedia_yt/shorts_queue/` (#01–#49)
- the live @bytecodemedia /shorts tab
- our long videos (`ours.txt`, plus ChatGPT 52Esovl-QW4)

## 48h signal (2026-10-29): rank tour topics first for IG
- IG Linux folders (bank #1, from CXB's 1.1M directories video) hit 448 views in ~26h, ~3.5x our IG median. Rank 'Every X explained / tour of something everyone sees' topics from CXB's 100k+ long videos first for IG (e.g. #9 whole backend map, #23 every chip, #10 Unix vs Linux). FB: broad everyone-has-a-side debates beat niche vendor comparisons (AWS vs Azure 40 views despite best hold).

## Already used / approved (not in the bank)
- Oct 27 approved: **CI/CD in plain English** (IG 10:00; it replaced Kubernetes) and **AWS vs Azure** (FB 10:30). Source: `instagram/topics/2026-10-27.json`.
- **Kubernetes:** already posted 2026-10-06 FB as `reel-k8s-pod-deployment-service` (Pod vs Deployment vs Service), so fb-in swapped the Kubernetes plain-English Reel to CI/CD. Treat any Kubernetes topic as USED.

## Top 10 Cloud X Berry Shorts by views
| # | Views | Title |
|---|---|---|
| 1 | 43,000 | How GIT works. |
| 2 | 34,000 | Use AI Save Time |
| 3 | 27,000 | Programming Language Difficulty |
| 4 | 25,000 | Skills that get you Hired Faster |
| 5 | 18,000 | Underrated Tech Skills That Increase Your Salary |
| 6 | 18,000 | Every Computer Science Student MUST Know These Concepts! |
| 7 | 14,000 | Freshers vs 3 years vs 5 years salary |
| 8 | 11,000 | THE Smartest Way to Learn Databases (Beginners Guide) |
| 9 | 9,900 | Top 5 React.js Courses on Udemy for 2025 |
| 10 | 8,800 | API 360° – Everything You Need to Know as a Developer |

Long-video giants (the same subject areas):

| Views | Title |
|---|---|
| 1.1M | LINUX isn't Hard (File Directories) |
| 582k | MCP vs API |
| 447k | Backend Ecosystem |
| 424k | 7 Coding Laws of Senior Developer |
| 356k | Networking Topics |
| 310k | 8 API Laws |
| 251k | Every API Auth Method |
| 170k | UNIX vs LINUX |
| 127k | Auto Increment vs UUID |
| 125k | 10 CLI Tools |
| 98k | URL vs URI |
| 76k | How SSH Works |

## What the top 40 Shorts pick (my hand classification)
| Type | Count in top 40 | Examples |
|---|---|---|
| Career / skills / salary | 10 | hired faster 25k; underrated skills 18k; fresher vs 3 vs 5 yrs 14k; highest-paying cos 8.7k; fastest-growing jobs 5.5k; job in 3 months 5.3k; stop being a junior 3.3k |
| Programming-language overviews | 6 | difficulty 27k; Java outdated? 8k; use cases of top languages 6k; one language is enough 5k; the coding war 4.8k |
| How X works / X explained, broad | 7 | How Git works 43k; API 360 8.8k; Hugging Face 5.8k; VPN 4.8k; how the internet works 4k |
| Tool / resource lists | 7 | developer tools 8.7k; Python libraries 5k; APIs that save hours 4.2k; free AI courses 4.5k; testing tools 3.4k |
| Every X / must-know | 4 | every CS concept 18k; every DB type 5k; every ML algorithm 3.5k; 10 coding principles 7.9k |
| AI productivity / AI tools | 5 | Use AI Save Time 34k; Cursor BugBot 4.8k; AI map 3.1k |
| Consumer tech / security | 2 | Don't buy RAM 5.8k; password leaked 3.6k |

**Hits vs flops:**
- The hits are about the viewer's career, or a whole field at once (a ranking, list, map or "everything about X"). The payoff is obvious to any student or junior dev in 1 second.
- The flops are narrow single tools or single concepts:
  - Serverless in 30s: 56
  - 2FA explained: 69
  - AWS Basics: 171
  - AWS Tools: 195
  - ML vs DL: 224
- Personal "how I would learn X" roadmaps also flop: Java 133, Kubernetes 162.
- So do AI/hardware news and gimmicks: China AI education 85, underwater robot 150, Google Doppl 152.
- None of their hits are code gotchas. Our gotcha Shorts (5–46 views) fit the flop pattern, and our broad ones are our best: URL 557, 401 vs 403 282, Kafka 118, Every API style 97.

## Rules for using this bank
- One fact-checkable claim per scene.
- Salary, job-growth or "most used" claims must cite a named public source at build time: US BLS Occupational Outlook Handbook, Stack Overflow Developer Survey 2025, TIOBE or GitHub Octoverse. Use only the numbers that source shows; no invented numbers.
- No exact CXB titles; ours are reworded below.
- **USED:** a topic that's been used.
- **CLEAR:** no past Reel or Short covers it.
- **CLEAR (flag):** a nearby subject exists, but the angle is different. Read the note.

## RANKED TOPIC BANK: 36 clear topics (best-first by strength of the mirrored CXB hit)
| Rank | Our working title | Type | Mirrors CXB hit(s) | One-line angle | Dup check |
|---|---|---|---|---|---|
| 1 | Linux Folders Finally Make Sense: What /etc, /bin, /home and /var Actually Hold | {Tech} in Plain English | LINUX isn't Hard Once You Understand This (File Directories) – 1.1M (long) | Walk the Filesystem Hierarchy Standard as a city map; each folder is a numbered building (config, programs, users, logs, temp) | USED (approved 2026-10-28 IG) |
| 2 | Stop Wasting Hours: 5 Ways Developers Actually Use AI Every Day | AI tools / career | Use AI Save Time – 34k (Short) | Real workflows (explain an error, write tests, read an unfamiliar codebase, draft docs, regex/SQL) with a "check it" step on each | USED (approved 2026-10-28 FB; flag: our long video "How to Use AI as a Developer: 7 Senior Dev Rules" t_uXaF6orNk is the perfect YT link; no Reel or Short on it) |
| 3 | Every Programming Language Ranked from Easiest to Hardest | Top-N / ranking | Programming Language Difficulty – 27k (Short); Programming Languages Have Different Personalities – 3k | Tier list on objective reasons: manual memory (C/C++), borrow checker (Rust), types, setup cost; Python/JS at the bottom | USED (approved 2026-10-29 IG/FB) |
| 4 | The Skills That Actually Get Developers Hired Faster | Career / skills | Skills that get you Hired Faster – 25k; Skills To Get Job in 3 Months – 5.3k | Git, SQL, one cloud, debugging, testing, building and deploying a real project; each one is a numbered tile in a growing diagram | USED (approved 2026-10-29 IG/FB) |
| 5 | Underrated Tech Skills That Quietly Raise Your Salary | Career / salary | Underrated Tech Skills That Increase Your Salary – 18k | SQL, Linux, writing and docs, system design, cloud basics; pay claims only from the SO Survey 2025 pay-by-technology tables | CLEAR |
| 6 | The CS Concepts Every Developer Must Know (in 60 Seconds) | Every X / must-know | Every Computer Science Student MUST Know These Concepts! – 18k | Big-O, recursion, hash tables, trees and graphs, memory (stack vs heap), concurrency: one line each | USED (approved 2026-10-31 IG) |
| 7 | Junior vs Mid vs Senior Developer: What Really Changes | Career / VS | Freshers vs 3 years vs 5 years salary – 14k; 7 Coding Laws of Senior Developer – 424k (long) | Scope, ownership, code review, saying no, design. No salary numbers unless cited (BLS or Levels.fyi) | USED (approved 2026-10-30 IG/FB) |
| 8 | Laws Senior Developers Never Break: DRY, KISS, YAGNI and More | Top-N laws / principles | 7 Coding Laws of Senior Developer – 424k (long); 10 Essential Coding Principles – 7.9k (Short); Stop Being a Junior – 3.3k | Each law as a numbered card with a 1-line bad-vs-good example | USED (approved 2026-11-01 IG) |
| 9 | The Whole Backend in One Map: Every Layer Explained | Ecosystem map / Every X | Backend Ecosystem (long) – 447k; Top 10 Backend Technologies – 2.9k | Client → DNS → load balancer → server → cache → DB → queue → storage as one neon map; each box gets 1 line, no deep dives | USED (approved 2026-10-30 IG/FB) |
| 10 | Unix vs Linux: Finally the Real Difference | Big VS | UNIX vs LINUX Explained – 170k (long) | Unix is a 1969 Bell Labs OS family; Linux is Torvalds' 1991 Unix-like kernel. macOS is certified UNIX, Android runs on the Linux kernel | CLEAR |
| 11 | Auto-Increment ID vs UUID: Which Should Your Table Use? | Big VS | Auto Increment vs UUID – 127k (long) | Guessable IDs and merge conflicts vs random-UUID index bloat; UUIDv7 (RFC 9562) is the time-ordered middle ground | USED (approved 2026-11-02 IG) |
| 12 | Hugging Face in Plain English: the GitHub of AI Models | {Tech} in Plain English | What is Hugging Face? – 129k (long); Hugging Face Explained – 5.8k (Short) | Hub = models + datasets + Spaces; download a model in 3 lines with `transformers`; check the current model count on hf.co | USED (approved 2026-11-03 IG, tech expert 2026-11-02 18:14 PKT; pinned) |
| 13 | 10 Terminal Tools That Make You Faster Than Your Whole Team | Top-N tools | 10 Insanely Useful CLI Tools – 125k (long); CMD Commands – 2.6k | ripgrep, fzf, bat, tldr, htop, jq, zoxide…; each one shows the old command vs the new tool | CLEAR |
| 14 | How to Become an AI Engineer in 2026: the Whole Roadmap | Career roadmap | AI Engineer Full Course in 3 Hours – 126k (long); This is ALL You Need to Become a Data Scientist – 3.1k | Python → APIs → LLM basics → RAG → evals → deployment as a growing numbered path | USED (approved 2026-11-05 FB, tech expert 2026-11-04 18:10 PKT; flag: RAG/agents had their own Reels; this is the career map) |
| 15 | URL vs URI vs URN: the Confusing Trio, Solved | Big VS | URL vs URI – 98k (long) | Per RFC 3986, every URL is a URI but not every URI is a URL; ISBN URN example | CLEAR (flag: the "type a URL" Reel was about the network trip, not naming) |
| 16 | Design Patterns Every Developer Should Know (in Plain English) | Every X | 10 Backend Design Pattern Laws – 86k (long) | Singleton, Factory, Observer, Strategy, Adapter as everyday analogies, one card each | CLEAR (circuit breaker was done; not listed here) |
| 17 | How SSH Really Logs You In Without a Password | How X works | How SSH Really Works – 76k (long) | Key pair, server challenge, signed reply, encrypted tunnel on port 22; the private key never leaves your laptop | CLEAR |
| 18 | What Really Happens When You Run `python app.py` | How X works / ecosystem | Python's Complete Ecosystem Explained – 64k (long) | Source → bytecode (.pyc) → CPython virtual machine; pip, venv and the interpreter in one map | CLEAR (flag: GIL Reel exists; different angle) |
| 19 | Books That Turn You Into a Real AI Engineer | Resource list | Stop Watching AI Tutorials. Read These 6 Books – 62k (long) | 5–6 real, checkable books (e.g. Chip Huyen's *AI Engineering*, *Designing ML Systems*, *Hands-On ML*), each with 1 line on who it's for | CLEAR |
| 20 | LangChain in Plain English: When You Need It (and When You Don't) | {Tech} in Plain English | LangChain in 5 Minutes – 61k (long) | Chains, tools and retrievers as LEGO blocks; when plain API calls are enough | CLEAR (flag: our agent series is about concepts; no LangChain Reel) |
| 21 | JSON vs JSONL vs NDJSON: Why AI Datasets Use One Per Line | Big VS | JSON vs JSONL vs NDJSON – 51k (long) | One big array vs one object per line; streaming, logs and fine-tune files | CLEAR (flag: the structured-outputs Reel was about LLM replies) |
| 22 | Programming Languages That Will Rule 2026 (by Real Job Demand) | Top-N | 10 Programming Languages That Will Dominate 2026 – 48k (long); The Coding War – 4.8k | Rank using SO Survey 2025 plus TIOBE; Python, JS/TS, Java, Go, Rust, C#; one "where it's used" line each | CLEAR (keep a different week from #3/#24) |
| 23 | CPU vs GPU vs TPU vs NPU: Every Chip Explained | Every X / VS | Every Processing Unit Explained – 39k (long) | CPU = few smart cores, GPU = thousands of simple ones, TPU = Google's AI chip, NPU = phone AI chip | USED (approved 2026-10-31 FB) |
| 24 | What Every Top Programming Language Is Actually Used For | Every X | Use cases of Top Programming languages – 6k (Short) | Python → AI/data, JS → web, Swift/Kotlin → mobile, C++ → games/engines, Go → cloud tools, SQL → data | CLEAR |
| 25 | The File That Makes AI Coding Agents 10x Better (CLAUDE.md / AGENTS.md) | AI tools | The 4 Lines Every CLAUDE.md Needs – 40k (long) | Project rules, commands, test steps, don'ts; Claude Code reads CLAUDE.md at session start (per Anthropic docs) | CLEAR (flag: the vibe-coding-bugs long video NS1a8GLcyao is a good link) |
| 26 | Developer Tools You'll Use Every Single Day | Top-N tools | Developer Tools You Must Know (2026) – 8.7k (Short) | Editor, Git client, API tester, DB GUI, terminal, AI assistant; one tile each | CLEAR |
| 27 | Highest-Paying Tech Jobs and the Skill Behind Each | Career / salary | Highest Paying Companies For Data Science and AI – 8.7k; Top Paying Tech Skills – 2.6k | Roles and median pay only from the BLS OOH (US); the skill behind each role | CLEAR |
| 28 | Is Java Dead? Where Java Still Runs the World | Language overview | "Think Java is outdated? Think again" – 8k (Short) | Android, banks, big backends (Spring), Minecraft Java Edition; TIOBE top-5 at build time | CLEAR (flag: Java gotcha Reels exist; this is the big-picture defence) |
| 29 | Don't Buy a Coding Laptop Until You Watch This | Consumer tech | Don't Buy RAM Until You Watch This! – 5.8k (Short) | RAM, SSD, CPU for coding; cite official minimums (e.g. Android Studio system requirements) | USED (approved 2026-11-02 FB) |
| 30 | The Fastest-Growing Tech Jobs Right Now | Career | Fastest Growing IT Jobs in 2026 – 5.5k (Short) | BLS-projected growth for data scientist, information security analyst, software developer; use the exact % from BLS | USED (approved 2026-11-03 FB, tech expert 2026-11-02 18:14 PKT) |
| 31 | Why Learning One Language Deeply Beats Learning Five | Career | Why one language is enough? – 5k (Short) | Concepts transfer (loops, data structures, debugging); depth gets interviews | CLEAR |
| 32 | Python Libraries You Need for Every Kind of Job | Top-N tools | Essential Python Libraries and Frameworks – 5k (Short) | Data: pandas/NumPy; web: Django/FastAPI; AI: PyTorch/transformers; automation: requests/Playwright | CLEAR |
| 33 | How a VPN Actually Works (and What It Can't Hide) | How X works | HOW a VPN Works in 10 Seconds – 4.8k (Short) | Encrypted tunnel to the VPN server, new IP; doesn't stop logins/cookies from tracking you | USED (approved 2026-11-01 FB) |
| 34 | Free Courses from Google, Harvard and Microsoft That Beat Paid Ones | Resource list | FREE AI Courses That Will Make You Smarter – 4.5k; Top 5 React Courses – 9.9k | CS50 (Harvard), Google ML Crash Course, Microsoft Learn; links verified at build time | CLEAR |
| 35 | Is Your Password Already Leaked? How Breaches Reach Your Login | Security explained | Your password might already be available somewhere – 3.6k (Short) | Breach dump → credential stuffing; check haveibeenpwned.com, use a password manager + 2FA | CLEAR (flag: the hashing vs encryption Reel was about storage; this is about the user) |
| 36 | How Netflix Streams to Millions Without Buffering | How X works | HOW Netflix Actually Works Behind the Scenes – 3.1k (Short) | Netflix Open Connect boxes inside ISPs, adaptive bitrate, encoding ladders | CLEAR (flag: caching Reel exists; this is a company story) |

Reserve (weaker evidence, clear of dups):
- Every Machine Learning Algorithm in 60 Seconds (Every ML Algorithms Explained – 3.5k)
- Selenium vs Playwright vs Cypress (Popular Automation Testing Tools – 3.4k)
- The Data Scientist Roadmap (Become a Data Scientist in 2026 – 3.1k)
- Every JavaScript Concept on One Map (Every Javascript concepts – 1.5k; Complete JavaScript Ecosystem – 31k long)
- Free Public APIs That Save You Hours (These APIs Will Save You HOURS – 4.2k; flag: API family, so pick only if the angle stays "useful free APIs", not API concepts)
- Programming Finally Explained for Total Beginners (I Wish Someone Explained Programming to Me Like This – 107k long)

## DROPPED as duplicates or close variants (do not propose)
| CXB-mirrored idea | CXB evidence | Why dropped |
|---|---|---|
| How Git works under the hood | How GIT works – 43k (their #1 Short) | Git family is used: Git vs GitHub, merge vs rebase (×2), reflog, reset vs revert |
| Smartest way to learn databases / Every database type | 11k / 5k | Close variant of SQL vs NoSQL (Reel 10-04, Short 09) |
| API 360 / What exactly is an API | 8.8k / 1.6k | "What is an API?" carousel 09-18, Every API Style, REST vs GraphQL |
| MCP vs API | 582k (long) | MCP vs custom tools, Agentic part 2 MCP, MCP voiced Reel |
| Every API authentication method | 251k (long) | API auth (keys/OAuth/JWT) Reel, JWT access/refresh |
| Hashing vs encryption vs encoding | 63k (long) | Hashing vs encryption Reel |
| Transformers / how LLMs work | 52k (long) | What is an LLM, tokens, context window, plus our ChatGPT long video |
| How the internet works / OSI / networking topics | 4k / 356k | Covered by "What happens when you type a URL" (Reel + 2 Shorts) and TCP vs UDP |
| Backend interview questions | 44k (long) | Our whole Interview Question series, plus the System Design interview long video |
| DevOps roadmap / Kubernetes / Docker | 1.2k / 162 | Docker ×6, Kubernetes 10-06, CI/CD approved 10-27 |
| AWS basics / AWS tools | 171 / 195 | AWS vs Azure approved 10-27 (these also flopped for CXB) |
| Agent harness / AI agents | 40k (long) | Agentic series parts 1–4, AI agent loop, agent failure modes |
| Vertical vs horizontal scaling | 4k (long) | Reel exists (and it flopped for them too) |
| Monolith vs microservices, Kafka, NGINX, .env, sorting, REST/GraphQL | — | Already posted |

- **Pinned (outside bank):** "Port already in use? Find the culprit in 1 command" (Linux/terminal) USED (approved 2026-11-05 IG, tech expert 2026-11-04 18:10 PKT).
