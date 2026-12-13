#!/usr/bin/env python3
"""JS async/await inside forEach doesn't wait.
Calendar V2 Day 2 slot 2 (15:00 PKT, 2026-09-27) · Facebook only.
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

# ---- verify demos on every build ----
def _run_keep_alive(script: Path) -> str:
    """Run a sync-then-async script; keep Node alive 250ms so late logs flush."""
    code = script.read_text()
    wrapped = code + "\nsetTimeout(() => {}, 250);\n"
    r = subprocess.run(
        ["node", "-e", wrapped],
        capture_output=True, text=True, check=True, timeout=5,
    )
    return r.stdout

broken_out = _run_keep_alive(FOLDER / "assets/broken.js").strip().splitlines()
assert broken_out[0] == "start" and broken_out[1] == "done", broken_out
assert set(broken_out[2:]) == {"item 1", "item 2", "item 3"}, broken_out
(FOLDER / "assets/broken_output.txt").write_text("\n".join(broken_out) + "\n")

forof_out = subprocess.run(
    ["node", str(FOLDER / "assets/fix_forof.js")],
    capture_output=True, text=True, check=True, timeout=5,
).stdout.strip().splitlines()
assert forof_out == ["start", "item 1", "item 2", "item 3", "done"], forof_out
(FOLDER / "assets/fix_forof_output.txt").write_text("\n".join(forof_out) + "\n")

pall_out = subprocess.run(
    ["node", str(FOLDER / "assets/fix_promiseall.js")],
    capture_output=True, text=True, check=True, timeout=5,
).stdout.strip().splitlines()
assert pall_out[0] == "start" and pall_out[-1] == "done", pall_out
assert set(pall_out[1:-1]) == {"item 1", "item 2", "item 3"}, pall_out
(FOLDER / "assets/fix_promiseall_output.txt").write_text("\n".join(pall_out) + "\n")

CODE = (FOLDER / "assets/snippet.js").read_text().strip().splitlines()
assert "forEach" in CODE[0] and 'console.log("done")' in CODE[-1]

SEG_IDS = ["hook", "broken", "why", "forof", "promiseall", "payoff", "cta"]

TOK = re.compile(
    r'("[^"]*")|(async|await|forEach|Promise|console|const|for|of|map)'
    r'|(\.log|\.all)|(\(|\)|\{|\}|;|,|\.|=>|=)|(\d+)|(\s+)|(\w+)'
)


def code_card(c, lines, x, y, size, active=None, k_line=1.0, strike_done=False):
    f = mono(size, 700)
    cw = f.getlength("M")
    lh = int(size * 1.75)
    pad = 22
    wmax = max(len(l) for l in lines) * cw
    if x is None:
        x = int((W - (wmax + pad * 2)) / 2)
    x1 = min(x + wmax + pad * 2, W - SAFE_X)
    y1 = y + lh * len(lines) + pad * 2 - (lh - size) // 2
    # keep card above dock
    if y1 > DOCK_TOP_LIMIT - 8:
        y1 = DOCK_TOP_LIMIT - 8
    rr(c.draw, [x, y, x1, y1], 22, fill=c.CARD, outline=mix(c.CARD, c.WHITE, 0.25), width=2)
    for d, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        c.draw.ellipse([x + 18 + d * 24, y - 26, x + 32 + d * 24, y - 12], fill=col)
    for i, line in enumerate(lines):
        ly = y + pad + i * lh
        if ly + size > DOCK_TOP_LIMIT - 20:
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
                c.draw.text((cx, ly), s, font=f, fill=col, features=["-liga", "-calt"])
            cx += cw * len(s)
        if strike_done and "done" in line:
            # red strike through the done line
            tw = f.getlength(line)
            yy = ly + size // 2
            c.draw.line([(x + pad, yy), (x + pad + tw, yy)], fill=c.RED, width=5)
    return (x, y, x1, y1, lh, pad)


def log_panel(c, lines, y, k=1.0, highlight_done=False, title="CONSOLE"):
    """Terminal-style log panel showing print order."""
    if k <= 0:
        return y
    pad = 20
    lh = 48
    h = pad * 2 + 40 + lh * len(lines)
    x0, x1 = SAFE_X + 30, min(W - SAFE_X - 30, TEXT_RIGHT_LOWER + 40)
    oy = int((1 - ease_out(k)) * 20)
    rr(c.draw, [x0, y + oy, x1, y + oy + h], 18,
       fill=mix(c.CARD, (0, 0, 0), 0.35), outline=mix(c.CARD, c.WHITE, 0.3), width=2)
    c.draw.text((x0 + 22, y + oy + 12), title, font=font(26, 800), fill=c.MUTED)
    for i, line in enumerate(lines):
        ly = y + oy + 52 + i * lh
        col = c.RED if (highlight_done and "done" in line) else (c.GREEN if line.startswith("item") else c.WHITE)
        prefix = "> "
        c.draw.text((x0 + 22, ly), prefix + line, font=mono(30, 700), fill=col,
                    features=["-liga", "-calt"])
        if highlight_done and "done" in line:
            # underline done in red
            tw = mono(30, 700).getlength(prefix + line)
            c.draw.line([(x0 + 22, ly + 36), (x0 + 22 + tw, ly + 36)], fill=c.RED, width=3)
    return y + h


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: code + 'done' already logged + sticker claim. Motion from t=0."""
    c.badge()
    c.title("forEach IGNORES await", color=c.RED, size=52)
    bob = int(8 * math.sin(c.lt * 6.0))
    # code card fully visible
    code_card(c, CODE, None, CONTENT_TOP + 20 + bob, 28, active=3 if c.lt < 0.5 else None)
    # console showing done FIRST — already on frame 0
    log_y = CONTENT_TOP + 320 + bob // 2
    shown = ["done"]
    if c.lt >= c.w("single") - 0.05:
        shown = ["done", "item 1", "item 2", "item 3"]
    log_panel(c, shown, log_y, k=1.0, highlight_done=True, title="LOG ORDER")
    # pulse on "done" word
    if c.lt >= c.w("done") - 0.02:
        c.chip("done LOGS FIRST", W // 2, min(CONTENT_TOP + 620, DOCK_TOP_LIMIT - 60),
               c.RED, c.p(c.w("done"), 0.25), size=34, fill=mix(c.CARD, c.RED, 0.25))


