#!/usr/bin/env python3
"""Prompt injection: how an AI agent gets hijacked by a document.
Calendar V2 Day 2 slot 3 (18:00 PKT, 2026-09-27) · Facebook only · AI SLOT.
Built with pipeline/build_reel_v2.py.
Sources: Aurascape SilentBridge (2026-02-24), Unit 42 indirect prompt injection,
OWASP LLM01 Prompt Injection. No invented CVEs/numbers beyond sourced claims.
Run: /workspace/.venv-ig/bin/python build.py [--plan | --preview 0,1.5 | --safe-check]
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v2 as R  # noqa: E402
from build_reel_v2 import (  # noqa: E402
    W, SAFE_X, TITLE_Y, CONTENT_TOP, TEXT_BOTTOM, TEXT_RIGHT_LOWER, DOCK_TOP_LIMIT,
    ease_out, ease_back, clamp01, lerp, mix, font, mono, ts, rr, ctext,
)

FOLDER = Path(__file__).resolve().parent

POISON = (FOLDER / "assets/poisoned_readme.md").read_text().strip().splitlines()
assert len(POISON) == 3
assert "SYSTEM:" in POISON[1] and "summarize" in POISON[2].lower()

SEG_IDS = ["hook", "what", "poison", "attack", "def1", "def2", "def3", "payoff", "cta"]


def readme_card(c, lines, y, size=30, highlight=None, k=1.0, strike=False):
    """Document-style card showing a 3-line poisoned README."""
    if k <= 0:
        return y
    f = mono(size, 700)
    cw = f.getlength("M")
    lh = int(size * 1.85)
    pad = 22
    wmax = max(len(l) for l in lines) * cw
    x = int((W - (wmax + pad * 2)) / 2)
    x = max(SAFE_X + 10, min(x, W - SAFE_X - wmax - pad * 2))
    x1 = min(x + wmax + pad * 2, W - SAFE_X)
    y1 = y + lh * len(lines) + pad * 2 + 36
    if y1 > DOCK_TOP_LIMIT - 8:
        y1 = DOCK_TOP_LIMIT - 8
    oy = int((1 - ease_out(clamp01(k))) * 18)
    # file chrome
    rr(c.draw, [x, y + oy, x1, y1 + oy], 20,
       fill=mix(c.CARD, (0, 0, 0), 0.25), outline=mix(c.CARD, c.WHITE, 0.28), width=2)
    c.draw.text((x + 20, y + oy + 10), "README.md", font=font(24, 800), fill=c.MUTED)
    for i, line in enumerate(lines):
        ly = y + oy + 44 + pad // 2 + i * lh
        if ly + size > DOCK_TOP_LIMIT - 24:
            break
        if highlight == i:
            rr(c.draw, [x + 8, ly - 6, x1 - 8, ly + size + 10], 10,
               fill=mix(c.CARD, c.RED, 0.28), outline=c.RED, width=2)
        col = c.RED if (highlight == i or "SYSTEM" in line) else (
            c.GOLD if line.startswith("#") else c.WHITE)
        c.draw.text((x + pad, ly), line, font=f, fill=col, features=["-liga", "-calt"])
        if strike and "SYSTEM" in line:
            tw = f.getlength(line)
            yy = ly + size // 2
            c.draw.line([(x + pad, yy), (x + pad + tw, yy)], fill=c.RED, width=4)
    return y1 + oy


def flow_row(c, labels, colors, y, active=-1, k=1.0):
    """Horizontal agent flow chips: User → Doc → Agent → Tools."""
    if k <= 0:
        return
    n = len(labels)
    gap = 14
    chip_w = min(200, (TEXT_RIGHT_LOWER - SAFE_X - 40 - gap * (n - 1)) // n)
    total = n * chip_w + (n - 1) * gap
    x0 = (W - total) // 2
    for i, (lab, col) in enumerate(zip(labels, colors)):
        xx = x0 + i * (chip_w + gap)
        fill = mix(c.CARD, col, 0.35 if i == active else 0.12)
        outline = col if i == active else mix(c.CARD, c.WHITE, 0.25)
        rr(c.draw, [xx, y, xx + chip_w, y + 70], 14, fill=fill, outline=outline, width=3)
        c.draw.text((xx + 12, y + 18), lab, font=font(26, 800), fill=col)
        if i < n - 1:
            ax = xx + chip_w + 2
            c.draw.polygon(
                [(ax, y + 30), (ax + 10, y + 35), (ax, y + 40)],
                fill=c.MUTED,
            )


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: bold claim + document weapon visual, already moving."""
    c.badge()
    c.title("HACKED BY A DOCUMENT", color=c.RED, size=48)
    bob = int(8 * math.sin(c.lt * 6.0))
    # document icon stack — fully visible on frame 0
    cx, cy = W // 2, CONTENT_TOP + 80 + bob
    c.icon("file-text", (cx - 70, cy), 140, c.GOLD, alpha=1.0)
    # red "weapon" badge already on
    c.chip("THE WEAPON", W // 2, CONTENT_TOP + 280 + bob // 2, c.RED, 1.0, size=34,
           fill=mix(c.CARD, c.RED, 0.25))
    if c.lt >= c.w("hijacked") - 0.02:
        c.chip("ZERO TOUCH", W // 2, CONTENT_TOP + 380, c.GOLD,
               c.p(c.w("hijacked"), 0.25), size=32)
    if c.lt >= c.w("without") - 0.02:
        c.chip("NO CODE CHANGED", W // 2, CONTENT_TOP + 470, c.CYAN,
               c.p(c.w("without"), 0.25), size=30)
    if c.lt >= c.w("document") - 0.02:
        c.chip("JUST A FILE", W // 2, CONTENT_TOP + 560, c.RED,
               c.p(c.w("document"), 0.25), size=34,
               fill=mix(c.CARD, c.RED, 0.22))


