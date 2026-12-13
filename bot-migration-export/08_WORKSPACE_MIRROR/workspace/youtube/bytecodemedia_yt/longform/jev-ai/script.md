# Jev AI Explainer — Script (ByteCode Media)

**Duration:** 277.32s (4:37)

**Voice:** Kokoro-82M `af_heart` @ speed 0.98

**Format:** 1920×1080 @ 30fps H.264/AAC

## Chapters

- **0:00** — Jev is not a chat LLM
- **0:13** — System One versus chat LLMs
- **0:28** — What Jev actually is
- **0:44** — Why developers care
- **1:03** — One request, many answers
- **1:20** — Support ticket request
- **1:34** — Typed answers back
- **1:52** — Setup in four steps
- **2:09** — First curl call
- **2:26** — Python SDK call
- **2:44** — LangChain TypeSafeClassifier
- **2:58** — Use case: ticket routing
- **3:11** — Use case: agent guardrails
- **3:27** — Use case: model routing
- **3:40** — Use case: confidence gates
- **3:56** — Limits to remember
- **4:15** — Recap

## Narration by scene

### 1. [0:00–0:13] Jev is not a chat LLM (`title`)

**On-screen:** Jev is not a chat LLM

> Stop burning a full chat model on every yes or no inside your agents. Jev is TypeSafe's first System One model. You send a state and typed questions, and you get calibrated decisions back in one round trip.

### 2. [0:13–0:28] System One versus chat LLMs (`compare`)

**On-screen:** System One versus chat LLMs

> Chat models are built to write text for humans. Jev is built to decide for software. TypeSafe says end-to-end latency is about seventy to five hundred milliseconds, with probabilities and confidence on every answer.

### 3. [0:28–0:44] What Jev actually is (`bullets`)

**On-screen:** What Jev actually is

> Jev is not a smaller chatbot. It is TypeSafe's flagship System One model. Ask choice, with up to two hundred fifty-five labelled options; score on an ordered scale; and noul, a zero to one yes-or-no. The name comes from Kahneman and Jevons.

### 4. [0:44–1:03] Why developers care (`layers`)

**On-screen:** Why developers care

> Why does this matter? TypeSafe claims Jev is far faster and cheaper than LLMs on classify and route tasks. Pricing is input tokens only; output is free. Official TypeSafe pricing is about four cents per million input tokens. And the fixed answer shape cannot make a type error.

### 5. [1:03–1:20] One request, many answers (`flow`)

**On-screen:** One request, many answers

> Every call has the same contract. Send a state—a string or structured data—plus a map of typed questions. Jev evaluates every question in parallel, then returns an answers map your app branches on. Adding questions barely changes latency.

### 6. [1:20–1:34] Support ticket request (`code`)

**On-screen:** Support ticket request

> Here is a real-shaped support ticket from the official TypeSafe quickstart. The state is an angry Stripe connect message. Questions mix a choice for which team should handle it, and a noul asking if the message is urgent.

### 7. [1:34–1:52] Typed answers back (`code`)

**On-screen:** Typed answers back

> The sample response resolves to model Jev one point thirteen. Under answers, department is a choice with the winning option, confidence, and a full probability map. is_urgent is a noul between zero and one. Your code reads those fields directly—no schema gymnastics.

### 8. [1:52–2:09] Setup in four steps (`steps`)

**On-screen:** Setup in four steps

> Setup uses official TypeSafe. Get early access, create a key in the console, and export TYPESAFE_API_KEY on the server. Then POST to api.typesafe.ai slash v one slash systemone. Keep the key out of the browser and out of git.

### 9. [2:09–2:26] First curl call (`terminal`)

**On-screen:** First curl call

> Here is the first curl. Export TYPESAFE_API_KEY — that is A P I, not A P T. POST to api.typesafe.ai slash v one slash systemone with model jev-latest, a state, and typed questions. You get an answers object, not a paragraph of prose.

### 10. [2:26–2:44] Python SDK call (`code`)

**On-screen:** Python SDK call

> Prefer a client? Install typesafe-sdk for Python. TypeSafeClient reads TYPESAFE_API_KEY and defaults to jev-latest. Pass state plus Choice and Noul questions into system_one, then read answers department choice and is_urgent noul as normal attributes.

### 11. [2:44–2:58] LangChain TypeSafeClassifier (`code`)

**On-screen:** LangChain TypeSafeClassifier

> If you already use LangChain, install langchain-typesafe and use TypeSafeClassifier. Pass state and questions to invoke, then read the nouls map. Same decision surface, wired into an agent node or middleware hook.

### 12. [2:58–3:11] Use case: ticket routing (`flow`)

**On-screen:** Use case: ticket routing

> Use case one: ticket routing. One choice question sends billing, bugs, or sales to the right queue. A noul can flag urgency, and confidence tells you when to auto-route versus ask a human.

### 13. [3:11–3:27] Use case: agent guardrails (`layers`)

**On-screen:** Use case: agent guardrails

> Use case two: guardrails for AI agents. LangChain documents AutoModeMiddleware, which uses Jev to inspect tool calls for risky actions before they execute. You want that check fast and typed, not another slow chat completion.

### 14. [3:27–3:40] Use case: model routing (`compare`)

**On-screen:** Use case: model routing

> Use case three: model routing. LangChain's ModelRouterMiddleware lets Jev pick a cheap model for simple lookups and a stronger model for high-stakes work. Keep frontier spend for the hard turns.

### 15. [3:40–3:56] Use case: confidence gates (`flow`)

**On-screen:** Use case: confidence gates

> Use case four: confidence gates. Choice and Score return confidence with every answer. TypeSafe's pattern is simple: auto-handle high-confidence decisions in code, and send only the uncertain cases to a human or a larger LLM.

### 16. [3:56–4:15] Limits to remember (`bullets`)

**On-screen:** Limits to remember

> Know the limits. Jev does not generate text, so it will not draft the reply or rewrite your code. It complements an LLM; it does not replace one. TypeSafe documents sixty-four K tokens for state plus questions, and thirty-two K for state plus the longest question.

### 17. [4:15–4:37] Recap (`recap`)

**On-screen:** Recap

> Quick recap. Jev takes state and typed questions and returns decisions software can trust, with probabilities and confidence. Use it to route tickets, gate tool calls, pick models, and escalate only when unsure. Official path is api.typesafe.ai with TYPESAFE_API_KEY. Subscribe to ByteCode Media for more AI for developers.

