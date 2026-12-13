#!/usr/bin/env python3
"""Hindsight: open-source agent memory that learns.
Calendar V2 Day 3 slot 3 (18:00 PKT, 2026-09-28) · Facebook only · AI SLOT.
Built with pipeline/build_reel_v2.py.
HOT-TOPIC GATE: github.com/trending daily #3 (2026-09-28), 39,531★ MIT.
Run: /workspace/.venv-ig/bin/python build.py [--plan | --preview 0,1.5 | --safe-check]
"""
import ast
import json
import math
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v2 as R  # noqa: E402
from build_reel_v2 import (  # noqa: E402
    W, SAFE_X, TITLE_Y, CONTENT_TOP, TEXT_BOTTOM, TEXT_RIGHT_LOWER, DOCK_TOP_LIMIT,
    ease_out, ease_back, clamp01, lerp, mix, font, mono, ts, rr, ctext,
)

FOLDER = Path(__file__).resolve().parent

META = json.loads((FOLDER / "assets/repo_meta.json").read_text())
assert META["full_name"] == "vectorize-io/hindsight"
assert META["license"] == "MIT"
assert META["stars"] == 39531
STARS = META["stars"]
STARS_TODAY = META["stars_today_github_trending"]

SNIP = (FOLDER / "assets/readme_snippet.py").read_text()
tree = ast.parse(SNIP)
ops = {n.func.attr for n in ast.walk(tree)
       if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
assert ops >= {"retain", "recall", "reflect"}, ops
assert "from hindsight_client import Hindsight" in SNIP

CODE_LINES = [
    "from hindsight_client import Hindsight",
    "client = Hindsight(base_url=...)",
    'client.retain(bank_id="my-bank",',
    '    content="Alice works at Google")',
    'client.recall(bank_id="my-bank",',
    '    query="What does Alice do?")',
]

SHOT = Image.open(FOLDER / "assets/github_card.png").convert("RGBA")

SEG_IDS = ["hook", "problem", "what", "how", "code", "facts", "payoff", "cta"]


def paste_shot(c, y, h=420, zoom=1.0, k=1.0):
    """Ken Burns-style repo screenshot card inside the safe zone."""
    if k <= 0:
        return
    max_w = TEXT_RIGHT_LOWER - SAFE_X - 20
    # source crop with slow zoom
    sw, sh = SHOT.size
    zw = int(sw / max(1.05, zoom))
    zh = int(zw * h / max_w)
    zh = min(zh, sh)
    x0 = (sw - zw) // 2
    y0 = int((sh - zh) * 0.15)
    crop = SHOT.crop((x0, y0, x0 + zw, y0 + zh)).resize((max_w, h), Image.LANCZOS)
    if k < 0.99:
        crop = crop.copy()
        crop.putalpha(crop.split()[-1].point(lambda v: int(v * clamp01(k))))
    oy = int((1 - ease_out(clamp01(k))) * 24)
    x = SAFE_X + 10
    c.img.paste(crop, (x, y + oy), crop)
    c.redraw()
    # thin frame
    rr(c.draw, [x - 2, y + oy - 2, x + max_w + 2, y + oy + h + 2], 16,
       fill=None, outline=mix(c.CARD, c.WHITE, 0.35), width=2)
    c.mark([x, y + oy, x + max_w, y + oy + h], "github_shot")


def code_card(c, lines, y, size=28, active=None, k=1.0):
    if k <= 0:
        return y
    f = mono(size, 700)
    cw = f.getlength("M")
    lh = int(size * 1.7)
    pad = 20
    show = lines
    wmax = max(len(l) for l in show) * cw
    x = max(SAFE_X + 8, int((W - (wmax + pad * 2)) / 2))
    x1 = min(x + wmax + pad * 2, TEXT_RIGHT_LOWER - 8)
    y1 = y + lh * len(show) + pad * 2
    if y1 > DOCK_TOP_LIMIT - 10:
        y1 = DOCK_TOP_LIMIT - 10
    oy = int((1 - ease_out(clamp01(k))) * 18)
    rr(c.draw, [x, y + oy, x1, y1 + oy], 18,
       fill=mix(c.CARD, (0, 0, 0), 0.3), outline=mix(c.CARD, c.WHITE, 0.28), width=2)
    for d, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        c.draw.ellipse([x + 16 + d * 22, y + oy - 22, x + 28 + d * 22, y + oy - 10], fill=col)
    for i, line in enumerate(show):
        ly = y + oy + pad + i * lh
        if ly + size > DOCK_TOP_LIMIT - 20:
            break
        if active == i:
            rr(c.draw, [x + 6, ly - 4, x1 - 6, ly + size + 8], 8,
               fill=mix(c.CARD, c.ACCENT, 0.28), outline=c.ACCENT, width=2)
        col = c.CYAN if line.startswith("from") or "import" in line else (
            c.GOLD if "retain" in line or "recall" in line or "reflect" in line else (
                c.GREEN if "Alice" in line or "Google" in line or "What does" in line else c.WHITE))
        c.draw.text((x + pad, ly), line[:48], font=f, fill=col, features=["-liga", "-calt"])
    return y1 + oy


def s_hook(c):
    """Frame 0: bold AGENTS THAT REMEMBER + forgetting visual already moving."""
    c.badge()
    c.title("AGENTS THAT REMEMBER", color=c.ACCENT, size=48)
    bob = int(7 * math.sin(c.lt * 5.5))
    # empty brain / bot that "forgets"
    c.icon("brain", ((W - 150) // 2, CONTENT_TOP + 40 + bob), 150, c.GOLD, alpha=1.0)
    # crossed-out chat bubbles feel
    c.chip("FORGETS EVERY CHAT", W // 2, CONTENT_TOP + 240 + bob // 2, c.RED, 1.0, size=32,
           fill=mix(c.CARD, c.RED, 0.22))
    if c.lt >= c.w("trending") - 0.02:
        k = c.p(c.w("trending"), 0.28)
        c.chip("OPEN SOURCE FIX", W // 2, CONTENT_TOP + 340, c.GREEN, k, size=32,
               fill=mix(c.CARD, c.GREEN, 0.2))
    if c.lt >= c.w("fixes") - 0.02:
        k = c.p(c.w("fixes"), 0.28)
        c.chip("HINDSIGHT", W // 2, CONTENT_TOP + 440, c.CYAN, k, size=34)


def s_problem(c):
    c.badge()
    c.title("STARTS FROM ZERO", color=c.RED, size=48)
    y = CONTENT_TOP + 20
    for t0, head, col in [
        (c.w("sessions"), "New session → blank slate", c.GOLD),
        (c.w("users"), "Users forgotten", c.RED),
        (c.w("lessons"), "Lessons lost", c.RED),
        (c.w("context"), "Context wiped", c.RED),
    ]:
        if c.lt < t0:
            y += 105
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 20)
        x1 = min(W - SAFE_X - 16, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 16)
        col = c.RED if "forgotten" in head.lower() or "lost" in head.lower() or "wiped" in head.lower() else c.GOLD
        rr(c.draw, [SAFE_X + 16, y + oy, x1, y + oy + 88], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 36, y + oy + 24), head, font=font(34, 800), fill=col)
        y += 105


def s_what(c):
    c.badge()
    c.title("AGENT MEMORY", size=50)
    # Ken Burns zoom jumps on each repo beat so sync sees a visual change
    z = 1.06
    if c.lt >= c.w("vectorize-io") - 0.02:
        z = 1.10 + 0.04 * clamp01((c.lt - c.w("vectorize-io")) / 0.4)
    if c.lt >= c.w("slash") - 0.02:
        z = 1.14 + 0.03 * clamp01((c.lt - c.w("slash")) / 0.3)
    if c.lt >= c.w("hindsight") - 0.02:
        z = 1.18 + 0.04 * clamp01((c.lt - c.w("hindsight")) / 0.4)
    paste_shot(c, CONTENT_TOP + 10, h=340, zoom=z, k=1.0)
    if c.lt >= c.w("vectorize-io") - 0.02:
        c.chip("vectorize-io", W // 2, CONTENT_TOP + 370,
               c.CYAN, c.p(c.w("vectorize-io"), 0.25), size=28)
    if c.lt >= c.w("hindsight") - 0.02:
        c.chip("hindsight", W // 2, CONTENT_TOP + 440,
               c.ACCENT, c.p(c.w("hindsight"), 0.25), size=32)
    if c.lt >= c.w("says") - 0.02:
        c.chip("THE REPO SAYS", W // 2, CONTENT_TOP + 510,
               c.GOLD, c.p(c.w("says"), 0.25), size=30)
    if c.lt >= c.w("memory") - 0.02:
        c.chip("AGENT MEMORY", W // 2, CONTENT_TOP + 560,
               c.CYAN, c.p(c.w("memory"), 0.22), size=30)
    if c.lt >= c.w("learns") - 0.02:
        c.chip("LEARNS OVER TIME", W // 2, CONTENT_TOP + 580,
               c.GREEN, c.p(c.w("learns"), 0.25), size=30)
    if c.lt >= c.w("history") - 0.02:
        c.chip("NOT JUST CHAT LOGS", W // 2, CONTENT_TOP + 650,
               c.GOLD, c.p(c.w("history"), 0.25), size=28)


def s_how(c):
    c.badge()
    c.title("THREE CALLS", size=50)
    if c.lt >= c.w("plugs") - 0.02 and c.lt < c.w("Retain"):
        c.chip("INTO THE LOOP", W // 2, CONTENT_TOP + 40,
               c.ACCENT, c.p(c.w("plugs"), 0.25), size=32)
    if c.lt >= c.w("three") - 0.02 and c.lt < c.w("Retain"):
        c.chip("3 API CALLS", W // 2, CONTENT_TOP + 130,
               c.GOLD, c.p(c.w("three"), 0.25), size=32)
    steps = [
        ("Retain", "RETAIN", "Store facts", c.CYAN),
        ("Recall", "RECALL", "Search memory", c.GOLD),
        ("Reflect", "REFLECT", "Reason on it", c.GREEN),
    ]
    y = CONTENT_TOP + 40
    for word, head, sub, col in steps:
        t0 = c.w(word)
        if c.lt < t0:
            y += 140
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.25))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 16, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 16)
        rr(c.draw, [SAFE_X + 16, y + oy, x1, y + oy + 120], 18,
           fill=mix(c.CARD, col, 0.18), outline=col, width=3)
        c.draw.text((SAFE_X + 40, y + oy + 22), head, font=font(40, 800), fill=col)
        c.draw.text((SAFE_X + 40, y + oy + 72), sub, font=font(30, 600), fill=c.WHITE)
        y += 140