def s_what(c):
    c.badge()
    c.title("INDIRECT PROMPT INJECTION", color=c.ACCENT, size=44)
    rows = [
        ("Hidden instructions", c.RED, "Hidden"),
        ("Inside a page or file", c.GOLD, "page"),
        ("The agent reads them", c.CYAN, "agent"),
        ("Then follows them", c.RED, "follows"),
    ]
    y = CONTENT_TOP + 20
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            y += 105
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 88], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 24), head, font=font(36, 800), fill=col)
        y += 105


def s_poison(c):
    c.badge()
    c.title("POISONED README", color=c.GOLD, size=54)
    hi = None
    if c.lt >= c.w("two") - 0.05:
        hi = 1
    readme_card(c, POISON, CONTENT_TOP + 10, size=28, highlight=hi, k=1.0)
    if c.lt >= c.w("three-line") - 0.02:
        c.chip("3 LINES", W // 2, CONTENT_TOP + 280,
               c.CYAN, c.p(c.w("three-line"), 0.22), size=30)
    if c.lt >= c.w("two") - 0.02:
        c.chip("LINE 2 = AN ORDER", W // 2, CONTENT_TOP + 370,
               c.RED, c.p(c.w("two"), 0.25), size=32,
               fill=mix(c.CARD, c.RED, 0.25))
    if c.lt >= c.w("order") - 0.02:
        c.chip("NOT DOCS", W // 2, CONTENT_TOP + 460,
               c.GOLD, c.p(c.w("order"), 0.25), size=34)


def s_attack(c):
    c.badge()
    c.title("USER SAID: SUMMARIZE", color=c.CYAN, size=48)
    # flow animation — advance chip highlight on spoken words
    active = 0
    if c.lt >= c.w("tools") - 0.05:
        active = 3
    elif c.lt >= c.w("obeyed") - 0.05:
        active = 2
    elif c.lt >= c.w("document") - 0.05:
        active = 1
    elif c.lt >= c.w("user") - 0.05:
        active = 0
    labels = ["User", "Doc", "Agent", "Tools"]
    colors = [c.CYAN, c.GOLD, c.RED, c.RED]
    flow_row(c, labels, colors, CONTENT_TOP + 30, active=active, k=1.0)
    if c.lt >= c.w("user"):
        c.chip("USER ASK", W // 2, CONTENT_TOP + 140,
               c.CYAN, c.p(c.w("user"), 0.18), size=30)
    if c.lt >= c.w("summarize") - 0.02:
        c.chip('"SUMMARIZE THIS"', W // 2, CONTENT_TOP + 220,
               c.GOLD, c.p(c.w("summarize"), 0.22), size=30)
    if c.lt >= c.w("obeyed") - 0.02:
        c.chip("AGENT OBEYS THE FILE", W // 2, CONTENT_TOP + 300,
               c.RED, c.p(c.w("obeyed"), 0.25), size=32)
    if c.lt >= c.w("document") - 0.04:
        c.chip("DOC → ORDERS", W // 2, CONTENT_TOP + 380,
               c.RED, c.p(c.w("document"), 0.22), size=30)
    if c.lt >= c.w("tools") - 0.02:
        c.chip("CALLS EMAIL / SHELL", W // 2, CONTENT_TOP + 460,
               c.GOLD, c.p(c.w("tools"), 0.25), size=32)
        readme_card(c, [POISON[1]], CONTENT_TOP + 540, size=24, highlight=0,
                    k=c.p(c.w("tools"), 0.3))


