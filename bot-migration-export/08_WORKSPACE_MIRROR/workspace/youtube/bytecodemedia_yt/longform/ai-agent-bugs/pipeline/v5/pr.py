"""GitHub-PR-style code-review card + 'pr' scene (diff card left, live diagram right) for ai-agent-bugs."""
import math
import re

import info as I
from info import (A, BOX, C, Diagram, F, INTER, JK, MONO, MUTED, T, clamp, col, draw_edge, draw_event, draw_node,
                  eb, eo, header, icon, mix, tc, tw, wrap, x_mark, check_mark)

KW = {"def", "return", "if", "not", "for", "in", "try", "except", "pass", "import", "from", "and", "or", "None",
      "True", "False", "raise", "with", "as", "class", "lambda", "is"}
TOK = re.compile(r'(#.*$)|("[^"]*"|\'[^\']*\')|(@[\w.]+)|(\b\d+(?:\.\d+)*\b)|(\b\w+\b)|(\s+)|(.)')
DIFF_BG = {"+": (46, 160, 67), "-": (248, 81, 73)}


def code_tokens(s):
    out = []
    for m in TOK.finditer(s):
        cm, st, dec, num, word, ws, ch = m.groups()
        if cm: out.append((cm, (125, 133, 151)))
        elif st: out.append((st, (165, 214, 255)))
        elif dec: out.append((dec, (251, 191, 36)))
        elif num: out.append((num, (121, 192, 255)))
        elif word: out.append((word, (210, 168, 255) if word in KW else (230, 237, 243)))
        elif ws: out.append((ws, None))
        else: out.append((ch, (230, 237, 243)))
    return out


