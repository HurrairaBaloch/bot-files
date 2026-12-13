#!/usr/bin/env python3
"""React stale-closure counter trap — stuck at 1.
Calendar V2 Day 4 slot 1 (11:00 PKT, 2026-09-29) · IG + FB.
Built with pipeline/build_reel_v2.py. Snippets verified in Node v20.
Run: /workspace/.venv-ig/bin/python build.py [--plan | --preview 0,1.5 | --safe-check]
"""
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
def _run_node(script: Path) -> dict:
    r = subprocess.run(
        ["node", str(script)],
        capture_output=True, text=True, check=True, timeout=5,
    )
    out = {}
    for line in r.stdout.strip().splitlines():
        if "=" not in line:
            continue
        k, v = line.split("=", 1)
        raw = v.strip()
        if raw in ("true", "false"):
            out[k.strip()] = raw == "true"
        else:
            out[k.strip()] = int(raw) if raw.lstrip("-").isdigit() else raw
    (FOLDER / "assets" / (script.stem + "_output.txt")).write_text(r.stdout)
    return out


BROKEN = _run_node(FOLDER / "assets/broken.js")
assert BROKEN["after1"] == 1 and BROKEN["after3"] == 1 and BROKEN["after5"] == 1, BROKEN
assert BROKEN["stuck"] is True, BROKEN

FIXED = _run_node(FOLDER / "assets/fixed.js")
assert FIXED["after1"] == 1 and FIXED["after3"] == 3 and FIXED["after5"] == 5, FIXED
assert FIXED["ok"] is True, FIXED

CODE_TRAP = [
    "useEffect(() => {",
    "  setInterval(() => {",
    "    setCount(count + 1)",
    "  }, 1000)",
    "}, [])",
]
CODE_FIX = [
    "useEffect(() => {",
    "  const id = setInterval(() => {",
    "    setCount(c => c + 1)",
    "  }, 1000)",
    "  return () => clearInterval(id)",
    "}, [])",
]

SEG_IDS = ["hook", "broken", "why", "fix", "rule", "cta"]

TOK = re.compile(
    r'("[^"]*")|(useEffect|setInterval|setCount|clearInterval|const|return|count)'
    r'|(\.log)|(\(|\)|\{|\}|;|,|\.|=>|=|\+|\[\])|(\d+)|(\s+)|(\w+)'
)


def code_card(c, lines, x, y, size, active=None, k_line=1.0, max_y=None, highlight_stale=False):
    f = mono(size, 700)
    cw = f.getlength("M")
    lh = int(size * 1.7)
    pad = 20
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
            rr(c.draw, [x + 8, ly - 6, x1 - 8, ly + size + 10], 10,
               fill=mix(c.CARD, c.ACCENT, 0.22 * k_line),
               outline=mix(c.CARD, c.ACCENT, 0.9 * k_line), width=2)
        cx = x + pad
        for m in TOK.finditer(line):
            s = m.group(0)
            col = (c.GOLD if m.group(1) else c.CYAN if m.group(2) else c.GREEN if m.group(3) else
                   mix(c.MUTED, c.WHITE, 0.3) if m.group(4) else c.RED if m.group(5) else c.WHITE)
            # paint stale count + 1 in red
            if highlight_stale and "count + 1" in line and s in ("count", "+", "1"):
                col = c.RED
            if highlight_stale and line.strip() == "}, [])" and s in ("[", "]", "(", ")"):
                col = c.GOLD
            if "c => c + 1" in line and s in ("c", "=>", "+"):
                col = c.GREEN
            if "clearInterval" in line and s == "clearInterval":
                col = c.GREEN
            if not m.group(6):
                c.draw.text((cx, ly), s, font=f, fill=col, features=["-liga", "-calt"])
            cx += cw * len(s)
    return (x, y, x1, y1, lh, pad)