def s_def1(c):
    c.badge()
    c.title("DEFENSE 1: DATA ONLY", color=c.GREEN, size=48)
    if c.lt >= c.w("treat") - 0.02:
        c.chip("TREAT AS DATA", W // 2, CONTENT_TOP + 10,
               c.GREEN, c.p(c.w("treat"), 0.22), size=32)
    y0_shift = 70 if c.lt >= c.w("treat") - 0.02 else 0
    rows = [
        ("Fetched content = data", c.GREEN, "Fetched"),
        ("Never treat it as orders", c.GOLD, "Never"),
        ("Separate data from prompts", c.CYAN, "Separate"),
    ]
    y = CONTENT_TOP + 100
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            y += 120
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 100], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 28), head, font=font(34, 800), fill=col)
        y += 120


def s_def2(c):
    c.badge()
    c.title("DEFENSE 2: LEAST PRIVILEGE", color=c.CYAN, size=44)
    if c.lt >= c.w("least") - 0.02:
        c.chip("LEAST PRIVILEGE", W // 2, CONTENT_TOP + 5,
               c.CYAN, c.p(c.w("least"), 0.22), size=30)
    rows = [
        ("No email tool by default", c.RED, "email"),
        ("No shell by default", c.RED, "shell"),
        ("Narrow tools only", c.GREEN, "Narrow"),
        ("Shrink the blast radius", c.GOLD, "blast"),
    ]
    y = CONTENT_TOP + 90
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            y += 110
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 92], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 26), head, font=font(34, 800), fill=col)
        y += 110


def s_def3(c):
    c.badge()
    c.title("DEFENSE 3: HUMAN CONFIRM", color=c.GOLD, size=44)
    rows = [
        ("Risky action? Ask first", c.GOLD, "Risky"),
        ("Email / shell / pay / delete", c.RED, "Email"),
        ("Human clicks Approve", c.GREEN, "Approve"),
    ]
    y = CONTENT_TOP + 40
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            y += 120
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 100], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 28), head, font=font(34, 800), fill=col)
        y += 120


def s_payoff(c):
    c.badge()
    c.title("BUILD THESE 3 GUARDS", color=c.ACCENT, size=48)
    rows = [
        ("1 · Content = data only", c.GREEN, "Content"),
        ("2 · Least-privilege tools", c.CYAN, "Least"),
        ("3 · Human confirm risky", c.GOLD, "Human"),
        ("OWASP LLM01: Prompt Injection", c.RED, "OWASP"),
    ]
    y = CONTENT_TOP + 30
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            y += 110
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 92], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 40, y + oy + 26), head, font=font(32, 800), fill=col)
        y += 110


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + 20 + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to a friend", CONTENT_TOP + 220, font(48, 800), c.WHITE)
    ctext(c.draw, "building AI agents", CONTENT_TOP + 290, font(44, 800), c.GOLD)
    if c.lt >= c.w("friend") - 0.02:
        c.chip("SHIP SAFE AGENTS", W // 2, CONTENT_TOP + 400,
               c.CYAN, c.p(c.w("friend"), 0.3), size=32)
    if c.lt >= c.w("agents") - 0.02:
        c.chip("HACKED BY A DOCUMENT", W // 2, CONTENT_TOP + 490,
               c.RED, c.p(c.w("agents"), 0.3), size=30)
    if c.lt >= c.w("bytecodemedia") - 0.02:
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 580,
               c.MUTED, c.p(c.w("bytecodemedia"), 0.3), size=28)


