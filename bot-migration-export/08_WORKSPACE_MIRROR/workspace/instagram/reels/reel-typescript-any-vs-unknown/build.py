#!/usr/bin/env python3
"""TypeScript any vs unknown — any = TS OFF.
Calendar V2 Day 3 slot 4 (21:30 PKT, 2026-09-28) · Facebook only.
Built with pipeline/build_reel_v2.py. Snippets verified with tsc + node.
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

TSC = str(FOLDER / "node_modules" / ".bin" / "tsc")
NODE = "node"


def _run_node(js: Path) -> str:
    r = subprocess.run([NODE, str(js)], capture_output=True, text=True, check=True, timeout=5)
    return r.stdout


# ---- verify demos on every build ----
any_out = _run_node(FOLDER / "assets/any_bug.js")
assert "result=NaN" in any_out, any_out
assert "typeof=number" in any_out, any_out
(FOLDER / "assets/any_bug_output.txt").write_text(any_out)

unk_out = _run_node(FOLDER / "assets/unknown_safe.js")
assert "caught=not a number" in unk_out, unk_out
assert "safe=true" in unk_out, unk_out
(FOLDER / "assets/unknown_safe_output.txt").write_text(unk_out)

rej = subprocess.run(
    [TSC, "--strict", "--target", "ES2020", "--module", "commonjs", "--noEmit",
     str(FOLDER / "assets/unknown_rejects.ts")],
    capture_output=True, text=True, timeout=30,
)
assert rej.returncode != 0, "unknown without narrowing must fail tsc"
assert "TS18046" in (rej.stdout + rej.stderr) or "unknown" in (rej.stdout + rej.stderr).lower(), rej
(FOLDER / "assets/unknown_rejects_tsc.txt").write_text(rej.stdout + rej.stderr)

CODE_ANY = [
    "function double(n: any) {",
    "  return n * 2;",
    "}",
    'double("oops")  // → NaN',
]
CODE_UNK = [
    "function double(n: unknown) {",
    '  if (typeof n !== "number")',
    "    throw new Error(...);",
    "  return n * 2;",
    "}",
]

SEG_IDS = ["hook", "anybug", "unknown", "why", "payoff", "cta"]

TOK = re.compile(
    r'("[^"]*")|(function|return|typeof|unknown|any|throw|new|Error|if|number)'
    r'|(\.Error)|(\(|\)|\{|\}|;|,|:|=>|\*|!==|=)|(\d+)|(\s+)|(\w+)'
)


def code_card(c, lines, x, y, size, active=None, k_line=1.0, max_y=None):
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
            col = (
                c.GOLD if m.group(1) else
                c.CYAN if m.group(2) else
                c.GREEN if m.group(3) else
                mix(c.MUTED, c.WHITE, 0.3) if m.group(4) else
                c.RED if m.group(5) else
                c.WHITE
            )
            # highlight any / unknown keywords
            if s == "any":
                col = c.RED
            elif s == "unknown":
                col = c.GREEN
            if not m.group(6):
                c.draw.text((cx, ly), s, font=f, fill=col, features=["-liga", "-calt"])
            cx += cw * len(s)
    return (x, y, x1, y1, lh, pad)


def result_chip(c, text, y, color, k=1.0, size=40):
    if k <= 0:
        return
    c.chip(text, W // 2, y, color, k=k, size=size, fill=mix(c.CARD, color, 0.22))


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: any = TS OFF + crossed ANY + motion."""
    c.badge()
    c.title("any = TS OFF", color=c.RED, size=58)
    bob = int(8 * math.sin(c.lt * 6.0))
    # big crossed-out ANY chip
    yy = CONTENT_TOP + 40 + bob
    rr(c.draw, [SAFE_X + 100, yy, W - SAFE_X - 100, yy + 120], 22,
       fill=mix(c.CARD, c.RED, 0.22), outline=c.RED, width=4)
    c.draw.text((SAFE_X + 180, yy + 30), ": any", font=font(56, 900), fill=c.RED)
    # strike through
    strike_k = min(1.0, c.lt * 2.5 + 0.35)  # starts drawing immediately
    x0, x1 = SAFE_X + 160, W - SAFE_X - 160
    c.draw.line([x0, yy + 60, x0 + int((x1 - x0) * strike_k), yy + 60],
                fill=c.GOLD, width=6)
    if c.lt >= c.w("turning"):
        c.chip("CHECKER OFF", W // 2, CONTENT_TOP + 220 + bob // 2,
               c.GOLD, c.p(c.w("turning"), 0.22), size=36)
    if c.lt >= c.w("TypeScript"):
        # second "TypeScript" in spoken line — use n=2 if available via ("TypeScript", 2)
        try:
            t0 = c.w(("TypeScript", 2))
        except Exception:
            t0 = c.w("TypeScript")
        if c.lt >= t0:
            c.chip("strict defaults matter", W // 2, CONTENT_TOP + 320,
                   c.CYAN, c.p(t0, 0.22), size=30)
    if c.lt >= c.w("off"):
        result_chip(c, "prefer unknown", CONTENT_TOP + 420, c.GREEN,
                    k=c.p(c.w("off"), 0.25), size=36)


