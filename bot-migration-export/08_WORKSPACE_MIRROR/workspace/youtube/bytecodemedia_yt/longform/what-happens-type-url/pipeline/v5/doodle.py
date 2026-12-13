"""Hand-drawn doodle icon set + duel / iconflow scenes (claude-code-vs-cursor).
All icons are drawn procedurally with the wobble-marker primitives in wb.py (original artwork, no
third-party icons, no vendor logos)."""
from __future__ import annotations
import math
import wb as WB

INK, RED, GREEN, BLUE, YEL, INK2 = WB.INK, WB.RED, WB.GREEN, WB.BLUE, WB.YEL, WB.INK2
clamp, P, T, eio = WB.clamp, WB.P, WB.T, WB.eio


def _steps(k, parts):
    n = len(parts)
    for i, f in enumerate(parts):
        kk = clamp(k * n - i)
        if kk > 0:
            f(kk)


def L(c, a, b, kk, col, seed, w=9):
    WB.stroke(c, WB.wobble(a, b, seed, 3), kk, col, w, pen=False)


def icon(c, name, cx, cy, s, k, col=INK, seed=1, fill=None):
    """Draw icon `name` centred at (cx,cy), half-size s, progress k (0..1)."""
    if k <= 0:
        return
    x0, y0, x1, y1 = cx - s, cy - s * 0.75, cx + s, cy + s * 0.75
    w = max(6, int(s / 13))
    if name == "terminal":
        def frame(kk): WB.rbox(c, x0, y0, x1, y1, kk, INK, seed, w, fill=(40, 44, 56))
        def bar(kk): L(c, (x0, y0 + s * 0.28), (x1, y0 + s * 0.28), kk, INK, seed + 1, w)
        def dots(kk):
            for j, cc in enumerate((RED, YEL, GREEN)):
                r = s * 0.06 * kk
                X = x0 + s * 0.18 + j * s * 0.2
                c.d.ellipse([X - r, y0 + s * 0.14 - r, X + r, y0 + s * 0.14 + r], fill=cc)
        def chev(kk):
            WB.stroke(c, [(x0 + s * 0.3, cy - s * 0.12), (x0 + s * 0.62, cy + s * 0.12), (x0 + s * 0.3, cy + s * 0.36)], kk, GREEN, w + 3, pen=False)
        def cur(kk):
            if (c.t * 2) % 1 < 0.6:
                L(c, (x0 + s * 0.8, cy + s * 0.38), (x0 + s * 0.8 + s * 0.45 * kk, cy + s * 0.38), 1, (240, 240, 240), seed + 2, w + 2)
        _steps(k, [frame, bar, dots, chev, cur])
    elif name == "editor":
        def frame(kk): WB.rbox(c, x0, y0, x1, y1, kk, INK, seed, w, fill=(255, 255, 255))
        def side(kk): L(c, (x0 + s * 0.5, y0), (x0 + s * 0.5, y1), kk, INK, seed + 1, w)
        def tabs(kk):
            WB.rbox(c, x0 + s * 0.6, y0 + s * 0.08, x0 + s * 1.05, y0 + s * 0.3, kk, BLUE, seed + 2, max(4, w - 3))
        def lines(kk):
            for j, (ln, cc) in enumerate(((0.9, BLUE), (0.6, INK), (1.1, GREEN), (0.7, INK))):
                X = x0 + s * 0.68
                Y = y0 + s * 0.52 + j * s * 0.24
                L(c, (X, Y), (X + s * ln * clamp(kk * 4 - j), Y), 1 if kk * 4 - j >= 1 else clamp(kk * 4 - j), cc, seed + 3 + j, w)
        def files(kk):
            for j in range(3):
                Y = y0 + s * 0.5 + j * s * 0.25
                L(c, (x0 + s * 0.12, Y), (x0 + s * 0.38, Y), kk, INK2, seed + 9 + j, max(4, w - 3))
        _steps(k, [frame, side, tabs, files, lines])
    elif name == "coin":
        def ring(kk): WB.rcircle(c, cx, cy, s * 0.75, s * 0.75, kk, (196, 140, 20), seed, w + 2)
        def dollar(kk): WB.write(c, "$", cx, cy - s * 0.62, WB.MARKER, int(s * 1.05), (196, 140, 20), kk, center=True, pen=False)
        _steps(k, [ring, dollar])
    elif name == "clock":
        def ring(kk): WB.rcircle(c, cx, cy, s * 0.75, s * 0.75, kk, BLUE, seed, w + 2)
        def hands(kk):
            L(c, (cx, cy), (cx, cy - s * 0.5), kk, INK, seed + 1, w + 2)
            a = c.t * 1.5
            L(c, (cx, cy), (cx + s * 0.42 * math.cos(a), cy + s * 0.42 * math.sin(a)), kk, RED, seed + 2, w)
        _steps(k, [ring, hands])
    elif name == "chip":
        def body(kk): WB.rbox(c, cx - s * 0.5, cy - s * 0.5, cx + s * 0.5, cy + s * 0.5, kk, col, seed, w, fill=WB.mixc(WB.BG, col, 0.15))
        def pins(kk):
            for j in range(3):
                o = -s * 0.25 + j * s * 0.25
                for a, b in (((cx + o, cy - s * 0.5), (cx + o, cy - s * 0.75)), ((cx + o, cy + s * 0.5), (cx + o, cy + s * 0.75)),
                             ((cx - s * 0.5, cy + o), (cx - s * 0.75, cy + o)), ((cx + s * 0.5, cy + o), (cx + s * 0.75, cy + o))):
                    L(c, a, b, kk, col, seed + j, max(4, w - 2))
        def lab(kk): WB.write(c, "AI", cx, cy - s * 0.3, WB.MARKER, int(s * 0.5), col, kk, center=True, pen=False)
        _steps(k, [body, pins, lab])
    elif name == "gear":
        def ring(kk): WB.rcircle(c, cx, cy, s * 0.5, s * 0.5, kk, col, seed, w + 2)
        def teeth(kk):
            for j in range(8):
                a = j * math.pi / 4 + 0.3 * c.t
                L(c, (cx + s * 0.55 * math.cos(a), cy + s * 0.55 * math.sin(a)), (cx + s * 0.8 * math.cos(a), cy + s * 0.8 * math.sin(a)), kk, col, seed + j, w + 4)
        def hub(kk): WB.rcircle(c, cx, cy, s * 0.18, s * 0.18, kk, col, seed + 20, w)
        _steps(k, [ring, teeth, hub])
    elif name == "folder":
        def body(kk): WB.stroke(c, [(x0, y0 + s * 0.2), (x0 + s * 0.6, y0 + s * 0.2), (x0 + s * 0.75, y0 + s * 0.4), (x1, y0 + s * 0.4), (x1, y1), (x0, y1), (x0, y0 + s * 0.2)], kk, (196, 140, 20), w, pen=False)
        def files(kk):
            for j in range(3):
                Y = y0 + s * 0.7 + j * s * 0.25
                L(c, (x0 + s * 0.3, Y), (x1 - s * 0.3 - j * s * 0.3, Y), kk, INK2, seed + j, max(4, w - 3))
        _steps(k, [body, files])
    elif name == "clipboard":
        def board(kk): WB.rbox(c, cx - s * 0.6, y0 - s * 0.1, cx + s * 0.6, y1 + s * 0.15, kk, INK, seed, w, fill=(255, 250, 230))
        def lines(kk):
            for j in range(3):
                Y = y0 + s * 0.3 + j * s * 0.38
                WB.check(c, cx - s * 0.32, Y, s * 0.12, kk, GREEN, seed + j, max(4, w - 3))
                L(c, (cx - s * 0.1, Y), (cx + s * 0.42, Y), kk, INK, seed + 5 + j, max(4, w - 3))
        _steps(k, [board, lines])
    elif name == "pencil":
        a, b = (cx - s * 0.7, cy + s * 0.7), (cx + s * 0.6, cy - s * 0.6)
        def body(kk):
            WB.stroke(c, WB.wobble(a, b, seed, 2), kk, (240, 170, 40), int(s * 0.32), pen=False)
        def tip(kk):
            WB.stroke(c, [(a[0] - s * 0.1, a[1] + s * 0.1), a], kk, INK, int(s * 0.2), pen=False)
            L(c, (b[0] - s * 0.1, b[1] + s * 0.1), b, kk, RED, seed + 1, int(s * 0.32))
        _steps(k, [body, tip])
    elif name == "flask":
        def body(kk):
            WB.stroke(c, [(cx - s * 0.2, y0), (cx - s * 0.2, cy - s * 0.1), (cx - s * 0.65, y1), (cx + s * 0.65, y1), (cx + s * 0.2, cy - s * 0.1), (cx + s * 0.2, y0)], kk, INK, w, pen=False)
        def liq(kk):
            if kk > 0:
                c.d.polygon([(cx - s * 0.42, cy + s * 0.35), (cx + s * 0.42, cy + s * 0.35), (cx + s * 0.6, y1 - 6), (cx - s * 0.6, y1 - 6)], fill=GREEN + (int(160 * kk),))
        _steps(k, [body, liq])
    elif name == "loop":
        def arc(kk):
            pts = [(cx + s * 0.6 * math.cos(a / 40 * 5.2 - 1.2), cy + s * 0.6 * math.sin(a / 40 * 5.2 - 1.2)) for a in range(41)]
            WB.stroke(c, pts, kk, col, w + 2, pen=False)
        def head(kk):
            a = 5.2 - 1.2
            px, py = cx + s * 0.6 * math.cos(a), cy + s * 0.6 * math.sin(a)
            WB.stroke(c, [(px - s * 0.3, py - s * 0.05), (px, py), (px - s * 0.05, py - s * 0.32)], kk, col, w + 2, pen=False)
        _steps(k, [arc, head])
    elif name == "tabkey":
        def key(kk): WB.rbox(c, cx - s, cy - s * 0.45, cx + s, cy + s * 0.45, kk, INK, seed, w, fill=(255, 255, 255))
        def lab(kk):
            WB.write(c, "TAB", cx - s * 0.35, cy - s * 0.32, WB.MARKER, int(s * 0.5), INK, kk, center=True, pen=False)
            WB.rarrow(c, (cx + s * 0.25, cy), (cx + s * 0.8, cy), kk, BLUE, seed + 3, w, int(s * 0.2))
        _steps(k, [key, lab])
    elif name == "chips3":
        for j, cc in enumerate((BLUE, GREEN, RED)):
            icon(c, "chip", cx + (j - 1) * s * 0.85, cy + (j % 2) * s * 0.35 - s * 0.15, s * 0.42, clamp(k * 3 - j), cc, seed + j * 7)
    elif name == "cloud":
        def puffs(kk):
            for j, (dx, dy, r) in enumerate(((-0.45, 0.1, 0.38), (0.0, -0.15, 0.5), (0.45, 0.1, 0.38))):
                WB.rcircle(c, cx + dx * s, cy + dy * s, r * s, r * s * 0.9, kk, BLUE, seed + j, w)
        def lab(kk): WB.write(c, "CI", cx, cy - s * 0.25, WB.MARKER, int(s * 0.45), BLUE, kk, center=True, pen=False)
        _steps(k, [puffs, lab])
    elif name == "person":
        def head(kk): WB.rcircle(c, cx, cy - s * 0.35, s * 0.3, s * 0.3, kk, col, seed, w)
        def body(kk):
            pts = [(cx - s * 0.6 + s * 1.2 * i / 20, cy + s * 0.75 - s * 0.6 * math.sin(math.pi * i / 20)) for i in range(21)]
            WB.stroke(c, pts, kk, col, w, pen=False)
        _steps(k, [head, body])
    elif name == "fire":
        def flame(kk):
            pts = []
            for i in range(41):
                a = i / 40 * 2 * math.pi
                r = s * 0.55 * (1 + 0.35 * max(0, -math.sin(a)) ** 3)
                pts.append((cx + r * 0.8 * math.cos(a), cy + s * 0.2 + r * math.sin(a) - (s * 0.5 if i == 30 else 0)))
            WB.stroke(c, pts, kk, RED, w + 2, pen=False)
        _steps(k, [flame])


