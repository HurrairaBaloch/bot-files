#!/usr/bin/env python3
"""Java HashMap internals — Asked in every Java interview.
Calendar V2 Day 2 slot 1 (11:00 PKT, 2026-09-27) · IG + FB.
Built with pipeline/build_reel_v2.py. Demo verified: javac+java assets/HashMapDemo.java
  → ASSERT_OK good=ok bad=null size=2 (assets/snippet_output.txt).
Run: /workspace/.venv-ig/bin/python build.py [--plan | --preview 0,1.5 | --safe-check]
Safe zone: R.TEXT_TOP / TITLE_Y / CONTENT_TOP; stickers + dock (put flow).
"""
import math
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

# ---- verify demo on every build ----
_demo = subprocess.run(
    ["java", "-cp", str(FOLDER / "assets"), "HashMapDemo"],
    capture_output=True, text=True, check=True,
)
assert "ASSERT_OK good=ok bad=null size=2" in _demo.stdout, _demo.stdout
(FOLDER / "assets/snippet_output.txt").write_text(_demo.stdout)
SNIPPET = (FOLDER / "assets/snippet.java").read_text().strip().splitlines()
assert SNIPPET[0].startswith("map.put")

SEG_IDS = ["hook", "put", "hash", "bucket", "equals", "tree", "resize", "payoff", "cta"]


def bucket_row(c, n=8, fill=None, glow_i=None, y=None, k=1.0, labels=None):
    """Post-office sorting boxes (HashMap buckets). fill = list of occupancy 0..1 per box."""
    y = y if y is not None else CONTENT_TOP + 80
    fill = fill or [0.0] * n
    labels = labels or [str(i) for i in range(n)]
    gap = 12
    box_w = (W - 2 * SAFE_X - gap * (n - 1)) // n
    box_h = 150
    for i in range(n):
        x0 = SAFE_X + i * (box_w + gap)
        x1 = x0 + box_w
        oy = int((1 - ease_out(k)) * 20)
        col = c.ACCENT
        glow = 0.0
        if glow_i is not None and i == glow_i:
            glow = 0.55 + 0.25 * abs(math.sin(c.lt * 7))
            col = c.GOLD
        rr(c.draw, [x0, y + oy, x1, y + oy + box_h], 14,
           fill=mix(c.CARD, col, 0.10 + 0.35 * fill[i] + 0.2 * glow),
           outline=col, width=2 + int(3 * glow))
        # fill bars (entries in bucket)
        bar_h = int((box_h - 36) * clamp01(fill[i]))
        if bar_h > 0:
            rr(c.draw, [x0 + 8, y + oy + box_h - 12 - bar_h, x1 - 8, y + oy + box_h - 12], 8,
               fill=mix(c.CARD, col, 0.55 + 0.3 * glow))
        f = font(22, 700)
        tw, th = ts(c.draw, labels[i], f)
        c.draw.text((x0 + (box_w - tw) / 2, y + oy + 8), labels[i], font=f, fill=c.MUTED)
    return y + box_h


def letter(c, text, cx, cy, size=70, k=1.0, col=None):
    if k <= 0:
        return
    col = col or c.GOLD
    s = size * (0.55 + 0.45 * ease_back(min(1.0, k))) if k < 1 else size
    rr(c.draw, [cx - s, cy - s * 0.7, cx + s, cy + s * 0.7], int(s * 0.28),
       fill=mix(c.CARD, col, 0.2), outline=col, width=4)
    f = mono(int(s * 0.7), 800)
    tw, th = ts(c.draw, text, f)
    c.draw.text((cx - tw / 2, cy - th / 2 - 4), text, font=f, fill=c.WHITE)


