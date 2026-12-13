"""Request-journey whiteboard scene + running millisecond timer (what-happens-type-url longform)."""
from __future__ import annotations
import math
import wb as WB
from wb import (W, H, INK, INK2, BLUE, RED, GREEN, YEL, BG, MARKER, KB, F, P, T, clamp, eo, eio, mixc,
                rbox, rcircle, rarrow, check, cross, stroke, wobble, write, wrap, fit, tsize, sticky)

MONO = "/usr/share/fonts/truetype/sand-box/google/JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"
STATIONS = ["BROWSER", "CACHE", "RESOLVER", "TCP", "TLS", "REQUEST", "SERVER", "RESPONSE", "RENDER"]
GLYPH = ["</>", "?", "DNS", "SYN", "LOCK", "GET", "LB", "200", "PAINT"]
SX = [140 + i * (1640 / 8) for i in range(9)]
SY = 190
R0 = 50
COL = {"red": RED, "green": GREEN, "blue": BLUE, "ink": INK, "gray": INK2}


def _lock(c, cx, cy, s, col):
    c.d.rounded_rectangle([cx - s, cy - s * 0.2, cx + s, cy + s * 0.9], 6, outline=col, width=6)
    c.d.arc([cx - s * 0.65, cy - s * 1.1, cx + s * 0.65, cy + s * 0.3], 180, 360, fill=col, width=6)


def strip(c, w):
    act = w.get("active", -1)
    frm = w.get("from", act)
    intro = w.get("intro", False)
    # draw-on timing for intro (hook): stations appear one by one
    for i in range(9):
        if intro:
            ki = P(c, 0.15 + i * 0.32, 0.35)
        else:
            ki = 1.0
        if ki <= 0:
            continue
        x = SX[i]
        if i > 0:
            stroke(c, wobble((SX[i - 1] + R0 + 6, SY), (x - R0 - 6, SY), 40 + i, 2), ki if intro else 1, INK2, 5, pen=False)
        done = (act >= 0 and i < act) or (intro and w.get("all_done") and ki >= 1 and P(c, 0.15 + i * 0.32 + 0.4, 0.1) >= 1)
        if i == act:
            pulse = 1 + 0.08 * math.sin(c.t * 6)
            c.d.ellipse([x - R0 * pulse, SY - R0 * pulse, x + R0 * pulse, SY + R0 * pulse], fill=mixc(BG, (200, 222, 255), 0.9))
            rcircle(c, x, SY, R0 * pulse, R0 * pulse, 1, BLUE, 60 + i, 9)
            col = BLUE
        elif done:
            c.d.ellipse([x - R0, SY - R0, x + R0, SY + R0], fill=mixc(BG, (196, 240, 200), 0.9))
            rcircle(c, x, SY, R0, R0, 1, GREEN, 60 + i, 7)
            col = GREEN
        else:
            rcircle(c, x, SY, R0, R0, ki, INK2, 60 + i, 5)
            col = INK2
        g = GLYPH[i]
        if g == "LOCK":
            _lock(c, x, SY - 8, 20, col)
        else:
            s = fit(g, MARKER, 34, 80, 18)
            write(c, g, x, SY - s * 0.62, MARKER, s, col, ki, center=True, pen=False)
        write(c, STATIONS[i], x, SY + R0 + 10, KB, 28, col if col != INK2 else INK2, ki, center=True, pen=False)
    # travelling packet
    if intro:
        k = clamp((c.lt - 0.2) / 3.2)
        a, b = 0, 8
    else:
        k = eio(P(c, w.get("travel_t", 0.15), 1.1))
        a, b = frm, min(act, 8)
    if b >= 0:
        px = SX[a] + (SX[b] - SX[a]) * eio(k)
        py = SY - R0 - 26 - 18 * abs(math.sin(math.pi * k * max(1, abs(b - a))))
        c.d.rounded_rectangle([px - 22, py - 15, px + 22, py + 15], 5, fill=YEL, outline=INK, width=4)
        c.d.line([(px - 22, py - 15), (px, py + 2), (px + 22, py - 15)], fill=INK, width=3)