def scene_duel(c, w):
    """Two doodled icons head-to-head. Each side: icon, head, 0-3 bullet lines, optional verdict (x/check)."""
    WB.title(c, w.get("title"), instant=w.get("instant_title"))
    vs = w.get("vs", True)
    if vs:
        tv = T(c, w.get("vs_cue"), 0.12)
        kv = P(c, tv, 0.35)
        if kv > 0:
            s = int(120 * WB.eb(kv))
            WB.write(c, "VS", 960, 420, WB.MARKER, max(10, s), RED, 1.0, center=True, pen=False)
    for side, key in ((0, "left"), (1, "right")):
        sd = w.get(key)
        if not sd:
            continue
        cx = sd.get("cx", 520 if side == 0 else 1400)
        tt = T(c, sd.get("cue"), 0.05 if side == 0 else 0.4)
        ik = P(c, tt, sd.get("draw", 1.0))
        iy = sd.get("iy", 380)
        icon(c, sd["icon"], cx, iy, sd.get("s", 150), ik, {"red": RED, "green": GREEN, "blue": BLUE, "ink": INK}[sd.get("col", "ink")], 900 + side * 50)
        hy = iy + sd.get("s", 150) * 0.75 + 30
        col = {"red": RED, "green": GREEN, "blue": BLUE, "ink": INK}[sd.get("hcol", "blue")]
        hk = P(c, tt + 0.5, 0.45)
        hb = WB.write(c, sd["head"], cx, hy, WB.MARKER, sd.get("hsize", 66), col, hk, center=True)
        WB.stroke(c, WB.wobble((hb[0], hb[3] + 12), (hb[2], hb[3] + 8), 950 + side, 3), P(c, tt + 0.9, 0.3), col, 7, pen=False)
        items = sd.get("items", [])
        times = c.seq([{"cue": it.get("cue")} for it in items], start=0.2, span=0.85) if items else []
        for i, it in enumerate(items):
            tk = P(c, max(times[i], tt + 0.6), 0.5)
            s2 = WB.fit(it["text"], WB.KB, sd.get("size", 54), 780, 28)
            yy = hy + 100 + i * sd.get("rowh", 72)
            WB.write(c, it["text"], cx, yy, WB.KB, s2, it.get("col") and {"red": RED, "green": GREEN}[it["col"]] or INK, tk, center=True)
        v = sd.get("verdict")
        if v:
            tvd = T(c, sd.get("verdict_cue"), 0.8)
            kk = P(c, tvd, 0.5)
            vx, vy = cx + sd.get("s", 150) + 40, iy - sd.get("s", 150) * 0.6
            (WB.cross if v == "x" else WB.check)(c, vx, vy, 48, kk, RED if v == "x" else GREEN, 980 + side, 15)
    for j, n in enumerate(w.get("notes", [])):
        tm = T(c, n.get("cue"), n.get("frac", 0.7))
        col = {"red": RED, "green": GREEN, "blue": BLUE, "ink": INK}[n.get("color", "red")]
        bb = WB.write(c, n["text"], n.get("x", 960), n["y"], WB.MARKER, n.get("size", 54), col,
                      P(c, tm, 0.25 + len(n["text"]) / 38), center=n.get("center", True))
        if n.get("underline"):
            WB.stroke(c, WB.wobble((bb[0], bb[3] + 12), (bb[2], bb[3] + 8), 990 + j, 4), P(c, tm + 0.6, 0.4), col, 8, pen=False)
    for j, s in enumerate(w.get("stickies", [])):
        tm = T(c, s.get("cue"), s.get("frac", 0.6))
        WB.sticky(c, s["x"], s["y"], s.get("w", 420), s.get("h", 170), s["lines"], s.get("color", "yellow"), P(c, tm, 0.4), 70 + j, s.get("size", 44))
        if s.get("x_mark") and P(c, tm + 0.4, 0.4) > 0:
            WB.cross(c, s["x"] + s.get("w", 420) - 45, s["y"] + 45, 30, P(c, tm + 0.4, 0.4), RED, 80 + j, 12)
        if s.get("check_mark") and P(c, tm + 0.4, 0.4) > 0:
            WB.check(c, s["x"] + s.get("w", 420) - 55, s["y"] + 45, 34, P(c, tm + 0.4, 0.4), GREEN, 85 + j, 12)