def s_broken(c):
    c.badge()
    c.title("THE BROKEN LOOP", color=c.GOLD, size=54)
    code_card(c, CODE, None, CONTENT_TOP + 10, 30,
              active=0 if c.lt < c.w("done") else 3,
              k_line=1.0)
    # reveal log order on spoken words
    lines = []
    if c.lt >= c.w("done") - 0.02:
        lines.append("done")
    if c.lt >= c.w("before") - 0.02:
        lines += ["item 1", "item 2", "item 3"]
    if lines:
        log_panel(c, lines, CONTENT_TOP + 340, k=c.p(c.w("done"), 0.25),
                  highlight_done=True, title="REAL OUTPUT")
    if c.lt >= c.w("finished") - 0.02:
        c.chip("AWAITS NOT FINISHED", W // 2, min(CONTENT_TOP + 620, DOCK_TOP_LIMIT - 60),
               c.RED, c.p(c.w("finished"), 0.25), size=32)


def s_why(c):
    c.badge()
    c.title("WHY forEach FAILS", color=c.ACCENT, size=54)
    rows = [
        ("callback returns a Promise", c.CYAN, "callback"),
        ("forEach never awaits it", c.RED, "forEach"),
        ("loop finishes instantly", c.GOLD, "finishes"),
        ("'done' prints first", c.RED, "done"),
        ("items print later", c.MUTED, "later"),
    ]
    y = CONTENT_TOP + 30
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            y += 100
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 24)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 84], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 22), head, font=font(34, 800), fill=col)
        y += 100


def s_forof(c):
    c.badge()
    c.title("FIX 1: for…of", color=c.GREEN, size=56)
    lines = [
        "for (const n of items) {",
        "  await work(n);",
        "}",
        'console.log("done");',
    ]
    # Highlight for-line ON "for", await-line ON "await" (sync)
    act = None
    if c.lt >= c.w("await") - 0.05:
        act = 1
    elif c.lt >= c.w("for") - 0.05:
        act = 0
    code_card(c, lines, None, CONTENT_TOP + 10, 30, active=act)
    if c.lt >= c.w("for") - 0.02:
        c.chip("for…of", W // 2, CONTENT_TOP + 280,
               c.GREEN, c.p(c.w("for"), 0.22), size=34)
    # sequential log
    shown = []
    if c.lt >= c.w("waits") - 0.02:
        shown = ["item 1", "item 2", "item 3"]
    if c.lt >= c.w("then") - 0.02:
        shown = ["item 1", "item 2", "item 3", "done"]
    if shown:
        log_panel(c, shown, CONTENT_TOP + 380, k=0.9, highlight_done=False, title="SEQUENTIAL")
    if c.lt >= c.w("then") - 0.02:
        c.chip("done LAST ✓", W // 2, min(CONTENT_TOP + 620, DOCK_TOP_LIMIT - 60),
               c.GREEN, c.p(c.w("then"), 0.25), size=34, fill=mix(c.CARD, c.GREEN, 0.22))


