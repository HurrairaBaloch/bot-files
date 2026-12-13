# AI-Coding Long-Video Series: Research (2026-10-20, ~18:40 PKT)

## Method and data-quality notes
- **Autocomplete:** suggestqueries.google.com with client=youtube&ds=yt, fetched today.
- **Outliers:** YouTube search filtered to this year's videos, with subscriber counts read from each watch page (subscriberCountText) of OTHER channels. Our channel was never opened.
- **CORRECTION:** my first scraping pass read the wrong "subscribers" string. It gave Tech With Tim 9.76K and TechWorld with Nana 20.8K; the real counts are 2.1M and 1.5M. Every ratio below was re-fetched from the watch page.
- **Big-channel results are not outliers.** Tech With Tim and Nana are high in absolute views but under 1x their subscriber count.
- **Recency:** anything older than about 3 months (before 2026-07-20) is flagged STALE?.

## Autocomplete (today)
- **how to code with ai:** "…in 2026", "…in vs code", "…agents", "…for free", "how to code with claude ai", "how to learn code with ai"
- **best ai model for coding:** "…2026", "…free", "best local ai model for coding", "best open source ai model for coding", "best ai for coding 2026"
- **what is mcp:** "…server", "…explained", "…in ai agents", "…and a2a", "…in github copilot", "…server in ai"
- **mcp server:** "…tutorial", "…explained", "…claude code", "…setup vscode", "…playwright", "…and ai agents", "mcp servers for vibe coding"
- **build ai agent:** "…from scratch", "…with python", "…for beginners", "…tutorial", "…with claude"
- **claude code:** "…vs codex", "…vs cursor", "…skills", "…subagents", "…workflow"
- **context window:** "…engineering", "…management", "…limit", "…optimization". "ai getting dumber" and "ai keeps getting dumber" also exist.
- **mcp security:** "…issues", "…best practices", "mcp prompt injection", "prompt injection attacks". These are thin but present.
- **vibe coding bugs:** almost nothing (only the bare phrase).
- **test driven development ai:** only the bare phrase. This is weak demand.
- **ai code review:** "…tools", "…agent", "…github", "…bot". This is decent.

## Verified outliers (views ÷ subscribers, from watch-page data)
| Ratio | Views | Subs | Published | Video |
|---|---|---|---|---|
| 12.1x | 27,228 | 2.25K | 2026-10-16 | Bruno Vega, "Best Free Local AI for Coding": https://youtu.be/T0N4rPwVL4M |
| 7.6x | 490,704 | 64.8K | 2026-08-06 | Cloud X Berry, "MCP vs API Explained: Do We Still Need API After MCP?" (6:42): https://youtu.be/7yNvsFrwpp0 |
| 3.2x | 51,943 | 16.2K | 2026-06-26 (STALE?) | NetworkCoder, "This Open-Source AI Beats Bigger Models - Run Locally": https://youtu.be/UDzw3qzmtvo |
| 2.4x | 115,340 | 47.5K | 2026-08-29 | Kai, "You Don't Need Frontier Models Anymore (Qwen 3.8 27B…)": https://youtu.be/3DVRznjCIS8 |
| 2.0x | 92,141 | 45.7K | 2026-10-18 | Sharbel A., "Unlimited Claude Code For Free (Runs On Your Computer)": https://youtu.be/K8lVHiFnN2A |
| 1.5x | 50,890 | 33.1K | 2026-10-13 | Zero to MVP, "Claude Haiku 5.5 vs Local Qwen 3.8 27B": https://youtu.be/wm2OVdfr_Oo |
| 1.5x | 73,984 | 49.5K | 2026-05-20 (STALE?) | Zen van Riel, "The Agentic Engineer Workflow You Need In 2026": https://youtu.be/ElYxdpYi4U0 (the reference for topic b) |
| 1.4x | 21,088 | 15.2K | 2026-10-14 | Mark Gadala-Maria, "Run The BEST Local AI Coding Models on a Normal PC": https://youtu.be/ZoF5GojzKAE |
| 1.0x | 154,029 | 147K | 2026-08-26 | Roboverse, "AI Agents Explained for Beginners (And How to Build One)": https://youtu.be/HTNz4L2XM58 |
| 82x (tiny base) | 1,230 | 15 | 2026-10-14 | CawachLabs, "The Hidden Prompt Injection Inside Your AI Agent": https://youtu.be/ksuCdZhO8Hg. Weak signal because the base is tiny. |