# ---------- scenes ----------
def s_hook(c):
    """Frame 0: ASKED IN EVERY JAVA INTERVIEW + pulsing put() + buckets already moving."""
    c.badge()
    c.title("ASKED IN EVERY JAVA INTERVIEW", color=c.GOLD, size=48)
    bob = int(10 * math.sin(c.lt * 5.5))
    # code chip already visible
    f = mono(40, 700)
    line = "map.put(k, v)"
    tw, th = ts(c.draw, line, f)
    y = CONTENT_TOP + 30 + bob
    rr(c.draw, [(W - tw) / 2 - 36, y - 18, (W + tw) / 2 + 36, y + th + 22], 20,
       fill=c.CARD, outline=c.ACCENT, width=3)
    c.draw.text(((W - tw) / 2, y), line, font=f, fill=c.CYAN, features=["-liga", "-calt"])
    # buckets with a highlight sweeping from frame 0
    glow = int((c.lt * 3.2) % 8)
    fills = [0.15 + 0.1 * abs(math.sin(c.lt * 4 + i)) for i in range(8)]
    fills[glow] = 0.85
    bucket_row(c, fill=fills, glow_i=glow, y=CONTENT_TOP + 200 + bob // 2, k=1.0)
    if c.lt >= c.w("actually") - 0.02:
        c.chip("WHAT DOES put() DO?", W // 2, CONTENT_TOP + 420,
               c.WHITE, c.p(c.w("actually"), 0.3), size=34)


def s_put(c):
    c.badge()
    c.title("POST-OFFICE BOXES", color=c.ACCENT, size=56)
    # metaphor: 8 sorting boxes
    k = c.p(0.0, 0.3)
    fills = [0.2, 0.35, 0.1, 0.5, 0.15, 0.4, 0.25, 0.3]
    glow = 3 if c.lt >= c.w("boxes") - 0.05 else None
    bucket_row(c, fill=fills, glow_i=glow, y=CONTENT_TOP + 40, k=k)
    if c.lt >= c.w("post") - 0.02:
        c.chip("POST OFFICE", W // 2, CONTENT_TOP + 220,
               c.WHITE, c.p(c.w("post"), 0.3), size=34)
    if c.lt >= c.w("boxes") - 0.02:
        c.chip("BUCKETS = SORTING BOXES", W // 2, CONTENT_TOP + 300,
               c.GOLD, c.p(c.w("boxes"), 0.3), size=34)
    if c.lt >= c.w("buckets") - 0.02:
        c.chip("BUCKETS", W // 2, CONTENT_TOP + 320,
               c.ACCENT, c.p(c.w("buckets"), 0.3), size=36)
    if c.lt >= c.w("put") - 0.02:
        c.chip("put() = DROP THE LETTER IN", W // 2, CONTENT_TOP + 400,
               c.CYAN, c.p(c.w("put"), 0.3), size=32)
    if c.lt >= c.w("one") - 0.02:
        letter(c, "K", W // 2, CONTENT_TOP + 500, 64, c.p(c.w("one"), 0.35), c.GOLD)


def s_hash(c):
    c.badge()
    c.title("1. hashCode() → INDEX", color=c.CYAN, size=52)
    # flow: key → hash → index — each card pops ON its spoken word (voice sync)
    y = CONTENT_TOP + 50
    steps = [
        ("key", "KEY.hashCode()", c.CYAN, "hashCode"),
        ("hash", "turns → number", c.WHITE, "turns"),
        ("num", "a number", c.ACCENT, "number"),
        ("bkt", "→ bucket slot", c.GREEN, "bucket"),
        ("idx", "bucket INDEX", c.GOLD, "index"),
    ]
    for i, (lab, text, col, word) in enumerate(steps):
        t0 = c.w(word) - 0.02
        if c.lt < t0:
            # reserve space so later cards don't jump
            y += 92
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.22))
        oy = int((1 - kk) * 28)
        x0, x1 = SAFE_X + 40, W - SAFE_X - 40
        rr(c.draw, [x0, y + oy, x1, y + oy + 78], 16,
           fill=mix(c.CARD, col, 0.18 + 0.25 * (1 - kk)), outline=col, width=3 + int(2 * (1 - kk)))
        c.draw.text((x0 + 28, y + oy + 18), f"{i + 1}.  {text}", font=font(36, 800), fill=col)
        y += 92
    if c.lt >= c.w("index") - 0.02:
        c.chip("index = hash & (n - 1)", W // 2, min(y + 10, DOCK_TOP_LIMIT - 70),
               c.GOLD, c.p(c.w("index"), 0.25), size=32)


