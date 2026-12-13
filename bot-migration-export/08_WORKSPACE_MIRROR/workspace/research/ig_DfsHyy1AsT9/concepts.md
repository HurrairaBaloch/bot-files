# AI Engineer roadmap: 8 areas x 20 concepts (from IG Reel DfsHyy1AsT9)
## LLM
Tokenization; Transformer Architecture; Self-Attention; Context Windows; KV Cache; Temperature and Top-p; System Prompts; Few-shot Prompting; Chain of Thought; Reasoning Models; Structured Outputs; Prompt Caching; Token Pricing; Hallucinations; Multimodal Inputs; Fine-tuning with LoRA; QLoRA; Quantization; Distillation; Open vs Closed Models
## RAG
Embeddings; Cosine Similarity; Chunking Strategies; Vector Databases; pgvector; HNSW Indexes; Metadata Filtering; BM25 Keyword Search; Hybrid Search; Reranking; Query Rewriting; HyDE; Contextual Retrieval; Parent-Child Chunking; Document Parsing; Citations; GraphRAG; Agentic RAG; Recall@k; MRR and nDCG
## AI Agents
Tool Calling; The Agent Loop; ReAct Pattern; Planning; Reflection; Short-term Memory; Long-term Memory; MCP Servers; MCP Clients; Agent Skills; Multi-agent Handoffs; Orchestrator-Worker Pattern; LangGraph; OpenAI Agents SDK; State and Checkpoints; Human in the Loop; Context Engineering; Context Compaction; Stop Conditions; A2A Protocol
## Evals
Golden Datasets; Error Analysis; LLM as a Judge; Pairwise Comparison; Rubric Scoring; Faithfulness; Answer Relevance; Context Precision; Tool Call Accuracy; Trajectory Evals; Regression Evals in CI; A/B Testing Prompts; Human Labeling; Synthetic Test Data; Tracing; Langfuse; OpenTelemetry for LLMs; P95 Latency; Cost per Request; User Feedback Loops
## AI System Design
Model Routing; Model Fallbacks; Semantic Caching; Prefix Caching; Token Budgets; Streaming Responses; Time to First Token; Throughput vs Latency; Inference Serving with vLLM; Continuous Batching; PagedAttention; Speculative Decoding; GPU vs API Cost; Batch Inference; Async Job Pipelines; Provider Rate Limits; Multi-tenant Design; RAG vs Fine-tuning; Context Window Management; Cost Optimization
## AI Security
Prompt Injection; Indirect Prompt Injection; Jailbreaks; OWASP Top 10 for LLMs; Input Guardrails; Output Validation; PII Redaction; Data Leakage; Least-privilege Tools; Tool Sandboxing; Secrets Management; API Key Rotation; Authorization for Agents; Human Approval for Actions; Content Moderation; Data Poisoning; Access Control in RAG; MCP Server Trust; Audit Logging; Red Teaming
## Deployment
Docker; Docker Compose; Kubernetes Basics; CI/CD Pipelines; GitHub Actions; Eval Gates in CI; Environment Configs; Infrastructure as Code; Serverless Functions; GPU Instances; Ollama for Local Models; Autoscaling; Load Balancing; Canary Releases; Feature Flags; Prompt Versioning; Model Versioning; Health Checks; Alerts and Dashboards; Rollbacks
## Backend
REST APIs; HTTP and Status Codes; Async and Await; Streaming with SSE; WebSockets; Authentication with JWT; OAuth 2.0; SQL vs NoSQL; Database Indexing; Transactions and ACID; Caching with Redis; Message Queues; Background Jobs; Rate Limiting; Idempotency Keys; Retries with Backoff; File Uploads to S3; Pagination; Input Validation with Pydantic; Logging and Monitoring
