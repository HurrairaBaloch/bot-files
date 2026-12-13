#!/usr/bin/env python3
"""SQL NULL trap: NOT IN returns zero rows.
Calendar V2 Day 2 slot 4 (21:30 PKT, 2026-09-27) · Facebook only.
Built with pipeline/build_reel_v2.py. Demos verified via Python sqlite3.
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
def _run_py(script: Path) -> dict:
    r = subprocess.run(
        ["/workspace/.venv-ig/bin/python", str(script)],
        capture_output=True, text=True, check=True, timeout=5,
    )
    out = {}
    for line in r.stdout.strip().splitlines():
        k, v = line.split("=", 1)
        out[k] = int(v)
    (FOLDER / "assets" / (script.stem + "_output.txt")).write_text(r.stdout)
    return out

NULL_SKIP = _run_py(FOLDER / "assets/demo_null_skip.py")
assert NULL_SKIP == {"total": 5, "neq_banned": 2, "is_distinct": 4, "nulls": 2}, NULL_SKIP

NOTIN = _run_py(FOLDER / "assets/demo_notin.py")
assert NOTIN == {"notin": 0, "notexists": 3, "notin_safe": 3}, NOTIN

SNIP_NEQ = (FOLDER / "assets/snippet_neq.sql").read_text().strip().splitlines()
SNIP_NOTIN = (FOLDER / "assets/snippet_notin.sql").read_text().strip().splitlines()
SNIP_FIX = (FOLDER / "assets/snippet_fix.sql").read_text().strip().splitlines()

SEG_IDS = ["hook", "puzzle1", "puzzle2", "why", "fix", "payoff", "cta"]

TOK = re.compile(
    r"('[^']*')|(SELECT|FROM|WHERE|NOT|IN|IS|NULL|DISTINCT|EXISTS|AND|OR)"
    r"|(\*|!=|=|;|,|\(|\))|(\d+)|(\s+)|(\w+)"
)


def code_card(c, lines, x, y, size, active=None, k_line=1.0):
    f = mono(size, 700)
    cw = f.getlength("M")
    lh = int(size * 1.7)
    pad = 20
    wmax = max((len(l) for l in lines), default=1) * cw
    if x is None:
        x = int((W - (wmax + pad * 2)) / 2)
    x1 = min(x + wmax + pad * 2, W - SAFE_X)
    y1 = y + lh * len(lines) + pad * 2 - (lh - size) // 2
    if y1 > DOCK_TOP_LIMIT - 8:
        y1 = DOCK_TOP_LIMIT - 8
    rr(c.draw, [x, y, x1, y1], 20, fill=c.CARD, outline=mix(c.CARD, c.WHITE, 0.25), width=2)
    for d, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        c.draw.ellipse([x + 18 + d * 24, y - 26, x + 32 + d * 24, y - 12], fill=col)
    for i, line in enumerate(lines):
        ly = y + pad + i * lh
        if ly + size > DOCK_TOP_LIMIT - 20:
            break
        if active == i:
            rr(c.draw, [x + 8, ly - 6, x1 - 8, ly + size + 10], 10,
               fill=mix(c.CARD, c.ACCENT, 0.22 * k_line),
               outline=mix(c.CARD, c.ACCENT, 0.9 * k_line), width=2)
        cx = x + pad
        for m in TOK.finditer(line):
            s = m.group(0)
            col = (c.GOLD if m.group(1) else c.CYAN if m.group(2) else
                   mix(c.MUTED, c.WHITE, 0.35) if m.group(3) else
                   c.RED if m.group(4) else c.WHITE)
            if not m.group(5):
                c.draw.text((cx, ly), s, font=f, fill=col, features=["-liga", "-calt"])
            cx += cw * len(s)
    return (x, y, x1, y1)


def result_card(c, label, value, y, color, k=1.0, sub=None):
    """Big result count card (e.g. 0 ROWS)."""
    if k <= 0:
        return
    oy = int((1 - ease_out(k)) * 28)
    x0, x1 = SAFE_X + 40, min(W - SAFE_X - 40, TEXT_RIGHT_LOWER + 60)
    h = 150 if sub else 130
    rr(c.draw, [x0, y + oy, x1, y + oy + h], 22,
       fill=mix(c.CARD, color, 0.18), outline=color, width=4)
    c.draw.text((x0 + 28, y + oy + 18), label, font=font(28, 800), fill=c.MUTED)
    c.draw.text((x0 + 28, y + oy + 54), value, font=font(64, 900), fill=color)
    if sub:
        c.draw.text((x0 + 28, y + oy + 118), sub, font=font(26, 700), fill=mix(c.MUTED, c.WHITE, 0.4))


def row_chips(c, rows, y, start_word_times):
    """Show table rows as chips; NULLs in red."""
    x = SAFE_X + 20
    for name, status, t0 in rows:
        if c.lt < t0:
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.2))
        label = f"{name}: NULL" if status is None else f"{name}: {status}"
        col = c.RED if status is None else (c.GOLD if status == "banned" else c.GREEN)
        tw = font(28, 800).getlength(label) + 36
        if x + tw > TEXT_RIGHT_LOWER and y > 900:
            x = SAFE_X + 20
            y += 70
        oy = int((1 - kk) * 16)
        rr(c.draw, [x, y + oy, x + tw, y + oy + 52], 14,
           fill=mix(c.CARD, col, 0.2), outline=col, width=2)
        c.draw.text((x + 16, y + oy + 12), label, font=font(28, 800), fill=col)
        x += int(tw) + 12
    return y


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: big 0 ROWS?! + empty result. Motion from t=0."""
    c.badge()
    bob = int(10 * math.sin(c.lt * 7.0))
    c.title("0 ROWS?!", color=c.RED, size=72)
    # empty result table visual — full opacity frame 0
    x0, x1 = SAFE_X + 50, min(W - SAFE_X - 50, TEXT_RIGHT_LOWER + 40)
    y0 = CONTENT_TOP + 30 + bob
    rr(c.draw, [x0, y0, x1, y0 + 280], 22,
       fill=mix(c.CARD, c.RED, 0.12), outline=c.RED, width=3)
    c.draw.text((x0 + 28, y0 + 24), "RESULT", font=font(28, 800), fill=c.MUTED)
    # dashed empty feel
    for i in range(3):
        yy = y0 + 80 + i * 55
        rr(c.draw, [x0 + 28, yy, x1 - 28, yy + 40], 10,
           fill=mix(c.CARD, c.WHITE, 0.04), outline=mix(c.MUTED, c.RED, 0.35), width=2)
    # big count already visible
    c.draw.text((x0 + 28, y0 + 210), "0 rows returned", font=font(40, 900), fill=c.RED)
    if c.lt >= c.w("thousand") - 0.04:
        c.chip("TABLE HAS 1000+", W // 2, min(CONTENT_TOP + 420, DOCK_TOP_LIMIT - 70),
               c.GOLD, c.p(c.w("thousand"), 0.25), size=34,
               fill=mix(c.CARD, c.GOLD, 0.22))