def s_bucket(c):
    c.badge()
    c.title("2. DROP INTO A BUCKET", color=c.ACCENT, size=52)
    fills = [0.08] * 8
    glow = None
    # On "bucket": light up slot 5 + drop the letter (hard pop for sync)
    if c.lt >= c.w("bucket") - 0.02:
        glow = 5
        fills[5] = 0.35 + 0.55 * ease_out(clamp01((c.lt - c.w("bucket") + 0.02) / 0.25))
    bucket_row(c, fill=fills, glow_i=glow, y=CONTENT_TOP + 40, k=1.0)
    if c.lt >= c.w("bucket") - 0.02:
        progress = ease_out(clamp01((c.lt - c.w("bucket") + 0.02) / 0.28))
        bx = SAFE_X + 5 * ((W - 2 * SAFE_X - 12 * 7) // 8 + 12) + ((W - 2 * SAFE_X - 12 * 7) // 8) // 2
        cy = CONTENT_TOP + 40 + int(lerp(-50, 90, progress))
        letter(c, "K→V", bx, cy, 52, max(0.5, progress), c.GOLD)
        c.chip("THIS BUCKET", W // 2, CONTENT_TOP + 240,
               c.GOLD, clamp01((c.lt - c.w("bucket") + 0.02) / 0.2), size=34)
    if c.lt >= c.w("empty") - 0.02:
        c.chip("EMPTY? STORE IT", W // 2, CONTENT_TOP + 340,
               c.GREEN, c.p(c.w("empty"), 0.22), size=34)
    if c.lt >= c.w("stores") - 0.02:
        c.chip("STORE ENTRY", W // 2, CONTENT_TOP + 430,
               c.CYAN, c.p(c.w("stores"), 0.22), size=32)
    if c.lt >= c.w("Average") - 0.02:
        c.chip("AVERAGE CASE", W // 2, CONTENT_TOP + 520,
               c.GOLD, c.p(c.w("Average"), 0.22), size=32)
    if c.lt >= c.w("fast") - 0.02:
        c.chip("O(1)", W // 2, CONTENT_TOP + 610,
               c.GREEN, c.p(c.w("fast"), 0.22), size=44,
               fill=mix(c.CARD, c.GREEN, 0.25))


def s_equals(c):
    c.badge()
    c.title("3. COLLISION → equals()", color=c.GOLD, size=50)
    # two keys same bucket
    k = c.p(0.0, 0.3)
    fills = [0.1] * 8
    fills[3] = 0.9
    bucket_row(c, fill=fills, glow_i=3, y=CONTENT_TOP + 20, k=k)
    y = CONTENT_TOP + 220
    rows = [
        ("two keys land", "collision incoming", c.ACCENT, "keys"),
        ("same bucket", "two keys, one box", c.GOLD, "same"),
        ("walk the list", "HashMap walks chain", c.CYAN, "walks"),
        ("equals() check", "find a match", c.GREEN, "equals"),
        ("match? replace", "else append", c.WHITE, "match"),
    ]
    for i, (head, sub, col, word) in enumerate(rows):
        t0 = c.w(word) - 0.05
        if c.lt < t0:
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.28))
        oy = int((1 - kk) * 22)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 80], 16,
           fill=mix(c.CARD, col, 0.14), outline=col, width=3)
        c.draw.text((SAFE_X + 48, y + oy + 10), head, font=font(30, 800), fill=col)
        c.draw.text((SAFE_X + 48, y + oy + 46), sub, font=font(24, 600), fill=c.MUTED)
        y += 95


