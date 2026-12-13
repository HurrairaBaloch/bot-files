#!/usr/bin/env python3
"""JS event loop trap — 'Guess the output'. Calendar V2 Day 1 slot 1 (11:00 PKT 2026-09-26).
Built with pipeline/build_reel_v2.py. Snippet verified in Node v20.19.2 -> A D C B (assets/snippet_output.txt).
Run: /workspace/.venv-ig/bin/python build.py [--plan | --preview 0,1.5 | --safe-check]
Safe zone (user, 2026-09-26, top heading was cut off): layout moved down onto R.TEXT_TOP / R.TITLE_Y / R.CONTENT_TOP;
all text inside SAFE_TOP/SAFE_BOTTOM/SAFE_SIDE, enforced by the build's safe-zone check. NOTE: the published out/reel.mp4
(posted 2026-09-26 11:00 PKT) was rendered with the OLD layout (badge y=320, title y=410); this file is the fixed layout.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v2 as R  # noqa: E402
from build_reel_v2 import W, SAFE_X, ease_out, ease_in_out, ease_back, clamp01, lerp, mix, font, mono, ts, rr, ctext  # noqa
from build_reel_v2 import TITLE_Y, CONTENT_TOP, TEXT_RIGHT_LOWER  # noqa  safe-zone layout lines (2026-09-26)

FOLDER = Path(__file__).resolve().parent
CODE = (FOLDER / "assets/snippet.js").read_text().strip().splitlines()
assert CODE == ['console.log("A");',
                'setTimeout(() => console.log("B"), 0);',
                'Promise.resolve().then(() => console.log("C"));',
                'console.log("D");']
ANSWER = (FOLDER / "assets/snippet_output.txt").read_text().split()[:4]
assert ANSWER == ["A", "D", "C", "B"], ANSWER

SEG_IDS = ["hook", "trap", "stack", "timeout", "promise", "sync", "loop", "answer", "rule", "cta"]


def gw(c, seg_id, word, n=0):
    """Global time of a word in any segment."""
    i = SEG_IDS.index(seg_id)
    return c.tl["segments"][i]["start"] + R.word_local(c.tl, i, word, n)


def gs(c, seg_id):
    i = SEG_IDS.index(seg_id)
    return 0.0 if i == 0 else c.tl["segments"][i]["start"]


def kp(c, t0, dur=0.45, ease=ease_out):
    return ease((c.t - t0) / dur)


# ---------- code card ----------
TOK = re.compile(r'("[^"]*")|(console|setTimeout|Promise)|(\.log|\.resolve|\.then)|(=>|\(\)|[(){};,.])|(\d+)|(\s+)|(\w+)')


def code_card(c, x, y, size, active=None, sweep=None, k_line=1.0):
    f = mono(size, 700)
    cw = f.getlength("M")
    lh = int(size * 1.75)
    pad = 26
    wmax = max(len(l) for l in CODE) * cw
    if x is None:
        x = int((W - (wmax + pad * 2)) / 2)
    x1 = x + wmax + pad * 2
    y1 = y + lh * len(CODE) + pad * 2 - (lh - size) // 2
    rr(c.draw, [x, y, x1, y1], 26, fill=c.CARD, outline=mix(c.CARD, c.WHITE, 0.25), width=2)
    for d, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        c.draw.ellipse([x + 22 + d * 26, y - 30, x + 38 + d * 26, y - 14], fill=col)
    for i, line in enumerate(CODE):
        ly = y + pad + i * lh
        if active == i or (sweep is not None and abs(sweep - i) < 0.5):
            a = k_line if active == i else 1 - abs(sweep - i) * 2
            rr(c.draw, [x + 10, ly - 10, x1 - 10, ly + size + 14], 12, fill=mix(c.CARD, c.ACCENT, 0.22 * a),
               outline=mix(c.CARD, c.ACCENT, 0.9 * a), width=2)
        cx = x + pad
        for m in TOK.finditer(line):
            s = m.group(0)
            col = (c.GOLD if m.group(1) else c.CYAN if m.group(2) else c.GREEN if m.group(3) else
                   mix(c.MUTED, c.WHITE, 0.3) if m.group(4) else c.RED if m.group(5) else c.WHITE)
            if not m.group(6):
                c.draw.text((cx, ly), s, font=f, fill=col, features=["-liga", "-calt"])  # show => literally
            cx += cw * len(s)
    return (x, y, x1, y1, lh, pad, cw)


def line_anchor(card, i):
    x, y, x1, y1, lh, pad, cw = card
    return x1 + 56, y + pad + i * lh + 12    # just outside the card, so the code stays readable


# ---------- tokens ----------
TCOL = {"A": None, "B": R.CYAN, "C": R.GREEN, "D": None}


def tile(c, letter, cx, cy, size=86, k=1.0, col=None, alpha_fill=0.0):
    col = col or TCOL[letter] or c.ACCENT
    if k <= 0:
        return
    s = size * (0.6 + 0.4 * ease_back(k)) if k < 1 else size
    rr(c.draw, [cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], int(s * 0.22), fill=mix(c.CARD, col, 0.18 + alpha_fill),
       outline=col, width=4)
    f = mono(int(s * 0.58), 800)
    tw, th = ts(c.draw, letter, f)
    c.draw.text((cx - tw / 2, cy - th / 2 - s * 0.12), letter, font=f, fill=c.WHITE)


# board geometry (explanation scenes) — safe zone 2026-09-26: everything below the headline box (CONTENT_TOP = 640),
# shifted +40..+100 px from the first layout; the queue tokens stay left of TEXT_RIGHT_LOWER (like/comment column)
CODE_Y = CONTENT_TOP                    # 640 (was 540); window dots at CODE_Y-30
BOARD_Y = CODE_Y + 260                  # 900: top of the queue boxes (code card ends ~851)
STACK = (80, BOARD_Y, 470, BOARD_Y + 260)
MICRO = (510, BOARD_Y, 1000, BOARD_Y + 122)
TASK = (510, BOARD_Y + 140, 1000, BOARD_Y + 260)
OUT = (80, BOARD_Y + 310, 1000, BOARD_Y + 450)
OUT_SLOT = [(300 + i * 130, OUT[1] + 70) for i in range(4)]
BOARD_CHIP_Y = OUT[3] + 80              # 1430: board chips (was 1390)
QUEUE_TOKEN_DX = 110                    # token x offset inside MICRO/TASK (was 150; keeps B left of the button column while it moves)


def box(c, rect, label, sub, col, k=1.0, glow=0.0):
    if k <= 0:
        return
    x0, y0, x1, y1 = rect
    oy = int((1 - ease_out(k)) * 24)
    rr(c.draw, [x0, y0 + oy, x1, y1 + oy], 22, fill=mix(c.CARD, col, 0.08 + 0.18 * glow), outline=col, width=3 + int(3 * glow))
    c.draw.text((x0 + 24, y0 + 16 + oy), label, font=font(30, 800), fill=col)
    c.draw.text((x0 + 24, y0 + 56 + oy), sub, font=font(26, 600), fill=c.MUTED)


def board(c):
    """Shared state for scenes stack..loop, driven by global word times."""
    c.badge()
    c.title("THE EVENT LOOP", color=c.ACCENT)
    t = c.t
    # active code line
    act = None
    for i, (sid, w) in enumerate((("stack", "line"), ("timeout", None), ("promise", None), ("sync", None))):
        st = gw(c, sid, w) if w else gs(c, sid)
        if t >= st:
            act, act_t = i, st
    if t >= gs(c, "loop"):
        act = None
    card = code_card(c, None, CODE_Y, 24, active=act, k_line=kp(c, act_t, 0.25) if act is not None else 1)
    # boxes
    empty = t >= gw(c, "loop", "empty")
    def flash(*times, hold=0.75):
        """Glow that starts ON the word (voice sync): 0.12 s rise from the word start, then fades over `hold`."""
        v = 0.0
        for tt in times:
            d = t - tt
            if d >= 0:
                v = max(v, d / 0.12 if d < 0.12 else clamp01(1 - (d - 0.12) / hold))
        return v
    micro_glow = max(flash(gw(c, "promise", "microtask")), flash(gw(c, "loop", "microtask"), hold=1.2))
    task_glow = max(flash(gw(c, "timeout", "task")), flash(gw(c, "loop", "B"), hold=1.2))
    stack_glow = flash(gw(c, "stack", "stack"), gw(c, "stack", "prints"), gw(c, "sync", "normal"), gw(c, "loop", "empty"))
    box(c, STACK, "CALL STACK", "runs code right now", c.ACCENT, kp(c, gs(c, "stack")), stack_glow)
    box(c, TASK, "TASK QUEUE", "timers wait here", c.CYAN, kp(c, gw(c, "timeout", "scheduled")), task_glow)
    box(c, MICRO, "MICROTASK QUEUE", "promise callbacks wait", c.GREEN, kp(c, gw(c, "promise", "microtask")), micro_glow)
    # output bar
    out_glow = flash(gw(c, "stack", "away"), gw(c, "sync", "prints"), gw(c, "loop", "C"), gw(c, "loop", "B"))
    rr(c.draw, OUT, 22, fill=mix(c.CARD, c.GOLD, 0.16 * out_glow), outline=mix(mix(c.CARD, c.WHITE, 0.3), c.GOLD, out_glow),
       width=2 + int(3 * out_glow))
    c.draw.text((OUT[0] + 24, OUT[1] + 52), "OUTPUT", font=font(30, 800), fill=c.MUTED)
    # stack content
    sx, sy = (STACK[0] + STACK[2]) / 2, STACK[1] + 170
    if empty:
        k = kp(c, gw(c, "loop", "empty"), 0.3)
        ctext(c.draw, "EMPTY", sy - 30 + int((1 - k) * 20), font(44, 800), mix(c.CARD, c.GOLD, k), cx=int(sx))
    # event loop arrow (rotating ring) from "loop"
    if t >= gw(c, "loop", "loop"):
        import math
        k = kp(c, gw(c, "loop", "loop"), 0.3)
        cx, cy, r = 490, (MICRO[3] + TASK[1]) // 2, 34
        ang = (t - gw(c, "loop", "loop")) * 5
        c.draw.arc([cx - r, cy - r, cx + r, cy + r], math.degrees(ang), math.degrees(ang) + 280, fill=c.GOLD, width=8)
        ex, ey = cx + r * math.cos(ang + math.radians(280)), cy + r * math.sin(ang + math.radians(280))
        c.draw.ellipse([ex - 9, ey - 9, ex + 9, ey + 9], fill=c.GOLD)
        c.chip("EVENT LOOP", W // 2, BOARD_CHIP_Y, c.GOLD, k, size=30)
    # tokens: list of (appear_t, [(t_move, dest_xy)...])
    L = lambda i: line_anchor(card, i)
    mq = ((MICRO[0] + MICRO[2]) / 2 + QUEUE_TOKEN_DX, (MICRO[1] + MICRO[3]) / 2)
    tq = ((TASK[0] + TASK[2]) / 2 + QUEUE_TOKEN_DX, (TASK[1] + TASK[3]) / 2)
    plan = {
        "A": (gw(c, "stack", "line"), L(0), [(gw(c, "stack", "prints"), (sx, sy)), (gw(c, "stack", "away") , OUT_SLOT[0])]),
        "B": (gw(c, "timeout", "setTimeout"), L(1), [(gw(c, "timeout", "task"), tq), (gw(c, "loop", "B"), OUT_SLOT[3])]),
        "C": (gw(c, "promise", "promise"), L(2), [(gw(c, "promise", "microtask"), mq), (gw(c, "loop", "C"), OUT_SLOT[2])]),
        "D": (gw(c, "sync", "Line"), L(3), [(gw(c, "sync", "normal"), (sx, sy)), (gw(c, "sync", "prints"), OUT_SLOT[1])]),
    }
    for letter, (t_in, p0, moves) in plan.items():
        if t < t_in:
            continue
        pos = p0
        for tm, dest in moves:
            k = ease_out((t - tm) / 0.5)      # moves start visibly on the word (voice sync)
            if k <= 0:
                break
            pos = (lerp(pos[0], dest[0], k), lerp(pos[1], dest[1], k))
        tile(c, letter, pos[0], pos[1], 92, kp(c, t_in, 0.3))
    return card


# ---------- scenes ----------
HOOK_CODE_Y = CONTENT_TOP + 40         # 680 (was 600): frame-0 code card, window dots at 650
SLOTS_Y = 1100                          # was 1060 (code card ends ~944)
HOOK_CHIP_Y = 1290                      # was 1250


def slots(c, letters, k_show=1.0, pulse=0.0):
    for i in range(4):
        cx = W // 2 - 225 + i * 150
        if letters and i < len(letters) and letters[i]:
            tile(c, letters[i][0], cx, SLOTS_Y, 120, letters[i][1], col=c.WHITE)
        else:
            k = ease_back(clamp01(k_show - i * 0.12)) if k_show < 1 + 0.36 else 1
            if k <= 0:
                continue
            s = 120 * (0.6 + 0.4 * min(1, k)) * (1 + 0.05 * pulse)
            rr(c.draw, [cx - s / 2, SLOTS_Y - s / 2, cx + s / 2, SLOTS_Y + s / 2], 26, fill=c.CARD, outline=c.GOLD, width=4)
            f = font(int(s * 0.5), 800)
            tw, th = ts(c.draw, "?", f)
            c.draw.text((cx - tw / 2, SLOTS_Y - th / 2 - s * 0.1), "?", font=f, fill=c.GOLD)


def s_hook(c):
    """Frame 0: headline + full code visible at full opacity; highlight sweeps the lines immediately."""
    import math
    c.badge()
    c.title("GUESS THE OUTPUT", color=c.GOLD, size=62)
    sweep = (c.lt * 2.6) % 4.6 - 0.3          # moving highlight from frame 0
    code_card(c, None, HOOK_CODE_Y, 32, sweep=sweep)
    # answer slots visible (full opacity) on frame 0; they breathe from frame 0 and bounce on "Guess"
    pulse = math.sin(c.lt * 7) * 0.6
    if c.lt >= c.w("Guess"):
        pulse += 2.5 * max(0.0, 1 - (c.lt - c.w("Guess")) / 0.5)
    slots(c, None, 2, pulse)
    if c.lt >= c.w("print"):
        c.chip("PAUSE & GUESS", W // 2, HOOK_CHIP_Y, c.WHITE, (c.lt - c.w("print")) / 0.3, size=32)


def s_trap(c):
    c.badge()
    c.title("GUESS THE OUTPUT", color=c.GOLD, size=62)
    sweep = None
    if c.w("top") - 0.05 <= c.lt <= c.w("trap"):
        sweep = (c.lt - c.w("top") + 0.05) / max(0.3, c.w("trap") - c.w("top")) * 4.2 - 0.2   # top -> bottom
    card = code_card(c, None, HOOK_CODE_Y, 32, sweep=sweep)
    if sweep is not None:
        x, y, x1, y1 = card[:4]
        k = clamp01((c.lt - c.w("top") + 0.05) / 0.9)
        c.arrow(x1 + 30, y + 10, x1 + 30, y + 10 + (y1 - y - 20) * k, c.GOLD, width=8, k=1.0) if x1 + 40 < W else None
        c.chip("TOP → BOTTOM?", W // 2, HOOK_CHIP_Y, c.GOLD, k * 1.3, size=36)
    marks = [("A", c.w("A")), ("B", c.w("B")), ("C", c.w("C")), ("D", c.w("D"))]
    letters = [(l, clamp01((c.lt - t0) / 0.25)) if c.lt >= t0 else None for l, t0 in marks]
    slots(c, letters, 2)
    if c.lt >= c.w("trap") - 0.05:
        k = ease_out((c.lt - c.w("trap") + 0.05) / 0.3)
        x0, x1 = W // 2 - 300, W // 2 - 300 + 600 * k
        c.draw.line([(x0, SLOTS_Y + 50), (x1, SLOTS_Y - 50)], fill=c.RED, width=12)
        c.chip("THE TRAP", W // 2, HOOK_CHIP_Y, c.RED, k * 1.2, size=40, fill=mix(c.CARD, c.RED, 0.25))


def s_board(c):
    board(c)
    t = c.t
    if c.seg["id"] == "timeout" and t >= gw(c, "timeout", "zero"):
        c.chip("0 ms ≠ NOW", W // 2, BOARD_CHIP_Y, c.CYAN, (t - gw(c, "timeout", "zero")) / 0.3, size=34)
    if c.seg["id"] == "stack" and t >= gw(c, "stack", "one"):
        c.chip("ONE THING AT A TIME", W // 2, BOARD_CHIP_Y, c.ACCENT, (t - gw(c, "stack", "one")) / 0.3, size=36)
    if c.seg["id"] == "promise" and t >= gw(c, "promise", "somewhere"):
        c.chip("DIFFERENT QUEUE", W // 2, BOARD_CHIP_Y, c.GREEN, (t - gw(c, "promise", "somewhere")) / 0.3, size=30)
    if c.seg["id"] == "sync" and t >= gw(c, "sync", "normal"):
        c.chip("NORMAL CODE = NOW", W // 2, BOARD_CHIP_Y, c.ACCENT, (t - gw(c, "sync", "normal")) / 0.3, size=30)


def s_answer(c):
    c.badge()
    c.title("THE ANSWER", color=c.GREEN, size=62)
    times = [c.w("A"), c.w("D"), c.w("C"), c.w("B")]
    for i, (letter, t0) in enumerate(zip(ANSWER, times)):
        if c.lt >= t0 - 0.05:
            tile(c, letter, W // 2 - 270 + i * 180, 860, 160, clamp01((c.lt - t0 + 0.05) / 0.3))
    if c.lt >= c.w("answer"):
        k = c.p(c.w("answer"), 0.3)
        f = mono(52, 700)
        wrong = "not A B C D"
        tw, th = ts(c.draw, wrong, f)
        y = 1050 + int((1 - k) * 16)
        c.draw.text(((W - tw) / 2, y), wrong, font=f, fill=mix(c.BG, c.MUTED, k))
        c.draw.line([((W - tw) / 2 - 10, y + th / 2 + 6), ((W + tw) / 2 + 10, y + th / 2 + 6)], fill=mix(c.BG, c.RED, k), width=5)
    if c.lt >= c.w("B") + 0.2:
        c.chip("CHECKED IN NODE.JS", W // 2, 1240, c.GREEN, (c.lt - c.w("B") - 0.2) / 0.3, size=30)


def s_rule(c):
    c.badge()
    c.title("THE RULE", color=c.GOLD, size=62)
    rows = [("1", "Normal code", "call stack", c.ACCENT, "normal"),
            ("2", "Promises", "microtask queue", c.GREEN, "promises"),
            ("3", "Timers", "task queue", c.CYAN, "timers")]
    y = CONTENT_TOP + 10                # 650 (was 640)
    for num, head, sub, col, word in rows:
        t0 = c.w(word) - 0.05
        if c.lt >= t0:
            k = ease_out((c.lt - t0) / 0.3)
            oy = int((1 - k) * 30)
            rr(c.draw, [90, y + oy, W - 90, y + oy + 170], 26, fill=c.CARD, outline=col, width=4)
            rr(c.draw, [120, y + oy + 35, 220, y + oy + 135], 22, fill=mix(c.CARD, col, 0.35), outline=col, width=3)
            ctext(c.draw, num, y + oy + 48, font(60, 800), c.WHITE, cx=170)
            c.draw.text((260, y + oy + 30), head, font=font(52, 800), fill=col)
            c.draw.text((262, y + oy + 104), sub, font=font(32, 600), fill=c.MUTED)
        y += 200
    if c.lt >= c.w("timers") + 0.5:
        c.chip("SAVE THIS", W // 2, 1340, c.GOLD, (c.lt - c.w("timers") - 0.5) / 0.3, size=34)


def s_cta(c):
    c.badge()
    k = c.p(0.0, 0.35)
    c.icon("send", ((W - 170) // 2, CONTENT_TOP - 20 + int((1 - k) * 30)), 170, c.ACCENT, alpha=k)
    ctext(c.draw, "Send this to", 830, font(58, 800), c.WHITE)
    ctext(c.draw, "a dev friend", 910, font(66, 800), c.ACCENT)
    if c.lt >= c.w("friend"):
        c.chip("DID THEY GET A D C B?", W // 2, 1100, c.GOLD, (c.lt - c.w("friend")) / 0.3, size=34)
    if c.lt >= c.w("right"):
        c.chip("@bytecodemedia", W // 2, 1220, c.MUTED, (c.lt - c.w("right")) / 0.3, size=30)


SEGMENTS = [
    R.Segment("hook", "Four lines of JavaScript. Guess the order they print.", s_hook, beats=["Guess", "print"]),
    R.Segment("trap", "If you said A, B, C, D, top to bottom, that's the trap.", s_trap, beats=["A", "C", "top", "trap"]),
    R.Segment("stack", "JavaScript runs one thing at a time, on the call stack. So line one prints A right away.",
              s_board, beats=["one", "stack", "line", "prints", "away"]),
    R.Segment("timeout", "setTimeout doesn't run B now. Even with zero milliseconds, B is scheduled for later, in the task queue.",
              s_board, beats=["setTimeout", "zero", "scheduled", "task"]),
    R.Segment("promise", "The promise callback goes somewhere else: the microtask queue.", s_board,
              beats=["promise", "somewhere", "microtask"]),
    R.Segment("sync", "Line four is normal code, so D prints right after A.", s_board, beats=["Line", "normal", "prints"]),
    R.Segment("loop", "Now the stack is empty. The event loop empties the microtask queue first, so C prints. Only then does B run, last.",
              s_board, beats=["empty", "loop", "microtask", "C", "B"]),
    R.Segment("answer", "So the answer is A, D, C, B.", s_answer, beats=["answer", "D", "B"]),
    R.Segment("rule", "Remember the rule: normal code first, then promises, then timers.", s_rule,
              beats=["normal", "promises", "timers"]),
    R.Segment("cta", "Send this to a dev friend and see if they get it right.", s_cta, beats=["friend", "right"]),
]
assert [s.id for s in SEGMENTS] == SEG_IDS

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="JavaScript event loop trap — Guess the output",
    slot_note="Calendar V2 Day 1 slot 1 (11:00 PKT, 2026-09-26)",
    badge="JS INTERVIEW TRAP",
    theme_prefer="graphite_orange",
    topic_type="code",                  # fonts.py: code / JS interview trap -> Inter Tight or Inter + JetBrains Mono
    font_prefer="inter_tight_code",     # display-optimised Inter cut: big tight headlines next to JetBrains Mono code
    segments=SEGMENTS,
    cover_title="JavaScript Event Loop",
    cover_topic_key="javascript",
    cover_subline="Guess the output",
    seo_topic="Node.js event loop explained",
    caption_line1="JavaScript event loop explained: guess the output",
    caption_line2=("A classic JavaScript interview question: why setTimeout with 0 ms runs after a Promise, "
                   "explained with the call stack, the microtask queue and the task queue."),
    caption_body=(
        "WHAT: These four lines print A, D, C, B, not A, B, C, D (checked in Node.js v20).\n\n"
        "HOW:\n"
        "• Normal code runs first on the call stack: A, then D\n"
        "• Promise callbacks wait in the microtask queue: C\n"
        "• setTimeout callbacks wait in the task queue, even with 0 ms: B\n"
        "• When the stack is empty, the event loop runs every microtask before the next task\n\n"
        "Takeaway: normal code first, then promises, then timers."),
    caption_cta="Send this to a dev friend and see if they get it right. Save it for your next JavaScript interview.",
    alt_text=("JavaScript event loop explained: an animated code puzzle where four console.log lines print A, D, C, B, "
              "showing the call stack, the microtask queue for promises and the task queue for setTimeout."),
    hook={
        "options": [
            {"formula": "CG", "spoken": "Four lines of JavaScript. Guess the order they print.", "screen": "GUESS THE OUTPUT", "score": 18},
            {"formula": "MC", "spoken": "setTimeout with zero milliseconds doesn't run when you think.", "screen": "setTimeout(0) ISN'T INSTANT", "score": 15},
            {"formula": "SC", "spoken": "Line four of this code prints before line two. Here's why.", "screen": "LINE 4 BEATS LINE 2", "score": 16},
        ],
        "chosen": 0,
        "reason": ("Interactive curiosity gap: the code is readable on frame 0, so viewers stop to guess (watch time) and want "
                   "to test friends (sends/comments). B gives away the key idea too early; C is clever but needs a second "
                   "read, so it stops the scroll less."),
        "open_loop": "Which order do the 4 lines print? -> answer A, D, C, B revealed in the 'answer' scene near the end, then the rule",
    },
    topic_score={"B": 4, "T": 4, "E": 4, "S": 5, "F": 5},
    sources=[
        "Node.js v20.19.2 run on the box: node assets/snippet.js -> A D C B (assets/snippet_output.txt, 5/5 runs identical)",
        "HTML Standard, event loop processing model (microtask checkpoint after each task): https://html.spec.whatwg.org/multipage/webappapis.html#event-loop-processing-model",
        "Node.js docs, The Node.js Event Loop: https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick",
        "MDN, Using microtasks in JavaScript: https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/Microtask_guide",
    ],
)

if __name__ == "__main__":
    R.main(SPEC)