def s_promiseall(c):
    c.badge()
    c.title("FIX 2: Promise.all", color=c.CYAN, size=54)
    lines = [
        "await Promise.all(",
        "  items.map(n => work(n))",
        ");",
        'console.log("done");',
    ]
    code_card(c, lines, None, CONTENT_TOP + 10, 28,
              active=0 if c.lt >= c.w("Promise") - 0.05 else None)
    if c.lt >= c.w("parallel") - 0.02:
        c.chip("ALL IN PARALLEL", W // 2, CONTENT_TOP + 320,
               c.CYAN, c.p(c.w("parallel"), 0.25), size=34)
    if c.lt >= c.w("waits") - 0.02:
        c.chip("WAITS FOR EVERY ONE", W // 2, CONTENT_TOP + 410,
               c.GOLD, c.p(c.w("waits"), 0.25), size=32)
    if c.lt >= c.w("then") - 0.02:
        # show done last
        log_panel(c, ["item 1", "item 2", "item 3", "done"], CONTENT_TOP + 480,
                  k=c.p(c.w("then"), 0.25), title="PARALLEL → done LAST")


def s_payoff(c):
    c.badge()
    c.title("THE RULE", color=c.GOLD, size=58)
    rows = [
        ("forEach + async = trap", c.RED, "forEach"),
        ("it never waits", c.GOLD, "never"),
        ("use for…of → sequential", c.GREEN, "for"),
        ("or Promise.all → parallel", c.CYAN, "Promise"),
        ("pick the order you need", c.WHITE, "order"),
    ]
    y = CONTENT_TOP + 40
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 88], 16,
           fill=mix(c.CARD, col, 0.14), outline=col, width=3)
        c.draw.text((SAFE_X + 44, y + oy + 24), head, font=font(34, 800), fill=col)
        y += 100


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + 20 + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to a friend", CONTENT_TOP + 220, font(50, 800), c.WHITE)
    ctext(c.draw, "who still awaits in forEach", CONTENT_TOP + 290, font(42, 800), c.GOLD)
    if c.lt >= c.w("friend") - 0.02:
        c.chip("SEND TO A JS DEV", W // 2, CONTENT_TOP + 400,
               c.CYAN, c.p(c.w("friend"), 0.3), size=32)
    if c.lt >= c.w("awaits") - 0.02:
        c.chip("STOP await IN forEach", W // 2, CONTENT_TOP + 490,
               c.RED, c.p(c.w("awaits"), 0.3), size=30)
    if c.lt >= c.w("forEach") - 0.02:
        c.chip("forEach TRAP", W // 2, CONTENT_TOP + 560,
               c.GOLD, c.p(c.w("forEach"), 0.25), size=34,
               fill=mix(c.CARD, c.GOLD, 0.22))
    if c.lt >= c.w("bytecodemedia") - 0.02:
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 640,
               c.MUTED, c.p(c.w("bytecodemedia"), 0.3), size=28)


