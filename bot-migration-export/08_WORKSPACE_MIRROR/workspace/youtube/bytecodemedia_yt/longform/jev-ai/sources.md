# Sources — Jev AI explainer

Every factual claim in the video is tied to a source below. Performance and cost numbers are attributed as TypeSafe's claims.

| Fact | Source |
|---|---|
| Jev is TypeSafe's first System One model; not a text-generating LLM; state + typed questions → typed decisions | https://typesafe.ai/blog/introducing-system-one-models-and-jev · https://docs.typesafe.ai/introduction |
| Question types: choice (≤255 options + probabilities + confidence), score (ordered scale), noul (0–1 yes/no) | https://docs.typesafe.ai/primitives · https://docs.typesafe.ai/api |
| Latency claim 70–500 ms; much faster/cheaper than LLMs on System One tasks; cannot hallucinate structurally (type-safe outputs) | https://typesafe.ai/blog/introducing-system-one-models-and-jev |
| Name: Kahneman System 1 + William Stanley Jevons | https://typesafe.ai/blog/introducing-system-one-models-and-jev (FAQ) |
| Official endpoint `POST https://api.typesafe.ai/v1/systemone`; env `TYPESAFE_API_KEY`; model `jev-latest` | https://docs.typesafe.ai/introduction/quickstart · https://docs.typesafe.ai/api |
| Support-ticket request/response shape (department choice, is_urgent noul, sample answers) | https://docs.typesafe.ai/introduction/quickstart |
| Official pricing: input-token only, **$0.042 / MTok**, output free (Jev 1.13) | https://docs.typesafe.ai/models · TypeSafe blog ($0.042 / MTok) |
| Context budgets: 64k state+questions; 32k state+longest question | https://docs.typesafe.ai/models |
| Python SDK `typesafe-sdk` / `TypeSafeClient.system_one` with Choice, Noul, Score | https://docs.typesafe.ai/introduction/quickstart · https://docs.typesafe.ai/sdk/python |
| LangChain `TypeSafeClassifier`, `ModelRouterMiddleware`, `AutoModeMiddleware` (tool-call risk check) | https://www.langchain.com/blog/building-a-harness-with-jev |
| Use cases: routing, classification, guardrails/gating, model routing | TypeSafe blog + LangChain blog + docs patterns |

## About jevtypesafeai.com

`jevtypesafeai.com` presents itself as a **third-party hosted gateway** for Jev (`POST …/api/v1/decide`, keys like `jv_live_…`). Its own pages point users who want raw model access to **TypeSafe AI's official service** (`api.typesafe.ai`). Pricing on that gateway is listed around **$0.25–$0.42 / M input tokens** (prepaid packs), which differs from TypeSafe's official **$0.042 / MTok**.

**This video only teaches the official TypeSafe path** (`api.typesafe.ai` + `$TYPESAFE_API_KEY`). The gateway is documented here for verification completeness and is not presented as the primary setup.

## Left out / not shown

- Gateway ownership details beyond its own self-description.
- Gateway-only ready-made shortcut endpoints (email triage presets, etc.) not confirmed on docs.typesafe.ai.
- Marketing multiples like “200x / 400x” (LangChain cites TypeSafe reports); we preferred TypeSafe's own latency and $/MTok figures.
- Any real API keys (placeholder `$TYPESAFE_API_KEY` only).
