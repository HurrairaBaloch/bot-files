"""Senior-dev-AI longform extensions (monkeypatched onto render.py):
- draw_mascot: moods (neutral/happy/suspicious/shock/wink) + per-scene position override + badge prop
- scene_code: width-fit font, cue-synced line marks (highlight + tag pill), faster typing
- scene_terminal: sequential per-command timeline (cue-able), outputs after each command
- new scenes: rule (numbered title card), prompts (junior vs senior), board (7-rule recap), endcard
"""
from __future__ import annotations

import math

import render as R
from render import clamp, ease_out, ease_back, ease_io, rgba, mix, ink_on, font, fit_size, wrap

# ---------------------------------------------------------------- mascot
def draw_mascot(ctx, env_val):
    s = ctx.s
    cx, top, sc = s.get("mascot") or ctx.L.mascot
    mood = s.get("mood", "neutral")
    t = ctx.t
    d = ctx.d
    pal = ctx.pal
    bob = 7 * math.sin(t * 2 * math.pi / 1.5) + 3 * math.sin(ctx.lt * 2 * math.pi / 0.9)
    bob += max(0.0, 1.0 - ctx.lt / 0.8) * 10 * math.sin(ctx.lt * 18)
    sway = 9 * math.sin(t * 2 * math.pi / 2.1)
    S = lambda v: v * sc
    body_c = pal["primary"]
    dark = (14, 18, 26)
    y = top + 34 * sc + bob * (sc / 0.85) ** 0.5
    ax1, ay1 = cx + S(sway), y - S(30)
    d.line((cx, y, ax1, ay1), fill=rgba((230, 235, 245), 1), width=int(S(5)))
    r = S(9) + 2 * math.sin(t * 6)
    ant = pal["bad"] if mood == "shock" else pal["accent"]
    d.ellipse((ax1 - r - 6, ay1 - r - 6, ax1 + r + 6, ay1 + r + 6), fill=rgba(ant, 0.25))
    d.ellipse((ax1 - r, ay1 - r, ax1 + r, ay1 + r), fill=rgba(ant, 1))
    hw, hh = S(140), S(100)
    d.rounded_rectangle((cx - hw / 2 - S(12), y + S(32), cx - hw / 2 + S(4), y + S(68)), int(S(6)), fill=rgba(pal["third"], 1))
    d.rounded_rectangle((cx + hw / 2 - S(4), y + S(32), cx + hw / 2 + S(12), y + S(68)), int(S(6)), fill=rgba(pal["third"], 1))
    d.rounded_rectangle((cx - hw / 2, y, cx + hw / 2, y + hh), int(S(28)), fill=rgba(body_c, 1))
    d.rounded_rectangle((cx - hw / 2 + S(14), y + S(14), cx + hw / 2 - S(14), y + hh - S(14)), int(S(18)), fill=rgba(dark, 1))
    cyc = t / 2.2
    ph = (cyc - math.floor(cyc)) * 2.2
    jitter = (math.floor(cyc) * 0.37) % 0.6
    blink = 1.0
    if jitter <= ph <= jitter + 0.14:
        blink = abs((ph - jitter) / 0.07 - 1)
    ey = y + S(40)
    ec = pal["accent"]
    w3 = max(2, int(S(5)))
    for side, ex in ((-1, cx - S(30)), (1, cx + S(30))):
        m = mood
        if mood == "wink":
            m = "happy" if side == 1 else "neutral"
        if m == "happy":
            d.arc((ex - S(12), ey - S(8), ex + S(12), ey + S(14)), 200, 340, fill=rgba(ec, 1), width=w3)
        elif m == "suspicious":
            eh = S(7) * max(0.4, blink)
            d.rounded_rectangle((ex - S(11), ey - eh / 2 + S(3), ex + S(11), ey + eh / 2 + S(3)), int(eh / 2), fill=rgba(ec, 1))
            d.line((ex - S(13), ey - S(9) - side * S(3), ex + S(13), ey - S(9) + side * S(3)), fill=rgba(ec, 1), width=w3)
        elif m == "shock":
            rr = S(12) * max(0.25, blink)
            d.ellipse((ex - S(12), ey - rr, ex + S(12), ey + rr), fill=rgba((255, 255, 255), 1))
            d.ellipse((ex - S(5), ey - min(rr, S(5)), ex + S(5), ey + min(rr, S(5))), fill=rgba(dark, 1))
        else:
            eh = max(S(3), S(20) * blink)
            d.rounded_rectangle((ex - S(10), ey - eh / 2, ex + S(10), ey + eh / 2), int(min(S(10), eh / 2)), fill=rgba(ec, 1))
    mo = clamp(env_val)
    my = y + S(66)
    if mood == "shock":
        rr = S(7) + S(9) * mo
        d.ellipse((cx - rr, my - rr, cx + rr, my + rr), outline=rgba((255, 255, 255), 1), width=max(2, int(S(4))))
    elif mood == "happy" and mo < 0.05:
        d.arc((cx - S(18), my - S(14), cx + S(18), my + S(8)), 20, 160, fill=rgba((255, 255, 255), 1), width=w3)
    else:
        mh = S(4) + S(22) * mo
        mw = S(34) + S(10) * mo
        d.rounded_rectangle((cx - mw / 2, my - mh / 2, cx + mw / 2, my + mh / 2), int(min(S(8), mh / 2)),
                            fill=rgba((255, 255, 255), 1) if mo > 0.04 else rgba((200, 210, 225), 1))
    by = y + hh + S(6)
    bw, bh = S(96), S(56)
    d.rounded_rectangle((cx - bw / 2, by, cx + bw / 2, by + bh), int(S(18)), fill=rgba(body_c, 1))
    lc = S(9) + S(3) * math.sin(t * 4)
    d.ellipse((cx - lc, by + bh / 2 - lc, cx + lc, by + bh / 2 + lc), fill=rgba(pal["accent"], 1))
    wave = math.sin(t * 2 * math.pi / 1.7 + 1) * S(6)
    lift = S(30) if s.get("wave_arm") else 0
    d.line((cx - bw / 2, by + S(14), cx - bw / 2 - S(24), by + S(34) + wave), fill=rgba(body_c, 1), width=int(S(10)))
    d.line((cx + bw / 2, by + S(14), cx + bw / 2 + S(24), by + S(34) - wave - lift * 2.2), fill=rgba(body_c, 1), width=int(S(10)))
    badge = s.get("badge")
    if badge:
        k = ease_back((ctx.lt - 0.35) / 0.4)
        if k > 0:
            col = {"!": pal["bad"], "?": pal["accent"], "✓": pal["good"]}.get(badge, pal["accent"])
            bx, byy = cx + hw / 2 + S(26), y - S(18) + 4 * math.sin(t * 3)
            rr = S(24) * k
            d.ellipse((bx - rr, byy - rr, bx + rr, byy + rr), fill=rgba(col, 1), outline=rgba((255, 255, 255), 1), width=max(2, int(S(3))))
            if k > 0.6:
                f = font(ctx.F["head"], max(10, int(S(30) * k)))
                d.text((bx, byy + S(1)), "✓" if badge == "✓" else badge, font=f if badge != "✓" else font(("Inter", 700), max(10, int(S(30) * k))),
                       fill=(255, 255, 255, 255), anchor="mm")