def pr_card(c, g, p, state):
    lt = c.lt
    x0, y0, w = p.get("x0", 70), p.get("y0", 178), p.get("w", 930)
    acc = col(p.get("accent", "cyan"))
    k = I.Pk(c, 0.0 if c.idx else -1, 0.45)
    if k <= 0:
        return
    lines = p["lines"]
    LH, FS = p.get("lh", 40), p.get("fs", 24)
    fm = F(MONO, FS, 500)
    flag = p.get("flag")
    cm = p.get("comment")
    t_cm = tc(c, cm["cue"]) if cm else None
    kc = I.Pk(c, t_cm, 0.45) if cm else 0
    bub_h = 0
    if cm and kc > 0:
        cl = wrap(cm["text"], F(INTER, 24, 500), w - 150)
        bub_h = (78 + 30 * len(cl)) * eo(kc)
    t0 = tc(c, p.get("t0"), 0.05) if p.get("t0") is not None else (c.at(0.02) if c.idx else -1)
    hh = 64 + 46 + len(lines) * LH + bub_h + 18
    y1 = y0 + hh
    dy = 24 * (1 - eo(k))
    y0 += dy; y1 += dy
    g.glow(x0 + w / 2, y0 + hh / 2, max(w, hh) * 0.55, acc, 0.10 * k)
    g.rr((x0, y0, x0 + w, y1), 20, fill=A((13, 17, 33), 0.97 * k), outline=A((52, 60, 92), k), w=2)
    g.rr((x0, y0, x0 + w, y0 + 64), 20, fill=A((22, 28, 52), k))
    g.d.rectangle([x0 * 2, (y0 + 40) * 2, (x0 + w) * 2, (y0 + 64) * 2], fill=A((22, 28, 52), k))
    # PR icon (branch merge glyph)
    ix, iy = x0 + 34, y0 + 32
    g.circ(ix - 7, iy - 11, 5, outline=A(acc, k), w=2.5)
    g.circ(ix - 7, iy + 11, 5, outline=A(acc, k), w=2.5)
    g.circ(ix + 9, iy + 11, 5, outline=A(acc, k), w=2.5)
    g.line([(ix - 7, iy - 6), (ix - 7, iy + 6)], A(acc, k), 2.5)
    g.line([(ix + 9, iy + 6), (ix + 9, iy - 6), (ix + 2, iy - 11)], A(acc, k), 2.5)
    T(c, (x0 + 62, y0 + 33), p["title"], F(INTER, 25, 700), A(C["white"], k), anchor="lm")
    tw1 = tw(p["title"], F(INTER, 25, 700))
    T(c, (x0 + 72 + tw1, y0 + 33), f"#{p['num']}", F(INTER, 25, 500), A(MUTED, k), anchor="lm")
    # author chip / CI / verdict (right side of header)
    who = p.get("author", "ai-agent")
    fa = F(INTER, 20, 650)
    aw = tw(who, fa) + 56
    ax1 = x0 + w - 16
    g.rr((ax1 - aw, y0 + 16, ax1, y0 + 48), 16, fill=A((32, 40, 72), k), outline=A(acc, 0.8 * k), w=1.5)
    icon(g, "bot" if "ai" in who else "user", ax1 - aw + 20, y0 + 32, 22, acc, k)
    T(c, (ax1 - aw + 38, y0 + 33), who, fa, A(C["white"], k), anchor="lm")
    vx = ax1 - aw - 12
    ci = p.get("ci")
    if ci:
        kk = I.Pk(c, tc(c, ci.get("cue")) if ci.get("cue") else t0 + 0.3, 0.4)
        if kk > 0:
            fc_ = F(MONO, 20, 700)
            cw = tw(ci["text"], fc_) + 52
            cc = col(ci.get("col", "green"))
            g.rr((vx - cw, y0 + 16, vx, y0 + 48), 16, fill=A(mix(cc, (10, 15, 34), 0.75), kk), outline=A(cc, kk), w=1.5)
            check_mark(g, vx - cw + 20, y0 + 32, 14, cc, kk, 3)
            T(c, (vx - cw + 36, y0 + 33), ci["text"], fc_, A(C["white"], kk), anchor="lm")
    # file row
    fy = y0 + 64
    g.d.line([(x0 * 2, fy * 2), ((x0 + w) * 2, fy * 2)], fill=A((52, 60, 92), k), width=2)
    nadd = sum(1 for s_, _ in lines if s_ == "+"); ndel = sum(1 for s_, _ in lines if s_ == "-")
    T(c, (x0 + 24, fy + 23), p["file"], F(MONO, 20, 600), A(MUTED, k), anchor="lm")
    fx = x0 + 34 + tw(p["file"], F(MONO, 20, 600))
    T(c, (fx, fy + 23), f"+{nadd}", F(MONO, 20, 700), A((86, 211, 100), k), anchor="lm")
    T(c, (fx + 50, fy + 23), f"-{ndel}", F(MONO, 20, 700), A((248, 113, 113), k), anchor="lm")
    # diff lines
    ly = fy + 46
    step = p.get("step", 0.16)
    for i, (sign, txt) in enumerate(lines):
        kl = I.Pk(c, t0 + 0.25 + i * step, 0.25)
        yy = ly + i * LH
        if flag and cm and i >= flag["line"] + flag.get("span", 1):
            yy += bub_h
        if kl <= 0:
            continue
        if sign in DIFF_BG:
            g.d.rectangle([(x0 + 2) * 2, yy * 2, (x0 + w - 2) * 2, (yy + LH) * 2], fill=A(DIFF_BG[sign], 0.17 * kl))
            g.d.rectangle([(x0 + 2) * 2, yy * 2, (x0 + 6) * 2, (yy + LH) * 2], fill=A(DIFF_BG[sign], 0.9 * kl))
            T(c, (x0 + 22, yy + LH / 2), sign, fm, A(DIFF_BG[sign], kl), anchor="lm")
        x = x0 + 50 + 10 * (1 - eo(kl))
        for tok, cc in code_tokens(txt):
            if cc is not None:
                T(c, (x, yy + LH / 2), tok, fm, A(cc, kl), anchor="lm", rec=False)
            x += tw(tok, fm)
        c.rec.append(((x0 + 50, yy, x, yy + LH), txt[:30], "text", 0))
        if x > x0 + w - 8:
            c.rec.append(((x0, yy, x, yy + LH), "code overflow", "text", 2))
    # flag + comment bubble
    if flag:
        kf = I.Pk(c, tc(c, flag["cue"]), 0.4)
        if kf > 0:
            fc2 = C["red"] if state == "bad" else C["green"]
            yy = ly + flag["line"] * LH
            span = flag.get("span", 1)
            g.rr((x0 + 8, yy + 2, x0 + w - 8, yy + LH * span - 2), 8, outline=A(fc2, kf), w=2.5)
            g.glow(x0 + w - 30, yy + LH / 2, 34, fc2, 0.5 * kf)
            g.circ(x0 + w - 30, yy + LH / 2, 13 * eb(kf), fill=A(fc2, kf))
            if state == "bad":
                x_mark(g, x0 + w - 30, yy + LH / 2, 11, (255, 255, 255), kf, 3)
            else:
                check_mark(g, x0 + w - 30, yy + LH / 2, 13, (8, 30, 18), kf, 3)
    if cm and kc > 0 and bub_h > 10:
        fl = flag["line"] + flag.get("span", 1) if flag else len(lines)
        by0 = ly + fl * LH + 8
        by1 = by0 + bub_h - 14
        cc = C["red"] if cm.get("kind", state) == "bad" else C["green"]
        g.rr((x0 + 18, by0, x0 + w - 18, by1), 14, fill=A((24, 30, 56), kc), outline=A(mix(cc, (60, 70, 100), 0.4), kc), w=2)
        g.rr((x0 + 18, by0, x0 + 26, by1), 4, fill=A(cc, kc))
        if kc > 0.6:
            a = clamp((kc - 0.6) * 2.5)
            g.circ(x0 + 62, by0 + 36, 20, fill=A(mix(cc, (255, 255, 255), 0.15), a))
            T(c, (x0 + 62, by0 + 37), "SR", F(INTER, 17, 800), A((10, 14, 30), a), anchor="mm")
            T(c, (x0 + 94, by0 + 30), cm.get("who", "senior-reviewer"), F(INTER, 21, 750), A(C["white"], a), anchor="lm")
            lab = "requested changes" if cm.get("kind", state) == "bad" else "approved these changes"
            T(c, (x0 + 104 + tw(cm.get("who", "senior-reviewer"), F(INTER, 21, 750)), by0 + 30), lab, F(INTER, 21, 500), A(cc, a), anchor="lm")
            for j, ln in enumerate(wrap(cm["text"], F(INTER, 24, 500), w - 150)):
                T(c, (x0 + 94, by0 + 68 + j * 30), ln, F(INTER, 24, 500), A((226, 232, 240), a), anchor="lm")
    c.pr_bottom = y1


