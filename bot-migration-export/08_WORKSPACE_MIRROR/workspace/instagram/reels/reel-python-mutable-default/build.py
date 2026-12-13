#!/usr/bin/env python3
"""Python mutable default argument trap — Guess the output.
Calendar V2 Day 3 slot 2 (15:00 PKT, 2026-09-28) · Facebook only.
Built with pipeline/build_reel_v2.py. Snippets verified with CPython.
Run: /workspace/.venv-ig/bin/python build.py [--plan | --preview 0,1.5 | --safe-check]
"""
import ast
import math
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v2 as R  # noqa: E402
from build_reel_v2 import (  # noqa: E402
    W, SAFE_X, TITLE_Y, CONTENT_TOP, TEXT_BOTTOM, TEXT_RIGHT_LOWER, DOCK_TOP_LIMIT,
    ease_out, ease_back, clamp01, lerp, mix, font, mono, ts, rr, ctext,
)

FOLDER = Path(__file__).resolve().parent
if "templates" in FOLDER.parts:
    raise SystemExit("Copy this template into /workspace/instagram/reels/reel-<slug>/ first.")

# ---- verify demos on every build ----
def _run_py(script: Path) -> dict:
    r = subprocess.run(
        ["/workspace/.venv-ig/bin/python", str(script)],
        capture_output=True, text=True, check=True, timeout=5,
    )
    out = {}
    for line in r.stdout.strip().splitlines():
        k, v = line.split("=", 1)
        out[k.strip()] = ast.literal_eval(v.strip())
    (FOLDER / "assets" / (script.stem + "_output.txt")).write_text(r.stdout)
    return out

BROKEN = _run_py(FOLDER / "assets/broken.py")
assert BROKEN["call1"] == [1], BROKEN
assert BROKEN["call2"] == [1, 2], BROKEN
assert BROKEN["defaults"] == ([1, 2],), BROKEN

FIXED = _run_py(FOLDER / "assets/fixed.py")
assert FIXED["call1"] == [1], FIXED
assert FIXED["call2"] == [2], FIXED
assert FIXED["defaults"] == (None,), FIXED

CODE_TRAP = [
    "def add(item, items=[]):",
    "    items.append(item)",
    "    return items",
]
CODE_FIX = [
    "def add(item, items=None):",
    "    if items is None:",
    "        items = []",
    "    items.append(item)",
]

SEG_IDS = ["hook", "call1", "call2", "why", "fix", "payoff", "cta"]

TOK = re.compile(
    r'("[^"]*")|(def|return|append|None|if|is|items|item|add)'
    r'|(\.append)|(\(|\)|\[|\]|:|,|=)|(\d+)|(\s+)|(\w+)'
)


def code_card(c, lines, x, y, size, active=None, k_line=1.0, max_y=None):
    f = mono(size, 700)
    cw = f.getlength("M")
    lh = int(size * 1.75)
    pad = 22
    wmax = max(len(l) for l in lines) * cw
    if x is None:
        x = int((W - (wmax + pad * 2)) / 2)
    x1 = min(x + wmax + pad * 2, W - SAFE_X)
    y1 = y + lh * len(lines) + pad * 2 - (lh - size) // 2
    limit = max_y if max_y is not None else DOCK_TOP_LIMIT - 8
    if y1 > limit:
        y1 = limit
    rr(c.draw, [x, y, x1, y1], 22, fill=c.CARD, outline=mix(c.CARD, c.WHITE, 0.25), width=2)
    for d, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        c.draw.ellipse([x + 18 + d * 24, y - 26, x + 32 + d * 24, y - 12], fill=col)
    for i, line in enumerate(lines):
        ly = y + pad + i * lh
        if ly + size > limit - 12:
            break
        if active == i:
            rr(c.draw, [x + 8, ly - 8, x1 - 8, ly + size + 12], 10,
               fill=mix(c.CARD, c.ACCENT, 0.22 * k_line),
               outline=mix(c.CARD, c.ACCENT, 0.9 * k_line), width=2)
        cx = x + pad
        for m in TOK.finditer(line):
            s = m.group(0)
            col = (c.GOLD if m.group(1) else c.CYAN if m.group(2) else c.GREEN if m.group(3) else
                   mix(c.MUTED, c.WHITE, 0.3) if m.group(4) else c.RED if m.group(5) else c.WHITE)
            if not m.group(6):
                # highlight mutable default [] in red
                if "[]" in s or (s == "[]"):
                    col = c.RED
                if line.strip().endswith("items=[]:") and s in ("[", "]", "items", "="):
                    if s in ("[", "]") or (s == "=" and "items" in line):
                        col = c.RED
                c.draw.text((cx, ly), s, font=f, fill=col, features=["-liga", "-calt"])
            cx += cw * len(s)
        # strike / underline mutable default on the def line
        if "items=[]" in line.replace(" ", ""):
            # paint [] in red overlay
            prefix = "def add(item, items="
            px = x + pad + f.getlength(prefix)
            c.draw.text((px, ly), "[]", font=f, fill=c.RED, features=["-liga", "-calt"])
    return (x, y, x1, y1, lh, pad)


