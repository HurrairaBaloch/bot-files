#!/usr/bin/env python3
"""NestJS race: check-then-act — the order that got charged twice.
Calendar V2 Day 1 slot 3 (21:30 PKT, 2026-09-26) · FB only.
Built with pipeline/build_reel_v2.py. Race demo verified: node assets/race_demo.js → buggy=2 atomic=1.
Run: /workspace/.venv-ig/bin/python build.py [--plan | --preview 0,1.5 | --safe-check]
"""
import json
import math
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v2 as R  # noqa: E402
from build_reel_v2 import (  # noqa: E402
    W, SAFE_X, TITLE_Y, CONTENT_TOP, TEXT_BOTTOM, TEXT_RIGHT_LOWER,
    ease_out, ease_back, clamp01, lerp, mix, font, mono, ts, rr, ctext,
)

FOLDER = Path(__file__).resolve().parent

# ---- verify demo + snippets on every build ----
BUGGY = (FOLDER / "assets/buggy_snippet.txt").read_text().strip().splitlines()
FIX_SQL = (FOLDER / "assets/fix_sql.txt").read_text().strip().splitlines()
FIX_PRISMA = (FOLDER / "assets/fix_prisma.txt").read_text().strip().splitlines()
assert "await findById" in BUGGY[0] and "charge" in BUGGY[2]
assert any("UPDATE orders" in ln for ln in FIX_SQL)
assert any("updateMany" in ln for ln in FIX_PRISMA)

_demo = subprocess.run(
    ["node", str(FOLDER / "assets/race_demo.js")],
    capture_output=True, text=True, check=True,
)
assert "ASSERT_OK buggy=2 atomic=1" in _demo.stdout, _demo.stdout
_demo_json = json.loads(_demo.stdout.split("ASSERT_OK")[0].strip())
assert _demo_json["buggy"]["chargeCount"] == 2
assert _demo_json["atomic"]["chargeCount"] == 1
(FOLDER / "assets/race_demo_output.txt").write_text(_demo.stdout)

SEG_IDS = ["hook", "logs", "both", "why", "gap", "fix", "win", "idem", "payoff", "cta"]


# ---------- helpers ----------
def code_block(c, lines, y, size=28, active=None, max_w=None):
    """Monospace code card. Returns bottom y."""
    f = mono(size, 600)
    cw = f.getlength("M")
    lh = int(size * 1.55)
    pad = 22
    content_w = max((len(ln) for ln in lines), default=1) * cw
    box_w = min(max_w or (W - 2 * SAFE_X), content_w + pad * 2 + 20)
    x0 = (W - box_w) // 2
    x1 = x0 + box_w
    y1 = y + pad * 2 + lh * len(lines)
    rr(c.draw, [x0, y, x1, y1], 22, fill=c.CARD, outline=mix(c.CARD, c.WHITE, 0.22), width=2)
    for d, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        c.draw.ellipse([x0 + 18 + d * 22, y + 10, x0 + 32 + d * 22, y + 24], fill=col)
    for i, ln in enumerate(lines):
        ly = y + pad + 18 + i * lh
        if active == i:
            rr(c.draw, [x0 + 8, ly - 4, x1 - 8, ly + size + 8], 10,
               fill=mix(c.CARD, c.RED if "charge" in ln or "race" in ln else c.ACCENT, 0.22),
               outline=mix(c.CARD, c.RED if "charge" in ln else c.ACCENT, 0.85), width=2)
        # simple token color
        cx = x0 + pad
        # clamp line to box
        shown = ln
        while f.getlength(shown) > box_w - pad * 2 and len(shown) > 4:
            shown = shown[:-1]
        col = c.WHITE
        if ln.strip().startswith("--") or ln.strip().startswith("//"):
            col = c.MUTED
        elif any(k in ln for k in ("UPDATE", "SET", "WHERE", "AND", "const", "await", "if", "return")):
            col = c.CYAN
        if "pending" in ln or "processing" in ln:
            # draw then overpaint keyword? keep simple
            col = c.GOLD if "pending" in ln or "processing" in ln else col
        if "charge" in ln.lower() or "race" in ln.lower():
            col = c.RED
        if "updateMany" in ln or "count" in ln:
            col = c.GREEN
        c.draw.text((cx, ly), shown, font=f, fill=col, features=["-liga", "-calt"])
    return y1