# ---------------------------------------------------------------- code
def _mark_col(ctx, kind):
    return {"bad": ctx.pal["bad"], "good": ctx.pal["good"]}.get(kind, ctx.pal["accent"])


def scene_code(ctx):
    s = ctx.s
    R.draw_heading(ctx, s.get("heading"))
    x0, y0, x1, y1 = ctx.L.box
    code_lines = s["code"]
    code = "\n".join(code_lines)
    lang = s.get("lang", "python")
    nlines = len(code_lines)
    outl = s.get("output", [])
    marks = s.get("marks", [])
    code_w = int((x1 - x0) * (0.64 if outl else 1.0))
    if not outl:
        code_w = min(code_w, int((x1 - x0) * 0.86))
    longest = max(len(l) for l in code_lines)
    tag_room = 0
    fsz = 36
    while fsz > 18:
        f = font(ctx.F["mono"], fsz)
        lh = int(fsz * 1.36)
        eh = 58 + 22 + nlines * lh + 18
        if f.getlength("M" * longest) + 46 <= code_w and eh <= (y1 - y0 - 16):
            break
        fsz -= 1
    f = font(ctx.F["mono"], fsz)
    lh = int(fsz * 1.36)
    eh = 58 + 22 + nlines * lh + 18
    top = y0 + 6 + max(0, (y1 - y0 - eh) / 2) * 0.55 + (1 - ease_out(ctx.lt / 0.35)) * 28
    cx1 = x0 + code_w
    body = R._window(ctx, x0, top, cx1, top + eh, s.get("filename", "main.py"))
    chars = R._code_chars(code, lang)
    n = len(chars)
    t0 = ctx.at(0.02)
    t1 = ctx.at(s.get("type_end", 0.30 if marks else 0.45))
    t1 = min(t1, t0 + max(1.2, n / 34.0))          # never slower than ~34 chars/s
    k = clamp((ctx.lt - t0) / max(0.1, t1 - t0))
    R._typed_code(ctx, code, lang, x0 + 22, body + 14 + fsz, f, lh, int(round(n * k)), cursor=ctx.lt < t1 + 0.45)
    # line typed times
    starts, acc = [], 0
    for ln in code_lines:
        starts.append(t0 + (t1 - t0) * (acc + len(ln)) / max(1, n)); acc += len(ln) + 1
    active = None
    for m in marks:
        tm = max(ctx.cue(m.get("cue"), m.get("frac", 0.5)), starts[m["line"]] + 0.05)
        if ctx.lt >= tm:
            active = (m, tm)
    if active is None and ctx.lt > t1 + 0.2 and nlines and not marks:
        hi = int((ctx.lt - t1 - 0.2) / 0.9) % nlines
        while hi < nlines and not code_lines[hi].strip():
            hi = (hi + 1) % nlines
        hy0 = body + 14 + hi * lh + 4
        ctx.d.rounded_rectangle((x0 + 10, hy0, cx1 - 10, hy0 + lh), 8, fill=rgba(ctx.pal["accent"], 0.13))
    # dim past marks, strong current
    for m in marks:
        tm = max(ctx.cue(m.get("cue"), m.get("frac", 0.5)), starts[m["line"]] + 0.05)
        if ctx.lt < tm:
            continue
        col = _mark_col(ctx, m.get("kind"))
        cur = active and active[0] is m
        ka = ease_out((ctx.lt - tm) / 0.25)
        lines_span = m.get("span", 1)
        hy0 = body + 14 + m["line"] * lh + 4
        hy1 = hy0 + lh * lines_span
        pulse = 0.5 + 0.5 * math.sin((ctx.lt - tm) * 5.0) if cur else 0
        a = (0.20 + 0.08 * pulse) if cur else 0.09
        ctx.d.rounded_rectangle((x0 + 10, hy0, cx1 - 10, hy1), 8, fill=rgba(col, a * ka),
                                outline=rgba(col, (0.9 if cur else 0.35) * ka), width=3 if cur else 2)
        ctx.d.rectangle((x0 + 4, hy0 + 2, x0 + 9, hy1 - 2), fill=rgba(col, ka))
        tag = m.get("tag")
        if tag and cur:
            ft = font(ctx.F["head"], max(18, fsz - 6))
            tw = ft.getlength(tag) + 34
            line_end = x0 + 22 + f.getlength(code_lines[m["line"]].rstrip())
            tx1 = cx1 - 18
            tx0 = tx1 - tw
            if tx0 > line_end + 40:
                slide = (1 - ease_back((ctx.lt - tm) / 0.35)) * 40
                ym = hy0 + lh / 2
                ctx.d.rounded_rectangle((tx0 + slide, ym - lh * 0.42, tx1 + slide, ym + lh * 0.42), int(lh * 0.42), fill=rgba(col, ka))
                ctx.d.polygon([(tx0 + slide - 14, ym), (tx0 + slide + 2, ym - 9), (tx0 + slide + 2, ym + 9)], fill=rgba(col, ka))
                ctx.text(((tx0 + tx1) / 2 + slide, ym + 1), tag, ft, rgba(ink_on(col), ka), anchor="mm", role="label")
    if outl:
        ox0, ox1 = cx1 + 22, x1
        oy = top
        fo = font(ctx.F["mono"], max(20, min(fsz, 26)))
        max_out = ox1 - ox0 - 40
        wrapped = []
        for ln in outl:
            cur = ""
            for w in ln.split(" "):
                trial = (cur + " " + w) if cur else w
                if fo.getlength(trial) <= max_out or not cur:
                    cur = trial
                else:
                    wrapped.append((cur, ln)); cur = "  " + w
            wrapped.append((cur, ln))
        oh2 = max(150, 70 + len(wrapped) * int(fo.size * 1.4) + 20)
        tout = max(t1 + 0.1, ctx.cue(s.get("output_cue"), 0.0) if s.get("output_cue") else t1 + 0.1)
        ko = ease_out((ctx.lt - tout) / 0.35)
        if ko > 0:
            okc = ctx.pal["bad"] if s.get("output_bad") else ctx.pal["good"]
            ctx.d.rounded_rectangle((ox0, oy + (1 - ko) * 24, ox1, oy + oh2), 20, fill=rgba((6, 10, 14), 0.95 * ko),
                                    outline=rgba(okc, 0.85 * ko), width=3)
            ctx.text((ox0 + 20, oy + 30 + (1 - ko) * 24), "OUTPUT", font(ctx.F["head"], 24), rgba(okc, ko), anchor="lm", role="label")
            yy = oy + 76 + (1 - ko) * 24
            hi = s.get("highlight_output", [])
            for txt, src in wrapped:
                col = ctx.pal["accent"] if any(h in src for h in hi) else (236, 240, 245)
                ctx.text((ox0 + 20, yy), txt, fo, rgba(col, ko), anchor="ls", role="code", maxw=max_out)
                yy += int(fo.size * 1.4)
            if ctx.lt > tout + 0.8:
                pulse = 0.55 + 0.45 * abs(math.sin(ctx.lt * 2.2))
                ctx.d.rounded_rectangle((ox0, oy, ox1, oy + oh2), 20, outline=rgba(okc, 0.4 * pulse), width=2)