SEGMENTS = [
    R.Segment(
        "hook",
        "This loop says it's done before a single await has finished.",
        s_hook,
        beats=["done", "single", "await", "finished"],
    ),
    R.Segment(
        "broken",
        "Watch the real log order. done prints before any item has finished.",
        s_broken,
        beats=["Watch", "done", "before", "item", "finished"],
    ),
    R.Segment(
        "why",
        "The callback returns a Promise, but forEach never awaits it, so the loop finishes and done prints later items.",
        s_why,
        beats=["callback", "forEach", "finishes", "done", "later"],
    ),
    R.Segment(
        "forof",
        "Fix one: for of with await. It waits for each item, then done.",
        s_forof,
        beats=["Fix", "for", "await", "waits", "then"],
    ),
    R.Segment(
        "promiseall",
        "Fix two: await Promise all with map. It runs in parallel, waits for every one, then done.",
        s_promiseall,
        beats=["Fix", "Promise", "parallel", "waits", "then"],
    ),
    R.Segment(
        "payoff",
        "Rule: forEach plus async is a trap. It never waits. Use for of, or Promise all. Pick the order you need.",
        s_payoff,
        beats=["forEach", "never", "for", "Promise", "order"],
    ),
    R.Segment(
        "cta",
        "Send this to a friend who still awaits inside forEach. Follow bytecodemedia.",
        s_cta,
        beats=["friend", "awaits", "forEach", "bytecodemedia"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="JS async/await inside forEach doesn't wait",
    slot_note="Calendar V2 Day 2 slot 2 (15:00 PKT, 2026-09-27) · Facebook only",
    badge="JS GOTCHA",
    theme_prefer=None,
    topic_type="code",  # → Inter Tight / Inter + JetBrains Mono; last was inter_code → inter_tight_code
    font_prefer=None,
    segments=SEGMENTS,
    cover_title="forEach Ignores await",
    cover_topic_key="javascript",
    cover_subline="async inside forEach trap",
    seo_topic="async await forEach trap",
    caption_line1="async await forEach trap explained",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Send this to a JS friend. Follow @bytecodemedia for daily dev tips.",
    alt_text=(
        "JavaScript gotcha: async await inside forEach does not wait — done logs before items. "
        "Fix with for...of for sequential awaits, or await Promise.all(items.map(...)) for parallel."
    ),
    hook={
        "options": [
            {
                "formula": "RF",
                "spoken": "This loop says it's done before a single await has finished.",
                "screen": "forEach IGNORES await",
                "score": 19,
            },
            {
                "formula": "MC",
                "spoken": "Stop awaiting inside forEach. It never waits for your promises.",
                "screen": "STOP await IN forEach",
                "score": 17,
            },
            {
                "formula": "CG",
                "spoken": "Guess the log order. Your forEach with await is lying to you.",
                "screen": "GUESS THE LOG ORDER",
                "score": 16,
            },
        ],
        "chosen": 0,
        "reason": (
            "RF shows the surprising result first (done before await finishes) and matches the on-screen claim "
            "'forEach IGNORES await'; MC is clear but less curiosity; CG is weaker without showing the result."
        ),
        "open_loop": "Why does done print first? -> forEach ignores returned promises; fixed with for...of / Promise.all",
    },
    topic_score={"B": 5, "T": 4, "E": 4, "S": 5, "F": 5},  # 23/25
    sources=[
        "Stack Overflow #37576685 'Using async/await with a forEach loop' (most-viewed JS async/forEach Q): "
        "https://stackoverflow.com/questions/37576685/using-async-await-with-a-foreach-loop",
        "MDN Array.prototype.forEach — callback return value is ignored: "
        "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/forEach",
        "MDN for...of + await; Promise.all: "
        "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of",
        "Box demos (Node v20): assets/broken.js → start/done/items; fix_forof.js → items then done; "
        "fix_promiseall.js → items then done. Outputs saved in assets/*_output.txt",
    ],
    stickers=[
        R.Sticker("IGNORES await", seg="hook", at="done", x=W // 2, y=1280, angle=-7,
                  fill=R.RED, until="finished"),
        R.Sticker("done FIRST", seg="broken", at="done", x=W // 2, y=1280, angle=6, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("NO AWAIT", seg="why", at="forEach", x=W // 2, y=1280, angle=-6, fill=R.RED),
        R.Sticker("SEQUENTIAL", seg="forof", at="waits", x=W // 2, y=1280, angle=5, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("PARALLEL", seg="promiseall", at="parallel", x=W // 2, y=1280, angle=-5, fill=R.CYAN),
        R.Sticker("THE RULE", seg="payoff", at="never", x=W // 2, y=1280, angle=7, fill=R.GOLD, color=(30, 22, 8)),
    ],
    dock=R.Dock(
        items=["Hook", "Broken", "Why", "for…of", "all()", "Rule", "Send"],
        steps=["hook", "broken", "why", "forof", "promiseall", "payoff", "cta"],
    ),
    sfx_events=[
        ("broken", "done", "ding"),
        ("forof", "then", "ding"),
        ("promiseall", "then", "ding"),
        ("broken", "Watch", "typing"),
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