def s_tree(c):
    c.badge()
    c.title("4. LIST → TREE AT 8", color=c.RED, size=54)
    # show chain growing then becoming tree
    y = CONTENT_TOP + 40
    n_nodes = 1
    if c.lt >= c.w("eight") - 0.05:
        n_nodes = 8
    elif c.lt >= c.w("list") - 0.05:
        # grow
        n_nodes = min(8, 2 + int((c.lt - c.w("list") + 0.05) * 6))
    else:
        n_nodes = max(1, int(1 + c.lt * 3))
    if c.lt >= c.w("list") - 0.02:
        c.chip("ONE BUCKET LIST", W // 2, CONTENT_TOP + 160,
               c.ACCENT, c.p(c.w("list"), 0.2), size=32)
    # chain of nodes
    for i in range(min(n_nodes, 8)):
        cx = SAFE_X + 80 + i * 110
        if cx + 50 > TEXT_RIGHT_LOWER and y > 900:
            break
        cy = y + 60
        col = c.RED if n_nodes >= 8 else c.ACCENT
        rr(c.draw, [cx - 40, cy - 40, cx + 40, cy + 40], 14,
           fill=mix(c.CARD, col, 0.25), outline=col, width=3)
        ctext(c.draw, str(i + 1), cy - 22, font(36, 800), c.WHITE, cx=cx)
        if i < n_nodes - 1 and i < 7:
            c.draw.line([(cx + 42, cy), (cx + 68, cy)], fill=c.MUTED, width=4)
    if c.lt >= c.w("eight") - 0.02:
        c.chip("8 ENTRIES", W // 2, CONTENT_TOP + 200,
               c.RED, c.p(c.w("eight"), 0.3), size=34,
               fill=mix(c.CARD, c.RED, 0.22))
    if c.lt >= c.w("tree") - 0.02:
        c.chip("→ RED-BLACK TREE", W // 2, CONTENT_TOP + 300,
               c.GOLD, c.p(c.w("tree"), 0.3), size=34)
    if c.lt >= c.w("log") - 0.02:
        c.chip("O(log n) WORST CASE", W // 2, CONTENT_TOP + 400,
               c.GOLD, c.p(c.w("log"), 0.3), size=36)
    if c.lt >= c.w("Java") - 0.02:
        c.chip("JAVA 8+", W // 2, CONTENT_TOP + 500,
               c.CYAN, c.p(c.w("Java"), 0.3), size=34)


def s_resize(c):
    c.badge()
    c.title("5. RESIZE AT 0.75", color=c.CYAN, size=54)
    # load factor bar — jumps on spoken words for sync
    lf = 0.28
    if c.lt >= c.w("about") - 0.02:
        lf = 0.45
    if c.lt >= c.w("seventy") - 0.02:
        lf = 0.62
    if c.lt >= c.w("full") - 0.02:
        # hard snap to 0.75 ON "full"
        lf = 0.75
    bar_x0, bar_x1 = SAFE_X + 40, W - SAFE_X - 40
    bar_y = CONTENT_TOP + 80
    rr(c.draw, [bar_x0, bar_y, bar_x1, bar_y + 70], 18, fill=c.CARD, outline=c.MUTED, width=2)
    fill_x = bar_x0 + int((bar_x1 - bar_x0) * lf)
    col = c.GOLD if lf < 0.74 else c.RED
    rr(c.draw, [bar_x0 + 4, bar_y + 4, fill_x, bar_y + 66], 14, fill=mix(c.CARD, col, 0.55))
    mx = bar_x0 + int((bar_x1 - bar_x0) * 0.75)
    c.draw.line([(mx, bar_y - 10), (mx, bar_y + 80)], fill=c.RED, width=4)
    c.draw.text((mx - 40, bar_y + 90), "0.75", font=font(32, 800), fill=c.RED)

    if c.lt >= c.w("about") - 0.02:
        c.chip("FILLING UP…", W // 2, CONTENT_TOP + 240,
               c.ACCENT, c.p(c.w("about"), 0.2), size=32)
    if c.lt >= c.w("seventy") - 0.02:
        c.chip("LOAD FACTOR 0.75", W // 2, CONTENT_TOP + 330,
               c.GOLD, c.p(c.w("seventy"), 0.2), size=36)
    if c.lt >= c.w("full") - 0.02:
        c.chip("MAP IS FULL → RESIZE", W // 2, CONTENT_TOP + 430,
               c.RED, c.p(c.w("full"), 0.2), size=34, fill=mix(c.CARD, c.RED, 0.25))
    if c.lt >= c.w("doubles") - 0.02:
        c.chip("8 BUCKETS → 16", W // 2, CONTENT_TOP + 530,
               c.CYAN, c.p(c.w("doubles"), 0.2), size=40)
    if c.lt >= c.w("spreads") - 0.02:
        c.chip("ENTRIES RE-HASH / SPREAD", W // 2, CONTENT_TOP + 630,
               c.GREEN, c.p(c.w("spreads"), 0.2), size=30)