# ---------------------------------------------------------------- terminal
def scene_terminal(ctx):
    s = ctx.s
    R.draw_heading(ctx, s.get("heading"))
    x0, y0, x1, y1 = ctx.L.box
    lines = s["lines"][:12]
    fsz = 30
    longest = max(len(l.get("cmd", l.get("out", ""))) + (2 if "cmd" in l else 0) for l in lines)
    while fsz > 17:
        f = font(ctx.F["mono"], fsz)
        lh = int(fsz * 1.45)
        eh = 58 + 24 + len(lines) * lh + 18
        if eh <= (y1 - y0 - 16) and f.getlength("M" * longest) + 60 <= (x1 - x0):
            break
        fsz -= 1
    f = font(ctx.F["mono"], fsz)
    lh = int(fsz * 1.45)
    eh = 58 + 24 + len(lines) * lh + 18
    top = y0 + 6 + max(0, (y1 - y0 - eh) / 2) * 0.55 + (1 - ease_out(ctx.lt / 0.35)) * 28
    body = R._window(ctx, x0, top, x1, top + eh, s.get("title", "bash"))
    pal = ctx.pal
    cmd_idx = [i for i, l in enumerate(lines) if "cmd" in l]
    ctimes = ctx.seq([{"cue": lines[i].get("cue")} for i in cmd_idx], start=0.02, span=0.55)
    sched = {}
    for j, i in enumerate(cmd_idx):
        st = ctimes[j]
        nxt = ctimes[j + 1] if j + 1 < len(cmd_idx) else ctx.dur
        dur = min(len(lines[i]["cmd"]) / 30.0, max(0.4, (nxt - st) - 0.7))
        sched[i] = (st, st + dur)
        k = i + 1
        ot = st + dur + 0.25
        while k < len(lines) and "cmd" not in lines[k]:
            sched[k] = (ot, ot); ot += 0.14; k += 1
    y = body + 22 + fsz
    last_rev = None
    for i, l in enumerate(lines):
        st, en = sched.get(i, (0, 0))
        if ctx.lt < st:
            break
        if "cmd" in l:
            c = l["cmd"]
            nn = int(clamp((ctx.lt - st) / max(0.05, en - st)) * len(c))
            bb = ctx.text((x0 + 22, y), "$", f, rgba(pal["accent"], 1), anchor="ls", role="code")
            bb2 = ctx.text((bb[2] + 14, y), c[:nn], f, (240, 244, 248, 255), anchor="ls", role="code")
            nxt_started = any(sched.get(k, (1e9,))[0] <= ctx.lt for k in range(i + 1, len(lines)))
            if nn < len(c) or (not nxt_started and int(ctx.lt * 2.4) % 2 == 0):
                cx = bb2[2] if c[:nn] else bb[2] + 14
                ctx.d.rectangle((cx + 3, y - fsz * 0.8, cx + 3 + fsz * 0.5, y + 4), fill=rgba(pal["accent"], 0.9))
        else:
            ko = ease_out((ctx.lt - st) / 0.3)
            col = pal["good"] if l.get("ok") else (pal["bad"] if l.get("err") else (190, 198, 210))
            if l.get("ok") or l.get("err"):
                last_rev = (y, col, st)
            ctx.text((x0 + 22, y), l.get("out", ""), f, rgba(col, ko), anchor="ls", role="code")
        y += lh
    if last_rev:
        yy, col, st = last_rev
        pulse = 0.5 + 0.5 * math.sin((ctx.lt - st) * 4)
        ctx.d.rounded_rectangle((x0 + 10, yy - fsz - 4, x1 - 10, yy + lh - fsz - 2), 8, fill=rgba(col, 0.08 + 0.06 * pulse))


