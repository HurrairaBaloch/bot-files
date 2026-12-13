"""Interview Question #10 demo: a tool guard for an email-reading AI agent.
OWASP LLM01:2025 mitigations 4 (least privilege) + 5 (human approval for high-risk actions).
No model is called: this is the deterministic code that sits between the model's tool request and the tool."""

RISKY = {"send_email", "delete", "pay", "wire"}


def run_tool(name, ok=False):
    if name in RISKY and not ok:
        return "BLOCKED: ask a human"
    return f"ran {name}"


# The hidden line in the email asked the agent to call send_email.
print(run_tool("summarize"))
print(run_tool("send_email"))
print(run_tool("send_email", ok=True))
