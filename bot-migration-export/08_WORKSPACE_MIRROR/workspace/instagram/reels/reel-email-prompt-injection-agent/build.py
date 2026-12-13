#!/usr/bin/env python3
"""2026-10-17 10:30 PKT (FACEBOOK ONLY): Interview Question #10 — Why one email can hijack your AI agent
(prompt injection, OWASP LLM01:2025). Style QUIZ (previous FB Reel was whiteboard). Clarity-first (35-55 s).
    /workspace/.venv-ig/bin/python reels/reel-email-prompt-injection-agent/build.py --style quiz --platform facebook [--plan]
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent
_H = json.loads((HERE / "out" / "hooks.json").read_text())       # growth.py hooks (5 scored variants, auto-pick)
_V = [v["text"] for v in _H["variants"]]
HOOK = _H["picked"]["text"]
CHOSEN = _V.index(HOOK)
LOOP = "Now look at that one email again."
CODE = [
    'RISKY = {"send_email", "delete", "pay", "wire"}',
    "def run_tool(name, ok=False):",
    "    if name in RISKY and not ok:",
    '        return "BLOCKED: ask a human"',
    '    return f"ran {name}"',
]

SEGMENTS = [
    # Spoken hook (auto-picked, 15 words) spans the first 2 segments.
    R.Segment("hook", "Your AI agent can leak private data from one email.",
              R.Big("one email\nhijacks your agent", kicker="Interview Question #10", tone="info",
                    stamp="LEAK?!", stamp_at="data", sub="just text in an inbox", sub_at="private")),
    R.Segment("hook2", "Which rule limits the damage?",
              R.Big("WHICH\nRULE?", kicker="The question", text_at="limits", tone="alert",
                    sub="filter? prompt? guard?", sub_at="damage")),
    R.Segment("term", "Interviewers call it prompt injection: text the agent reads starts acting like a command.",
              R.Flow(["EMAIL TEXT", "AI AGENT"], at=[None, "agent"], title="prompt injection",
                     note="read as a command", note_at="command", bad_node=0, bad_label="hidden order",
                     bad_at="injection")),
    R.Segment("analogy", "Like an assistant reading your mail: one letter says, send me the card. Letters aren't the boss.",
              R.Steps(["assistant reads mail", "a letter says:", "\"send me the card\"", "letters aren't the boss"],
                      at=["assistant", "letter", "card", "boss"], title="LIKE A NEW ASSISTANT", good=True)),
    R.Segment("how1", "The agent glues your task and the email into one text.",
              R.Flow(["YOUR TASK", "EMAIL", "ONE TEXT"], at=[None, "email", "text"], title="what goes wrong")),
    R.Segment("how2", "The model can't reliably tell them apart, so the hidden line can call tools and leak data.",
              R.Flow(["HIDDEN LINE", "TOOL CALL"], at=[None, "call"], gate="NO CHECK", gate_at="reliably",
                     title="then it acts", bad_node=0, bad_label="looks like data", bad_at="hidden",
                     note="data leaks", note_at="leak")),
    R.Segment("demo", "The guard: summarize runs, but send email waits for your approval.",
              R.Code(CODE, file="guard.py", lang="python", focus=3, focus_at="summarize",
                     marks=[(3, "bad", "send"), (4, "good", "approval")],
                     output=["ran summarize", "BLOCKED: ask a human", "ran send_email"],
                     output_at="runs", title="Run it in Python")),
    R.Segment("fix", "The fix: treat emails as data, keep tools few, and approve risky actions.",
              R.Big("DATA, NOT\nORDERS", kicker="The fix", text_at="data", stamp="GUARDED", stamp_at="approve",
                    tone="good")),
    R.Segment("summary", "No filter is perfect, so limit what one email can do.",
              R.Steps(["emails are data", "fewest tools", "human approves risky"], at=["filter", "limit", "do"],
                      title="KEEP IN MIND", good=True)),
    R.Segment("cta", "Send this to an agent builder. One word: data or orders?",
              R.Cta("DATA\nOR ORDERS?", at="One", sub="send it to a friend", sub_at="agent")),
    R.Segment("loop", LOOP,
              R.Big("one email\nhijacks your agent", kicker="Interview Question #10", text_at="email",
                    sub="now you know why", sub_at="again", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why one email can hijack your AI agent (Interview Question #10)",
    seo_topic="prompt injection ai agent email llm security owasp interview question",
    search_phrase="prompt injection",
    caption_line1="Prompt injection: how one email can hijack your AI agent (Interview Question 10)\n"
                  "A hidden line in an email can make an agent call tools it should not. Treat outside text as "
                  "data, keep tools few, and approve risky actions.",
    caption_cta="Send this to a friend building agents: would yours obey that email?",
    caption_question="",
    alt_text="Split-screen quiz on prompt injection, Interview Question 10. An email with a hidden instruction makes "
             "an AI agent treat text it reads like a command. Analogy: an assistant reading your mail, where a "
             "letter says send me the card, but letters are not the boss. The agent merges your task and the email "
             "into one text, so the hidden line can call tools. A Python tool guard runs summarize but blocks "
             "send_email until a human approves. The fix: treat emails as data, keep tools few, approve risky "
             "actions. No filter is perfect.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "one email hijacks your agent" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "which rule limits the damage? -> prompt injection defined -> assistant + letter -> one text -> "
                     "tool call -> guard demo -> data not orders",
        "loop_line": LOOP},
    topic_score={"B": 4, "T": 5, "E": 4, "S": 5, "F": 5},
    sources=["OWASP Top 10 for LLM Applications 2025, LLM01:2025 Prompt Injection (indirect injection via external "
             "content; impacts incl. disclosure of sensitive information and unauthorized access to functions; "
             "'it is unclear if there are fool-proof methods of prevention'; mitigations 4 least privilege, "
             "5 human approval for high-risk actions, 6 segregate and identify external content). "
             "https://genai.owasp.org/llmrisk/llm01-prompt-injection/",
             "OWASP LLM01 Scenario #5: prompt injection in an LLM-powered email assistant (CVE-2024-5184).",
             "assets/guard.py run on build day (CPython 3.13.5): ran summarize / BLOCKED: ask a human / "
             "ran send_email."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["/workspace/.venv-ig/bin/python", "assets/guard.py"],
                             expect=["ran summarize\nBLOCKED: ask a human\nran send_email"],
                             source="assets/guard.py")],
    hashtags=["#programming", "#coder", "#computerscience", "#100daysofcode", "#technology"],
    cover_title="PROMPT INJECTION",
    cover_kicker="",
    cover_topic_key="agent",
    slot_note="2026-10-17 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