def timer(c, w):
    m0, m1 = w["ms"]
    cue = w.get("ms_cue")
    t0 = T(c, cue, 0.05) if cue else c.v0
    dur = w.get("ms_dur", max(0.6, c.vdur * 0.7))
    v = m0 + (m1 - m0) * eio(clamp((c.lt - t0) / dur))
    x0, y0 = 36, 22
    c.d.rounded_rectangle([x0, y0, x0 + 372, y0 + 82], 18, fill=(32, 34, 44))
    cx, cy = x0 + 44, y0 + 41
    c.d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], outline=YEL, width=5)
    a = c.t * 5
    c.d.line([(cx, cy), (cx + 17 * math.sin(a), cy - 17 * math.cos(a))], fill=YEL, width=4)
    c.d.rectangle([cx - 6, cy - 34, cx + 6, cy - 27], fill=YEL)
    txt = f"{int(round(v)):>4d} ms"
    c.d.text((x0 + 86, cy), txt, font=F(MONO, 50), fill=(255, 255, 255), anchor="lm")
    lab = w.get("ms_label", "example timeline")
    c.d.text((x0 + 392, cy), lab, font=F(KB, 30), fill=INK2, anchor="lm")


def _seq(c, d):
    lanes = d["lanes"]
    n = len(lanes)
    xa, xb = d.get("x0", 1060), d.get("x1", 1760)
    xs = [xa + (xb - xa) * i / (n - 1) for i in range(n)]
    ytop, ybot = d.get("y0", 430), 890
    kh = P(c, 0.1, 0.5)
    for i, ln in enumerate(lanes):
        s = fit(ln, MARKER, 40, (xb - xa) / max(1, n - 1) - 20 if n > 2 else 360, 20)
        write(c, ln, xs[i], ytop, MARKER, s, INK, kh, center=True, pen=False)
        if kh >= 1:
            for yy in range(int(ytop + 62), ybot, 28):
                c.d.line([(xs[i], yy), (xs[i], yy + 14)], fill=INK2, width=4)
    msgs = d["msgs"]
    times = c.seq([{"cue": m.get("cue")} for m in msgs], start=d.get("start", 0.12), span=d.get("span", 0.8))
    step = d.get("step", min(105, (ybot - ytop - 120) / max(1, len(msgs))))
    for j, m in enumerate(msgs):
        k = P(c, times[j], 0.55)
        if k <= 0:
            continue
        y = ytop + 120 + j * step
        a, b = xs[m["from"]], xs[m["to"]]
        dirn = 1 if b > a else -1
        col = COL[m.get("col", "blue")]
        rarrow(c, (a + 10 * dirn, y), (b - 10 * dirn, y), k, col, 900 + j, 7, 24)
        s = fit(m["text"], KB, d.get("msg_size", 36), abs(b - a) - 30, 20)
        write(c, m["text"], (a + b) / 2, y - s * 1.25, KB, s, col, clamp(k * 1.6 - 0.4), center=True, pen=False)


def _code(c, d):
    x0, y0 = d.get("x", 1000), d.get("y", 360)
    lines = d["lines"]
    wbox = d.get("w", 820)
    lh = 52
    k = P(c, T(c, d.get("cue"), 0.1), 0.5)
    if k <= 0:
        return
    rbox(c, x0, y0, x0 + wbox, y0 + 60 + lh * len(lines), k, INK, 950, 7, fill=(40, 44, 56))
    for i, ln in enumerate(lines):
        kk = P(c, T(c, d.get("cue"), 0.1) + 0.3 + i * 0.25, 0.3)
        if kk <= 0:
            continue
        col = (255, 226, 120) if i == 0 else (200, 230, 255)
        if ln.startswith("#"):
            col = (150, 160, 175)
        s = fit(ln, MONO, 36, wbox - 50, 20)
        c.d.text((x0 + 28, y0 + 30 + i * lh + lh / 2), ln[:max(1, int(len(ln) * clamp(kk * 1.3)))], font=F(MONO, s), fill=col, anchor="lm")
        c.rec.append(((x0 + 28, y0 + 30 + i * lh, x0 + 28 + tsize(ln, MONO, s)[0], y0 + 30 + (i + 1) * lh), ln[:40], "text", 0))


def _sticky(c, d):
    tk = T(c, d.get("cue"), 0.45)
    k = P(c, tk, 0.5)
    sticky(c, d.get("x", 1080), d.get("y", 400), d.get("w", 660), d.get("h", 380), d["lines"], d.get("col", "yellow"), k,
           d.get("seed", 7), d.get("size", 50))
    if d.get("label") and k > 0:
        write(c, d["label"], d.get("x", 1080) + 20, d.get("y", 400) - 70, MARKER, 44, RED, clamp(k * 2), pen=False)