def terminal(c, g, tm, state):
    kk = I.Pk(c, tc(c, tm["cue"]), 0.4)
    if kk <= 0:
        return
    x0, y0, w = tm["x"], tm["y"], tm["w"]
    fsz = tm.get("fs", 21)
    f = F(MONO, fsz, 600)
    n = len(tm["out"]) + 1
    lh = fsz * 1.55
    h = 46 + n * lh + 10
    a = clamp(kk * 2)
    g.rr((x0, y0, x0 + w, y0 + h), 14, fill=A((5, 8, 18), 0.97 * a), outline=A((60, 70, 100), a), w=2)
    for i, cc in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        g.circ(x0 + 24 + i * 22, y0 + 22, 6, fill=A(cc, a))
    T(c, (x0 + w - 18, y0 + 22), tm.get("label", "terminal: real output"), F(INTER, 18, 600), A(MUTED, a), anchor="rm")
    T(c, (x0 + 22, y0 + 48 + lh * 0.5), tm["cmd"], f, A(C["cyan"], a), anchor="lm")
    rows = [tm["cmd"]] + [o[0] for o in tm["out"]]
    for i, (txt, cc) in enumerate(tm["out"]):
        ki = I.Pk(c, tc(c, tm["cue"]) + 0.35 + 0.3 * i, 0.3)
        if ki <= 0:
            continue
        nshow = max(1, int(len(txt) * clamp(ki * 1.6)))
        T(c, (x0 + 22, y0 + 48 + lh * (i + 1.5)), txt[:nshow], f, A(col(cc), 1), anchor="lm", rec=False)
    wmax = max(tw(r, f) for r in rows) + 44
    c.rec.append(((x0, y0, x0 + max(w, wmax), y0 + h), "terminal", "text", 0))


def scene_pr(c, g, s):
    D = Diagram(c, s)
    header(c, g, s)
    evs = s.get("events", [])
    for ev in evs:
        if ev["type"] == "zones":
            draw_event(c, g, D, ev)
    for i, e in enumerate(s.get("edges", [])):
        draw_edge(c, g, D, e, i, 0)
    for n in D.nodes.values():
        draw_node(c, g, n, D)
    for i, e in enumerate(s.get("edges", [])):
        draw_edge(c, g, D, e, i, 1)
    pr_card(c, g, s["pr"], s.get("state", "bad"))
    if s.get("term"):
        terminal(c, g, s["term"], s.get("state", "bad"))
    for ev in evs:
        if ev["type"] != "zones":
            draw_event(c, g, D, ev)


SCENES = {"pr": scene_pr}