def s_code(c):
    c.badge()
    c.title("FROM THE README", size=46)
    active = None
    n_show = 1
    if c.lt >= c.w("Python") - 0.02:
        n_show = 2
        active = 0
    if c.lt >= c.w("README") - 0.02:
        n_show = 2
        active = 1
    if c.lt >= c.w("Retain") - 0.02:
        n_show = 4
        active = 2
    if c.lt >= c.w("Alice") - 0.02:
        active = 3
    if c.lt >= c.w("Google") - 0.02:
        active = 3
        # flash accent by toggling active line weight via chip
        c.chip("ALICE @ GOOGLE", W // 2, CONTENT_TOP + 520,
               c.GREEN, c.p(c.w("Google"), 0.25), size=28)
    if c.lt >= c.w("Recall") - 0.02:
        n_show = 6
        active = 4
    code_card(c, CODE_LINES[:n_show], CONTENT_TOP + 20, size=26, active=active, k=1.0)
    if c.lt >= c.w("Alice") - 0.02 and c.lt < c.w("Google"):
        c.chip("RETAIN → RECALL", W // 2, CONTENT_TOP + 520,
               c.ACCENT, c.p(c.w("Alice"), 0.28), size=30)


def s_facts(c):
    c.badge()
    c.title("VERIFIED TODAY", size=48)
    # MIT card
    y = CONTENT_TOP + 20
    kk = ease_out(clamp01(c.lt / 0.2))
    oy = int((1 - kk) * 18)
    x1 = min(W - SAFE_X - 16, TEXT_RIGHT_LOWER)
    rr(c.draw, [SAFE_X + 16, y + oy, x1, y + oy + 110], 16,
       fill=mix(c.CARD, c.GREEN, 0.16), outline=c.GREEN, width=3)
    c.draw.text((SAFE_X + 40, y + oy + 30), "MIT LICENSE", font=font(40, 800), fill=c.GREEN)
    # stars card pops on thirty, then flashes on thousand / stars
    if c.lt >= c.w("thirty") - 0.02:
        k = c.p(c.w("thirty"), 0.25)
        oy = int((1 - ease_out(k)) * 18)
        accent = c.ACCENT if c.lt >= c.w("stars") - 0.02 else c.GOLD
        y2 = CONTENT_TOP + 160
        rr(c.draw, [SAFE_X + 16, y2 + oy, x1, y2 + oy + 130], 16,
           fill=mix(c.CARD, accent, 0.2), outline=accent, width=3)
        label = f"{STARS:,} STARS"
        if c.lt >= c.w("thousand") - 0.02 and c.lt < c.w("stars"):
            label = "39,000+"
        c.draw.text((SAFE_X + 40, y2 + oy + 28), label, font=font(42, 800), fill=accent)
        c.draw.text((SAFE_X + 40, y2 + oy + 82), "GitHub · live count", font=font(28, 600), fill=c.WHITE)
    if c.lt >= c.w("Trending") - 0.02:
        k = c.p(c.w("Trending"), 0.25)
        oy = int((1 - ease_out(k)) * 18)
        y3 = CONTENT_TOP + 320
        # pulse outline on "today"
        col = c.CYAN if c.lt < c.w("today") + 0.3 else mix(c.CYAN, c.WHITE, 0.3)
        if c.lt >= c.w("today") - 0.02:
            col = c.ACCENT
        rr(c.draw, [SAFE_X + 16, y3 + oy, x1, y3 + oy + 130], 16,
           fill=mix(c.CARD, col, 0.2), outline=col, width=3)
        c.draw.text((SAFE_X + 40, y3 + oy + 28), "+4,520 TODAY", font=font(40, 800), fill=col)
        c.draw.text((SAFE_X + 40, y3 + oy + 82), "GitHub Trending #3", font=font(28, 600), fill=c.WHITE)
    if c.lt >= c.w("today") - 0.02:
        c.chip("TRENDING NOW", W // 2, CONTENT_TOP + 480,
               c.ACCENT, c.p(c.w("today"), 0.22), size=32)
    # second "thousand" in "four thousand" — flash a chip
    # spoken: "...four thousand new stars." — second thousand is index #1
    tw = None
    try:
        tw = c.w("thousand", 1)
    except Exception:
        tw = None
    if tw is not None and c.lt >= tw - 0.02:
        c.chip("+4K STARS TODAY", W // 2, CONTENT_TOP + 480,
               c.GOLD, c.p(tw, 0.25), size=30)