def _chain(c, d):
    """Vertical numbered chain of boxes (e.g. root -> TLD -> authoritative)."""
    items = d["items"]
    times = c.seq([{"cue": it.get("cue")} for it in items], start=d.get("start", 0.15), span=d.get("span", 0.75))
    x0, x1 = d.get("x0", 1080), d.get("x1", 1780)
    y = d.get("y", 360)
    hgt, gap = d.get("h", 100), d.get("gap", 40)
    for i, it in enumerate(items):
        k = P(c, times[i], 0.5)
        if k <= 0:
            continue
        yy = y + i * (hgt + gap)
        col = COL[it.get("col", "ink")]
        rbox(c, x0, yy, x1, yy + hgt, k, col, 980 + i, 7, fill=mixc(BG, WB.STICKY[it.get("fill", "blue")], 0.6))
        s = fit(it["text"], KB, 44, x1 - x0 - 50, 22)
        write(c, it["text"], (x0 + x1) / 2, yy + hgt / 2 - s * 0.62, KB, s, INK, clamp(k * 2 - 0.6), center=True, pen=False)
        if i > 0:
            rarrow(c, ((x0 + x1) / 2, yy - gap + 4), ((x0 + x1) / 2, yy - 4), clamp(k * 2), INK2, 990 + i, 6, 18)


def _render(c, d):
    """DOM tree + pipeline boxes."""
    _chain(c, d)


def scene_journey(c, w):
    strip(c, w)
    # left: heading + points
    hy = w.get("head_y", 330)
    if w.get("head"):
        th = T(c, w.get("head_cue"), 0.02)
        s = fit(w["head"], MARKER, 72, w.get("head_w", 860), 40)
        hb = write(c, w["head"], 120, hy, MARKER, s, COL[w.get("head_col", "ink")], P(c, th, 0.5))
        stroke(c, wobble((hb[0], hb[3] + 12), (hb[2], hb[3] + 8), 31, 3), P(c, th + 0.5, 0.3), YEL, 14, pen=False)
    pts = w.get("points", [])
    times = c.seq([{"cue": p.get("cue")} for p in pts], start=0.1, span=0.85)
    py = w.get("points_y", 460)
    pw = w.get("points_w", 820)
    for i, p in enumerate(pts):
        k = P(c, times[i], 0.6)
        if k <= 0:
            continue
        lines, s = wrap(p["text"], KB, p.get("size", 46), pw - 70, max_lines=2, minsize=30)
        mk = p.get("mark", "dot")
        cy = py + 26
        col = COL[p.get("col", "ink")]
        if mk == "check":
            check(c, 140, cy, 22, clamp(k * 2), GREEN, 70 + i, 9)
        elif mk == "cross":
            cross(c, 140, cy, 20, clamp(k * 2), RED, 70 + i, 9)
        elif mk == "num":
            write(c, str(p.get("n", i + 1)), 140, cy - 30, MARKER, 46, BLUE, clamp(k * 2), center=True, pen=False)
        else:
            c.d.ellipse([132, cy - 9, 150, cy + 9], fill=col)
        for j, ln in enumerate(lines):
            bb = write(c, ln, 190, py + j * s * 1.18, KB, s, col, clamp(k * 1.5 - 0.3 - j * 0.3))
        if p.get("hi") and k >= 1:
            highlighter(c, 186, py - 4, 186 + tsize(lines[0], KB, s)[0] + 10, py + s * 1.05, P(c, times[i] + 0.8, 0.3), YEL, 110)
        py += len(lines) * s * 1.18 + p.get("gap", 34)
    for d in w.get("panels", []):
        {"seq": _seq, "code": _code, "sticky": _sticky, "chain": _chain}[d["type"]](c, d)
    for nt in w.get("notes", []):
        tm = nt["t"] if "t" in nt else T(c, nt.get("cue"), 0.7)
        col = COL[nt.get("color", "red")]
        s = fit(nt["text"], MARKER, nt.get("size", 54), nt.get("maxw", 1600), 26)
        bb = write(c, nt["text"], nt.get("x", 960), nt["y"], MARKER, s, col, P(c, tm, 0.3 + len(nt["text"]) / 40),
                   center=nt.get("center", True))
        if nt.get("circle") and P(c, tm + 0.8, 0.5) > 0:
            rcircle(c, (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2, (bb[2] - bb[0]) / 2 + 40, (bb[3] - bb[1]) / 2 + 26,
                    eio(P(c, tm + 0.8, 0.5)), col, 77, 8)


highlighter = WB.highlighter