def s_anybug(c):
    c.badge()
    c.title("any LETS IT THROUGH", color=c.RED, size=48)
    act = None
    if c.lt >= c.w("string"):
        act = 0
    if c.lt >= c.w("any"):
        act = 0  # highlight : any line on the spoken word
    if c.lt >= c.w("NaN"):
        act = 3
    code_card(c, CODE_ANY, None, CONTENT_TOP + 10, 28, active=act,
              k_line=1.0 if c.lt < c.w("any") else ease_out(clamp01((c.lt - c.w("any")) / 0.2 + 0.4)))
    # pulse sticker-like chip ON the word "any" so sync sees a visible change
    if c.lt >= c.w("any"):
        c.chip("typed: any", W // 2, CONTENT_TOP + 300,
               c.RED, c.p(c.w("any"), 0.18), size=34,
               fill=mix(c.CARD, c.RED, 0.28))
    if c.lt >= c.w("string") and c.lt < c.w("any"):
        c.chip('raw = "oops"', W // 2, CONTENT_TOP + 300,
               c.GOLD, c.p(c.w("string"), 0.22), size=32)
    if c.lt >= c.w("runtime"):
        c.chip("no compile error", W // 2, CONTENT_TOP + 410,
               c.MUTED, c.p(c.w("runtime"), 0.22), size=30)
    if c.lt >= c.w("NaN"):
        result_chip(c, "→  NaN", CONTENT_TOP + 500, c.RED,
                    k=c.p(c.w("NaN"), 0.25), size=52)


def s_unknown(c):
    c.badge()
    c.title("unknown FORCES NARROW", color=c.GREEN, size=46)
    act = None
    if c.lt >= c.w("unknown"):
        act = 0
    if c.lt >= c.w("typeof"):
        act = 1
    code_card(c, CODE_UNK, None, CONTENT_TOP + 5, 26, active=act)
    if c.lt >= c.w("blocks"):
        c.chip("tsc error TS18046", W // 2, CONTENT_TOP + 340,
               c.RED, c.p(c.w("blocks"), 0.22), size=30)
    if c.lt >= c.w("typeof"):
        c.chip('typeof n === "number"', W // 2, CONTENT_TOP + 430,
               c.CYAN, c.p(c.w("typeof"), 0.22), size=30)
    if c.lt >= c.w("narrow"):
        result_chip(c, "THEN use it", CONTENT_TOP + 520, c.GREEN,
                    k=c.p(c.w("narrow"), 0.25), size=36)


def s_why(c):
    c.badge()
    c.title("THE DIFFERENCE", color=c.ACCENT, size=52)
    rows = [
        ("any = checker OFF", c.RED, "any"),
        ("unknown = prove it first", c.GREEN, "unknown"),
        ("untrusted data → unknown", c.CYAN, "untrusted"),
        ("narrow, then use", c.GOLD, "narrow"),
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


def s_payoff(c):
    c.badge()
    c.title("THE RULE", color=c.GOLD, size=58)
    rows = [
        ("ban casual any", c.RED, "ban"),
        ("use unknown for APIs", c.GREEN, "unknown"),
        ("typeof / type guards", c.CYAN, "typeof"),
        ("strict catches more", c.WHITE, "strict"),
    ]
    y = CONTENT_TOP + 30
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


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + 20 + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to a TypeScript friend", CONTENT_TOP + 220, font(42, 800), c.WHITE)
    ctext(c.draw, "before their next code review", CONTENT_TOP + 290, font(36, 800), c.GOLD)
    if c.lt >= c.w("friend"):
        c.chip("any vs unknown", W // 2, CONTENT_TOP + 400,
               c.CYAN, c.p(c.w("friend"), 0.3), size=32)
    if c.lt >= c.w("review"):
        c.chip("SAVE FOR REVIEW", W // 2, CONTENT_TOP + 490,
               c.GOLD, c.p(c.w("review"), 0.3), size=30)
    if c.lt >= c.w("bytecodemedia"):
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 580,
               c.MUTED, c.p(c.w("bytecodemedia"), 0.3), size=28)