def s_payoff(c):
    c.badge()
    c.title("REMEMBER ACROSS CHATS", size=44)
    for i, (word, lab, col) in enumerate([
        ("Retain", "1  RETAIN", c.CYAN),
        ("Recall", "2  RECALL", c.GOLD),
        ("Reflect", "3  REFLECT", c.GREEN),
    ]):
        t0 = c.w(word)
        if c.lt < t0:
            continue
        k = c.p(t0, 0.28)
        y = CONTENT_TOP + 40 + i * 130
        x1 = min(W - SAFE_X - 16, TEXT_RIGHT_LOWER if y > 960 else W - SAFE_X - 16)
        oy = int((1 - ease_out(k)) * 18)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 100], 16,
           fill=mix(c.CARD, col, 0.18), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 28), lab, font=font(42, 800), fill=col)
    if c.lt >= c.w("sessions") - 0.02:
        c.chip("AGENTS THAT REMEMBER", W // 2, CONTENT_TOP + 460,
               c.ACCENT, c.p(c.w("sessions"), 0.3), size=30)


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + 20 + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to a friend", CONTENT_TOP + 220, font(48, 800), c.WHITE)
    ctext(c.draw, "building AI agents", CONTENT_TOP + 290, font(44, 800), c.GOLD)
    if c.lt >= c.w("friend") - 0.02:
        c.chip("SEND TO A DEV", W // 2, CONTENT_TOP + 380,
               c.GOLD, c.p(c.w("friend"), 0.28), size=32)
    if c.lt >= c.w("agents") - 0.02:
        c.chip("vectorize-io/hindsight", W // 2, CONTENT_TOP + 470,
               c.CYAN, c.p(c.w("agents"), 0.3), size=28)
    if c.lt >= c.w("bytecodemedia") - 0.02:
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 560,
               c.MUTED, c.p(c.w("bytecodemedia"), 0.3), size=28)


