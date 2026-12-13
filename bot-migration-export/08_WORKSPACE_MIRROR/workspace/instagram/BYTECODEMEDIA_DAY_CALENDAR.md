# Bytecodemedia 13-day Reel calendar (LOCKED 2026-09-20)

Slots map to PKT: 1=08:00, 2=11:00, 3=15:00, 4=18:00, 5=20:30, 6=23:00

Follow exact day-by-day order. Do not reorder or skip ahead unless clarity/quality requires a swap (user allows minor changes).
When topic is a numbered series part: briefly reference previous part in the hook; keep consistent visual sub-style across that series.
Every video still uses RETENTION TEMPLATE in BYTECODEMEDIA_REEL_PLAYBOOK.md.

## Day 1
1. Load balancing algorithms explained
2. RAG series Part 1 — What RAG actually is
3. Rate limiting series Part 1 — Why rate limiting exists
4. REST vs GraphQL — real tradeoffs
5. What is an LLM & how it works (foundation before tokens)
6. Agentic series Part 1 — What is an AI agent, really

## Day 2
1. Caching strategies (cache-aside, write-through, write-back)
2. RAG series Part 2 — Chunking strategies
3. Rate limiting series Part 2 — Token bucket algorithm
4. API versioning strategies
5. Context window explained
6. Agentic series Part 2 — How MCP works

## Day 3
1. Database indexing — why queries get slow
2. RAG series Part 3 — Embeddings explained
3. Rate limiting series Part 3 — Sliding vs fixed window
4. Pagination done right (cursor vs offset)
5. Token costs compared across providers
6. Agentic series Part 3 — Building a simple agent with tool-calling

## Day 4
1. Horizontal vs vertical scaling
2. RAG series Part 4 — Vector databases
3. Rate limiting series Part 4 — Distributed rate limiting (series ends)
4. Webhooks explained simply
5. Why your LLM API bill is high
6. Agentic series Part 4 — Multi-agent systems (series ends)

## Day 5
1. Message queues (Kafka/RabbitMQ) — why you need one
2. RAG series Part 5 — Why your RAG app is hallucinating (series ends)
3. API authentication: keys vs OAuth vs JWT (API set ends)
4. Prompt caching — how it saves money (tokens set ends)
5. Common agent failure modes (agentic set ends)
6. CAP theorem in plain terms

## Day 6
1. Idempotency in APIs — why it matters
2. Few-shot vs zero-shot prompting
3. Streaming responses — why and how
4. Java garbage collection explained simply
5. Python GIL explained (and why it matters)
6. Why PHP still powers a huge chunk of the web

## Day 7
1. Node.js event loop explained
2. SQL vs NoSQL — real decision framework
3. Docker vs virtual machines — the real difference
4. Why your app feels slow (common bottlenecks)
5. Breaking down a newly released AI model
6. Connection pooling explained

## Day 8
1. Chain-of-thought prompting explained
2. Function calling / tool use explained
3. Java concurrency: threads vs virtual threads
4. Async/await in Python — when to actually use it
5. PHP performance tips most devs skip
6. Promises vs async/await — clearing the confusion

## Day 9
1. N+1 query problem explained
2. CI/CD pipeline explained in 60 seconds
3. Database query optimization — one practical tip
4. New dev tool spotlight — what it solves
5. Database sharding basics
6. System prompts vs user prompts — the difference

## Day 10
1. Handling LLM rate limits gracefully in your app
2. Common Java memory leak causes
3. Python decorators explained simply
4. Modern PHP (8.x) features devs don't know about
5. Common memory leaks in Node apps
6. Database transactions and ACID simply explained

## Day 11
1. Why containers restart (common causes)
2. Memory vs CPU bottlenecks — how to tell which
3. AI coding assistant comparison
4. Circuit breaker pattern
5. Structured output from LLMs (JSON mode)
6. Fallback strategies when an LLM API fails

## Day 12
1. Spring Boot: what dependency injection actually does
2. Common Python performance mistakes
3. Why your Node API is slow (common culprits)
4. Read replicas — how they actually help
5. Basic Kubernetes concepts without the jargon
6. Fine-tuning vs RAG vs prompting — when to use which

## Day 13
1. Java Streams API — practical examples
(slots 2–6: after Day 13 Part 1, either continue with optional batch 74–110 topics OR start next cycle — prefer filling remaining Day 13 slots with high-clarity backlog from playbook before looping)

## After Day 13
Loop to Day 1, OR swap in batch 74–110 (JS hot topics, Angular, LLM SDKs, MCP deep-dives, Repo Spotlights) instead of stale repeats.

## Progress tracking
Maintain /workspace/instagram/calendar-progress.json with: current_day (1-13), last_completed_slot (0-6), last_date (YYYY-MM-DD Asia/Karachi).
On each slot: post that day's slot topic; after slot 6, increment day (wrap 13→1 or switch batch).