def s_puzzle1(c):
    c.badge()
    c.title("NULL ROWS VANISH", color=c.GOLD, size=54)
    code_card(c, SNIP_NEQ, None, CONTENT_TOP + 10, 32,
              active=1 if c.lt >= c.w("banned") - 0.05 else 0)
    # show counts
    if c.lt >= c.w("Null") - 0.04:
        result_card(c, "WHERE status != 'banned'", "2 ROWS", CONTENT_TOP + 220,
                    c.RED, k=c.p(c.w("Null"), 0.25), sub="2 NULL rows silently skipped")
    if c.lt >= c.w("four") - 0.04:
        c.chip("EXPECTED 4  ·  GOT 2", W // 2, min(CONTENT_TOP + 430, DOCK_TOP_LIMIT - 70),
               c.GOLD, c.p(c.w("four"), 0.25), size=32)


def s_puzzle2(c):
    c.badge()
    c.title("NOT IN → ZERO", color=c.RED, size=58)
    code_card(c, SNIP_NOTIN, None, CONTENT_TOP + 8, 28,
              active=1 if c.lt >= c.w("NOT") - 0.05 else 0)
    if c.lt >= c.w("null") - 0.04:
        c.chip("SUBQUERY HAS NULL", W // 2, CONTENT_TOP + 260,
               c.GOLD, c.p(c.w("null"), 0.22), size=32)
    if c.lt >= c.w("zero") - 0.04:
        result_card(c, "NOT IN (… NULL …)", "0 ROWS", CONTENT_TOP + 340,
                    c.RED, k=c.p(c.w("zero"), 0.25), sub="entire query dies")


def s_why(c):
    c.badge()
    c.title("THREE-VALUED LOGIC", color=c.ACCENT, size=50)
    rows = [
        ("NULL = unknown", c.GOLD, "unknown"),
        ("unknown = banned → UNKNOWN", c.CYAN, "equals"),
        ("banned compare → UNKNOWN", c.GOLD, "banned"),
        ("NOT UNKNOWN → still UNKNOWN", c.RED, "still"),
        ("WHERE drops UNKNOWN rows", c.RED, "drop"),
        ("filters keep TRUE only", c.GREEN, "TRUE"),
    ]
    y = CONTENT_TOP + 20
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            y += 96
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 80], 16,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((SAFE_X + 40, y + oy + 20), head, font=font(32, 800), fill=col)
        y += 96