SEGMENTS = [
    R.Segment(
        "hook",
        "Your AI agent forgets everything after every chat. This trending open-source repo fixes that.",
        s_hook,
        beats=["forgets", "everything", "chat", "trending", "open-source", "fixes"],
    ),
    R.Segment(
        "problem",
        "Between sessions, the agent starts from zero. No users, no lessons, no context.",
        s_problem,
        beats=["sessions", "zero", "users", "lessons", "context"],
    ),
    R.Segment(
        "what",
        "The repo is vectorize-io slash hindsight. The repo says: agent memory that learns, not just chat history.",
        s_what,
        beats=["vectorize-io", "hindsight", "says", "memory", "learns", "history"],
    ),
    R.Segment(
        "how",
        "It plugs into your agent loop with three calls. Retain stores. Recall searches. Reflect reasons.",
        s_how,
        beats=["plugs", "three", "Retain", "stores", "Recall", "Reflect"],
    ),
    R.Segment(
        "code",
        "Here's the Python from the README. Retain Alice works at Google. Recall what does Alice do.",
        s_code,
        beats=["Python", "README", "Retain", "Alice", "Google", "Recall"],
    ),
    R.Segment(
        "facts",
        "The repo says MIT license. Over thirty nine thousand GitHub stars. Trending today — four thousand new stars.",
        s_facts,
        beats=["MIT", "thirty", "stars", "Trending", "today", ("thousand", 1)],
    ),
    R.Segment(
        "payoff",
        "Agents that remember across sessions. Retain. Recall. Reflect.",
        s_payoff,
        beats=["Agents", "remember", "sessions", "Retain", "Recall", "Reflect"],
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
    title="Hindsight: open-source agent memory that learns",
    slot_note="Calendar V2 Day 3 slot 3 (18:00 PKT, 2026-09-28) · Facebook only · AI SLOT",
    badge="OPEN SOURCE · AI",
    theme_prefer=None,  # rotate away from obsidian_lime → charcoal_violet
    topic_type="ai_news",  # → outfit_ai (≠ inter_code last)
    font_prefer="outfit_ai",
    segments=SEGMENTS,
    cover_title="Agents That Remember",
    cover_topic_key="github",
    cover_subline="Hindsight · Agent Memory",
    seo_topic="AI agent memory open source Hindsight",
    caption_line1="AI agent memory that learns: Hindsight open source",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Send this to a friend building AI agents. Follow @bytecodemedia for daily AI + dev tips.",
    alt_text=(
        "Open-source spotlight: vectorize-io/hindsight — agent memory that learns. "
        "Problem: agents forget between sessions. Three ops from the README: retain, recall, reflect. "
        f"MIT license, {STARS:,} GitHub stars verified on build day."
    ),
    hook={
        "options": [
            {
                "formula": "RP",
                "spoken": "Your AI agent forgets everything after every chat. This trending open-source repo fixes that.",
                "screen": "AGENTS THAT REMEMBER",
                "score": 19,
            },
            {
                "formula": "SC",
                "spoken": "Most AI agents wipe their brain after every chat. This free GitHub repo stops that.",
                "screen": "STOP WIPING MEMORY",
                "score": 17,
            },
            {
                "formula": "NUM",
                "spoken": f"Thirty nine thousand stars for one idea: AI agents that actually learn.",
                "screen": "39K STARS · MEMORY",
                "score": 16,
            },
        ],
        "chosen": 0,
        "reason": (
            "Calendar draft RP hook matches on-screen AGENTS THAT REMEMBER; pain then open-source fix. "
            "SC is close but weaker without 'trending'. NUM leads with stars before the problem."
        ),
        "open_loop": "How does the repo fix forgetting? -> retain/recall/reflect + README snippet",
    },
    topic_score={"B": 4, "T": 5, "E": 4, "S": 5, "F": 5},  # 23/25
    sources=[
        f"https://github.com/vectorize-io/hindsight — {STARS:,} stars, MIT, description "
        f"'Hindsight: Agent Memory That Learns' (fetched 2026-09-28 PKT; assets/repo_meta.json).",
        f"https://github.com/trending?since=daily — #3 daily on 2026-09-28 with +{STARS_TODAY:,} stars today "
        "(VoiceStudio #1, paperclip #2, hindsight #3). No swap.",
        "README Quick Start Python client (retain/recall/reflect) — assets/readme_snippet.py verbatim; "
        "AST-checked for retain/recall/reflect calls (snippet cannot run without a local Hindsight server).",
        "https://hindsight.vectorize.io/ — docs claim agents forget between sessions; memory that learns.",
    ],
    stickers=[
        R.Sticker("FORGETS", seg="hook", at="forgets", x=W // 2, y=1280, angle=-8, fill=R.RED),
        R.Sticker("BLANK", seg="problem", at="zero", x=W // 2, y=1280, angle=6, fill=R.RED),
        R.Sticker("LEARNS", seg="what", at="learns", x=W // 2, y=1280, angle=-6, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("3 CALLS", seg="how", at="three", x=W // 2, y=1280, angle=5, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("README", seg="code", at="README", x=W // 2, y=1280, angle=-5, fill=R.CYAN),
        R.Sticker("MIT", seg="facts", at="MIT", x=W // 2, y=1280, angle=7, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("REMEMBER", seg="payoff", at="remember", x=W // 2, y=1280, angle=-7, fill=R.GOLD, color=(30, 22, 8)),
    ],
    dock=R.Dock(
        items=["Hook", "Problem", "Repo", "Loop", "Code", "Stars", "Payoff", "Send"],
        steps=["hook", "problem", "what", "how", "code", "facts", "payoff", "cta"],
    ),
    sfx_events=[
        ("what", "hindsight", "ding"),
        ("how", "Reflect", "ding"),
        ("code", "Retain", "typing"),
        ("facts", "stars", "ding"),
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
