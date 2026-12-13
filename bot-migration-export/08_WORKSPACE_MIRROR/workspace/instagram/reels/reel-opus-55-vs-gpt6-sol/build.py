#!/usr/bin/env python3
"""Claude Opus 5.5 vs GPT-6 Sol (+ Luna) — Calendar V2 Day 1 slot 2 (18:00 PKT 2026-09-26).
Facebook-only. Built with pipeline/build_reel_v2.py.
Facts verified 2026-09-26 (Anthropic pricing page + TechCrunch + OpenAI community / Azure tables).
Run: /workspace/.venv-ig/bin/python build.py [--plan | --preview 0,1.5,8,20 | --safe-check]
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v2 as R  # noqa: E402
from build_reel_v2 import (  # noqa: E402
    W, SAFE_X, ease_out, ease_back, clamp01, lerp, mix, font, ts, rr, ctext,
    TITLE_Y, CONTENT_TOP, TEXT_RIGHT_LOWER, TEXT_BOTTOM,
)

FOLDER = Path(__file__).resolve().parent
SEG_IDS = ["hook", "who", "opus", "sol", "luna", "compare", "cta"]


# ---------- shared layout helpers (safe-zone aware) ----------
SPLIT_TOP = CONTENT_TOP + 20          # 660
SPLIT_H = 360
MID_X = W // 2
LEFT = (SAFE_X, SPLIT_TOP, MID_X - 16, SPLIT_TOP + SPLIT_H)
RIGHT = (MID_X + 16, SPLIT_TOP, W - SAFE_X, SPLIT_TOP + SPLIT_H)
# Anthropic warm / OpenAI cool accents derived from theme
ANTH = None  # filled per-frame from c.GOLD-ish
OAI = None


def panel(c, rect, label, sub, col, k=1.0, glow=0.0, pulse=0.0):
    """Rounded brand panel. k=0 hidden; glow/pulse for motion."""
    if k <= 0:
        return
    x0, y0, x1, y1 = rect
    oy = int((1 - ease_out(min(1.0, k))) * 28)
    fill = mix(c.CARD, col, 0.10 + 0.22 * glow)
    rr(c.draw, [x0, y0 + oy, x1, y1 + oy], 28,
       fill=fill, outline=col, width=3 + int(4 * glow + 2 * pulse))
    c.draw.text((x0 + 28, y0 + 28 + oy), label, font=font(34, 800), fill=col)
    if sub:
        c.draw.text((x0 + 28, y0 + 78 + oy), sub, font=font(28, 600), fill=c.MUTED)


def price_block(c, cx, y, big, unit, col, k=1.0):
    """Big $X / $Y price reveal."""
    if k <= 0:
        return
    s = 0.7 + 0.3 * ease_back(min(1.0, k))
    f = font(int(72 * s), 800)
    tw, th = ts(c.draw, big, f)
    c.draw.text((cx - tw / 2, y), big, font=f, fill=col)
    fu = font(28, 600)
    uw, _ = ts(c.draw, unit, fu)
    c.draw.text((cx - uw / 2, y + th + 8), unit, font=fu, fill=c.MUTED)


def checklist_row(c, y, num, text, col, k=1.0):
    if k <= 0:
        return
    oy = int((1 - ease_out(min(1.0, k))) * 24)
    x0, x1 = SAFE_X, min(W - SAFE_X, TEXT_RIGHT_LOWER + 40)
    # Keep lower-half rows safely left of like/comment column
    if y + oy > 960:
        x1 = min(x1, TEXT_RIGHT_LOWER)
    rr(c.draw, [x0, y + oy, x1, y + oy + 120], 22, fill=c.CARD, outline=col, width=3)
    rr(c.draw, [x0 + 18, y + oy + 22, x0 + 98, y + oy + 98], 18,
       fill=mix(c.CARD, col, 0.35), outline=col, width=3)
    ctext(c.draw, str(num), y + oy + 34, font(48, 800), c.WHITE, cx=x0 + 58)
    c.draw.text((x0 + 120, y + oy + 36), text, font=font(36, 700), fill=c.WHITE)


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: split Anthropic | OpenAI already moving; huge '90 MINUTES APART'."""
    c.badge()
    c.title("90 MINUTES APART", color=c.GOLD, size=58)
    # Motion from frame 0: panels breathe + vertical bob
    # Strong motion only in the first ~2.5s; settle before "ninety" so sync locks on the 90 card
    if c.lt < 2.6:
        pulse = 0.35 + 0.35 * math.sin(c.lt * 6.5)
        bob = int(8 * math.sin(c.lt * 3.2))
    else:
        pulse = 0.15
        bob = 0
    left = (LEFT[0], LEFT[1] + bob, LEFT[2], LEFT[3] + bob)
    right = (RIGHT[0], RIGHT[1] - bob, RIGHT[2], RIGHT[3] - bob)
    panel(c, left, "ANTHROPIC", "Claude Opus 5.5", c.GOLD, k=1.0, glow=pulse, pulse=pulse * 0.4)
    panel(c, right, "OPENAI", "GPT-6 Sol + Luna", c.CYAN, k=1.0, glow=1 - pulse, pulse=(1 - pulse) * 0.4)
    # VS chip in the middle gap
    vs_y = (SPLIT_TOP + SPLIT_H // 2) + bob // 2
    c.chip("VS", MID_X, vs_y, c.WHITE, k=1.0, size=40, fill=mix(c.CARD, c.ACCENT, 0.35))
    # Beat: "OpenAI" — punch right panel
    if c.lt >= c.w("OpenAI") - 0.02:
        k = ease_out((c.lt - c.w("OpenAI") + 0.02) / 0.25)
        panel(c, right, "OPENAI", "GPT-6 Sol + Luna", c.CYAN, k=1.0, glow=0.9 * k, pulse=0.6 * k)
    # Beat: "Anthropic" — punch left panel
    if c.lt >= c.w("Anthropic") - 0.02:
        k = ease_out((c.lt - c.w("Anthropic") + 0.02) / 0.25)
        panel(c, left, "ANTHROPIC", "Claude Opus 5.5", c.GOLD, k=1.0, glow=0.9 * k, pulse=0.6 * k)
    # Beat: "models" — mid chip (short anim so it settles before "ninety")
    if c.lt >= c.w("models"):
        k = ease_out((c.lt - c.w("models")) / 0.15)
        c.chip("NEW MODELS", MID_X, CONTENT_TOP + SPLIT_H + 40, c.WHITE, k=k, size=34)
    # Beat: "ninety" — huge number pop exactly on the word (must dominate sync)
    if c.lt >= c.w("ninety"):
        k = ease_back(min(1.0, (c.lt - c.w("ninety")) / 0.22))
        # big gold card so peak change is unmistakable
        oy = int((1 - k) * 40)
        y = CONTENT_TOP + SPLIT_H + 110 + oy
        rr(c.draw, [MID_X - 220, y, MID_X + 220, y + 110], 26,
           fill=mix(c.CARD, c.GOLD, 0.35 * k), outline=c.GOLD, width=5)
        ctext(c.draw, "90 MIN", y + 22, font(64, 800), mix(c.BG, c.GOLD, k))
        c.mark([MID_X - 220, y, MID_X + 220, y + 110], "ninety-card")
    # Beat: "apart" — TechCrunch confirm chip
    if c.lt >= c.w("apart"):
        k = ease_out((c.lt - c.w("apart")) / 0.22)
        c.chip("SAME DAY", MID_X, CONTENT_TOP + SPLIT_H + 280, c.ACCENT, k=k, size=34)


def s_who(c):
    c.badge()
    c.title("WHO SHIPPED WHAT", color=c.ACCENT, size=54)
    # Anthropic row on "Anthropic"
    if c.lt >= c.w("Anthropic") - 0.05:
        k = ease_out((c.lt - c.w("Anthropic") + 0.05) / 0.3)
        oy = int((1 - k) * 24)
        y = CONTENT_TOP + 20 + oy
        rr(c.draw, [SAFE_X, y, W - SAFE_X, y + 200], 26, fill=c.CARD, outline=c.GOLD, width=4)
        c.draw.text((SAFE_X + 36, y + 36), "ANTHROPIC", font=font(30, 800), fill=c.GOLD)
        c.draw.text((SAFE_X + 36, y + 90), "Claude Opus 5.5", font=font(48, 800), fill=c.WHITE)
        c.draw.text((SAFE_X + 36, y + 150), "Sep 22, 2026", font=font(28, 600), fill=c.MUTED)
    # Opus name beat
    if c.lt >= c.w("Opus") - 0.05:
        k = ease_out((c.lt - c.w("Opus") + 0.05) / 0.28)
        c.chip("OPUS 5.5", MID_X, CONTENT_TOP + 240, c.GOLD, k=k, size=34)
    # Arrow / ninety minutes later
    if c.lt >= c.w("Ninety") - 0.05:
        k = ease_out((c.lt - c.w("Ninety") + 0.05) / 0.3)
        c.chip("+90 MINUTES", MID_X, CONTENT_TOP + 300, c.GOLD, k=k, size=36)
    # OpenAI row on "OpenAI"
    if c.lt >= c.w("OpenAI") - 0.05:
        k = ease_out((c.lt - c.w("OpenAI") + 0.05) / 0.3)
        oy = int((1 - k) * 24)
        y = CONTENT_TOP + 340 + oy
        rr(c.draw, [SAFE_X, y, min(W - SAFE_X, TEXT_RIGHT_LOWER + 60), y + 220], 26,
           fill=c.CARD, outline=c.CYAN, width=4)
        c.draw.text((SAFE_X + 36, y + 36), "OPENAI", font=font(30, 800), fill=c.CYAN)
        c.draw.text((SAFE_X + 36, y + 90), "GPT-6 Sol + Luna", font=font(44, 800), fill=c.WHITE)
        c.draw.text((SAFE_X + 36, y + 155), "Same day, 90 min later", font=font(28, 600), fill=c.MUTED)
    if c.lt >= c.w("Sol") - 0.05:
        k = ease_out((c.lt - c.w("Sol") + 0.05) / 0.28)
        c.chip("SOL", MID_X - 160, CONTENT_TOP + 600, c.CYAN, k=k, size=34)
    if c.lt >= c.w("Luna"):
        k = ease_out((c.lt - c.w("Luna")) / 0.22)
        c.chip("LUNA", MID_X + 160, CONTENT_TOP + 600, c.GREEN, k=k, size=34)


def s_opus(c):
    c.badge()
    c.title("OPUS 5.5 PRICE", color=c.GOLD, size=56)
    # $4 / $20 on "four"
    if c.lt >= c.w("four") - 0.05:
        k = ease_out((c.lt - c.w("four") + 0.05) / 0.35)
        price_block(c, MID_X - 220, CONTENT_TOP + 40, "$4", "input / MTok", c.GOLD, k)
    if c.lt >= c.w("twenty") - 0.05:
        k = ease_out((c.lt - c.w("twenty") + 0.05) / 0.35)
        price_block(c, MID_X + 220, CONTENT_TOP + 40, "$20", "output / MTok", c.ACCENT, k)
    # divider
    if c.lt >= c.w("four"):
        c.draw.line([(MID_X, CONTENT_TOP + 60), (MID_X, CONTENT_TOP + 200)],
                    fill=mix(c.CARD, c.WHITE, 0.35), width=3)
    if c.lt >= c.w("output") - 0.05:
        k = ease_out((c.lt - c.w("output") + 0.05) / 0.28)
        c.chip("PER MILLION TOKENS", MID_X, CONTENT_TOP + 230, c.WHITE, k=k, size=30)
    # company-says claim on "forty"
    if c.lt >= c.w("forty") - 0.05:
        k = ease_out((c.lt - c.w("forty") + 0.05) / 0.3)
        oy = int((1 - k) * 20)
        y = CONTENT_TOP + 280 + oy
        rr(c.draw, [SAFE_X, y, W - SAFE_X, y + 160], 24,
           fill=mix(c.CARD, c.GOLD, 0.12), outline=c.GOLD, width=3)
        c.draw.text((SAFE_X + 36, y + 36), "Anthropic says", font=font(28, 600), fill=c.MUTED)
        c.draw.text((SAFE_X + 36, y + 84), "~40% cheaper than Opus 5", font=font(40, 800), fill=c.WHITE)
    # "cheaper" beat — underline the claim
    if c.lt >= c.w("cheaper") - 0.05:
        k = ease_out((c.lt - c.w("cheaper") + 0.05) / 0.28)
        c.chip("~40% CHEAPER", MID_X, CONTENT_TOP + 480, c.GOLD, k=k, size=34)
    if c.lt >= c.w("workloads") - 0.05:
        k = ease_out((c.lt - c.w("workloads") + 0.05) / 0.28)
        c.chip("TYPICAL WORKLOADS", MID_X, CONTENT_TOP + 560, c.MUTED, k=k, size=28)
    # cache chip
    if c.lt >= c.w("cache") - 0.05:
        k = ease_out((c.lt - c.w("cache") + 0.05) / 0.3)
        c.chip("CACHE READ $0.20/MTok", MID_X, CONTENT_TOP + 660, c.CYAN, k=k, size=32)


def s_sol(c):
    c.badge()
    c.title("GPT-6 SOL PRICE", color=c.CYAN, size=56)
    # shells visible immediately (scene start beat)
    price_block(c, MID_X - 220, CONTENT_TOP + 40, "$2", "input / MTok", mix(c.CARD, c.CYAN, 0.35), 0.35)
    price_block(c, MID_X + 220, CONTENT_TOP + 40, "$10", "output / MTok", mix(c.CARD, c.ACCENT, 0.35), 0.35)
    c.draw.line([(MID_X, CONTENT_TOP + 60), (MID_X, CONTENT_TOP + 200)],
                fill=mix(c.CARD, c.WHITE, 0.25), width=3)
    if c.lt >= c.w("two") - 0.05:
        k = ease_out((c.lt - c.w("two") + 0.05) / 0.35)
        price_block(c, MID_X - 220, CONTENT_TOP + 40, "$2", "input / MTok", c.CYAN, k)
    if c.lt >= c.w("ten") - 0.05:
        k = ease_out((c.lt - c.w("ten") + 0.05) / 0.35)
        price_block(c, MID_X + 220, CONTENT_TOP + 40, "$10", "output / MTok", c.ACCENT, k)
    if c.lt >= c.w("two"):
        c.draw.line([(MID_X, CONTENT_TOP + 60), (MID_X, CONTENT_TOP + 200)],
                    fill=mix(c.CARD, c.WHITE, 0.35), width=3)
    if c.lt >= c.w("coding") - 0.05:
        k = ease_out((c.lt - c.w("coding") + 0.05) / 0.3)
        c.chip("CODING + COMPLEX", MID_X, CONTENT_TOP + 280, c.CYAN, k=k, size=36)
    if c.lt >= c.w("Half") - 0.05:
        k = ease_out((c.lt - c.w("Half") + 0.05) / 0.3)
        oy = int((1 - k) * 20)
        y = CONTENT_TOP + 400 + oy
        x1 = min(W - SAFE_X, TEXT_RIGHT_LOWER + 40)
        rr(c.draw, [SAFE_X, y, x1, y + 140], 24,
           fill=mix(c.CARD, c.CYAN, 0.12), outline=c.CYAN, width=3)
        c.draw.text((SAFE_X + 36, y + 30), "Half the price of", font=font(28, 600), fill=c.MUTED)
        c.draw.text((SAFE_X + 36, y + 78), "the 5.6 series", font=font(44, 800), fill=c.WHITE)


def s_luna(c):
    c.badge()
    c.title("GPT-6 LUNA PRICE", color=c.GREEN, size=56)
    price_block(c, MID_X - 220, CONTENT_TOP + 40, "$0.10", "input / MTok", mix(c.CARD, c.GREEN, 0.35), 0.35)
    price_block(c, MID_X + 220, CONTENT_TOP + 40, "$0.50", "output / MTok", mix(c.CARD, c.ACCENT, 0.35), 0.35)
    c.draw.line([(MID_X, CONTENT_TOP + 60), (MID_X, CONTENT_TOP + 200)],
                fill=mix(c.CARD, c.WHITE, 0.25), width=3)
    if c.lt >= c.w("ten") - 0.05:
        k = ease_out((c.lt - c.w("ten") + 0.05) / 0.35)
        price_block(c, MID_X - 220, CONTENT_TOP + 40, "$0.10", "input / MTok", c.GREEN, k)
    if c.lt >= c.w("fifty") - 0.05:
        k = ease_out((c.lt - c.w("fifty") + 0.05) / 0.35)
        price_block(c, MID_X + 220, CONTENT_TOP + 40, "$0.50", "output / MTok", c.ACCENT, k)
    if c.lt >= c.w("ten"):
        c.draw.line([(MID_X, CONTENT_TOP + 60), (MID_X, CONTENT_TOP + 200)],
                    fill=mix(c.CARD, c.WHITE, 0.35), width=3)
    # use cases land on extract / summarize / questions
    y0 = CONTENT_TOP + 280
    for i, (word, label, col) in enumerate([
        ("extract", "EXTRACT", c.GREEN),
        ("summarize", "SUMMARIZE", c.CYAN),
        ("questions", "QUICK Q", c.GOLD),
    ]):
        if c.lt >= c.w(word) - 0.05:
            k = ease_out((c.lt - c.w(word) + 0.05) / 0.28)
            cx = SAFE_X + 160 + i * 280
            # keep chips left of lower-right UI if on lower half
            if y0 > 960:
                cx = min(cx, TEXT_RIGHT_LOWER - 80)
            c.chip(label, cx, y0, col, k=k, size=32)
    if c.lt >= c.w("high-volume") - 0.05:
        k = ease_out((c.lt - c.w("high-volume") + 0.05) / 0.3)
        c.chip("HIGH-VOLUME SIMPLE", MID_X, CONTENT_TOP + 420, c.GREEN, k=k, size=34)


def s_compare(c):
    c.badge()
    c.title("WHO FOR WHAT", color=c.ACCENT, size=56)
    rows = [
        ("Opus", "Opus 5.5 → top Anthropic", c.GOLD),
        ("Sol", "Sol → heavy coding", c.CYAN),
        ("Luna", "Luna → tiny cost/call", c.GREEN),
    ]
    y = CONTENT_TOP + 10
    for i, (word, text, col) in enumerate(rows):
        if c.lt >= c.w(word) - 0.05:
            k = ease_out((c.lt - c.w(word) + 0.05) / 0.3)
            checklist_row(c, y, i + 1, text, col, k)
        y += 150
    if c.lt >= c.w("want") - 0.05:
        k = ease_out((c.lt - c.w("want") + 0.05) / 0.28)
        c.chip("WHEN YOU WANT…", MID_X, CONTENT_TOP + 470, c.MUTED, k=k, size=28)
    if c.lt >= c.w("model") - 0.05:
        k = ease_out((c.lt - c.w("model") + 0.05) / 0.28)
        c.chip("TOP ANTHROPIC MODEL", MID_X, CONTENT_TOP + 560, c.GOLD, k=k, size=30)
    if c.lt >= c.w("tiny") - 0.05:
        k = ease_out((c.lt - c.w("tiny") + 0.05) / 0.3)
        c.chip("PRICE MAP = DECISION", MID_X, CONTENT_TOP + 680, c.GOLD, k=k, size=32)


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this price map", 860, font(52, 800), c.WHITE)
    ctext(c.draw, "to a dev friend", 940, font(56, 800), c.ACCENT)
    if c.lt >= c.w("friend") - 0.05:
        kk = ease_out((c.lt - c.w("friend") + 0.05) / 0.3)
        c.chip("PICKING A MODEL TODAY?", MID_X, 1120, c.GOLD, k=kk, size=32)
    if c.lt >= c.w("today") - 0.05:
        kk = ease_out((c.lt - c.w("today") + 0.05) / 0.3)
        c.chip("@bytecodemedia", MID_X, 1250, c.MUTED, k=kk, size=30)


SEGMENTS = [
    R.Segment(
        "hook",
        "OpenAI and Anthropic launched new AI models ninety minutes apart.",
        s_hook,
        beats=["OpenAI", "Anthropic", "models", "ninety", "apart"],
    ),
    R.Segment(
        "who",
        "Same day, September twenty-second. Anthropic shipped Claude Opus five point five. "
        "Ninety minutes later, OpenAI shipped GPT-six Sol and Luna.",
        s_who,
        beats=["Anthropic", "Opus", "Ninety", "OpenAI", "Sol", "Luna"],
    ),
    R.Segment(
        "opus",
        "Opus five point five: four dollars per million input tokens, twenty per million output. "
        "Anthropic says about forty percent cheaper than Opus five on typical workloads, "
        "and cache reads are twenty cents per million.",
        s_opus,
        beats=["four", "twenty", "output", "forty", "cheaper", "workloads", "cache"],
    ),
    R.Segment(
        "sol",
        "GPT-six Sol: two dollars in, ten out — made for coding and complex work. "
        "Half the price of the five point six series.",
        s_sol,
        beats=["two", "ten", "coding", "Half"],
    ),
    R.Segment(
        "luna",
        "And Luna: ten cents in, fifty cents out — high-volume simple jobs like extract, "
        "summarize, or quick questions.",
        s_luna,
        beats=["ten", "fifty", "high-volume", "extract", "summarize", "questions"],
    ),
    R.Segment(
        "compare",
        "So who for what? Opus five point five when you want Anthropic's top model. "
        "Sol for heavy coding. Luna when cost per call must stay tiny.",
        s_compare,
        beats=["Opus", "want", "model", "Sol", "Luna", "tiny"],
    ),
    R.Segment(
        "cta",
        "Save this price map. Send it to a dev friend picking a model today.",
        s_cta,
        beats=["friend", "today"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="Claude Opus 5.5 vs GPT-6 Sol (+ Luna)",
    slot_note="Calendar V2 Day 1 slot 2 (18:00 PKT, 2026-09-26) — Facebook only",
    badge="AI MODEL LAUNCH",
    theme_prefer=None,                 # rotate away from graphite_orange
    topic_type="vs",                   # Archivo / Poppins Black battle fonts
    segments=SEGMENTS,
    cover_title="Opus 5.5 vs GPT-6 Sol",
    cover_topic_key="anthropic",
    cover_subline="90 minutes apart",
    seo_topic="Claude Opus 5.5 vs GPT-6 Sol",
    caption_line1="Claude Opus 5.5 vs GPT-6 Sol",
    caption_line2=(
        "Anthropic Claude Opus 5.5 and OpenAI GPT-6 Sol + Luna launched 90 minutes apart on Sep 22 — "
        "here is the price and use-case map for developers."
    ),
    caption_body=(
        "WHAT: Two new flagship-tier AI models shipped the same day, ninety minutes apart "
        "(TechCrunch confirmed the timing).\n\n"
        "HOW (company list prices, per million tokens):\n"
        "• Claude Opus 5.5 — $4 input / $20 output. Anthropic says ~40% cheaper than Opus 5 "
        "on typical workloads; cache reads $0.20/MTok\n"
        "• GPT-6 Sol — $2 / $10 for coding and complex work (half the 5.6 series price)\n"
        "• GPT-6 Luna — $0.10 / $0.50 for high-volume simple jobs (extract, summarize, quick Q)\n\n"
        "Takeaway: Opus 5.5 for Anthropic's top model, Sol for heavy coding, Luna when cost per call must stay tiny."
    ),
    caption_cta="Send this price map to a dev friend picking a model today. Follow @bytecodemedia for more.",
    alt_text=(
        "Animated comparison of Claude Opus 5.5 versus GPT-6 Sol and Luna pricing: "
        "$4/$20, $2/$10, and $0.10/$0.50 per million tokens, launched 90 minutes apart."
    ),
    hook={
        "options": [
            {
                "formula": "NUM",
                "spoken": "OpenAI and Anthropic launched new AI models ninety minutes apart.",
                "screen": "90 MINUTES APART",
                "score": 19,
            },
            {
                "formula": "SC",
                "spoken": "Two flagship AI models shipped ninety minutes apart. Here's the price map.",
                "screen": "90 MINUTES APART",
                "score": 16,
            },
            {
                "formula": "RF",
                "spoken": "Claude Opus five point five costs four dollars in, twenty out.",
                "screen": "$4 IN / $20 OUT",
                "score": 15,
            },
        ],
        "chosen": 0,
        "reason": (
            "NUM stops the scroll with a sourced same-day launch gap; split Anthropic/OpenAI panels "
            "are already moving on frame 0; payoff is the price map (save/send)."
        ),
        "open_loop": "Why does 90 minutes matter? -> same-day price/use-case map paid off in compare + CTA",
    },
    topic_score={"B": 5, "T": 5, "E": 4, "S": 5, "F": 5},
    sources=[
        "Anthropic Claude Opus 5.5 + pricing: https://www.anthropic.com/claude-opus-5-5 (and platform.claude.com pricing) — $4/$20, company says ~40% cheaper than Opus 5, cache reads $0.20/MTok",
        "TechCrunch 2026-09-22: https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna — confirms Anthropic released Opus 5.5 ~90 minutes before OpenAI Sol/Luna",
        "OpenAI GPT-6 Sol $2/$10 (coding/complex) + Luna $0.10/$0.50 (high-volume simple); half the 5.6 series price — OpenAI community + Azure pricing tables (re-checked 2026-09-26)",
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