**Strong absolute demand on big channels (under 1x, but they prove the topic):**
- Nana, "MCP Explained Simply": 545K views in 1 month, https://youtu.be/oblaHqULUHk
- IBM, "Skills vs MCP vs RAG vs Memory": 229K, https://youtu.be/X4FVEEegCbk
- IBM, "Context Engineering for AI Agents: 4 Failure Modes": 213K in 5 days, https://youtu.be/BwXremQ-i6I
- Gaurav Sen, "1M context window": 207K in 3 weeks, https://youtu.be/inYutMr6fN4
- Tech With Tim: Local AI Explained 777K, AI Agents Explained 467K, Build Local AI Agent 161K, Codex vs Claude 170K, MCP Servers Explained and Built 96K

**Weak demand (pure security, TDD and vibe-coding-security videos on mid/large channels):**
- Tech With Tim, "Vibe Coding Has A Security Problem": 29K
- Google Cloud Tech, "How to vibe code securely": 4.4K
- Netsec Explained: 1.5K
- TestinGil, TDD with agents: 42 views

## Trend read (last 3 months)
1. **Local/free coding models are the hottest outlier cluster.** Five verified outliers since Aug, three of them in the last week.
2. **"MCP vs API" / "what is MCP" conceptual videos** pull huge views. Plain "build an MCP server" tutorials on big channels underperform (Caleb Curry 12K on 744K subs).
3. **Context engineering / context window** is rising, per IBM and Gaurav Sen.
4. **AI agents from scratch in Python** gets steady, high absolute views.
5. **The Python MCP SDK is now 2.x (2.3.0 on PyPI today).** FastMCP was renamed to MCPServer, so tutorials from more than 3 months ago are now wrong. This is a freshness edge for us.

## Box feasibility (tested today)
- **MCP:** `pip install mcp` gives 2.3.0. I wrote a stdio server with an `add` tool and connected a Python ClientSession. list_tools returned ['add'] and call_tool returned 5. **The MCP demo works.**
- **LLM for agent demos:** no ollama is installed. The box has 8 cores and 15 GB RAM, with about 5 GB free. A small local model (1–3B, CPU) is feasible but slow. A hosted API key would need Waqas via the secure request. Decide this before topics 3, 4, 6 and 8.

---
## Ranked topics (10)

### 1. MCP server (build first) ★
- **Title:** "MCP Server Tutorial 2026: Build One in Python and Connect a Client (SDK 2.x)"
- **Evidence:**
  - Autocomplete has "mcp server tutorial", "mcp server explained" and "what is mcp server".
  - Cloud X Berry is 7.6x with 491K views (MCP vs API, Aug).
  - Nana has 545K in 1 month.
  - The SDK 2.x rename makes older tutorials stale.
- **Hook (0–15s):** The terminal shows the AI answering "what's in my notes database?" with real rows. Text reads "Your AI can't see your data. 40 lines fix that." Cut to the old `from mcp.server.fastmcp` import failing with ModuleNotFoundError: "Every tutorial before this summer breaks."
- **Demo:**
  - An MCPServer exposing 2 tools and 1 resource over a local SQLite notes DB, labelled IN-MEMORY/DEMO DB on screen.
  - A Python client lists the tools and calls them.
  - Optionally, show the JSON-RPC messages.
  - Feasibility: **verified today.**
- **Structure/visuals:** Code-along screencast plus a 3-box architecture diagram (client, server, tools) that finishes drawing before each point lands.
- **Thumbnail:** One subject, a glowing plug connecting into a server box. Text "BUILD AN MCP SERVER".
- **Length:** 8 min.
- **Feasibility:** High.
- **Accuracy risks:**
  - The 2.x API names: verify against the migration guide at https://py.sdk.modelcontextprotocol.io/v2/migration/.
  - Transport naming (stdio vs streamable HTTP).
  - Don't claim every client supports resources.