# ---------------------------------------------------------------- rule card
def scene_rule(ctx):
    s = ctx.s
    n, total = s["n"], s.get("total", 7)
    W = ctx.L.W
    c1, c2 = ctx.c1, ctx.c2
    d = ctx.d
    # rotating burst behind the number
    bx, by = 380, 400
    kb = ease_out(ctx.lt / 0.6)
    for j in range(18):
        a = j * math.pi / 9 + ctx.lt * 0.35
        r0, r1 = 170 * kb, (330 + 30 * math.sin(ctx.lt * 3 + j)) * kb
        d.line((bx + r0 * math.cos(a), by + r0 * math.sin(a), bx + r1 * math.cos(a), by + r1 * math.sin(a)),
               fill=rgba(c1, 0.10), width=10)
    k = ease_back((ctx.lt - 0.05) / 0.45)
    if k > 0:
        fr = font(ctx.F["head"], 44)
        ctx.text((130, 205), "RULE", fr, rgba(ctx.pal["accent"], clamp(k)), anchor="ls", role="label")
        size = max(10, int(330 * k))
        fn = font(ctx.F["head"], size)
        num = f"{n:02d}"
        ctx.text((120, 560), num, fn, rgba(c2, clamp(k)), anchor="ls", role="heading", stroke=6, stroke_fill=(0, 0, 0))
        nw = fn.getlength(num)
        fo = font(ctx.F["head"], 60)
        ctx.text((140 + nw, 560), f"/{total:02d}", fo, rgba(ctx.pal["muted"], clamp(k)), anchor="ls", role="label")
    # title words kinetic
    title = s["title"].upper()
    hl = set((s.get("highlight") or "").upper().split())
    lines, size = wrap(title, ctx.F["head"], 92, 1080, max_lines=2, minsize=56)
    f = font(ctx.F["head"], size)
    y = 660
    wi = 0
    for li, ln in enumerate(lines):
        xx = 120
        for w in ln.split():
            kw = ease_out((ctx.lt - 0.35 - wi * 0.07) / 0.3)
            wi += 1
            if kw > 0:
                col = c2 if w.strip(".,!?") in hl else (255, 255, 255)
                ctx.text((xx, y + li * size * 1.08 + (1 - kw) * 30), w, f, rgba(col, kw), anchor="ls", role="heading",
                         stroke=3, stroke_fill=(0, 0, 0))
            xx += f.getlength(w + " ")
    # pips
    py = 820
    for j in range(total):
        cx = 132 + j * 46
        kp = ease_back((ctx.lt - 0.6 - j * 0.04) / 0.3)
        if kp <= 0:
            continue
        r = 13 * kp * (1.25 if j + 1 == n else 1)
        if j + 1 < n:
            d.ellipse((cx - r, py - r, cx + r, py + r), fill=rgba(ctx.pal["muted"], 0.8))
        elif j + 1 == n:
            gl = 0.5 + 0.5 * math.sin(ctx.lt * 5)
            d.ellipse((cx - r - 8, py - r - 8, cx + r + 8, py + r + 8), fill=rgba(c2, 0.18 + 0.15 * gl))
            d.ellipse((cx - r, py - r, cx + r, py + r), fill=rgba(c2, 1))
        else:
            d.ellipse((cx - r, py - r, cx + r, py + r), outline=rgba(ctx.pal["muted"], 0.7), width=3)
    # glow disc under big mascot
    mx, mt, msc = s.get("mascot", (1450, 250, 2.2))
    gr = 260 + 10 * math.sin(ctx.lt * 2)
    d.ellipse((mx - gr, mt + 140 * msc / 2.2 - gr * 0.2, mx + gr, mt + 140 * msc / 2.2 + gr * 1.6), fill=rgba(c1, 0.07))