def scene_iconflow(c, w):
    """Flow of 3-5 doodle icons with hand-drawn arrows and labels; optional loop-back arrow."""
    WB.title(c, w.get("title"))
    nodes = w["nodes"]
    n = len(nodes)
    times = c.seq([{"cue": nd.get("cue")} for nd in nodes], start=0.05, span=0.7)
    xs = [270 + i * (1380 / (n - 1)) for i in range(n)]
    cy = w.get("y", 470)
    for i, nd in enumerate(nodes):
        k = P(c, times[i], 0.8)
        if k <= 0:
            continue
        if i > 0:
            WB.rarrow(c, (xs[i - 1] + 120, cy), (xs[i] - 120, cy), P(c, times[i] - 0.15, 0.35), INK2, 1100 + i, 8, 26)
        col = {"red": RED, "green": GREEN, "blue": BLUE, "ink": INK}[nd.get("col", "ink")]
        icon(c, nd["icon"], xs[i], cy, nd.get("s", 95), k, col, 1000 + i * 13)
        lines, s = WB.wrap(nd["label"], WB.KB, 46, 290, max_lines=2)
        for j, ln in enumerate(lines):
            WB.write(c, ln, xs[i], cy + 110 + j * s * 1.1, WB.KB, s, INK, clamp(k * 2 - 0.8), center=True, pen=False)
    if w.get("loop"):
        tl = T(c, w.get("loop_cue"), 0.85)
        kl = P(c, tl, 0.7)
        if kl > 0:
            pts = [(xs[-1], cy - 130)] + [(xs[-1] - (xs[-1] - xs[1]) * i / 20, cy - 130 - 90 * math.sin(math.pi * i / 20)) for i in range(21)] + [(xs[1], cy - 125)]
            WB.stroke(c, pts, kl, RED, 8, pen=False)
            if kl >= 1:
                WB.write(c, w.get("loop_label", "repeat"), (xs[1] + xs[-1]) / 2, cy - 290, WB.MARKER, 46, RED, 1, center=True, pen=False)
    for j, nt in enumerate(w.get("notes", [])):
        tm = T(c, nt.get("cue"), 0.7)
        col = {"red": RED, "green": GREEN, "ink": INK, "blue": BLUE}[nt.get("color", "red")]
        WB.write(c, nt["text"], nt.get("x", 960), nt["y"], WB.MARKER, nt.get("size", 54), col,
                 P(c, tm, 0.3 + len(nt["text"]) / 40), center=True)