def result_chip(c, text, y, color, k=1.0, size=40):
    if k <= 0:
        return
    c.chip(text, W // 2, y, color, k=k, size=size,
           fill=mix(c.CARD, color, 0.22))


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: GUESS THE OUTPUT + trap code + mystery Call 2. Motion from t=0."""
    c.badge()
    c.title("GUESS THE OUTPUT", color=c.GOLD, size=56)
    bob = int(8 * math.sin(c.lt * 6.0))
    code_card(c, CODE_TRAP, None, CONTENT_TOP + 10 + bob, 32, active=0)
    # Call 1 preview already visible; Call 2 as ???
    if c.lt >= 0.0:
        result_chip(c, "call 1 → [1]", CONTENT_TOP + 280 + bob // 2, c.GREEN, k=1.0, size=34)
    mystery_k = 0.85 + 0.15 * math.sin(c.lt * 8.0)
    yy = CONTENT_TOP + 370 + bob // 2
    rr(c.draw, [SAFE_X + 80, yy, W - SAFE_X - 80, yy + 90], 18,
       fill=mix(c.CARD, c.RED, 0.18 * mystery_k), outline=c.RED, width=3)
    c.draw.text((SAFE_X + 120, yy + 24), "call 2 →  ???", font=font(40, 800), fill=c.RED)
    # appear exactly on "Guess" (no early -0.02) so sync onset matches the word
    if c.lt >= c.w("Guess"):
        c.chip("GUESS CALL 2", W // 2, min(CONTENT_TOP + 520, DOCK_TOP_LIMIT - 60),
               c.GOLD, c.p(c.w("Guess"), 0.22), size=34)


def s_call1(c):
    c.badge()
    c.title("CALL ONE", color=c.CYAN, size=56)
    code_card(c, ["add(1)"], None, CONTENT_TOP + 20, 40, active=0)
    if c.lt >= c.w("append"):
        c.chip("items.append(1)", W // 2, CONTENT_TOP + 200,
               c.CYAN, c.p(c.w("append"), 0.22), size=34)
    if c.lt >= c.w("returns"):
        result_chip(c, "→  [1]", CONTENT_TOP + 300, c.GREEN,
                    k=c.p(c.w("returns"), 0.25), size=52)
    if c.lt >= c.w("fine"):
        c.chip("LOOKS FINE", W // 2, CONTENT_TOP + 430,
               c.GREEN, c.p(c.w("fine"), 0.25), size=36,
               fill=mix(c.CARD, c.GREEN, 0.22))


def s_call2(c):
    c.badge()
    c.title("CALL TWO", color=c.RED, size=56)
    code_card(c, ["add(2)"], None, CONTENT_TOP + 10, 40, active=0)
    # expected vs actual
    if c.lt >= c.w("only"):
        c.chip("you passed 2", W // 2, CONTENT_TOP + 200,
               c.MUTED, c.p(c.w("only"), 0.22), size=32)
    if c.lt >= c.w("returns"):
        result_chip(c, "→  [1, 2]", CONTENT_TOP + 300, c.RED,
                    k=c.p(c.w("returns"), 0.25), size=52)
    if c.lt >= c.w("two") - 0.05 and c.lt >= c.w("returns"):
        # second "two" in "one and two" — use n=2 if available; chip on surprise
        pass
    if c.lt >= c.w("and"):
        c.chip("1 STUCK AROUND", W // 2, CONTENT_TOP + 430,
               c.GOLD, c.p(c.w("and"), 0.25), size=34,
               fill=mix(c.CARD, c.GOLD, 0.22))


def s_why(c):
    c.badge()
    c.title("ONE LIST, REUSED", color=c.ACCENT, size=52)
    rows = [
        ("defaults run ONCE at def", c.CYAN, "once"),
        ("same list object", c.RED, "Same"),
        ("reused every call", c.GOLD, "reused"),
        ("check defaults → ([1, 2],)", c.RED, "defaults"),
    ]
    y = CONTENT_TOP + 20
    for head, col, word in rows:
        t0 = c.w(word)
        if c.lt < t0:
            y += 110
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 24)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 92], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 26), head, font=font(32, 800), fill=col)
        y += 110


def s_fix(c):
    c.badge()
    c.title("FIX: default None", color=c.GREEN, size=52)
    act = None
    if c.lt >= c.w("None"):
        act = 0
    if c.lt >= c.w("new"):
        act = 2
    # highlight Fix beat: pulse border via active line 0 briefly at scene start word
    if c.lt < c.w("None") and c.lt >= c.w("Fix"):
        act = 0
    code_card(c, CODE_FIX, None, CONTENT_TOP + 10, 28, active=act)
    if c.lt >= c.w("Fix") and c.lt < c.w("None"):
        c.chip("SAFE DEFAULT", W // 2, CONTENT_TOP + 320,
               c.GOLD, c.p(c.w("Fix"), 0.22), size=34)
    if c.lt >= c.w("None"):
        c.chip("items=None", W // 2, CONTENT_TOP + 320,
               c.GREEN, c.p(c.w("None"), 0.22), size=34)
    if c.lt >= c.w("new"):
        c.chip("items = []  HERE", W // 2, CONTENT_TOP + 410,
               c.CYAN, c.p(c.w("new"), 0.22), size=32)
    if c.lt >= c.w("fresh"):
        result_chip(c, "call1 [1]  ·  call2 [2]", CONTENT_TOP + 500, c.GREEN,
                    k=c.p(c.w("fresh"), 0.25), size=34)


def s_payoff(c):
    c.badge()
    c.title("THE RULE", color=c.GOLD, size=58)
    rows = [
        ("never mutable defaults", c.RED, "never"),
        ("use None, then new list", c.GREEN, "None"),
        ("Ruff flags it: B006", c.CYAN, "Ruff"),
        ("fresh list every call", c.WHITE, "Fresh"),
    ]
    y = CONTENT_TOP + 40
    for head, col, word in rows:
        t0 = c.w(word)
        if c.lt < t0:
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 96], 16,
           fill=mix(c.CARD, col, 0.14), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 28), head, font=font(34, 800), fill=col)
        y += 110
    if c.lt >= c.w("flags"):
        c.chip("B006", W // 2, min(CONTENT_TOP + 520, DOCK_TOP_LIMIT - 70),
               c.CYAN, c.p(c.w("flags"), 0.22), size=40,
               fill=mix(c.CARD, c.CYAN, 0.25))


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + 20 + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to a Python friend", CONTENT_TOP + 220, font(46, 800), c.WHITE)
    ctext(c.draw, "before their next interview", CONTENT_TOP + 290, font(40, 800), c.GOLD)
    if c.lt >= c.w("friend") - 0.02:
        c.chip("PYTHON GOTCHA", W // 2, CONTENT_TOP + 400,
               c.CYAN, c.p(c.w("friend"), 0.3), size=32)
    if c.lt >= c.w("interview") - 0.02:
        c.chip("ASKED IN INTERVIEWS", W // 2, CONTENT_TOP + 490,
               c.GOLD, c.p(c.w("interview"), 0.3), size=30)
    if c.lt >= c.w("bytecodemedia") - 0.02:
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 580,
               c.MUTED, c.p(c.w("bytecodemedia"), 0.3), size=28)


SEGMENTS = [
    R.Segment(
        "hook",
        "This Python function remembers things it should forget. Guess what the second call prints.",
        s_hook,
        beats=["remembers", "forget", "Guess", "second"],
    ),
    R.Segment(
        "call1",
        "Call one. You append one. It returns one. Looks fine.",
        s_call1,
        beats=["Call", "append", "returns", "fine"],
    ),
    R.Segment(
        "call2",
        "Call two. You only append two. But it returns one and two.",
        s_call2,
        beats=["Call", "only", "returns", "and"],
    ),
    R.Segment(
        "why",
        "Defaults run once at def time. Same list, reused every call. Check defaults after both calls.",
        s_why,
        beats=["once", "Same", "reused", "Check", "defaults"],
    ),
    R.Segment(
        "fix",
        "Fix it. Default to None. Then if items is None, make a new list. Now each call starts fresh.",
        s_fix,
        beats=["Fix", "None", "new", "fresh"],
    ),
    R.Segment(
        "payoff",
        "Rule: never use a mutable default. Use None, then a new list. Ruff flags it. Fresh list every call.",
        s_payoff,
        beats=["never", "None", "Ruff", "flags", "Fresh"],
    ),
    R.Segment(
        "cta",
        "Send this to a Python friend before their next interview. Follow bytecodemedia.",
        s_cta,
        beats=["friend", "interview", "bytecodemedia"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="Python mutable default argument trap",
    slot_note="Calendar V2 Day 3 slot 2 (15:00 PKT, 2026-09-28) · Facebook only",
    badge="PYTHON GOTCHA",
    theme_prefer=None,
    topic_type="code",  # last font = inter_tight_code → picks inter_code
    font_prefer="inter_code",
    segments=SEGMENTS,
    cover_title="Python Mutable Default Trap",
    cover_topic_key="python",
    cover_subline="Guess the output · items=[]",
    seo_topic="Python mutable default argument",
    caption_line1="Python mutable default argument trap explained",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Send this to a Python friend. Follow @bytecodemedia for daily gotchas.",
    alt_text=(
        "Python gotcha: mutable default argument items=[] is shared across calls. "
        "add(1) then add(2) returns [1, 2]. Fix with items=None then create a new list. Ruff B006."
    ),
    hook={
        "options": [
            {
                "formula": "CG",
                "spoken": "This Python function remembers things it should forget. Guess what the second call prints.",
                "screen": "GUESS THE OUTPUT",
                "score": 19,
            },
            {
                "formula": "RF",
                "spoken": "You called add with two. It returned one and two. Same list. Same bug.",
                "screen": "SAME LIST, EVERY CALL",
                "score": 17,
            },
            {
                "formula": "MC",
                "spoken": "Stop putting empty lists in your function defaults. Python reuses them.",
                "screen": "STOP items=[] DEFAULTS",
                "score": 16,
            },
        ],
        "chosen": 0,
        "reason": (
            "CG + guess-the-output matches the slot type and draft hook; frame 0 shows the trap code and a mystery "
            "Call 2. RF spoils the answer; MC is clear but weaker curiosity."
        ),
        "open_loop": "What does Call 2 print? -> [1, 2] because defaults are evaluated once; fix with None",
    },
    topic_score={"B": 5, "T": 4, "E": 4, "S": 5, "F": 5},  # 23/25
    sources=[
        "Stack Overflow #1132941 'Least Astonishment' and the Mutable Default Argument (canonical): "
        "https://stackoverflow.com/questions/1132941/least-astonishment-and-the-mutable-default-argument",
        "Python docs — Function definitions (default parameter values evaluated once): "
        "https://docs.python.org/3/reference/compound_stmts.html#function-definitions",
        "Ruff B006 mutable-argument-default: "
        "https://docs.astral.sh/ruff/rules/mutable-argument-default/",
        "Box demos (CPython): assets/broken.py → call1=[1] call2=[1,2] defaults=([1,2],); "
        "assets/fixed.py → call1=[1] call2=[2] defaults=(None,). Outputs in assets/*_output.txt",
    ],
    stickers=[
        R.Sticker("REMEMBERS", seg="hook", at="remembers", x=W // 2, y=1280, angle=-7,
                  fill=R.GOLD, color=(30, 22, 8), until="second"),
        R.Sticker("LOOKS FINE", seg="call1", at="fine", x=W // 2, y=1280, angle=6, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("BUG", seg="call2", at="returns", x=W // 2, y=1280, angle=-8, fill=R.RED),
        R.Sticker("SHARED", seg="why", at="Same", x=W // 2, y=1280, angle=5, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("FIX", seg="fix", at="None", x=W // 2, y=1280, angle=-5, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("B006", seg="payoff", at="flags", x=W // 2, y=1280, angle=7, fill=R.CYAN),
    ],
    dock=R.Dock(
        items=["Guess", "Call1", "Call2", "Why", "Fix", "Rule", "Send"],
        steps=["hook", "call1", "call2", "why", "fix", "payoff", "cta"],
    ),
    sfx_events=[
        ("call2", "returns", "ding"),
        ("fix", "fresh", "ding"),
        ("call1", "Call", "typing"),
        ("why", "defaults", "ding"),
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