### 2. What is MCP (concept, MCP vs API)
- **Title:** "What Is MCP? MCP vs API Explained With a Real Example"
- **Evidence:**
  - "what is mcp", "what is mcp server in ai", "what is mcp and a2a"
  - Cloud X Berry is 7.6x.
  - Nana has 545K.
  - KodeKloud's "MCP vs API" has 277K (3mo, borderline stale).
- **Hook:** A side-by-side shows the same "get weather" task as 3 custom API integrations vs 1 MCP server. Text: "Same AI. 3 integrations → 1."
- **Demo:** Reuse the #1 server, but add a 2nd client (e.g. a CLI and a tiny script) using the same server unchanged, and show that the raw API path needs a separate glue layer.
- **Structure/visuals:** Explainer led by diagrams and analogies, with a split-screen comparison. Little code.
- **Thumbnail:** A single USB-C-style connector. Text "MCP vs API".
- **Length:** 6–7 min.
- **Feasibility:** High.
- **Accuracy risk:** Don't oversell MCP as replacing APIs; MCP servers usually wrap APIs.
- **Note:** This could be merged into #1, but keeping them separate gives distinct structures. Publish #1 first.

### 3. Build your first AI agent
- **Title:** "Build an AI Agent in Python From Scratch (No Framework, 2026)"
- **Evidence:**
  - "build ai agent from scratch", "…with python", "…for beginners"
  - Roboverse 1.0x with 154K
  - Tech With Tim: 467K, 235K and 161K (big channel)
- **Hook:** The agent receives "find the failing test in this repo and tell me why". It runs tools by itself and prints the answer. Text: "This is 60 lines. No framework."
- **Demo:**
  - A while-loop agent with 3 tools (read_file, run_shell restricted to pytest, finish) on a small buggy repo.
  - It **needs an LLM**: either a local small model via ollama/llama.cpp on CPU (slow, so speed up the footage and label it) or an API key via the secure request.
  - Bonus: the agent uses the #1 MCP server as its tool source, which links the series.
- **Structure/visuals:** A loop diagram (think, act, observe) animated live alongside the terminal trace.
- **Thumbnail:** One small robot at a terminal. Text "FIRST AI AGENT".
- **Length:** 8 min.
- **Feasibility:** Medium (LLM access).
- **Accuracy risks:** Local small models can fail at tool calling; record several takes and show a failure honestly. Never expose the API key on screen.

### 4. Best (free/local) AI model for coding (RISKY: goes stale fast)
- **Title:** "Best AI Model for Coding 2026: What the Benchmarks Actually Say (Free and Paid)"
- **Evidence:**
  - "best ai model for coding 2026", "…free", "best local ai model for coding"
  - Strongest outlier cluster: Bruno Vega 12.1x, Kai 2.4x, Sharbel 2.0x, Zero to MVP 1.5x, Mark G-M 1.4x