def s_payoff(c):
    c.badge()
    c.title("THE INTERVIEW PAYOFF", color=c.GOLD, size=50)
    y = CONTENT_TOP + 40
    items = [
        ("bad hashCode()", "O(1) collapses", c.RED, "bad"),
        ("turns slow", "O(log n) / O(n)", c.GOLD, "turns"),
        ("or worse", "one giant bucket", c.RED, "worse"),
        ("override equals", "+ hashCode", c.CYAN, "equals"),
        ("BOTH together", "never one alone", c.GREEN, "both"),
        ("save this", "tree@8 · 0.75 · ×2", c.ACCENT, "Save"),
    ]
    for head, sub, col, word in items:
        t0 = c.w(word) - 0.05
        if c.lt < t0:
            continue
        kk = ease_out(clamp01((c.lt - t0) / 0.28))
        oy = int((1 - kk) * 24)
        x1 = min(W - SAFE_X - 20, TEXT_RIGHT_LOWER if y + oy > 960 else W - SAFE_X - 20)
        rr(c.draw, [SAFE_X + 20, y + oy, x1, y + oy + 88], 16,
           fill=mix(c.CARD, col, 0.14), outline=col, width=3)
        c.draw.text((SAFE_X + 48, y + oy + 12), head, font=font(32, 800), fill=col)
        c.draw.text((SAFE_X + 48, y + oy + 50), sub, font=font(26, 600), fill=c.MUTED)
        y += 98


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 160) // 2, CONTENT_TOP + 20 + int((1 - k) * 24)), 160, c.ACCENT, alpha=k)
    ctext(c.draw, "Save this for your", CONTENT_TOP + 220, font(52, 800), c.WHITE)
    ctext(c.draw, "next Java interview", CONTENT_TOP + 300, font(56, 800), c.GOLD)
    if c.lt >= c.w("Java") - 0.02:
        c.chip("JAVA INTERVIEW", W // 2, CONTENT_TOP + 400,
               c.GOLD, c.p(c.w("Java"), 0.3), size=32)
    if c.lt >= c.w("friend") - 0.02:
        c.chip("SEND TO A JAVA DEV", W // 2, CONTENT_TOP + 480,
               c.CYAN, c.p(c.w("friend"), 0.3), size=32)
    if c.lt >= c.w("hashCode") - 0.02:
        c.chip("STOP FREESTYLING hashCode", W // 2, CONTENT_TOP + 560,
               c.RED, c.p(c.w("hashCode"), 0.3), size=28)
    if c.lt >= c.w("bytecodemedia") - 0.02:
        c.chip("@bytecodemedia", W // 2, CONTENT_TOP + 640,
               c.MUTED, c.p(c.w("bytecodemedia"), 0.3), size=28)