def req_row(c, label, ts_str, y, k=1.0, col=None, flash=0.0):
    if k <= 0:
        return
    col = col or c.ACCENT
    oy = int((1 - ease_out(k)) * 28)
    x0, x1 = SAFE_X + 10, W - SAFE_X - 10
    # keep right edge clear of lower action column when y > 960
    if y + oy > 960:
        x1 = min(x1, TEXT_RIGHT_LOWER)
    rr(c.draw, [x0, y + oy, x1, y + oy + 110], 20,
       fill=mix(c.CARD, col, 0.12 + 0.25 * flash), outline=col, width=3 + int(2 * flash))
    c.draw.text((x0 + 28, y + oy + 18), label, font=mono(34, 700), fill=col)
    c.draw.text((x0 + 28, y + oy + 62), f"POST /pay   {ts_str}", font=mono(26, 600), fill=c.MUTED)


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: CHARGED TWICE + two request lines already visible; gentle bob = motion."""
    c.badge()
    c.title("CHARGED TWICE", color=c.RED, size=64)
    # motion from frame 0
    bob = int(8 * math.sin(c.lt * 5.5))
    flash1 = 0.35 + 0.25 * abs(math.sin(c.lt * 6))
    flash2 = 0.35 + 0.25 * abs(math.sin(c.lt * 6 + 1.2))
    req_row(c, "r1-88c2", "27.410", CONTENT_TOP + 20 + bob, 1.0, c.CYAN, flash1)
    req_row(c, "r2-88c9", "27.418", CONTENT_TOP + 160 + bob, 1.0, c.GOLD, flash2)
    if c.lt >= c.w("Eight") - 0.02:
        k = clamp01((c.lt - c.w("Eight") + 0.02) / 0.25)
        c.chip("8 ms APART", W // 2, CONTENT_TOP + 320, c.GOLD, k, size=36)
    if c.lt >= c.w("charged") - 0.02:
        k = clamp01((c.lt - c.w("charged") + 0.02) / 0.25)
        c.chip("2× CHARGE", W // 2, CONTENT_TOP + 420, c.RED, k, size=40,
               fill=mix(c.CARD, c.RED, 0.28))


def s_logs(c):
    c.badge()
    c.title("THE REQUEST LOG", color=c.ACCENT, size=56)
    if c.lt >= c.w("NestJS") - 0.02:
        c.chip("NestJS + Prisma", W // 2, CONTENT_TOP - 20, c.ACCENT, c.p(c.w("NestJS"), 0.25), size=32)
    k1 = c.p(0.0, 0.3)
    req_row(c, "r1-88c2", "14:22:27.410", CONTENT_TOP + 50, k1, c.CYAN)
    if c.lt >= c.w("one") - 0.02:
        c.chip("r1 @ .410", W // 2 - 220, CONTENT_TOP + 190, c.CYAN, c.p(c.w("one"), 0.25), size=30)
    if c.lt >= c.w("ten") - 0.02:
        c.chip("27.410", W // 2 + 200, CONTENT_TOP + 190, c.CYAN, c.p(c.w("ten"), 0.25), size=34)
    k2 = 0.0
    if c.lt >= c.w("two") - 0.02:
        k2 = clamp01((c.lt - c.w("two") + 0.02) / 0.28)
    req_row(c, "r2-88c9", "14:22:27.418", CONTENT_TOP + 280, k2, c.GOLD)
    if c.lt >= c.w("milliseconds") - 0.02:
        c.chip("Δ 8 ms", W // 2, CONTENT_TOP + 450, c.GOLD, c.p(c.w("milliseconds"), 0.3), size=42)


def s_both(c):
    c.badge()
    c.title("BOTH READ PENDING", color=c.GOLD, size=54)
    # two parallel status chips
    if c.lt >= c.w("Both") - 0.02:
        k = clamp01((c.lt - c.w("Both") + 0.02) / 0.3)
        c.chip("r1 → pending", W // 2 - 200, CONTENT_TOP + 80, c.CYAN, k, size=34)
        c.chip("r2 → pending", W // 2 + 200, CONTENT_TOP + 80, c.GOLD, k, size=34)
    if c.lt >= c.w("charge") - 0.02:
        k = clamp01((c.lt - c.w("charge") + 0.02) / 0.3)
        c.chip("r1 charge()", W // 2 - 200, CONTENT_TOP + 220, c.RED, k, size=34)
        c.chip("r2 charge()", W // 2 + 200, CONTENT_TOP + 220, c.RED, k, size=34)
    if c.lt >= c.w("IDs") - 0.02:
        k = clamp01((c.lt - c.w("IDs") + 0.02) / 0.3)
        c.chip("ch_7f0a3c", W // 2 - 200, CONTENT_TOP + 360, c.RED, k, size=30)
        c.chip("ch_7f0a41", W // 2 + 200, CONTENT_TOP + 360, c.RED, k, size=30)
    if c.lt >= c.w("order") - 0.02:
        c.chip("1 ORDER · 2 CHARGES", W // 2, CONTENT_TOP + 500, c.RED,
               c.p(c.w("order"), 0.3), size=36, fill=mix(c.CARD, c.RED, 0.25))


def s_why(c):
    c.badge()
    c.title("LOOKS SAFE. ISN'T.", color=c.RED, size=56)
    k = c.p(0.0, 0.35)
    oy = int((1 - k) * 40)
    active = None
    if c.lt >= c.w("Await") - 0.05:
        active = 0
    if c.lt >= c.w("if") - 0.05:
        active = 1
    if c.lt >= c.w("pending") - 0.05:
        active = 1  # highlight the if-pending line
    if c.lt >= c.w("snapshot") - 0.05:
        active = 2
    code_block(c, BUGGY, CONTENT_TOP + 10 + oy, size=30, active=active)
    if c.lt >= c.w("safe") - 0.02:
        c.chip("LOOKS SAFE", W // 2, CONTENT_TOP + 300, c.GOLD, c.p(c.w("safe"), 0.25), size=34)
    if c.lt >= c.w("Await") - 0.02:
        c.chip("await findById", W // 2, CONTENT_TOP + 300, c.CYAN, c.p(c.w("Await"), 0.25), size=34)
    if c.lt >= c.w("pending") - 0.02:
        c.chip("if status === pending", W // 2, CONTENT_TOP + 300, c.GOLD, c.p(c.w("pending"), 0.25), size=32)
    if c.lt >= c.w("snapshot") - 0.02:
        c.chip("SNAPSHOT, NOT A LOCK", W // 2, CONTENT_TOP + 400, c.RED,
               c.p(c.w("snapshot"), 0.3), size=34)


def s_gap(c):
    c.badge()
    c.title("THE ASYNC GAP", color=c.GOLD, size=58)
    # timeline: check → gap → write
    y = CONTENT_TOP + 40
    steps = [
        ("1. CHECK", "status === pending", c.CYAN, "check"),
        ("2. GAP", "await … other request", c.GOLD, "slipped"),
        ("3. WRITE", "charge() twice", c.RED, "act"),
    ]
    # map words that exist in this segment
    word_for = {"check": "Between", "slipped": "slipped", "act": "act"}
    for i, (head, sub, col, key) in enumerate(steps):
        w = word_for[key]
        t0 = c.w(w) - 0.05
        if c.lt < t0 and i > 0:
            # first always from start
            if i == 0:
                t0 = 0.0
            else:
                continue
        if i == 0:
            t0 = 0.0
        k = ease_out(clamp01((c.lt - t0) / 0.3))
        oy = int((1 - k) * 24)
        x0, x1 = SAFE_X + 20, min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [x0, y + oy, x1, y + oy + 130], 22, fill=mix(c.CARD, col, 0.14), outline=col, width=3)
        c.draw.text((x0 + 28, y + oy + 22), head, font=font(40, 800), fill=col)
        c.draw.text((x0 + 28, y + oy + 78), sub, font=font(30, 600), fill=c.MUTED)
        y += 155
    if c.lt >= c.w("act") - 0.02:
        c.chip("CHECK-THEN-ACT", W // 2, min(y + 20, TEXT_BOTTOM - 80), c.RED,
               c.p(c.w("act"), 0.3), size=36)


def s_fix(c):
    c.badge()
    c.title("ONE ATOMIC STEP", color=c.GREEN, size=56)
    oy = int((1 - c.p(0.0, 0.3)) * 30)
    active = None
    if c.lt >= c.w("Update") - 0.05:
        active = 0
    if c.lt >= c.w("pending") - 0.05:
        active = 3  # AND status = pending line index
    code_block(c, FIX_SQL, CONTENT_TOP + 40 + oy, size=28, active=active)
    if c.lt >= c.w("check") - 0.02:
        c.chip("CHECK + WRITE", W // 2, CONTENT_TOP - 10, c.CYAN, c.p(c.w("check"), 0.25), size=34)
    if c.lt >= c.w("atomic") - 0.02:
        c.chip("CHECK + WRITE = 1 QUERY", W // 2, CONTENT_TOP + 400, c.GREEN,
               c.p(c.w("atomic"), 0.3), size=32)


def s_win(c):
    c.badge()
    c.title("COUNT === 1 WINS", color=c.GREEN, size=56)
    oy = int((1 - c.p(0.0, 0.3)) * 24)
    active = 0 if c.lt >= c.w("updateMany") - 0.05 else None
    if c.lt >= c.w("Count") - 0.05:
        active = 4  # if (r.count !== 1)
    code_block(c, FIX_PRISMA, CONTENT_TOP + 40 + oy, size=26, active=active)
    if c.lt >= c.w("updateMany") - 0.02:
        c.chip("prisma.updateMany", W // 2, CONTENT_TOP - 10, c.GREEN, c.p(c.w("updateMany"), 0.25), size=32)
    if c.lt >= c.w("Count") - 0.02:
        c.chip("count === 1 → charge", W // 2 - 10, CONTENT_TOP + 400, c.GREEN,
               c.p(c.w("Count"), 0.3), size=32)
    if c.lt >= c.w("Zero") - 0.02:
        c.chip("count === 0 → abort", W // 2 - 10, CONTENT_TOP + 490, c.RED,
               c.p(c.w("Zero"), 0.3), size=32)
    if c.lt >= c.w("select") - 0.02:
        c.chip("OR: SELECT … FOR UPDATE", W // 2, CONTENT_TOP + 580, c.CYAN,
               c.p(c.w("select"), 0.3), size=30)


def s_idem(c):
    c.badge()
    c.title("ALSO: IDEMPOTENCY KEY", color=c.ACCENT, size=48)
    k = c.p(0.0, 0.35)
    c.icon("key", ((W - 140) // 2, CONTENT_TOP + 40 + int((1 - k) * 20)), 140, c.GOLD, alpha=k)
    if c.lt >= c.w("idempotency") - 0.02:
        c.chip("Idempotency-Key: ord_20394", W // 2, CONTENT_TOP + 260,
               c.GOLD, c.p(c.w("idempotency"), 0.3), size=32)
    if c.lt >= c.w("provider") - 0.02:
        c.chip("RETRY ≠ SECOND CHARGE", W // 2, CONTENT_TOP + 380,
               c.GREEN, c.p(c.w("provider"), 0.3), size=34)


def s_payoff(c):
    c.badge()
    c.title("THE RULE", color=c.GOLD, size=60)
    y = CONTENT_TOP + 60
    items = [
        ("Every", "Every if-check", c.WHITE, 52),
        ("await", "before an await", c.CYAN, 52),
        ("race", "is a RACE", c.RED, 64),
        ("happen", "waiting to happen.", c.GOLD, 52),
    ]
    for word, label, col, sz in items:
        t0 = 0.0 if word == "Every" else (c.w(word) - 0.04)
        if c.lt >= t0:
            k = ease_out(clamp01((c.lt - t0) / 0.28))
            oy = int((1 - k) * 20)
            ctext(c.draw, label, y + oy, font(sz, 800), mix(c.BG, col, k))
            if word == "race" and k > 0.2:
                # underline flash so sync detector sees a new visual
                tw, th = ts(c.draw, label, font(sz, 800))
                c.draw.line([((W - tw) / 2, y + oy + th + 8), ((W + tw) / 2, y + oy + th + 8)],
                            fill=mix(c.BG, c.RED, k), width=6)
            y += 100 if word != "race" else 120
    if c.lt >= c.w("happen") - 0.02:
        c.chip("SAVE THIS", W // 2, min(y + 30, TEXT_BOTTOM - 70), c.GOLD,
               c.p(c.w("happen"), 0.3), size=36)


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to the dev", CONTENT_TOP + 220, font(48, 800), c.WHITE)
    ctext(c.draw, "who writes payments", CONTENT_TOP + 290, font(48, 800), c.ACCENT)
    if c.lt >= c.w("payment") - 0.02:
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 420,
               c.MUTED, c.p(c.w("payment"), 0.3), size=32)


SEGMENTS = [
    R.Segment(
        "hook",
        "Two requests. Eight milliseconds apart. The customer got charged twice.",
        s_hook,
        beats=["Eight", "charged"],
    ),
    R.Segment(
        "logs",
        "A real NestJS post-mortem. Request one at twenty-seven point four ten. Request two, eight milliseconds later.",
        s_logs,
        beats=["NestJS", "one", "ten", "two", "milliseconds"],
    ),
    R.Segment(
        "both",
        "Both read status pending. Both called charge. Two provider charge IDs. One order.",
        s_both,
        beats=["Both", "charge", "IDs", "order"],
    ),
    R.Segment(
        "why",
        "The bug looks safe. Await find by ID, then if status equals pending. That if only saw a snapshot.",
        s_why,
        beats=["safe", "Await", "if", "pending", "snapshot"],
    ),
    R.Segment(
        "gap",
        "Between the check and the write, the other request slipped through. Classic check then act.",
        s_gap,
        beats=["Between", "slipped", "act"],
    ),
    R.Segment(
        "fix",
        "Fix it. Make check and write one atomic step. Update where status is still pending.",
        s_fix,
        beats=["check", "atomic", "Update", "pending"],
    ),
    R.Segment(
        "win",
        "In Prisma, updateMany. Count equals one wins. Zero means you lost the race. Or select for update.",
        s_win,
        beats=["updateMany", "Count", "Zero", "select"],
    ),
    R.Segment(
        "idem",
        "Also send an idempotency key to the payment provider.",
        s_idem,
        beats=["idempotency", "provider"],
    ),
    R.Segment(
        "payoff",
        "Every if-check before an await is a race waiting to happen.",
        s_payoff,
        beats=["Every", "await", "race", "happen"],
    ),
    R.Segment(
        "cta",
        "Send this to the dev who writes the payment code.",
        s_cta,
        beats=["Send", "payment"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="NestJS race condition: the order that got charged twice",
    slot_note="Calendar V2 Day 1 slot 3 (21:30 PKT, 2026-09-26) · FB only",
    badge="NESTJS RACE",
    theme_prefer=None,  # rotate: next after midnight_cyan → charcoal_violet
    topic_type="mistakes",  # archivo_narrow_warning (≠ last archivo_battle)
    font_prefer="archivo_narrow_warning",
    segments=SEGMENTS,
    cover_title="Charged Twice",
    cover_topic_key="nodejs",
    cover_subline="NestJS check-then-act race",
    seo_topic="NestJS race condition charged twice",
    caption_line1="NestJS race condition: the order that got charged twice",
    caption_line2="Check-then-act race in NestJS + Prisma: two POST /pay 8 ms apart both charged the customer.",
    caption_body=(
        "WHAT: Two concurrent pay requests both read status=pending and both charged.\n\n"
        "HOW:\n"
        "• await findById then if (status==='pending') is a snapshot\n"
        "• Fix: UPDATE … WHERE status='pending' (updateMany count===1)\n"
        "• Or SELECT … FOR UPDATE; plus idempotency key to the provider\n\n"
        "Takeaway: every if-check before an await is a race waiting to happen."
    ),
    caption_cta="Send this to the dev who writes the payment code. Follow @bytecodemedia for daily AI + dev tips.",
    alt_text=(
        "NestJS race condition explainer: two POST /pay requests 8 milliseconds apart both read "
        "status pending and charge the customer twice; fix with an atomic UPDATE WHERE status is pending."
    ),
    hook={
        "options": [
            {
                "formula": "RF",
                "spoken": "Two requests. Eight milliseconds apart. The customer got charged twice.",
                "screen": "CHARGED TWICE",
                "score": 19,
            },
            {
                "formula": "MC",
                "spoken": "This if-statement looks safe. It charged a customer twice.",
                "screen": "THIS IF CHARGED TWICE",
                "score": 17,
            },
            {
                "formula": "SC",
                "spoken": "Your payment endpoint can charge twice. Here's the eight millisecond race.",
                "screen": "8 ms RACE",
                "score": 16,
            },
        ],
        "chosen": 0,
        "reason": (
            "Result-first with a concrete 8 ms number and double-charge pain stops the scroll; "
            "frame 0 shows both request lines; payoff matches the atomic-fix rule."
        ),
        "open_loop": "How did 8 ms cause a double charge? → check-then-act race → atomic UPDATE WHERE pending",
    },
    topic_score={"B": 5, "T": 5, "E": 4, "S": 5, "F": 5},  # 24
    sources=[
        "dev.to/michaelajayi_dev/the-order-that-got-charged-twice-a-race-condition-post-mortem-18bc (Sep 14 2026; NestJS/Prisma; r1 .410 / r2 .418; ch_7f0a3c / ch_7f0a41)",
        "PostgreSQL explicit locking: https://www.postgresql.org/docs/current/explicit-locking.html (SELECT … FOR UPDATE)",
        "Prisma updateMany returns count of affected rows (atomic conditional update pattern)",
        "Local demo: node assets/race_demo.js → ASSERT_OK buggy=2 atomic=1 (assets/race_demo_output.txt)",
        "Prior @bytecodemedia Reel: idempotency keys (conceptual link)",
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