- **Real benchmark data (only these; re-check on publish day):**
  - Vals AI SWE-bench Verified (https://www.vals.ai/benchmarks/swebench), page "Updated 9/1/2026":
    - Claude Opus 5: 97.00%
    - DeepSeek V4 Pro 0813: 96.40%
    - GPT-5.6 Sol: 96.20%
    - Grok 4.6: 95.60%
    - Qwen 3.8 27B: 86.00%
    - All five use the Mini-SWE-agent harness.
  - **Vals states the benchmark has SATURATED and is no longer run on new models.** Ridgebench (https://www.ridgebench.com/benchmarks/swe-bench) confirms that models released after Sep 1 have no score.
  - LLMBoard (https://www.llmboard.ai/benchmarks/swe-bench-verified-581) shows different numbers for the same benchmark: Claude Fable 5 at 95.0% top, Evidence grade C. **Leaderboards disagree.** This is the video's angle: "the benchmark everyone quotes is maxed out."
- **Hook:** Text "The #1 coding benchmark is maxed out at 97%. So how do you pick?" Then the cost column shows $1.29 vs $0.10 per task (Vals table).
- **Demo:** Run the same 5-bug mini test suite through 2 small local models on the box (CPU) and score pass/fail live. Label it "our tiny test, not a benchmark". Paid models only with keys.
- **Structure/visuals:** A data/table video with animated bar charts from sourced numbers only, with source URLs on screen.
- **Thumbnail:** One subject, a podium or trophy. Text "BEST CODING AI 2026?"
- **Length:** 7–8 min.
- **Feasibility:** Medium.
- **Accuracy risks:** HIGH. Numbers go stale within weeks, leaderboards conflict, scores depend on the harness, and no vendor logos are allowed. Re-fetch on the publish day.

### 5. (b) Why your AI coding agent gets dumber the longer you chat
- **Title:** "Context Window Explained: Why Your AI Coding Agent Gets Dumber Over Time"
- **Evidence:**
  - "context window management", "…limit", "context window engineering", "ai keeps getting dumber"
  - IBM Context Engineering: 213K in 5 days
  - Gaurav Sen: 207K in 3 weeks
  - The reference ElYxdpYi4U0 (Zen van Riel, 1.5x, May, STALE?) is about agentic workflow broadly, not drift specifically.
- **Hook:** At message 1 the agent follows the rule "use snake_case". By message 40 (simulated long chat) it breaks the rule. Text: "Same AI. It forgot."
- **Demo:**
  - A token counter (tiktoken or a char estimate) shows the context filling up.
  - A scripted long conversation with a local small model demonstrates instruction loss.
  - Then a "compaction" summary step restores behaviour.
  - Feasibility: medium, because it needs an LLM. A deterministic token-budget visual is doable without one.
- **Structure/visuals:** A "fill-the-bucket" context meter animation as the visual spine, with before/after.
- **Thumbnail:** One subject, a brain-shaped bucket overflowing. Text "AI GETS DUMBER?"
- **Length:** 7 min.
- **Accuracy risks:**
  - Don't claim a specific model's window size without a source.
  - "Lost in the middle" degradation varies by model.
  - A small-model demo exaggerates the effect, so label it.

### 6. (e) One AI checking another AI's code (verifier)
- **Title:** "AI Code Review Agent: One AI Checks Another AI's Code"
- **Evidence:** "ai code review agent", "ai code review tools", "…github", "…bot" (decent autocomplete). I found no verified small-channel outlier in this pass. Medium-confidence demand.
- **Hook:** Generator AI writes a function. Verifier AI flags a bug. The test proves the verifier right. Text: "AI wrote it. AI caught it."
- **Demo:** A generator, verifier and pytest pipeline in Python; it needs an LLM.
- **Structure/visuals:** A two-character "split brain" layout with a left pane and a right pane, plus a verdict stamp.
- **Thumbnail:** Two robot heads facing each other. Text "AI CHECKS AI".
- **Length:** 7 min.
- **Feasibility:** Medium.
- **Accuracy risk:** Don't claim verifiers catch everything; show a missed bug too.

### 7. How to code with AI in 2026 (workflow)
- **Title:** "How to Code With AI in 2026: The Workflow That Actually Ships"
- **Evidence:**
  - "how to code with ai in 2026", "…agents", "…for free"
  - Big-channel demand: Coding Sloth 781K (8mo, STALE?), Sajjaad 270K
  - Zen van Riel 1.5x (May, STALE?)
- **Hook:** Show a feature shipped end to end with a spec, a test, the AI implementation and a review. Text: "Not vibe coding. This."
- **Demo:** Build a small CLI feature on the box: spec file, failing test, AI patch (or a scripted edit if there is no LLM), green test.
- **Structure/visuals:** A 4-step roadmap timeline with checkpoints.
- **Thumbnail:** A developer silhouette with a roadmap. Text "CODE WITH AI 2026".
- **Length:** 8 min.
- **Feasibility:** Medium.
- **Accuracy risk:** This is opinion-heavy, so keep claims to what's demoed. It overlaps (d), so (d) can be a chapter here.

### 8. (d) Make AI fix bugs right: give it a failing test first
- **Title:** "Test Driven Development With AI: Give It a Failing Test First"
- **Evidence:** Autocomplete has only "test driven development ai". TestinGil got 42 views; Tech With Diego's spec-driven video got 11K on 39K subs in 20h. **Weak search demand.**
- **Recommendation:** Merge into #7 as a chapter, or make it a Short. A standalone video is low priority.
- **Hook:** The AI "fixes" the bug and breaks something else. Then, with a failing test given first, it fixes the right thing.
- **Demo:** pytest red then green. Feasible (needs an LLM or a scripted patch).
- **Structure/visuals:** Red/green test-bar visuals.
- **Thumbnail:** A red X turning into a green check. Text "TEST FIRST".
- **Length:** 6 min.
- **Accuracy risks:** Low.

### 9. (c) An MCP server leaked private repos: prompt injection explained
- **Title:** "MCP Prompt Injection Explained: How an Agent Leaked Private Repos"
- **Primary sources (verified):**
  - Invariant Labs, 2025-05-26: https://invariantlabs.ai/blog/mcp-github-vulnerability. A malicious issue in a public repo prompt-injects an agent using GitHub MCP (Claude Desktop, Claude 4 Opus). The agent pulls private-repo data and leaks it in a PR to the public repo. The demo account was ukend0464/pacman.
  - Invariant's toxic flow analysis: https://invariantlabs.ai/blog/toxic-flow-analysis
  - GitHub's response in github/github-mcp-server issue #844 (https://github.com/github/github-mcp-server/issues/844, 2026-04-21): "not a specific vulnerability in GitHub MCP". It is a general "lethal trifecta" risk (untrusted input, private data and an exfiltration tool). Mitigations are lockdown mode, read-only mode, fine-grained tokens and secret scanning.
- **Accuracy risks:**
  - The exploit is from **May 2025, which is STALE**.
  - The title must NOT say "MCP server leaked" as if it were a bug; GitHub disputes that framing. Use "How an AI agent was tricked into leaking private repos".
  - Never use GitHub or Claude logos.
- **Evidence:** "mcp prompt injection", "mcp security issues" (thin). Pure security videos underperform (Tech With Tim 29K, Google 4.4K). CawachLabs 82x is on a 15-sub base, so it's not meaningful.
- **Demo (safe, local only):** Our own MCP server's "read_issue" tool returns text containing an injected instruction. A toy agent with the tools read_notes(private) and post_public(file) follows it. Then the fix: drop the write tool, use an allowlist and require approval. Everything stays local; nothing is posted externally.
- **Structure/visuals:** A heist-style 3-step attack flow diagram (trifecta triangle).
- **Thumbnail:** A padlock cracked by a text bubble. Text "AI AGENT HACKED".
- **Length:** 7 min.
- **Feasibility:** Medium.

### 10. (a) Vibe-coded app breaks in production: 5 bugs AI left in
- **Overlap:** HIGH. It overlaps our "5 Bugs AI Coding Agents Ship to Production" (published 2026-10-12). Same format, same count.
- **Evidence:** "vibe coding bugs" has essentially no autocomplete. Vibe-coding security videos underperform. Theo's post x.com/theo/status/2112492504511832509 was **not verified by me (not fetched)**. A single post is a Shorts/news signal, not long-video evidence.
- **Recommendation:** Don't make it standalone. Either:
  - make a Short or community post that points to the Oct 12 video, or
  - merge it into #9 as "the security bugs vibe-coding leaves (secrets in client, missing auth check, injectable prompt)" with different bugs and a different structure.
- **If forced:** Title "Vibe Coding Security: 5 Holes I Found in a Vibe-Coded App". Demo: scan a deliberately vulnerable local Express app. Thumbnail: a cracked app icon, text "VIBE CODE HOLES". Length 7 min. Risk: repetition across videos (YPP).

---
## Order: tech expert's tentative (MCP, (a), agent) vs my recommendation
**Recommended order: 1 MCP server → 3 First AI agent → 4 Best/local model → 5 Context window → 2 What is MCP → 9 Prompt injection → 6 Verifier → 7 Workflow (with 8 as a chapter). (a) is dropped or merged.**

- **Confirm MCP server first:**
  - It's the only topic with a fully verified box demo today.
  - It has strong demand and the 7.6x outlier.
  - The SDK 2.x break gives us a real freshness edge over every older tutorial.
  - It feeds #2, #3 and #9.
- **Move (a) out of slot 2:**
  - It has no search demand.
  - It overlaps the Oct 12 video.
  - The Theo post is unverified and is a Shorts/news signal.
- **Agent second:**
  - It has high demand and reuses the MCP server as the tool source.
  - It's blocked only on LLM access. **Action needed:** decide between a local CPU model and an API key via the secure request before production.
- **Best/local model (#4):** this has the strongest small-channel outlier cluster, but it's the riskiest for staleness. Produce it close to its publish date and re-fetch the benchmarks that day.

## Distinct structure per video (YPP)
| # | Visual spine |
|---|---|
| 1 | Code-along with an architecture diagram |
| 2 | Analogy explainer with split screen |
| 3 | Loop-diagram trace |
| 4 | Data tables and bar charts |
| 5 | Context-meter animation |
| 6 | Two-pane AI-vs-AI |
| 7 | Roadmap timeline |
| 8 | Red/green test bars |
| 9 | Attack-flow heist diagram |

---
# Addendum (2026-10-20, 18:30 PKT): 7 tech-explainer topics and the combined ranking
Same method as above: autocomplete, then a this-year search with subscriber counts taken from each channel's page using the corrected parser. Tech expert's rule applies: **no slow CPU-model demos on camera**. Tiny tokenizers and toy demos are fine.

## Evidence
- **"how chatgpt works":**
  - Autocomplete: technically, for beginners, animation, explained simply, technically for beginners.
  - Outlier: **Xplained with MUSHROOMS, "How AI works, Explained with Mushrooms": 344,273 views / 1.54K subs = 223x, published 2 weeks ago.** https://youtu.be/vIM9qCyfVmg
  - Simple Things, "How AI Really Works": 561K / 295K = 1.9x (9 months old, STALE?). https://youtu.be/fgl1QsivXrE
- **Recommendations:**
  - Autocomplete: how does the youtube/spotify recommendation algorithm work, how to build a recommendation algorithm, how recommendation system works in ML.
  - No outliers found; small-channel videos get under 300 views.
- **Website offline:**
  - Autocomplete is generic ("website is down").
  - Dave's Garage, "Why the Web was Down": 577K / 1.15M = 0.5x (11 months old, STALE). https://youtu.be/KFvhpt8FN18
  - Event-driven: views come only when an outage is fresh.
- **Deepfakes:**
  - Autocomplete: how deepfakes are made/work, how to spot/detect deepfakes.
  - Coffeezilla: 2.85M (0.6x, 7 months old).
  - No small-channel outlier.
- **Facial recognition:**
  - Autocomplete: how facial recognition works / technology works.
  - Outlier: **Skynet Survival Guide, "How to Hide from Facial Recognition": 68,852 / 3.23K = 21.3x (5 months old, STALE?).** https://youtu.be/AFXeGpPrNis
- **Delete a photo:**
  - Autocomplete for "what happens when you delete…" is dominated by apps and accounts; it has nothing for photos.
  - Recent file-delete videos get under 50 views.
  - Weak demand.
- **GPS:**
  - Autocomplete: how gps works, trilateration explained, in mobile phones, without internet.
  - Veritasium's GPS-jamming video: 12.2M (4 months old).
  - Fact Quickie: 62K / 183K = 0.3x.
  - Small channels: no meaningful outliers.

## The 7 topics (ranked among themselves)

### T1. What happens inside ChatGPT (tokens, next-token generation)
- **Title:** "How ChatGPT Works Technically: Tokens and Next-Token Prediction in Code"
- **Hook:**
  - Type "Hello wor" and the toy model prints "ld", with probabilities next to it.
  - On-screen text: "It doesn't know answers. It guesses the next token."
- **Demo:**
  - Count tokens with `tiktoken` (a real BPE tokenizer, no LLM) on a sentence, an emoji and Urdu text.
  - Build a 30-line bigram next-token model trained on a small text and show temperature changing the output.
  - All of it runs instantly; no model calls.
- **Style:** a token-strip animation (coloured token chips) plus a probability bar chart.
- **Thumbnail:** one chat bubble splitting into coloured tiles, text "INSIDE CHATGPT".
- **Length:** 7–8 min.
- **Risks:**
  - The bigram model is not a transformer; say so on screen.
  - Don't state ChatGPT internals beyond published facts (it's transformer-based and uses next-token prediction).
  - Tokenizer encodings differ between models.
- **Evidence:** strongest of the 7, thanks to the 223x outlier from 2 weeks ago.

### T2. How facial recognition works
- **Title:** "How Facial Recognition Works: Faces Become Numbers (Embeddings Demo)"
- **Hook:**
  - Two photos of the same person score 0.92 similarity; a stranger scores 0.31.
  - On-screen text: "Your face is a list of 128 numbers."
- **Demo:**
  - OpenCV face detection (Haar/DNN, CPU, fast) on license-free or generated images.
  - Cosine similarity between embeddings from a small ONNX model (fast on CPU, not an LLM).
  - Before filming, check the installs (opencv-python, onnxruntime) and the model licence.
- **Style:** a landmark-dot overlay on the face, then a vector-space scatter.
- **Thumbnail:** one face with a dot mesh, text "YOUR FACE = NUMBERS".
- **Length:** 7 min.
- **Risks:**
  - Use generated or consented faces only; no real people.
  - Bias and accuracy claims need sources.
- **Evidence:** 21.3x (slightly stale).

### T3. How GPS knows your location
- **Title:** "How GPS Works: Trilateration Explained With Code (Why Time Matters)"
- **Hook:**
  - A clock error of 1 microsecond makes the code put us about 300 m off.
  - On-screen text: "GPS is a clock, not a map."
- **Demo:**
  - Python least-squares solve for position plus clock bias from 4 simulated satellites.
  - Add timing error and watch the dot drift on a matplotlib map.
- **Style:** an animated 2D/3D circle intersection, plus a "jamming" segment that ties in the Veritasium-trend topic.
- **Thumbnail:** one satellite above a location pin, text "HOW GPS FINDS YOU".
- **Length:** 7 min.
- **Risks:**
  - Use the correct physics: light travels about 300 m per µs; relativity corrections are about 38 µs/day (cite the source).
  - Don't claim phones use only GPS; they also use Wi-Fi/cell (A-GPS).

### T4. How recommendation algorithms decide what you watch
- **Title:** "How Recommendation Algorithms Work: Build One in 40 Lines of Python"
- **Hook:** "You watched 3 coding videos. Watch the model pick your 4th." A live ranked list updates.
- **Demo:**
  - Item-based collaborative filtering (cosine similarity) on a tiny MovieLens-style CSV, labelled DEMO DATA.
  - Show the feedback loop / filter bubble.
- **Style:** a user×item matrix heatmap that fills in.
- **Thumbnail:** one eye with a ranked list, text "WHY YOU SEE THIS".
- **Length:** 7 min.
- **Risks:**
  - Never claim to know YouTube's or TikTok's actual ranking; cite only public papers (e.g. Google's 2016 "Deep Neural Networks for YouTube Recommendations").
  - Don't mention our own channel's metrics.
- **Evidence:** good autocomplete, no outliers.

### T5. What happens when a major website goes offline
- **Title:** "Website Outage Explained: How One Bad Config Took Down Millions of Sites"
- **Hook:**
  - A local 3-service setup shows one bad config push, then everything returns 502.
  - On-screen text: "One line. Half the internet."
- **Demo:**
  - A local nginx/Node stack where a bad config or DNS change cascades.
  - Retries make it worse (thundering herd); a circuit breaker fixes it.
  - Everything is local.
- **Style:** a postmortem-timeline format (T+0, T+5 min…).
- **Thumbnail:** one broken globe/plug, text "WHY THE WEB WENT DOWN".
- **Length:** 8 min.
- **Risks:**
  - Facts about real outages come ONLY from the official postmortem; pick one and fetch its URL before scripting (e.g. a Cloudflare blog postmortem).
  - The topic is event-driven and older outages are stale; do it right after the next big outage.

### T6. How deepfakes fool people
- **Title:** "How Deepfakes Work (and 5 Ways to Spot One)"
- **Hook:** two faces side by side, with the text "One is fake. You have 3 seconds."
- **Demo:** only a limited one is feasible, because real face-swapping needs a GPU or slow processing. Options:
  - error-level analysis / frequency (FFT) artifacts on a generated image
  - a simple autoencoder diagram
- **Style:** an investigation board with red circles on the artifacts.
- **Thumbnail:** one half-real, half-pixel face, text "SPOT THE DEEPFAKE".
- **Length:** 7 min.
- **Risks:**
  - YPP and policy: don't create a deepfake of a real person; use generated faces only.
  - Detection tips go out of date quickly.
  - The topic is less developer-focused.

### T7. What happens when you delete a photo from your phone
- **Title:** "What Happens When You Delete a File: Recovering Deleted Data on Linux"
- **Hook:** delete photo.jpg, then recover it from the raw disk image with `strings`/`photorec`. On-screen text: "Deleted isn't gone."
- **Demo:**
  - Use a loopback ext4/FAT image on the box: write a JPEG, `rm` it, carve it back.
  - Then show `shred`/TRIM.
  - Fully feasible (needs the photorec/testdisk install).
- **Style:** a disk-block grid animation (inode pointer erased, data blocks still there).
- **Thumbnail:** one trash can with a photo escaping, text "DELETED ISN'T GONE".
- **Length:** 6–7 min.
- **Risks:**
  - Modern phones use file-based encryption and TRIM, so recovery usually fails on phones. State this clearly and frame the video around files/disks generally.
  - Demand is weak.

## Combined ranking (MCP server stays #1, already being built)
| # | Topic | Why here |
|---|---|---|
| 1 | MCP Server Tutorial 2026 (SDK 2.x) | In production; demo verified |
| 2 | How ChatGPT Works Technically (tokens and next-token) | 223x outlier from 2 weeks ago, strong autocomplete, instant no-LLM demo |
| 3 | Build an AI Agent in Python From Scratch | High demand. Tech expert's no-slow-CPU rule means this needs an API key via the secure request, or pre-recorded runs that are clearly labelled |
| 4 | What Is MCP? MCP vs API | 7.6x outlier, reuses the #1 server |
| 5 | Context Window Explained (why the agent gets dumber) | IBM 213K in 5 days; a token-meter demo works without an LLM |
| 6 | How Facial Recognition Works (embeddings) | 21.3x (5 months old), fast CPU demo |
| 7 | Best AI Model for Coding 2026 (RISKY/stale) | Strongest outlier cluster, but its on-camera model runs now need API keys; re-fetch the benchmarks on publish day |
| 8 | How GPS Works (trilateration in code) | Steady demand, the Veritasium trend, a pure-math demo |
| 9 | How Recommendation Algorithms Work (build one) | Good autocomplete, easy demo |
| 10 | MCP Prompt Injection Explained (Invariant Labs; absorbs (a)) | Thin demand; the incident is from 2025 |
| 11 | Website Outage Explained (postmortem) | Event-driven; hold until the next major outage |
| 12 | AI Code Review Agent (AI checks AI) | Needs an LLM; medium demand |
| 13 | How to Code With AI in 2026 (with (d) TDD as a chapter) | Opinion-heavy |
| 14 | What Happens When You Delete a File | Weak demand; the phone angle is mostly not recoverable |
| 15 | How Deepfakes Work | Policy risk, weak demo, less developer-focused |

**Dropped:** (a) as a standalone video, because it overlaps the 2026-10-12 video. **Merged:** (d) into #13.

## Distinct visual spine per video (YPP)
| # | Visual spine |
|---|---|
| 1 | Code-along with an architecture diagram |
| 2 | Token chips and probability bars |
| 3 | Loop trace |
| 4 | Analogy split screen |
| 5 | Context meter |
| 6 | Landmark mesh and vector scatter |
| 7 | Data tables |
| 8 | Circle intersection |
| 9 | Matrix heatmap |
| 10 | Attack-flow heist diagram |
| 11 | Postmortem timeline |
| 12 | Two-pane AI-vs-AI |
| 13 | Roadmap timeline |
| 14 | Disk-block grid |
| 15 | Investigation board |