def s_fix(c):
    c.badge()
    c.title("THE FIXES", color=c.GREEN, size=58)
    code_card(c, SNIP_FIX, None, CONTENT_TOP + 8, 30,
              active=0 if c.lt >= c.w("DISTINCT") - 0.05 else None)
    if c.lt >= c.w("DISTINCT") - 0.04:
        result_card(c, "IS DISTINCT FROM 'banned'", "4 ROWS ✓", CONTENT_TOP + 240,
                    c.GREEN, k=c.p(c.w("DISTINCT"), 0.25), sub="includes the NULLs")
    if c.lt >= c.w("EXISTS") - 0.04:
        c.chip("NOT EXISTS → 3 ROWS ✓", W // 2, CONTENT_TOP + 430,
               c.CYAN, c.p(c.w("EXISTS"), 0.25), size=32)
    if c.lt >= c.w("NULL") - 0.04:
        c.chip("IS NULL for null checks", W // 2, min(CONTENT_TOP + 520, DOCK_TOP_LIMIT - 70),
               c.GOLD, c.p(c.w("NULL"), 0.25), size=30)


def s_payoff(c):
    c.badge()
    c.title("THE RULE", color=c.GOLD, size=58)
    rows = [
        ("NULL is unknown, not a value", c.GOLD, "unknown"),
        ("!= and NOT IN skip / die on NULL", c.RED, "nothing"),
        ("IS DISTINCT FROM keeps NULLs", c.GREEN, "keeps"),
        ("NOT EXISTS is NULL-safe", c.CYAN, "safe"),
        ("Always handle NULL on purpose", c.WHITE, "handle"),
    ]
    y = CONTENT_TOP + 30
    for head, col, word in rows:
        t0 = c.w(word) - 0.04
        if c.lt < t0:
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 20)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 84], 16,
           fill=mix(c.CARD, col, 0.14), outline=col, width=3)
        c.draw.text((SAFE_X + 40, y + oy + 22), head, font=font(30, 800), fill=col)
        y += 96


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + 20 + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to a friend", CONTENT_TOP + 220, font(50, 800), c.WHITE)
    ctext(c.draw, "who writes SQL daily", CONTENT_TOP + 290, font(42, 800), c.GOLD)
    if c.lt >= c.w("friend") - 0.02:
        c.chip("SEND TO A SQL DEV", W // 2, CONTENT_TOP + 400,
               c.CYAN, c.p(c.w("friend"), 0.3), size=32)
    if c.lt >= c.w("SQL") - 0.02:
        c.chip("NULL TRAP", W // 2, CONTENT_TOP + 490,
               c.RED, c.p(c.w("SQL"), 0.3), size=34)
    if c.lt >= c.w("bytecodemedia") - 0.02:
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 580,
               c.MUTED, c.p(c.w("bytecodemedia"), 0.3), size=28)