# ---------------------------------------------------------------- prompts
def scene_prompts(ctx):
    s = ctx.s
    R.draw_heading(ctx, s.get("heading"))
    x0, y0, x1, y1 = ctx.L.box
    gap = 34
    lw = int((x1 - x0 - gap) * 0.36)
    L_, R_ = s["left"], s["right"]
    top = y0 + 6 + (1 - ease_out(ctx.lt / 0.35)) * 28
    fsz = 34
    f = font(ctx.F["mono"], fsz)
    lh = int(fsz * 1.65)
    eh = 58 + 26 + max(len(R_["lines"]), 3) * lh + 20
    top += max(0, (y1 - y0 - eh - 100) / 2) * 0.5
    pal = ctx.pal
    # left
    tl = ctx.cue(L_.get("cue"), 0.03)
    if ctx.lt >= tl - 0.2:
        ka = ease_out((ctx.lt - tl + 0.2) / 0.3)
        lx1 = x0 + lw
        body = R._window(ctx, x0, top, lx1, top + eh, L_.get("file", "junior.prompt"), title_col=pal["bad"])
        txt = " ".join(L_["lines"])
        nn = int(clamp((ctx.lt - tl) / max(0.3, len(txt) / 28)) * len(txt))
        lines, _ = wrap(txt[:nn] if nn < len(txt) else txt, ctx.F["mono"], fsz, lw - 50, max_lines=6, minsize=fsz)
        fb = font(ctx.F["mono"], 40)
        lines2, _ = wrap(txt, ctx.F["mono"], 40, lw - 50, max_lines=6, minsize=40)
        shown, acc = [], 0
        for ln in lines2:
            if acc >= nn:
                break
            shown.append(ln[:max(0, nn - acc)]); acc += len(ln) + 1
        yy = body + 34 + 40
        for ln in shown:
            ctx.text((x0 + 24, yy), ln, fb, rgba((240, 244, 248), ka), anchor="ls", role="code")
            yy += int(40 * 1.5)
        x1_of_pill[0] = lx1
        pill(ctx, x0, top, "JUNIOR", pal["bad"], ka)
        res = L_.get("result")
        if res:
            tr = ctx.cue(L_.get("result_cue"), 0.9)
            kr = ease_out((ctx.lt - tr) / 0.35)
            if kr > 0:
                ry = top + eh + 22 + (1 - kr) * 20
                fr = font(ctx.F["body"], 32)
                ctx.d.rounded_rectangle((x0, ry, lx1, ry + 62), 18, fill=rgba(mix(pal["panel"], pal["bad"], 0.25), kr), outline=rgba(pal["bad"], kr), width=2)
                ctx.text(((x0 + lx1) / 2, ry + 31), res, fr, rgba((255, 255, 255), kr), anchor="mm", maxw=lw - 30)
    # right
    rx0 = x0 + lw + gap
    tr0 = ctx.cue(R_.get("cue"), 0.18)
    if ctx.lt >= tr0 - 0.2:
        ka = ease_out((ctx.lt - tr0 + 0.2) / 0.3)
        body = R._window(ctx, rx0, top, x1, top + eh, R_.get("file", "senior.prompt"), title_col=pal["good"])
        x1_of_pill[0] = x1
        pill(ctx, rx0, top, "SENIOR", pal["good"], ka)
        times = ctx.seq([{"cue": c} for c in R_.get("cues", [None] * len(R_["lines"]))], start=0.2, span=0.85)
        times = [max(tr0, t) for t in times]
        yy = body + 26 + fsz
        cur = None
        for i, ln in enumerate(R_["lines"]):
            tm = times[i]
            if ctx.lt < tm:
                break
            nn = int(clamp((ctx.lt - tm) / max(0.25, len(ln) / 45)) * len(ln))
            # key: value colouring
            if ":" in ln[:14]:
                kpart, vpart = ln.split(":", 1)
                kpart += ":"
            else:
                kpart, vpart = "", ln
            shown = ln[:nn]
            kb = ctx.text((rx0 + 24, yy), shown[:len(kpart)], f, rgba(pal["accent"], 1), anchor="ls", role="code")
            ctx.text((kb[2] + (0 if shown[:len(kpart)] else 0), yy), shown[len(kpart):], f, rgba((240, 244, 248), 1), anchor="ls", role="code")
            cur = (i, tm, yy)
            yy += lh
        if cur:
            i, tm, yb = cur
            pulse = 0.5 + 0.5 * math.sin((ctx.lt - tm) * 5)
            ctx.d.rounded_rectangle((rx0 + 10, yb - fsz - 6, x1 - 10, yb + lh - fsz - 4), 8,
                                    fill=rgba(pal["good"], 0.08 + 0.07 * pulse))
            ctx.d.rectangle((rx0 + 4, yb - fsz - 4, rx0 + 9, yb + lh - fsz - 6), fill=rgba(pal["good"], 1))
        res = R_.get("result")
        if res:
            trr = ctx.cue(R_.get("result_cue"), 0.92)
            kr = ease_out((ctx.lt - trr) / 0.35)
            if kr > 0:
                ry = top + eh + 22 + (1 - kr) * 20
                fr = font(ctx.F["body"], 32)
                ctx.d.rounded_rectangle((rx0, ry, x1, ry + 62), 18, fill=rgba(mix(pal["panel"], pal["good"], 0.25), kr), outline=rgba(pal["good"], kr), width=2)
                ctx.text(((rx0 + x1) / 2, ry + 31), res, fr, rgba((255, 255, 255), kr), anchor="mm", maxw=x1 - rx0 - 30)