SEGMENTS = [
    R.Segment(
        "hook",
        "Every Java interview asks this. What actually happens when you call map put?",
        s_hook,
        beats=["Java", "asks", "actually", "put"],
    ),
    R.Segment(
        "put",
        "Picture a post office with sorting boxes. Those boxes are the buckets. put drops your key into one.",
        s_put,
        beats=["post", "boxes", "buckets", "put", "one"],
    ),
    R.Segment(
        "hash",
        "First, hashCode turns the key into a number, then that number becomes a bucket index.",
        s_hash,
        beats=["hashCode", "turns", "number", "bucket", "index"],
    ),
    R.Segment(
        "bucket",
        "If that bucket is empty, it stores the entry. Average case, that's O of one — fast.",
        s_bucket,
        beats=["bucket", "empty", "stores", "Average", "fast"],
    ),
    R.Segment(
        "equals",
        "If two keys land in the same bucket, HashMap walks the list and calls equals to find a match.",
        s_equals,
        beats=["keys", "same", "walks", "equals", "match"],
    ),
    R.Segment(
        "tree",
        "When one list hits eight entries, Java eight turns it into a red-black tree, so worst case is O of log n.",
        s_tree,
        beats=["list", "eight", "Java", "tree", "log"],
    ),
    R.Segment(
        "resize",
        "When the map is about seventy five percent full, it doubles the buckets and spreads the entries out.",
        s_resize,
        beats=["about", "seventy", "full", "doubles", "spreads"],
    ),
    R.Segment(
        "payoff",
        "A bad hashCode turns O of one into O of log n or worse. Override equals and hashCode both. Save this.",
        s_payoff,
        beats=["bad", "turns", "worse", "equals", "both", "Save"],
    ),
    R.Segment(
        "cta",
        "Save this for your next Java interview, and send it to a friend who still freestyles hashCode. Follow bytecodemedia.",
        s_cta,
        beats=["Java", "friend", "hashCode", "bytecodemedia"],
    ),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="Java HashMap internals — Asked in every Java interview",
    slot_note="Calendar V2 Day 2 slot 1 (11:00 PKT, 2026-09-27) · IG + FB",
    badge="JAVA INTERVIEW",
    theme_prefer=None,
    topic_type="code",
    font_prefer=None,  # rotate away from archivo_narrow_warning
    segments=SEGMENTS,
    cover_title="Java HashMap Internals",
    cover_topic_key="java",
    cover_subline="Asked in every interview",
    seo_topic="Java HashMap internals interview",
    caption_line1="Java HashMap internals: what map.put really does",
    caption_line2="(unused)",
    caption_body="(unused)",
    caption_cta="Save this for your next Java interview. Follow @bytecodemedia for daily dev tips.",
    alt_text=(
        "Animated Java interview explainer: HashMap put() flow with post-office bucket metaphor — "
        "hashCode to bucket index, equals on collision, red-black tree at 8 entries, resize at 0.75 load factor, "
        "and why equals and hashCode must be overridden together."
    ),
    hook={
        "options": [
            {
                "formula": "RP",
                "spoken": "Every Java interview asks this. What actually happens when you call map put?",
                "screen": "ASKED IN EVERY JAVA INTERVIEW",
                "score": 19,
            },
            {
                "formula": "CG",
                "spoken": "map put looks like one line. Under the hood it is five steps.",
                "screen": "map.put IS 5 STEPS",
                "score": 16,
            },
            {
                "formula": "SC",
                "spoken": "A bad hashCode turns your HashMap from O of one into a linked list.",
                "screen": "BAD hashCode = SLOW MAP",
                "score": 17,
            },
        ],
        "chosen": 0,
        "reason": (
            "Interview framing stops Java/backend scrollers immediately; on-screen promise matches the spoken line; "
            "B gives away the structure; C is strong but less broadly stopping than the interview callout."
        ),
        "open_loop": "What does map.put really do? -> five steps + payoff (equals+hashCode together) near the end",
    },
    topic_score={"B": 5, "T": 4, "E": 4, "S": 5, "F": 5},  # 23/25
    sources=[
        "OpenJDK HashMap.java (treeifyBin TREEIFY_THRESHOLD=8, DEFAULT_LOAD_FACTOR=0.75, resize ×2): "
        "https://github.com/openjdk/jdk/blob/master/src/java.base/share/classes/java/util/HashMap.java",
        "Java SE 21 HashMap docs: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html",
        "Effective Java (Bloch) Item 11: always override hashCode when you override equals",
        "Box demo: javac+java assets/HashMapDemo.java → ASSERT_OK good=ok bad=null size=2 (snippet_output.txt)",
    ],
    stickers=[
        R.Sticker("ASKED IN INTERVIEWS", seg="hook", at="Java", x=W // 2, y=1280, angle=-6,
                  fill=R.GOLD, color=(30, 22, 8), until="actually"),
        R.Sticker("BUCKETS", seg="put", at="boxes", x=W // 2, y=1280, angle=5, fill=R.CYAN),
        R.Sticker("O(1)", seg="bucket", at="fast", x=W // 2, y=1280, angle=-7, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("TREE@8", seg="tree", at="eight", x=W // 2, y=1280, angle=6, fill=R.RED),
        R.Sticker("0.75", seg="resize", at="seventy", x=W // 2, y=1280, angle=-5, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("BOTH", seg="payoff", at="both", x=W // 2, y=1280, angle=7, fill=R.GREEN, color=(10, 30, 20)),
    ],
    dock=R.Dock(
        items=["Hook", "Boxes", "Hash", "Bucket", "Equals", "Tree", "Resize", "Rule", "Save"],
        steps=["hook", "put", "hash", "bucket", "equals", "tree", "resize", "payoff", "cta"],
    ),
)

if __name__ == "__main__":
    R.main(SPEC)