SEGMENTS = [
    R.Segment(
        "hook",
        "This SQL query returned zero rows. The table has a thousand.",
        s_hook,
        beats=["SQL", "zero", "thousand"],
    ),
    R.Segment(
        "puzzle1",
        "First trap. WHERE status not equal banned. Null status rows vanish. You get two, not four.",
        s_puzzle1,
        beats=["First", "banned", "Null", "two", "four"],
    ),
    R.Segment(
        "puzzle2",
        "Worse. WHERE id NOT IN a subquery. One null in that list, and you get zero rows.",
        s_puzzle2,
        beats=["Worse", "NOT", "null", "zero"],
    ),
    R.Segment(
        "why",
        "Null means unknown. Unknown equals banned is unknown. Not unknown is still unknown. Filters drop unknown. TRUE only passes.",
        s_why,
        beats=["unknown", "equals", "banned", "still", "drop", "TRUE"],
    ),
    R.Segment(
        "fix",
        "Use IS DISTINCT FROM banned. Or NOT EXISTS. Or check nulls with IS NULL.",
        s_fix,
        beats=["DISTINCT", "EXISTS", "NULL"],
    ),
    R.Segment(
        "payoff",
        "Rule. Null is unknown, not a value. NOT IN with null returns nothing. DISTINCT FROM keeps nulls. EXISTS is safe. Always handle null.",
        s_payoff,
        beats=["unknown", "value", "nothing", "keeps", "safe", "handle"],
    ),
    R.Segment(
        "cta",
        "Send this to a friend who writes SQL. Follow bytecodemedia.",
        s_cta,
        beats=["friend", "SQL", "bytecodemedia"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="SQL NULL trap: NOT IN returns zero rows",
    slot_note="Calendar V2 Day 2 slot 4 (21:30 PKT, 2026-09-27) · Facebook only",
    badge="SQL GOTCHA",
    theme_prefer=None,
    topic_type="code",  # Inter Tight/Inter + JetBrains Mono; last was space_grotesk_ai
    font_prefer=None,
    segments=SEGMENTS,
    cover_title="SQL NULL NOT IN Trap",
    cover_topic_key="postgres",
    cover_subline="!= and NOT IN skip NULLs",
    seo_topic="SQL NULL NOT IN trap",
    caption_line1="SQL NULL NOT IN returns zero rows",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Send this to a SQL friend. Follow @bytecodemedia for daily dev tips.",
    alt_text=(
        "SQL interview trap: WHERE status != 'banned' skips NULL rows; "
        "WHERE id NOT IN (subquery with NULL) returns zero rows. "
        "Fix with IS DISTINCT FROM, NOT EXISTS, or IS NULL. Three-valued logic."
    ),
    hook={
        "options": [
            {
                "formula": "RF",
                "spoken": "This SQL query returned zero rows. The table has a thousand.",
                "screen": "0 ROWS?!",
                "score": 19,
            },
            {
                "formula": "CG",
                "spoken": "Guess how many rows this SQL returns when the subquery has one null.",
                "screen": "GUESS THE ROW COUNT",
                "score": 16,
            },
            {
                "formula": "MC",
                "spoken": "Stop using NOT IN with nullable columns. One null kills every row.",
                "screen": "STOP NOT IN + NULL",
                "score": 17,
            },
        ],
        "chosen": 0,
        "reason": (
            "RF opens on the shocking empty result (0 rows / table of 1000) matching the on-screen "
            "'0 ROWS?!'; CG is weaker without showing the result; MC is clear but less curiosity."
        ),
        "open_loop": "Why zero rows? -> NULL three-valued logic; NOT IN with NULL → UNKNOWN → filter drops all; fix IS DISTINCT FROM / NOT EXISTS",
    },
    topic_score={"B": 4, "T": 4, "E": 4, "S": 5, "F": 5},  # 22/25
    sources=[
        "PostgreSQL docs — comparison predicates / IS DISTINCT FROM: "
        "https://www.postgresql.org/docs/current/functions-comparison.html",
        "SQL standard three-valued logic; Stack Overflow classic 'NOT IN vs NOT EXISTS' / NULL traps "
        "(high-traffic interview + SO questions on NULL in NOT IN).",
        "SQLite / Postgres: NULL = x → UNKNOWN; WHERE keeps TRUE only. Verified on box with Python sqlite3: "
        "assets/demo_null_skip.py (neq_banned=2, is_distinct=4, nulls=2) and "
        "assets/demo_notin.py (notin=0, notexists=3).",
        "Hot-topic gate: perennial #1 SQL interview gotcha (NULL / three-valued logic / NOT IN); "
        "high search interest on SO + interview prep sites; stack differs from prior AI prompt-injection slot.",
    ],
    stickers=[
        R.Sticker("0 ROWS?!", seg="hook", at="zero", x=W // 2, y=1280, angle=-8,
                  fill=R.RED, until="thousand"),
        R.Sticker("SKIPPED", seg="puzzle1", at="Null", x=W // 2, y=1280, angle=6, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("ALL DEAD", seg="puzzle2", at="zero", x=W // 2, y=1280, angle=-6, fill=R.RED),
        R.Sticker("UNKNOWN", seg="why", at="unknown", x=W // 2, y=1280, angle=5, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("FIXED", seg="fix", at="DISTINCT", x=W // 2, y=1280, angle=-5, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("THE RULE", seg="payoff", at="unknown", x=W // 2, y=1280, angle=7, fill=R.GOLD, color=(30, 22, 8)),
    ],
    dock=R.Dock(
        items=["Hook", "!=NULL", "NOT IN", "Why", "Fix", "Rule", "Send"],
        steps=["hook", "puzzle1", "puzzle2", "why", "fix", "payoff", "cta"],
    ),
    sfx_events=[
        ("hook", "zero", "ding"),
        ("puzzle2", "zero", "ding"),
        ("fix", "DISTINCT", "ding"),
        ("puzzle1", "banned", "typing"),
        ("puzzle2", "NOT", "typing"),
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