x1_of_pill = [0]


def pill(ctx, x, y, label, col, k):
    f = font(ctx.F["head"], 22)
    w = f.getlength(label) + 30
    yy = y + 11
    xr = x1_of_pill[0] - 20
    ctx.d.rounded_rectangle((xr - w, yy, xr, yy + 36), 18, fill=rgba(col, k))
    ctx.text((xr - w / 2, yy + 18), label, f, rgba(ink_on(col), k), anchor="mm", role="label")


# ---------------------------------------------------------------- board (7 rules recap)
def scene_board(ctx):
    s = ctx.s
    R.draw_heading(ctx, s.get("heading"))
    x0, y0, x1, y1 = ctx.L.box
    items = s["items"]
    times = ctx.seq(items, start=0.08, span=0.85)
    colw = (x1 - x0 - 30) / 2
    rh, gap = 118, 22
    cols = [ctx.c1, ctx.c2, ctx.c3]
    cur = max([i for i, t in enumerate(times) if ctx.lt >= t] or [-1])
    for i, it in enumerate(items):
        k = ease_out((ctx.lt - times[i]) / 0.35)
        if k <= 0:
            continue
        c = 0 if i < 4 else 1
        r = i if i < 4 else i - 4
        bx = x0 + c * (colw + 30)
        by = y0 + 30 + r * (rh + gap) + (1 - k) * 30
        col = cols[i % 3]
        on = i == cur
        ctx.d.rounded_rectangle((bx, by, bx + colw, by + rh), 24, fill=rgba(mix(ctx.pal["panel"], col, 0.28 if on else 0.08), 0.96 * k),
                                outline=rgba(col, k if on else 0.5 * k), width=4 if on else 2)
        R._num_circle(ctx, bx + 62, by + rh / 2, 38, i + 1, col, k)
        txt = it["text"]
        maxw = colw - 140 - 64
        size = fit_size(txt, ctx.F["head"], 44, maxw, 26)
        ctx.text((bx + 122, by + rh / 2), txt, font(ctx.F["head"], size), rgba((255, 255, 255), k), anchor="lm", maxw=maxw)
        if i < cur:
            ctx.paste(R.IC.icon_plate("check", 40, ctx.pal["good"]), (bx + colw - 56, by + rh / 2 - 20), alpha=k)