SEGMENTS = [
    R.Segment(
        "hook",
        "Writing any in TypeScript is like turning TypeScript off.",
        s_hook,
        beats=["any", "turning", "TypeScript", "off"],
    ),
    R.Segment(
        "anybug",
        "Pass a string into a function typed any. At runtime you get NaN. No compile error.",
        s_anybug,
        beats=["string", "any", "runtime", "NaN"],
    ),
    R.Segment(
        "unknown",
        "Change any to unknown. TypeScript blocks the multiply until you narrow with typeof.",
        s_unknown,
        beats=["unknown", "blocks", "narrow", "typeof"],
    ),
    R.Segment(
        "why",
        "any turns the checker off. unknown means prove it first. Use unknown for untrusted data, then narrow.",
        s_why,
        beats=["any", "unknown", "untrusted", "narrow"],
    ),
    R.Segment(
        "payoff",
        "Rule: ban casual any. Prefer unknown for APIs. Narrow with typeof or a type guard. Strict catches more.",
        s_payoff,
        beats=["ban", "unknown", "typeof", "strict"],
    ),
    R.Segment(
        "cta",
        "Send this to a TypeScript friend before their next code review. Follow bytecodemedia.",
        s_cta,
        beats=["friend", "review", "bytecodemedia"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="TypeScript any vs unknown",
    slot_note="Calendar V2 Day 3 slot 4 (21:30 PKT, 2026-09-28) · Facebook only",
    badge="TYPESCRIPT",
    theme_prefer=None,
    topic_type="mistakes",
    font_prefer="archivo_narrow_warning",
    segments=SEGMENTS,
    cover_title="TypeScript any vs unknown",
    cover_topic_key="typescript",
    cover_subline="any = TS OFF · prefer unknown",
    seo_topic="TypeScript any vs unknown",
    caption_line1="TypeScript any vs unknown: any turns the checker off",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Send this to a TypeScript friend. Follow @bytecodemedia for daily gotchas.",
    alt_text=(
        "TypeScript tip: any disables type checking and can let a string become NaN at runtime. "
        "unknown requires narrowing with typeof or a type guard before use. Prefer unknown for untrusted data."
    ),
    hook={
        "options": [
            {
                "formula": "SC",
                "spoken": "Writing any in TypeScript is like turning TypeScript off.",
                "screen": "any = TS OFF",
                "score": 19,
            },
            {
                "formula": "RF",
                "spoken": "This any let a string become NaN at runtime. No compile error.",
                "screen": "any → NaN",
                "score": 17,
            },
            {
                "formula": "MC",
                "spoken": "Stop typing any. It turns your TypeScript checker off.",
                "screen": "STOP TYPING any",
                "score": 16,
            },
        ],
        "chosen": 0,
        "reason": (
            "SC matches the calendar draft hook; on-screen any = TS OFF is ≤6 words and honest. "
            "RF spoils the demo; MC is clear but weaker curiosity."
        ),
        "open_loop": "Why is any like turning TS off? → shows NaN bug; unknown forces typeof narrowing",
    },
    topic_score={"B": 4, "T": 5, "E": 4, "S": 5, "F": 5},  # 23/25
    sources=[
        "Microsoft — Announcing TypeScript 7.0 (native Go compiler; strict true by default; "
        "Microsoft says typically 8x–12x faster full builds): "
        "https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/",
        "TypeScript Handbook — any vs unknown (unknown is the type-safe counterpart of any; "
        "must narrow before use): https://www.typescriptlang.org/docs/handbook/2/functions.html#unknown",
        "TypeScript Handbook — Narrowing (typeof type guards): "
        "https://www.typescriptlang.org/docs/handbook/2/narrowing.html",
        "Box demos (tsc 5.6.3 + node): assets/any_bug.ts → result=NaN; "
        "assets/unknown_safe.ts → caught=not a number; "
        "assets/unknown_rejects.ts → TS18046 'n' is of type 'unknown'. Outputs in assets/*_output.txt",
    ],
    stickers=[
        R.Sticker("TS OFF", seg="hook", at="off", x=W // 2, y=1280, angle=-7,
                  fill=R.RED, until="off"),
        R.Sticker("typed any", seg="anybug", at="any", x=W // 2, y=1280, angle=-6, fill=R.RED),
        R.Sticker("NaN", seg="anybug", at="NaN", x=W // 2, y=1280, angle=6, fill=R.RED),
        R.Sticker("NARROW", seg="unknown", at="narrow", x=W // 2, y=1280, angle=-6, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("PROVE IT", seg="why", at="unknown", x=W // 2, y=1280, angle=5, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("BAN any", seg="payoff", at="ban", x=W // 2, y=1280, angle=-5, fill=R.RED),
    ],
    dock=R.Dock(
        items=["OFF", "any", "unknwn", "Diff", "Rule", "Send"],
        steps=["hook", "anybug", "unknown", "why", "payoff", "cta"],
    ),
    sfx_events=[
        ("anybug", "NaN", "ding"),
        ("unknown", "typeof", "ding"),
        ("payoff", "ban", "ding"),
        ("anybug", "string", "typing"),
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
