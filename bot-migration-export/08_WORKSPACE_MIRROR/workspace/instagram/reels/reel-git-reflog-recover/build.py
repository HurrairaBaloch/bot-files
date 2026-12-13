#!/usr/bin/env python3
"""git reflog: recover commits after git reset --hard.
Calendar V2 Day 3 slot 1 (11:00 PKT, 2026-09-28) · IG + FB.
Built with pipeline/build_reel_v2.py. Demo verified via assets/verify_demo.py.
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

# ---- verify real git demo on every build ----
_demo = subprocess.run(
    ["/workspace/.venv-ig/bin/python", str(FOLDER / "assets/verify_demo.py")],
    capture_output=True, text=True, check=True, timeout=15,
)
assert "ASSERT_OK" in _demo.stdout, _demo.stdout + _demo.stderr
(FOLDER / "assets/snippet_output.txt").write_text(_demo.stdout)
_hashes = {}
for line in (FOLDER / "assets/demo_hashes.txt").read_text().splitlines():
    k, v = line.split("=", 1)
    _hashes[k] = v
LOST_SHORT = _hashes["LOST_SHORT"]
assert len(LOST_SHORT) >= 7
REFLOG_LINES = (FOLDER / "assets/reflog_output.txt").read_text().strip().splitlines()
assert any(LOST_SHORT in ln for ln in REFLOG_LINES)
assert any("feat: a full day of work" in ln for ln in REFLOG_LINES)

SEG_IDS = ["hook", "panic", "reflog", "find", "rescue", "expire", "payoff", "cta"]

CMD_TOK = re.compile(
    r"(git|reflog|reset|branch|rescue|hard|--hard|HEAD~1|<hash>)"
    r"|(\$)|(\s+)|([^\s]+)"
)


def term_card(c, lines, y, active=None, k=1.0, title="terminal"):
    """Fake terminal window with git commands / reflog output."""
    if k <= 0:
        return y
    oy = int((1 - ease_out(min(1.0, k))) * 22)
    x0, x1 = SAFE_X + 30, min(W - SAFE_X - 30, TEXT_RIGHT_LOWER - 10)  # stay left of lower-right UI
    pad = 18
    size = 26
    f = mono(size, 700)
    lh = int(size * 1.7)
    max_chars = max(8, int((x1 - x0 - pad * 2) / max(f.getlength("M"), 1)))
    clipped = []
    for line in lines:
        if len(line) > max_chars:
            clipped.append(line[: max_chars - 1] + "…")
        else:
            clipped.append(line)
    h = pad * 2 + lh * max(len(clipped), 1) + 36
    y0 = y + oy
    y1 = min(y0 + h, DOCK_TOP_LIMIT - 10)
    rr(c.draw, [x0, y0, x1, y1], 20, fill=c.CARD, outline=mix(c.CARD, c.WHITE, 0.22), width=2)
    for d, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        c.draw.ellipse([x0 + 18 + d * 24, y0 + 14, x0 + 32 + d * 24, y0 + 28], fill=col)
    c.draw.text((x0 + 100, y0 + 10), title, font=font(22, 700), fill=c.MUTED)
    for i, line in enumerate(clipped):
        ly = y0 + 44 + i * lh
        if ly + size > y1 - 8:
            break
        if active == i:
            rr(c.draw, [x0 + 10, ly - 4, x1 - 10, ly + size + 8], 10,
               fill=mix(c.CARD, c.ACCENT, 0.22), outline=mix(c.CARD, c.ACCENT, 0.85), width=2)
        cx = x0 + pad
        for m in CMD_TOK.finditer(line):
            s = m.group(0)
            if m.group(3):  # whitespace
                cx += f.getlength(s)
                continue
            if cx >= x1 - pad - 4:
                break
            if m.group(2):  # $
                col = c.MUTED
            elif m.group(1):
                key = m.group(1)
                if key in ("git", "reflog", "branch", "rescue"):
                    col = c.CYAN
                elif key in ("reset", "hard", "--hard", "HEAD~1"):
                    col = c.RED
                elif key == "<hash>":
                    col = c.GOLD
                else:
                    col = c.WHITE
            else:
                col = c.WHITE
                if LOST_SHORT in s:
                    col = c.GOLD
                elif "feat:" in s or "day of work" in s:
                    col = c.GREEN
                elif "reset:" in s:
                    col = c.RED
            # hard clip so safe-zone never sees overflow glyphs
            if cx + f.getlength(s) > x1 - 8:
                break
            c.draw.text((cx, ly), s, font=f, fill=col, features=["-liga", "-calt"])
            cx += f.getlength(s)
    return y1


def strike_cmd(c, text, y, k_strike=0.0):
    """Big dangerous command with strike growing over it."""
    f = mono(44, 800)
    tw, th = ts(c.draw, text, f)
    x0 = (W - tw) / 2
    bob = int(6 * math.sin(c.lt * 6.0))
    rr(c.draw, [x0 - 28, y - 16 + bob, x0 + tw + 28, y + th + 20 + bob], 18,
       fill=mix(c.CARD, c.RED, 0.18), outline=c.RED, width=3)
    c.draw.text((x0, y + bob), text, font=f, fill=c.RED, features=["-liga", "-calt"])
    if k_strike > 0:
        # strike-through
        yy = y + bob + th // 2 + 4
        x1 = x0 + tw * ease_out(clamp01(k_strike))
        c.draw.line([(x0 - 10, yy), (x1 + 10, yy)], fill=c.GOLD, width=6)


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: NOT GONE: git reflog already big + pulsing; danger reset below."""
    c.badge()
    bob = int(10 * math.sin(c.lt * 7.0))
    c.title("NOT GONE: git reflog", color=c.GREEN, size=56)
    cx, cy = W // 2, CONTENT_TOP + 90 + bob
    c.icon("git-branch", (cx - 55, cy - 10), 110, c.GREEN)
    # command visible from frame 0; strike completes ON "hard"
    k_strike = 0.0
    if c.lt >= c.w("hard"):
        k_strike = clamp01((c.lt - c.w("hard")) / 0.22)
    strike_cmd(c, "git reset --hard", CONTENT_TOP + 240 + bob // 2, k_strike=k_strike)
    if c.lt >= c.w("hard"):
        c.chip("DANGER", W // 2, CONTENT_TOP + 360,
               c.RED, c.p(c.w("hard"), 0.22), size=40,
               fill=mix(c.CARD, c.RED, 0.25))
    if c.lt >= c.w("lost"):
        c.chip("1 DAY OF WORK", W // 2, CONTENT_TOP + 450,
               c.RED, c.p(c.w("lost"), 0.22), size=36,
               fill=mix(c.CARD, c.RED, 0.2))
    if c.lt >= c.w("gone"):
        c.chip("STILL REACHABLE", W // 2, min(CONTENT_TOP + 540, DOCK_TOP_LIMIT - 80),
               c.GREEN, c.p(c.w("gone"), 0.22), size=34,
               fill=mix(c.CARD, c.GREEN, 0.22))


def s_panic(c):
    c.badge()
    bob = int(6 * math.sin(c.lt * 5.0))
    c.title("log LOOKS EMPTY", color=c.RED, size=56)
    y = CONTENT_TOP + 20 + bob
    # BEFORE card always (motion via bob)
    x0, x1 = SAFE_X + 30, min(W // 2 - 16, TEXT_RIGHT_LOWER - 20)
    rr(c.draw, [x0, y, x1, y + 200], 18,
       fill=mix(c.CARD, c.GREEN, 0.12), outline=c.GREEN, width=2)
    c.draw.text((x0 + 16, y + 14), "BEFORE", font=font(24, 800), fill=c.GREEN)
    c.draw.text((x0 + 16, y + 64), "feat: day…", font=mono(24, 700), fill=c.WHITE,
                features=["-liga", "-calt"])
    c.draw.text((x0 + 16, y + 110), "start", font=mono(24, 700), fill=c.MUTED,
                features=["-liga", "-calt"])
    if c.lt >= c.w("empty"):
        c.chip("git log = empty", W // 2, CONTENT_TOP + 250,
               c.RED, c.p(c.w("empty"), 0.22), size=34,
               fill=mix(c.CARD, c.RED, 0.18))
    if c.lt >= c.w("reset"):
        kk = ease_out(c.p(c.w("reset"), 0.28))
        x2 = W // 2 + 8
        x3 = min(W - SAFE_X - 30, TEXT_RIGHT_LOWER - 10)
        oy = int((1 - kk) * 24)
        rr(c.draw, [x2, y + oy, x3, y + 200 + oy], 18,
           fill=mix(c.CARD, c.RED, 0.14), outline=c.RED, width=2)
        c.draw.text((x2 + 16, y + 14 + oy), "AFTER", font=font(24, 800), fill=c.RED)
        c.draw.text((x2 + 16, y + 64 + oy), "start", font=mono(24, 700), fill=c.MUTED,
                    features=["-liga", "-calt"])
        c.draw.text((x2 + 16, y + 110 + oy), "GONE?", font=mono(28, 800), fill=c.RED,
                    features=["-liga", "-calt"])
    if c.lt >= c.w("HEAD"):
        c.chip("HEAD moved", W // 2, CONTENT_TOP + 340,
               c.GOLD, c.p(c.w("HEAD"), 0.22), size=34,
               fill=mix(c.CARD, c.GOLD, 0.2))
    if c.lt >= c.w("disk"):
        c.chip("commit still on disk", W // 2, CONTENT_TOP + 430,
               c.GREEN, c.p(c.w("disk"), 0.22), size=32,
               fill=mix(c.CARD, c.GREEN, 0.2))


def s_reflog(c):
    c.badge()
    bob = int(6 * math.sin(c.lt * 5.5))
    c.title("git reflog", color=c.CYAN, size=64)
    lost_line = next((ln for ln in REFLOG_LINES if "feat:" in ln), None)
    if lost_line is None and len(REFLOG_LINES) > 1:
        lost_line = REFLOG_LINES[1]
    # short form for safe width
    if lost_line:
        # "abc1234 HEAD@{1}: commit: feat: a full day of work" -> keep hash + feat
        parts = lost_line.split()
        short_lost = f"{parts[0]}  feat: day of work" if parts else lost_line
    else:
        short_lost = f"{LOST_SHORT}  feat: day of work"
    short_reset = (REFLOG_LINES[0].split(":")[0] + ": reset HEAD~1") if REFLOG_LINES else "HEAD@{0}: reset"
    show = ["$ _"]
    if c.lt >= c.w("reflog"):
        show = ["$ git reflog"]
        c.chip("TYPE THIS", W // 2, CONTENT_TOP + 10,
               c.CYAN, c.p(c.w("reflog"), 0.2), size=42,
               fill=mix(c.CARD, c.CYAN, 0.28))
    if c.lt >= c.w("diary"):
        show.append(short_reset)
    if c.lt >= c.w("every"):
        show.append("… every HEAD move")
    if c.lt >= c.w("move"):
        show.append(short_lost)
    active = len(show) - 1
    term_y = CONTENT_TOP + (90 if c.lt >= c.w("reflog") else 10) + bob
    term_card(c, show, term_y, active=active, k=1.0, title="reflog")
    if c.lt >= c.w("diary"):
        c.chip("HEAD diary", W // 2, min(CONTENT_TOP + 420, DOCK_TOP_LIMIT - 90),
               c.GOLD, c.p(c.w("diary"), 0.22), size=34,
               fill=mix(c.CARD, c.GOLD, 0.22))
    if c.lt >= c.w("undid"):
        c.chip("includes the undo", W // 2, min(CONTENT_TOP + 510, DOCK_TOP_LIMIT - 80),
               c.GREEN, c.p(c.w("undid"), 0.22), size=32,
               fill=mix(c.CARD, c.GREEN, 0.2))


def s_find(c):
    c.badge()
    c.title("FIND THE HASH", color=c.GOLD, size=56)
    lost_line = next((ln for ln in REFLOG_LINES if "feat:" in ln), f"{LOST_SHORT} HEAD@{{1}}: commit: feat")
    # highlight the short hash
    y = CONTENT_TOP + 30
    f = mono(36, 800)
    # big hash reveal
    bob = int(8 * math.sin(c.lt * 5.0))
    label = LOST_SHORT
    tw, th = ts(c.draw, label, f)
    rr(c.draw, [(W - tw) / 2 - 40, y + bob, (W + tw) / 2 + 40, y + th + 28 + bob], 18,
       fill=mix(c.CARD, c.GOLD, 0.25), outline=c.GOLD, width=3)
    c.draw.text(((W - tw) / 2, y + 10 + bob), label, font=f, fill=c.GOLD,
                features=["-liga", "-calt"])
    if c.lt >= c.w("message"):
        c.chip("feat: day of work", W // 2, y + 120,
               c.GREEN, c.p(c.w("message"), 0.28), size=32,
               fill=mix(c.CARD, c.GREEN, 0.2))
    if c.lt >= c.w("one"):
        c.chip("usually HEAD@{1}", W // 2, CONTENT_TOP + 280,
               c.CYAN, c.p(c.w("one"), 0.25), size=34,
               fill=mix(c.CARD, c.CYAN, 0.18))


def s_rescue(c):
    c.badge()
    bob = int(6 * math.sin(c.lt * 5.0))
    c.title("2 WAYS TO RESCUE", color=c.GREEN, size=52)
    y = CONTENT_TOP + 10 + bob
    x0, x1 = SAFE_X + 30, min(W - SAFE_X - 30, TEXT_RIGHT_LOWER - 10)
    # card A always (scene motion via bob) — highlight glow on "branch"
    glow = 0.0
    if c.lt >= c.w("branch"):
        glow = 0.35 + 0.25 * abs(math.sin(c.lt * 8))
    rr(c.draw, [x0, y, x1, y + 150], 18,
       fill=mix(c.CARD, c.GREEN, 0.14 + glow * 0.25), outline=c.GREEN, width=3 + int(3 * glow))
    c.draw.text((x0 + 22, y + 14), "SAFER", font=font(24, 800), fill=c.GREEN)
    cmd = f"git branch rescue {LOST_SHORT}"
    c.draw.text((x0 + 22, y + 55), cmd, font=mono(26, 700), fill=c.CYAN,
                features=["-liga", "-calt"])
    c.draw.text((x0 + 22, y + 100), "keeps current HEAD", font=font(24, 700), fill=c.MUTED)
    if c.lt >= c.w("branch"):
        c.chip("git branch", W // 2, y + 170,
               c.CYAN, c.p(c.w("branch"), 0.2), size=36,
               fill=mix(c.CARD, c.CYAN, 0.25))
    if c.lt >= c.w("rescue"):
        c.chip(f"rescue {LOST_SHORT}", W // 2, y + 250,
               c.GREEN, c.p(c.w("rescue"), 0.2), size=34,
               fill=mix(c.CARD, c.GREEN, 0.22))
    if c.lt >= c.w("hash") and c.lt < c.w("reset"):
        c.chip(f"hash {LOST_SHORT}", W // 2, y + 250,
               c.GOLD, c.p(c.w("hash"), 0.2), size=34,
               fill=mix(c.CARD, c.GOLD, 0.22))
    if c.lt >= c.w("reset"):
        kk = ease_out(c.p(c.w("reset"), 0.22))
        oy = int((1 - kk) * 18)
        y2 = min(y + 330 + oy, DOCK_TOP_LIMIT - 170)
        rr(c.draw, [x0, y2, x1, y2 + 140], 18,
           fill=mix(c.CARD, c.GOLD, 0.14), outline=c.GOLD, width=3)
        c.draw.text((x0 + 22, y2 + 12), "OR MOVE HEAD", font=font(24, 800), fill=c.GOLD)
        cmd = f"git reset --hard {LOST_SHORT}"
        c.draw.text((x0 + 22, y2 + 50), cmd, font=mono(26, 700), fill=c.GOLD,
                    features=["-liga", "-calt"])
        c.draw.text((x0 + 22, y2 + 95), "rewinds your branch", font=font(24, 700), fill=c.MUTED)
    if c.lt >= c.w("HEAD"):
        c.chip("HEAD moves back", W // 2, min(CONTENT_TOP + 520, DOCK_TOP_LIMIT - 80),
               c.GOLD, c.p(c.w("HEAD"), 0.2), size=34,
               fill=mix(c.CARD, c.GOLD, 0.2))


def s_expire(c):
    c.badge()
    bob = int(8 * math.sin(c.lt * 4.5))
    c.title("DEFAULT: 90 DAYS", color=c.GOLD, size=56)
    # big 90 — scale pop on "ninety"
    scale = 1.0
    if c.lt >= c.w("ninety"):
        scale = 1.0 + 0.25 * (1.0 - ease_out(min(1.0, (c.lt - c.w("ninety")) / 0.25)))
    f = font(int(120 * scale), 900)
    label = "90"
    tw, th = ts(c.draw, label, f)
    col = c.GOLD
    c.draw.text(((W - tw) / 2, CONTENT_TOP + 20 + bob), label, font=f, fill=col)
    if c.lt >= c.w("ninety"):
        c.chip("ninety days", W // 2, CONTENT_TOP + 200,
               c.GOLD, c.p(c.w("ninety"), 0.2), size=36,
               fill=mix(c.CARD, c.GOLD, 0.22))
    else:
        c.chip("gc.reflogExpire", W // 2, CONTENT_TOP + 200,
               c.CYAN, 1.0, size=34, fill=mix(c.CARD, c.CYAN, 0.18))
    if c.lt >= c.w("days"):
        c.chip("then GC can delete", W // 2, CONTENT_TOP + 290,
               c.RED, c.p(c.w("days"), 0.2), size=34,
               fill=mix(c.CARD, c.RED, 0.2))
    if c.lt >= c.w("act"):
        c.chip("ACT BEFORE IT EXPIRES", W // 2, CONTENT_TOP + 380,
               c.GREEN, c.p(c.w("act"), 0.2), size=34,
               fill=mix(c.CARD, c.GREEN, 0.2))
    if c.lt >= c.w("vanish"):
        c.chip("or they vanish", W // 2, min(CONTENT_TOP + 470, DOCK_TOP_LIMIT - 80),
               c.RED, c.p(c.w("vanish"), 0.2), size=34,
               fill=mix(c.CARD, c.RED, 0.22))


def s_payoff(c):
    c.badge()
    bob = int(6 * math.sin(c.lt * 5.0))
    c.title("SAVE THIS CHEATSHEET", color=c.WHITE, size=48)
    steps = [
        ("1", "git reflog", c.CYAN, "reflog"),
        ("2", "find the hash", c.GOLD, "hash"),
        ("3", "branch rescue", c.GREEN, "branch"),
    ]
    y = CONTENT_TOP + 20 + bob
    for i, (num, text, col, word) in enumerate(steps):
        if c.lt < c.w(word):
            y += 120
            continue
        kk = ease_out(c.p(c.w(word), 0.28))
        oy = int((1 - kk) * 18)
        x0, x1 = SAFE_X + 30, min(W - SAFE_X - 30, TEXT_RIGHT_LOWER - 10)
        rr(c.draw, [x0, y + oy, x1, y + 100 + oy], 18,
           fill=mix(c.CARD, col, 0.16), outline=col, width=3)
        c.draw.text((x0 + 24, y + 28 + oy), num, font=font(44, 900), fill=col)
        c.draw.text((x0 + 90, y + 34 + oy), text, font=mono(30, 700), fill=c.WHITE,
                    features=["-liga", "-calt"])
        y += 120


def s_cta(c):
    c.badge()
    bob = int(8 * math.sin(c.lt * 5.0))
    c.title("SEND TO A DEV FRIEND", color=c.ACCENT, size=48)
    c.icon("send", (W // 2 - 55, CONTENT_TOP + 30 + bob), 110, c.ACCENT)
    if c.lt >= c.w("friend"):
        c.chip("tag a teammate", W // 2, CONTENT_TOP + 200,
               c.GOLD, c.p(c.w("friend"), 0.25), size=34,
               fill=mix(c.CARD, c.GOLD, 0.2))
    if c.lt >= c.w("reset"):
        c.chip("before their next reset", W // 2, CONTENT_TOP + 290,
               c.RED, c.p(c.w("reset"), 0.25), size=32,
               fill=mix(c.CARD, c.RED, 0.18))
    if c.lt >= c.w("Follow"):
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 380,
               c.CYAN, c.p(c.w("Follow"), 0.28), size=36,
               fill=mix(c.CARD, c.CYAN, 0.2))
    if c.lt >= c.w("gone"):
        c.chip("NOT GONE", W // 2, min(CONTENT_TOP + 470, DOCK_TOP_LIMIT - 90),
               c.GREEN, c.p(c.w("gone"), 0.25), size=36,
               fill=mix(c.CARD, c.GREEN, 0.22))
    if c.lt >= c.w("reflog"):
        c.chip("git reflog", W // 2, min(CONTENT_TOP + 560, DOCK_TOP_LIMIT - 80),
               c.CYAN, c.p(c.w("reflog"), 0.25), size=34,
               fill=mix(c.CARD, c.CYAN, 0.2))


SEGMENTS = [
    R.Segment(
        "hook",
        "You ran git reset hard and lost a day of work. It's not gone.",
        s_hook,
        beats=["hard", "lost", "gone"],
    ),
    R.Segment(
        "panic",
        "git log looks empty because reset moved HEAD. The commit is still on disk.",
        s_panic,
        beats=["empty", "reset", "HEAD", "disk"],
    ),
    R.Segment(
        "reflog",
        "Type git reflog. It is a diary of every HEAD move, including the one you just undid.",
        s_reflog,
        beats=["reflog", "diary", "every", "move", "undid"],
    ),
    R.Segment(
        "find",
        "Find the line with your commit message. Copy that short hash — usually the entry at one.",
        s_find,
        beats=["Find", "message", "hash", "one"],
    ),
    R.Segment(
        "rescue",
        "Safest fix: git branch rescue, then the hash. Or reset hard to that hash to move HEAD back.",
        s_rescue,
        beats=["branch", "rescue", "reset", "HEAD"],
    ),
    R.Segment(
        "expire",
        "By default the reflog keeps entries for ninety days. After that, act fast or they can vanish.",
        s_expire,
        beats=["ninety", "days", "act", "vanish"],
    ),
    R.Segment(
        "payoff",
        "Cheatsheet: git reflog, find the hash, then branch rescue. Save this before you panic.",
        s_payoff,
        beats=["reflog", "hash", "branch", "Save"],
    ),
    R.Segment(
        "cta",
        "Send this to a friend before their next hard reset. Follow bytecodemedia. Not gone — reflog.",
        s_cta,
        beats=["Send", "friend", "reset", "Follow", "gone", "reflog"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="git reflog: recover commits after git reset --hard",
    slot_note="Calendar V2 Day 3 slot 1 (11:00 PKT, 2026-09-28) · IG + FB",
    badge="GIT RESCUE",
    theme_prefer=None,  # rotate away from slate_amber
    topic_type="code",
    font_prefer=None,  # rotate away from inter_code
    segments=SEGMENTS,
    cover_title="git reflog Rescue",
    cover_topic_key="github",
    cover_subline="Undo reset --hard",
    seo_topic="git reflog recover commits reset hard",
    caption_line1="git reflog: recover commits after git reset --hard",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Save this before your next reset. Follow @bytecodemedia for daily git tips.",
    alt_text=(
        "Animated Git tip: after git reset --hard, lost commits stay reachable via git reflog "
        f"(demo hash {LOST_SHORT}). Find the hash, then git branch rescue <hash> or "
        "git reset --hard <hash>. Default gc.reflogExpire is 90 days."
    ),
    hook={
        "options": [
            {
                "formula": "RP",
                "spoken": "You ran git reset hard and lost a day of work. It's not gone.",
                "screen": "NOT GONE: git reflog",
                "score": 19,
            },
            {
                "formula": "MC",
                "spoken": "Stop panicking after reset hard. Your commit is still in the reflog.",
                "screen": "STOP. CHECK reflog",
                "score": 16,
            },
            {
                "formula": "SC",
                "spoken": "Deleted by reset hard? Git kept it for ninety days.",
                "screen": "DELETED? KEPT 90 DAYS",
                "score": 17,
            },
        ],
        "chosen": 0,
        "reason": (
            "Relatable pain + immediate relief ('not gone') stops the scroll; on-screen promise "
            "names the tool; B is weaker (lecture tone); C buries the tool name."
        ),
        "open_loop": "Is the day of work really gone? -> reflog + rescue commands + 90-day expiry payoff",
    },
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},  # 24/25
    sources=[
        "SO: How can I undo git reset --hard HEAD~1? https://stackoverflow.com/questions/366456/how-can-i-undo-git-reset-hard-head1",
        "git-scm docs: git reflog https://git-scm.com/docs/git-reflog",
        "gc.reflogExpire default 90 days: https://git-scm.com/docs/git-config#Documentation/git-config.txt-gcreflogExpire",
        f"Box demo: assets/verify_demo.py → ASSERT_OK lost={LOST_SHORT} (reflog_output.txt)",
    ],
    stickers=[
        R.Sticker("NOT GONE", seg="hook", at="gone", x=W // 2, y=1280, angle=-6,
                  fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("ON DISK", seg="panic", at="disk", x=W // 2, y=1280, angle=5, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("DIARY", seg="reflog", at="diary", x=W // 2, y=1280, angle=-7, fill=R.CYAN),
        R.Sticker("COPY HASH", seg="find", at="hash", x=W // 2, y=1280, angle=6, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("SAFER", seg="rescue", at="rescue", x=W // 2, y=1280, angle=-5, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("90 DAYS", seg="expire", at="days", x=W // 2, y=1280, angle=7, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("SAVE", seg="payoff", at="Save", x=W // 2, y=1280, angle=-6, fill=R.RED),
    ],
    dock=R.Dock(
        items=["Hook", "Panic", "Reflog", "Hash", "Rescue", "90d", "Sheet", "Send"],
        steps=["hook", "panic", "reflog", "find", "rescue", "expire", "payoff", "cta"],
    ),
    sfx_events=[
        ("reflog", "reflog", "typing"),
        ("find", "hash", "ding"),
        ("rescue", "branch", "ding"),
        ("expire", "ninety", "pop"),
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