def counter_chip(c, value, y, color, k=1.0, label="count"):
    if k <= 0:
        return
    # big counter display
    box_w = 420
    x0 = (W - box_w) // 2
    h = 110
    rr(c.draw, [x0, y, x0 + box_w, y + h], 20,
       fill=mix(c.CARD, color, 0.18), outline=color, width=3)
    c.draw.text((x0 + 28, y + 30), f"{label} = {value}", font=font(44, 800), fill=color)


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: STUCK AT 1 + trap code + counter=1 pulsing. Motion from t=0."""
    c.badge()
    c.title("STUCK AT 1", color=c.RED, size=64)
    bob = int(8 * math.sin(c.lt * 6.0))
    code_card(c, CODE_TRAP, None, CONTENT_TOP + 10 + bob, 28, active=2, highlight_stale=True)
    # counter stuck at 1 — always visible on frame 0
    counter_chip(c, 1, CONTENT_TOP + 360 + bob // 2, c.RED, k=1.0)
    # appear on "counter" (not early React) so sync onset matches
    if c.lt >= c.w("counter") and c.lt < c.w("second"):
        c.chip("SHOULD TICK UP", W // 2, min(CONTENT_TOP + 500, DOCK_TOP_LIMIT - 100),
               c.CYAN, c.p(c.w("counter"), 0.22), size=30)
    if c.lt >= c.w("second") and c.lt < c.w("stuck"):
        c.chip("EVERY SECOND", W // 2, min(CONTENT_TOP + 500, DOCK_TOP_LIMIT - 100),
               c.CYAN, c.p(c.w("second"), 0.22), size=32)
    if c.lt >= c.w("stuck"):
        c.chip("EVERY SECOND… STILL 1", W // 2, min(CONTENT_TOP + 500, DOCK_TOP_LIMIT - 100),
               c.GOLD, c.p(c.w("stuck"), 0.22), size=30)
    if c.lt >= c.w("one"):
        c.chip("STUCK AT ONE", W // 2, min(CONTENT_TOP + 590, DOCK_TOP_LIMIT - 60),
               c.RED, c.p(c.w("one"), 0.18), size=32)


def s_broken(c):
    c.badge()
    # title + code appear ON "trap" so scene-cut isn't the beat onset
    if c.lt >= c.w("trap"):
        kk = ease_out(clamp01((c.lt - c.w("trap")) / 0.2))
        c.title("THE TRAP", color=c.RED, size=56)
        code_card(c, CODE_TRAP, None, CONTENT_TOP + 10 + int((1 - kk) * 20), 28,
                  active=2, highlight_stale=True, k_line=kk)
    else:
        c.title("LOOK CLOSER", color=c.MUTED, size=52)
    if c.lt >= c.w("empty"):
        c.chip("deps = []", W // 2, CONTENT_TOP + 340,
               c.GOLD, c.p(c.w("empty"), 0.22), size=34)
    if c.lt >= c.w("interval"):
        c.chip("setInterval every 1s", W // 2, CONTENT_TOP + 430,
               c.CYAN, c.p(c.w("interval"), 0.22), size=32)
    if c.lt >= c.w("one"):
        counter_chip(c, 1, CONTENT_TOP + 520, c.RED, k=c.p(c.w("one"), 0.25))


def s_why(c):
    c.badge()
    c.title("STALE CLOSURE", color=c.ACCENT, size=52)
    rows = [
        ("effect closed over count", c.CYAN, "closed"),
        ("count was 0 on mount", c.GOLD, "zero"),
        ("every tick: setCount(0+1)", c.RED, "tick"),
        ("always writes 1 — stuck", c.RED, "writes"),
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
    c.title("THE FIX", color=c.GREEN, size=56)
    act = None
    if c.lt >= c.w("functional"):
        act = 2
    if c.lt >= c.w("cleanup"):
        act = 4
    code_card(c, CODE_FIX, None, CONTENT_TOP + 10, 26, active=act)
    if c.lt >= c.w("functional"):
        c.chip("setCount(c => c + 1)", W // 2, CONTENT_TOP + 380,
               c.GREEN, c.p(c.w("functional"), 0.22), size=32)
    if c.lt >= c.w("cleanup"):
        c.chip("clearInterval on unmount", W // 2, CONTENT_TOP + 470,
               c.CYAN, c.p(c.w("cleanup"), 0.22), size=30)
    if c.lt >= c.w("counts"):
        counter_chip(c, "1 → 2 → 3", CONTENT_TOP + 560, c.GREEN, k=c.p(c.w("counts"), 0.25))


def s_rule(c):
    c.badge()
    c.title("THE RULE", color=c.GOLD, size=52)
    rows = [
        ("never read state in intervals", c.RED, "never"),
        ("state from a closure is stale", c.GOLD, "state"),
        ("intervals keep the old value", c.RED, "interval"),
        ("use functional setState", c.GREEN, "functional"),
        ("deps + clearInterval cleanup", c.CYAN, "cleanup"),
        ("asked in React interviews", c.GOLD, "interviews"),
    ]
    y = CONTENT_TOP + 10
    for head, col, word in rows:
        t0 = c.w(word)
        if c.lt < t0:
            y += 88
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 18)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        row_h = 78
        if y + oy + row_h > DOCK_TOP_LIMIT - 8:
            break
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + row_h], 14,
           fill=mix(c.CARD, col, 0.14), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 22), head, font=font(28, 800), fill=col)
        y += 88


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + 20 + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to a React friend", CONTENT_TOP + 220, font(44, 800), c.WHITE)
    ctext(c.draw, "before their next interview", CONTENT_TOP + 290, font(40, 800), c.GOLD)
    if c.lt >= c.w("friend") - 0.02:
        c.chip("REACT GOTCHA", W // 2, CONTENT_TOP + 400,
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
        "This React counter should go up every second. It gets stuck at one.",
        s_hook,
        beats=["counter", "second", "stuck"],
    ),
    R.Segment(
        "broken",
        "Here's the trap. Empty dependency array. An interval that reads count. It stays at one.",
        s_broken,
        beats=["trap", "empty", "interval", "one"],
    ),
    R.Segment(
        "why",
        "Why? The effect closed over count. It was zero on mount. Every tick writes one. Stuck.",
        s_why,
        beats=["closed", "zero", "tick", "writes"],
    ),
    R.Segment(
        "fix",
        "Fix it. Use a functional update. Add cleanup with clearInterval. Now it counts up.",
        s_fix,
        beats=["Fix", "functional", "cleanup", "counts"],
    ),
    R.Segment(
        "rule",
        "Rule: never read state inside an interval. Use functional setState. Cleanup. Asked in interviews.",
        s_rule,
        beats=["never", "state", "interval", "functional", "cleanup", "interviews"],
    ),
    R.Segment(
        "cta",
        "Send this to a React friend before their next interview. Follow bytecodemedia.",
        s_cta,
        beats=["friend", "interview", "bytecodemedia"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="React stale closure counter stuck at 1",
    slot_note="Calendar V2 Day 4 slot 1 (11:00 PKT, 2026-09-29) · IG + FB",
    badge="REACT INTERVIEW",
    theme_prefer=None,
    topic_type="code",
    font_prefer=None,  # rotate away from last (archivo_narrow_warning / inter_code)
    segments=SEGMENTS,
    cover_title="React Stale Closure Trap",
    cover_topic_key="react",
    cover_subline="Counter stuck at 1 · setInterval",
    seo_topic="React stale closure setInterval useEffect",
    caption_line1="React stale closure: why your counter is stuck at 1",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Send this to a React friend. Follow @bytecodemedia for daily gotchas.",
    alt_text=(
        "React interview trap: useEffect with setInterval and setCount(count + 1) and empty deps "
        "closes over count=0 so the counter stays at 1. Fix with functional update setCount(c => c + 1) "
        "and clearInterval cleanup."
    ),
    hook={
        "options": [
            {
                "formula": "CG",
                "spoken": "This React counter should go up every second. It gets stuck at one.",
                "screen": "STUCK AT 1",
                "score": 20,
            },
            {
                "formula": "RF",
                "spoken": "Your setInterval counter is stuck at one. React closed over the old count.",
                "screen": "CLOSED OVER ZERO",
                "score": 17,
            },
            {
                "formula": "MC",
                "spoken": "Stop putting count plus one inside setInterval. Use the functional updater.",
                "screen": "USE c => c + 1",
                "score": 15,
            },
        ],
        "chosen": 0,
        "reason": (
            "CG matches the calendar draft hook word-for-word; frame 0 shows STUCK AT 1 + trap code + counter=1. "
            "RF spoils the why; MC is prescription-first and weaker curiosity."
        ),
        "open_loop": "Why stuck at 1? → effect closed over count=0; fix with setCount(c => c + 1) + clearInterval",
    },
    topic_score={"B": 5, "T": 4, "E": 4, "S": 5, "F": 5},  # 23/25 locked
    sources=[
        "react.dev — You Might Not Need an Effect: "
        "https://react.dev/learn/you-might-not-need-an-effect",
        "react.dev — useState updater function (functional updates): "
        "https://react.dev/reference/react/useState#updating-state-based-on-the-previous-state",
        "Stack Overflow — State not updating when using React state hook within setInterval: "
        "https://stackoverflow.com/questions/53024496/state-not-updating-when-using-react-state-hook-within-setinterval",
        "Box demos (Node): assets/broken.js → after1=1 after3=1 after5=1 stuck=true; "
        "assets/fixed.js → after1=1 after3=3 after5=5 ok=true. Outputs in assets/*_output.txt",
    ],
    stickers=[
        R.Sticker("STUCK", seg="hook", at="stuck", x=W // 2, y=1280, angle=-7,
                  fill=R.RED),
        R.Sticker("EMPTY []", seg="broken", at="empty", x=W // 2, y=1280, angle=6,
                  fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("CLOSED", seg="why", at="closed", x=W // 2, y=1280, angle=-8, fill=R.RED),
        R.Sticker("FIX", seg="fix", at="functional", x=W // 2, y=1280, angle=-5,
                  fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("RULE", seg="rule", at="never", x=W // 2, y=1280, angle=7, fill=R.GOLD, color=(30, 22, 8)),
    ],
    dock=R.Dock(
        items=["Hook", "Trap", "Why", "Fix", "Rule", "Send"],
        steps=["hook", "broken", "why", "fix", "rule", "cta"],
    ),
    sfx_events=[
        ("hook", "stuck", "ding"),
        ("broken", "one", "ding"),
        ("why", "writes", "ding"),
        ("fix", "counts", "ding"),
        ("broken", "trap", "typing"),
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