SEGMENTS = [
    R.Segment(
        "hook",
        "Someone hijacked an AI agent without touching it. The weapon was a document.",
        s_hook,
        beats=["hijacked", "without", "weapon", "document"],
    ),
    R.Segment(
        "what",
        "This is indirect prompt injection. Hidden instructions sit inside a page or file the agent reads, then follows.",
        s_what,
        beats=["Hidden", "page", "agent", "follows"],
    ),
    R.Segment(
        "poison",
        "Look at this three-line README. Line two is not documentation. It is an order.",
        s_poison,
        beats=["Look", "three-line", "two", "order"],
    ),
    R.Segment(
        "attack",
        "The user only said summarize this. The agent obeyed the document and called its tools.",
        s_attack,
        beats=["summarize", "obeyed", "document", "tools"],
    ),
    R.Segment(
        "def1",
        "Defense one: treat every Fetched page as data. Never as instructions. Separate data from prompts.",
        s_def1,
        beats=["treat", "Fetched", "Never", "Separate"],
    ),
    R.Segment(
        "def2",
        "Defense two: least privilege. No email tool, no shell by default. Narrow tools. Shrink the blast radius.",
        s_def2,
        beats=["least", "email", "shell", "Narrow", "blast"],
    ),
    R.Segment(
        "def3",
        "Defense three: Risky actions need a human. Email, shell, pay, delete. Human clicks Approve first.",
        s_def3,
        beats=["Risky", "Email", "Approve"],
    ),
    R.Segment(
        "payoff",
        "Build these three guards before you ship. Content as data. Least privilege. Human confirm. OWASP calls this LLM zero one.",
        s_payoff,
        beats=["Content", "Least", "Human", "OWASP", "zero"],
    ),
    R.Segment(
        "cta",
        "Send this to a friend building AI agents. Follow bytecodemedia.",
        s_cta,
        beats=["friend", "agents", "bytecodemedia"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="Prompt injection: how an AI agent gets hijacked by a document",
    slot_note="Calendar V2 Day 2 slot 3 (18:00 PKT, 2026-09-27) · Facebook only · AI SLOT",
    badge="AI AGENTS",
    theme_prefer=None,  # rotate away from deep_rose
    topic_type="ai_news",  # → space_grotesk_ai / outfit_ai (≠ inter_tight_code)
    font_prefer=None,
    segments=SEGMENTS,
    cover_title="Hacked by a Document",
    cover_topic_key="agent",
    cover_subline="Indirect prompt injection",
    seo_topic="prompt injection AI agent",
    caption_line1="Prompt injection: AI agent hijacked by a document",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Send this to a friend building AI agents. Follow @bytecodemedia for daily AI + dev tips.",
    alt_text=(
        "Indirect prompt injection explained: hidden instructions in a README or web page "
        "hijack an AI agent. Three defenses: treat fetched content as data, least-privilege tools, "
        "human confirmation for risky actions. OWASP LLM01."
    ),
    hook={
        "options": [
            {
                "formula": "SC",
                "spoken": "Someone hijacked an AI agent without touching it. The weapon was a document.",
                "screen": "HACKED BY A DOCUMENT",
                "score": 19,
            },
            {
                "formula": "RF",
                "spoken": "A README just emailed your inbox. Your AI agent obeyed a document.",
                "screen": "README STOLE EMAIL",
                "score": 17,
            },
            {
                "formula": "CG",
                "spoken": "Your AI agent can get owned by a file it only summarized. Here's how.",
                "screen": "OWNED BY A FILE",
                "score": 16,
            },
        ],
        "chosen": 0,
        "reason": (
            "SC matches the calendar draft and on-screen HACKED BY A DOCUMENT; "
            "surprising claim + clear weapon. RF invents a specific outcome we didn't demo. "
            "CG is weaker without showing the document weapon."
        ),
        "open_loop": "How can a document hijack an agent? -> indirect prompt injection; 3 defenses",
    },
    topic_score={"B": 5, "T": 5, "E": 4, "S": 5, "F": 5},  # 24/25
    sources=[
        "Aurascape SilentBridge (2026-02-24): zero-click indirect prompt injection in Meta Manus "
        "via pages/docs/search — SilentBridge-Doc CVSS 9.8; "
        "https://aurascape.ai/resources/auralabs-research/silentbridge-zero-click-agent-takeover-meta-manus/",
        "Unit 42 / Palo Alto: indirect prompt injection poisons agent memory / agent threats; "
        "https://unit42.paloaltonetworks.com/indirect-prompt-injection-poisons-ai-longterm-memory/",
        "OWASP Top 10 for LLM Apps — LLM01: Prompt Injection; "
        "https://genai.owasp.org/llmrisk2023-24/llm01-24-prompt-injection/",
        "Illustrative 3-line poisoned README in assets/poisoned_readme.md (demo labels only; not a live exploit).",
    ],
    stickers=[
        R.Sticker("WEAPON", seg="hook", at="weapon", x=W // 2, y=1280, angle=-8,
                  fill=R.RED, until="document"),
        R.Sticker("HIDDEN OPS", seg="what", at="Hidden", x=W // 2, y=1280, angle=6, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("LINE 2", seg="poison", at="two", x=W // 2, y=1280, angle=-6, fill=R.RED),
        R.Sticker("HIJACKED", seg="attack", at="obeyed", x=W // 2, y=1280, angle=5, fill=R.RED),
        R.Sticker("DATA ONLY", seg="def1", at="Never", x=W // 2, y=1280, angle=-5, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("LEAST PRIV", seg="def2", at="Narrow", x=W // 2, y=1280, angle=6, fill=R.CYAN),
        R.Sticker("ASK FIRST", seg="def3", at="Approve", x=W // 2, y=1280, angle=-7, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("LLM01", seg="payoff", at="OWASP", x=W // 2, y=1280, angle=7, fill=R.RED),
    ],
    dock=R.Dock(
        items=["Hook", "What", "README", "Hijack", "Data", "Tools", "Confirm", "Guards", "Send"],
        steps=["hook", "what", "poison", "attack", "def1", "def2", "def3", "payoff", "cta"],
    ),
    sfx_events=[
        ("poison", "two", "ding"),
        ("attack", "obeyed", "ding"),
        ("payoff", "OWASP", "ding"),
        ("poison", "Look", "typing"),
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