# ---------------------------------------------------------------- endcard (end-screen friendly)
def scene_endcard(ctx):
    s = ctx.s
    pal = ctx.pal
    x0 = 100
    k = ease_out(ctx.lt / 0.5)
    f = font(ctx.F["head"], 78)
    for i, ln in enumerate(s["lines"]):
        ctx.text((x0, 230 + i * 92 + (1 - k) * 30), ln, f, rgba((255, 255, 255) if i == 0 else pal["accent"], k), anchor="ls", role="heading",
                 stroke=3, stroke_fill=(0, 0, 0))
    # number chips 1-7 bounce
    for j in range(7):
        kc = ease_back((ctx.lt - 0.5 - j * 0.08) / 0.35)
        if kc <= 0:
            continue
        cx = x0 + 44 + j * 104
        cy = 470 + 10 * math.sin(ctx.t * 3 + j * 0.8)
        R._num_circle(ctx, cx, cy, max(6, 40 * kc), j + 1, [ctx.c1, ctx.c2, ctx.c3][j % 3], 1)
    fs = font(ctx.F["body"], 40)
    ctx.text((x0, 590), s.get("sub", ""), fs, rgba(pal["muted"], k), anchor="ls", role="text")
    # end-screen zone on the right: soft frame + label, left empty for YouTube elements
    ex0, ey0, ex1, ey1 = 1150, 230, 1830, 612
    kz = ease_out((ctx.lt - 0.8) / 0.5)
    if kz > 0:
        pulse = 0.5 + 0.5 * math.sin(ctx.t * 2.2)
        ctx.d.rounded_rectangle((ex0, ey0, ex1, ey1), 28, fill=rgba(pal["panel"], 0.35 * kz), outline=rgba(pal["accent"], (0.35 + 0.3 * pulse) * kz), width=4)
        fl = font(ctx.F["head"], 34)
        ctx.text((ex0, ey0 - 24), "WATCH NEXT", fl, rgba(pal["accent"], kz), anchor="ls", role="label")
        ax = 1000 + 18 * math.sin(ctx.t * 4)
        R._arrow(ctx, (ax, 420), (ax + 110, 420), kz, pal["accent"], w=10)


def _code_palette(ctx):
    return {"kw": (96, 180, 255), "str": (134, 239, 172), "num": (253, 186, 116),
            "com": (128, 146, 166), "fn": (125, 230, 245), "txt": (236, 240, 245)}


def install():
    R._code_palette = _code_palette
    R.draw_mascot = draw_mascot
    R.RENDERERS.update({"code": scene_code, "terminal": scene_terminal, "rule": scene_rule, "prompts": scene_prompts,
                        "board": scene_board, "endcard": scene_endcard})
