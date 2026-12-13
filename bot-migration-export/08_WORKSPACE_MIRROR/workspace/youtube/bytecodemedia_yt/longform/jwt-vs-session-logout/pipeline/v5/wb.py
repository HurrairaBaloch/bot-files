"""Whiteboard-doodle renderer for the senior-dev-ai longform (1920x1080).
Paper background, marker strokes drawn on stroke-by-stroke, Permanent Marker / Kalam lettering, red/green/yellow
accents, doodle robot, sticky-note outputs, highlighter captions. Ported from shorts_original/cors-postman-vs-browser
(v4 whiteboard format: wobble_path / partial / stroke / rbox / rcircle / rarrow / pen)."""
from __future__ import annotations

import math
import random
import re
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import render as R

W, H = 1920, 1080
FD = "/usr/share/fonts/truetype/sand-box/google/"
MARKER = FD + "Montserrat/Montserrat-VariableFont_wght.ttf"
KB = FD + "Inter/Inter-VariableFont_opsz,wght.ttf"
import os as _o
MONO = _o.path.join(_o.path.dirname(__file__), "assets/fonts/JetBrainsMono-VariableFont_wght.ttf")
KR = FD + "Inter/Inter-VariableFont_opsz,wght.ttf"
BG, GRID = (10, 20, 42), (20, 34, 62)
INK, INK2 = (240, 244, 252), (150, 170, 200)
BLUE, RED, GREEN = (90, 170, 255), (255, 82, 82), (60, 220, 120)
YEL = (255, 226, 70)
STICKY = {"yellow": (255, 236, 130), "red": (255, 196, 188), "green": (196, 240, 200), "blue": (200, 222, 255)}
KW = {"def", "return", "if", "raise", "for", "in", "with", "import", "from", "try", "except", "as", "not"}


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def eb(x, s=1.7):
    x = clamp(x) - 1
    return x * x * ((s + 1) * x + s) + 1
def mixc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


@lru_cache(maxsize=256)
def F(path, size):
    f = ImageFont.truetype(path, max(8, int(size)), layout_engine=ImageFont.Layout.BASIC)  # BASIC = no ligatures
    try:
        if "Montserrat" in path: f.set_variation_by_axes([800])
        elif "Inter" in path: f.set_variation_by_axes([24, 600]) if len(f.get_variation_axes()) == 2 else f.set_variation_by_axes([600])
        elif "JetBrains" in path: f.set_variation_by_axes([500])
    except Exception:
        pass
    return f


@lru_cache(maxsize=2)
def paper():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 60):
        d.line([(0, y), (W, y)], fill=GRID, width=1)
    rng = random.Random(3)
    for _ in range(3):
        x, y = rng.randint(200, 1700), rng.randint(150, 800)
        d.line([(x, y), (x + rng.randint(100, 300), y + rng.randint(-30, 30))], fill=mixc(BG, (150, 160, 190), 0.10), width=14)
    return im


def wobble(p0, p1, seed, amp=5.0, n=None):
    rng = random.Random(seed)
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    n = n or max(6, int(L / 28))
    nx, ny = (-(p1[1] - p0[1]) / (L or 1), (p1[0] - p0[0]) / (L or 1))
    ph, ph2 = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    pts = []
    for i in range(n + 1):
        t = i / n
        off = amp * (math.sin(t * 3.1 + ph) * 0.7 + math.sin(t * 7.3 + ph2) * 0.3) * math.sin(math.pi * t) ** 0.3
        pts.append((p0[0] + (p1[0] - p0[0]) * t + nx * off, p0[1] + (p1[1] - p0[1]) * t + ny * off))
    return pts


def partial(pts, k):
    if k >= 1:
        return pts, pts[-1]
    if k <= 0:
        return [], pts[0]
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(seg) * k
    out = [pts[0]]
    for i, sl in enumerate(seg):
        if tot <= sl:
            f = tot / (sl or 1)
            tip = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
            out.append(tip)
            return out, tip
        tot -= sl
        out.append(pts[i + 1])
    return out, pts[-1]


# ------------------------------------------------------------------ primitives (c = render.Ctx)
def stroke(c, pts, k, col, w=10, pen=True):
    part, tip = partial(pts, clamp(k))
    if len(part) >= 2:
        c.d.line(part, fill=col, width=int(w), joint="curve")
        r = w / 2
        for q in (part[0], part[-1]):
            c.d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=col)
    if pen and 0 < k < 1:
        c.pen = (tip, col)
    return tip


def rbox(c, x0, y0, x1, y1, k, col, seed, w=9, fill=None):
    if fill is not None and k > 0:
        c.d.rectangle([x0, y0, x1, y1], fill=fill)
    sides = [((x0 - 8, y0), (x1 + 6, y0 + 3)), ((x1, y0 - 6), (x1 - 2, y1 + 8)),
             ((x1 + 5, y1), (x0 - 6, y1 - 2)), ((x0, y1 + 6), (x0 + 3, y0 - 8))]
    tip = None
    for i, (a, b) in enumerate(sides):
        kk = clamp(k * 4 - i)
        if kk > 0:
            tip = stroke(c, wobble(a, b, seed * 10 + i, 4), kk, col, w, pen=False)
    if 0 < k < 1 and tip:
        c.pen = (tip, col)


def rcircle(c, cx, cy, rx, ry, k, col, seed, w=10):
    rng = random.Random(seed)
    a0 = rng.uniform(0, 6.28)
    pts = []
    for i in range(78):
        a = a0 + i / 72 * 2 * math.pi * 1.08
        wob = 1 + 0.035 * math.sin(a * 3 + seed)
        pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
    return stroke(c, pts, k, col, w)


def rarrow(c, p0, p1, k, col, seed, w=9, head=40):
    pts = wobble(p0, p1, seed, 6)
    tip = stroke(c, pts, clamp(k / 0.8), col, w, pen=False)
    if k > 0.8:
        kk = clamp((k - 0.8) / 0.2)
        a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        for s in (-1, 1):
            q = (p1[0] - head * math.cos(a + s * 0.45), p1[1] - head * math.sin(a + s * 0.45))
            stroke(c, wobble(p1, q, seed + s, 2, 4), kk, col, w, pen=False)
    elif k > 0:
        c.pen = (tip, col)


def check(c, x, y, s, k, col=GREEN, seed=1, w=11):
    pts = wobble((x - s, y), (x - s * 0.25, y + s * 0.75), seed, 2, 4) + wobble((x - s * 0.25, y + s * 0.75), (x + s, y - s * 0.9), seed + 1, 2, 6)
    stroke(c, pts, k, col, w)


def cross(c, x, y, s, k, col=RED, seed=1, w=11):
    stroke(c, wobble((x - s, y - s), (x + s, y + s), seed, 2, 5), clamp(k * 2), col, w)
    stroke(c, wobble((x + s, y - s), (x - s, y + s), seed + 1, 2, 5), clamp(k * 2 - 1), col, w)


@lru_cache(maxsize=512)
def _layer(text, path, size, col):
    f = F(path, size)
    bb = f.getbbox(text)
    w, h = bb[2] - bb[0] + 8, bb[3] - bb[1] + 8
    im = Image.new("RGBA", (max(1, w), max(1, h)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - bb[0], 4 - bb[1]), text, font=F(path, size), fill=col + (255,))
    return im, bb


def tsize(text, path, size):
    bb = F(path, size).getbbox(text)
    return bb[2] - bb[0], bb[3] - bb[1]


def write(c, text, x, y, path, size, col, k=1.0, center=False, label=None, pen=True):
    """Hand-lettered text revealed left->right as the pen writes it. (x,y) = top-left of ink."""
    if not text:
        return (x, y, x, y)
    im, bb = _layer(text, path, size, col)
    w = im.width - 8
    if center:
        x = x - w / 2
    box = (x, y, x + w, y + im.height - 8)
    if k <= 0:
        return box
    if k >= 1:
        c.img.paste(im, (int(x - 4), int(y - 4)), im)
    else:
        cut = im.crop((0, 0, max(1, int(4 + w * k)), im.height))
        c.img.paste(cut, (int(x - 4), int(y - 4)), cut)
        if pen:
            c.pen = ((x + w * k, y + (im.height - 8) * 0.8), col)
    c.rec.append((box, (label or text)[:50], "text", 0))
    return box


def fit(text, path, size, maxw, minsize=24):
    s = size
    while s > minsize and tsize(text, path, s)[0] > maxw:
        s -= 2
    return s


def wrap(text, path, size, maxw, max_lines=3, minsize=30):
    s = size
    while True:
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if tsize(t, path, s)[0] <= maxw or not cur:
                cur = t
            else:
                lines.append(cur); cur = w
        if cur:
            lines.append(cur)
        if (len(lines) <= max_lines and all(tsize(l, path, s)[0] <= maxw for l in lines)) or s <= minsize:
            return lines, s
        s -= 4


def T(c, cue, frac=0.05, after=-1.0):
    return c.cue(cue, frac, after) if cue else c.at(frac)


def P(c, t0, dur):
    return clamp((c.lt - t0) / max(0.05, dur))


def highlighter(c, x0, y0, x1, y1, k, col=YEL, a=170):
    if k <= 0:
        return
    xe = x0 + (x1 - x0) * eo(k)
    c.d.polygon([(x0 - 6, y0 + 6), (xe + 6, y0), (xe + 2, y1), (x0 - 10, y1 + 4)], fill=col + (a,))


def sticky(c, x, y, w, h, lines, col, k, seed, size=46, ink=(20, 22, 30)):
    """Sticky note slammed on (scale+rotate), with tape. Returns bbox."""
    if k <= 0:
        return
    s = eb(k)
    rot = random.Random(seed).uniform(-3.5, 3.5)
    im = _sticky_img(int(w), int(h), tuple(lines), STICKY[col], size, ink)
    if s < 0.999:
        im = im.resize((max(2, int(im.width * s)), max(2, int(im.height * s))), Image.BILINEAR)
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    cx, cy = x + w / 2, y + h / 2
    c.img.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
    c.rec.append(((x, y, x + w, y + h), "sticky:" + lines[0][:30], "text", 0))


@lru_cache(maxsize=64)
def _sticky_img(w, h, lines, col, size, ink):
    pad = 30
    im = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([pad + 8, pad + 12, pad + w + 8, pad + h + 12], fill=(0, 0, 0, 40))
    d.polygon([(pad, pad), (pad + w, pad), (pad + w, pad + h - 34), (pad + w - 34, pad + h), (pad, pad + h)], fill=col + (255,))
    d.polygon([(pad + w, pad + h - 34), (pad + w - 34, pad + h), (pad + w - 34, pad + h - 34)], fill=mixc(col, (0, 0, 0), 0.15) + (255,))
    d.rectangle([pad + w / 2 - 55, pad - 16, pad + w / 2 + 55, pad + 18], fill=(250, 245, 225, 200))
    n = len(lines)
    sz = size
    while sz > 22 and max(tsize(l, KB, sz)[0] for l in lines) > w - 50:
        sz -= 2
    lh = sz * 1.3
    y = pad + h / 2 - lh * n / 2
    for i, ln in enumerate(lines):
        bb = F(KB, sz).getbbox(ln)
        d.text((pad + w / 2 - (bb[2] - bb[0]) / 2 - bb[0], y + i * lh - bb[1] + (lh - (bb[3] - bb[1])) / 2), ln,
               font=F(KB if i == 0 else KB, sz), fill=ink + (255,))
    return im


def bubble(c, x0, y0, x1, y1, tail, text_lines, k, seed, size=44):
    if k <= 0:
        return
    c.d.rounded_rectangle([x0, y0, x1, y1], 40, fill=(255, 255, 255))
    pts = []
    rng = random.Random(seed)
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    for i in range(80):
        a = i / 72 * 2 * math.pi
        sx, sy = math.cos(a), math.sin(a)
        e = 6
        px = cx + rx * (abs(sx) ** (2 / e)) * (1 if sx >= 0 else -1)
        py = cy + ry * (abs(sy) ** (2 / e)) * (1 if sy >= 0 else -1)
        pts.append((px + rng.uniform(-1.5, 1.5), py + rng.uniform(-1.5, 1.5)))
    stroke(c, pts, clamp(k * 1.6), INK, 7, pen=False)
    kt = clamp(k * 1.6 - 0.5)
    if kt > 0:
        bx = tail[0]
        c.d.polygon([(bx - 30, y1 - 4), (bx + 30, y1 - 4), tail[1]], fill=(255, 255, 255))
        stroke(c, [(bx - 30, y1), tail[1], (bx + 30, y1)], kt, INK, 7, pen=False)
    lh = size * 1.25
    yy = (y0 + y1) / 2 - lh * len(text_lines) / 2
    for i, ln in enumerate(text_lines):
        write(c, ln, cx, yy + i * lh, KB, size, INK, clamp((k * 1.8 - 0.7 - i * 0.2) / 0.8), center=True)


def robot(c, cx, top, sc, mood, env, wave=False):
    t = c.t
    bob = 6 * math.sin(t * 2 * math.pi / 1.6)
    S = lambda v: v * sc
    y = top + bob
    lw = max(3, int(S(6)))
    fill = (214, 232, 250)
    # antenna
    ax = cx + S(8) * math.sin(t * 3)
    c.d.line([(cx, y + S(4)), (ax, y - S(34))], fill=INK, width=lw)
    c.d.ellipse([ax - S(11), y - S(45), ax + S(11), y - S(23)], fill=RED if mood == "shock" else YEL, outline=INK, width=lw)
    hw, hh = S(160), S(118)
    hy = y
    c.d.rounded_rectangle([cx - hw / 2, hy, cx + hw / 2, hy + hh], int(S(30)), fill=fill, outline=INK, width=lw)
    for s_ in (-1, 1):
        ex0 = cx + s_ * hw / 2
        c.d.rounded_rectangle([min(ex0, ex0 + s_ * S(16)), hy + S(40), max(ex0, ex0 + s_ * S(16)), hy + S(78)], int(S(6)), fill=fill, outline=INK, width=lw)
    # eyes
    ey = hy + S(48)
    cyc = (t / 2.6) % 1
    blink = 0.15 if cyc < 0.05 else 1.0
    for s_ in (-1, 1):
        ex = cx + s_ * S(36)
        m = mood if not (mood == "wink" and s_ == 1) else "happy"
        if mood == "wink" and s_ == -1:
            m = "neutral"
        if m == "happy":
            c.d.arc([ex - S(16), ey - S(10), ex + S(16), ey + S(16)], 200, 340, fill=INK, width=lw)
        elif m == "suspicious":
            c.d.line([(ex - S(15), ey + S(2)), (ex + S(15), ey + S(2))], fill=INK, width=lw + 1)
            c.d.line([(ex - S(16), ey - S(14) - s_ * S(4)), (ex + S(16), ey - S(14) + s_ * S(4))], fill=INK, width=lw)
        elif m == "shock":
            r = S(15)
            c.d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 255, 255), outline=INK, width=lw)
            c.d.ellipse([ex - S(5), ey - S(5), ex + S(5), ey + S(5)], fill=INK)
        else:
            r = S(9)
            c.d.ellipse([ex - r, ey - r * blink, ex + r, ey + r * blink], fill=INK)
    mo = clamp(env)
    my = hy + S(88)
    if mood == "shock":
        r = S(8) + S(8) * mo
        c.d.ellipse([cx - r, my - r, cx + r, my + r], fill=(60, 30, 30), outline=INK, width=lw)
    elif mo > 0.05:
        c.d.rounded_rectangle([cx - S(22), my - S(4) - S(12) * mo, cx + S(22), my + S(4) + S(12) * mo], int(S(8)), fill=(60, 30, 30), outline=INK, width=lw)
    else:
        c.d.arc([cx - S(22), my - S(16), cx + S(22), my + S(8)], 20, 160, fill=INK, width=lw)
    # body + arms
    by = hy + hh + S(8)
    c.d.rounded_rectangle([cx - S(56), by, cx + S(56), by + S(70)], int(S(18)), fill=fill, outline=INK, width=lw)
    c.d.text((cx, by + S(36)), "</>", font=F(MARKER, S(30)), fill=BLUE, anchor="mm")
    sw = math.sin(t * 2 * math.pi / 1.8) * S(8)
    c.d.line([(cx - S(56), by + S(18)), (cx - S(92), by + S(52) + sw)], fill=INK, width=lw + 2)
    if wave:
        c.d.line([(cx + S(56), by + S(18)), (cx + S(96), by - S(30) - sw * 2)], fill=INK, width=lw + 2)
    else:
        c.d.line([(cx + S(56), by + S(18)), (cx + S(92), by + S(52) - sw)], fill=INK, width=lw + 2)


# ------------------------------------------------------------------ scene pieces
def title(c, text, instant=False, y=118, x=110, size=74, col=INK, maxw=1480):
    if not text:
        return None
    s = fit(text, MARKER, size, maxw, 44)
    k = 1.0 if instant else P(c, 0.15, 0.25 + len(text) / 40)
    bb = write(c, text, x, y, MARKER, s, col, k, label="title")
    ku = P(c, 0.25 + len(text) / 40, 0.35) if not instant else P(c, 0.1, 0.35)
    stroke(c, wobble((bb[0], bb[3] + 18), (bb[0] + min(420, bb[2] - bb[0]), bb[3] + 13), 7, 3), ku, BLUE, 8, pen=False)
    return bb


def code_tokens(line):
    out = []
    for m in re.finditer(r"\s+|\w+|\"[^\"]*\"|'[^']*'|r\"[^\"]*\"|.", line):
        tok = m.group(0)
        col = INK
        if tok in KW:
            col = BLUE
        elif tok[:1] in "\"'" or tok.startswith('r"'):
            col = GREEN
        elif tok.isdigit():
            col = (196, 96, 20)
        out.append((tok, col))
    return out


def scene_snippet(c, w):
    title(c, w.get("title"), instant=w.get("instant_title"))
    lines = w["code"]
    x0 = w.get("x", 150)
    maxw = w.get("maxw", 1440)
    size = w.get("size", 62)
    while lines and size > 30 and max(tsize(l.replace("    ", "  ") + "  ", MONO, size)[0] for l in lines) > maxw:
        size -= 2
    lh = size * 1.5
    y0 = w.get("y", 290)
    indent = tsize("mm", MONO, size)[0] * 0.75
    # timing: lines written one after another
    t = w.get("code_t0", 0.45)
    spans = []
    for ln in lines:
        d = max(0.35, len(ln.strip()) / 42)
        spans.append((t, d)); t += d + 0.08
    geo = []
    for i, ln in enumerate(lines):
        nind = (len(ln) - len(ln.lstrip(" "))) // 4
        geo.append((x0 + nind * indent, y0 + i * lh, ln.strip()))
    # highlighter marks first (behind ink)
    for m in w.get("marks", []):
        if m.get("style") != "highlight":
            continue
        tm = max(T(c, m.get("cue"), 0.5), spans[m["line"]][0] + spans[m["line"]][1])
        gx, gy, s = geo[m["line"]]
        tw_ = tsize(s, MONO, size)[0]
        highlighter(c, gx - 10, gy - 4, gx + tw_ + 14, gy + size * 1.15, P(c, tm, 0.35), YEL if m.get("color") != "red" else (255, 170, 160))
    for i, (gx, gy, s) in enumerate(geo):
        k = P(c, *spans[i])
        if k <= 0:
            continue
        # tokenised colouring, baseline-aligned, revealed token by token
        fnt = F(MONO, size)
        full_w = fnt.getlength(s)
        lim = gx + full_w * k
        base = gy + size * 0.95
        xx = gx
        for tok, col in code_tokens(s):
            tw_ = fnt.getlength(tok)
            if xx >= lim:
                break
            if tok.strip():
                c.d.text((xx, base), tok, font=fnt, fill=col, anchor="ls")
            xx += tw_
        c.rec.append(((gx, gy, gx + full_w, gy + size * 1.2), "code:" + s[:30], "text", 0))
        if 0 < k < 1:
            c.pen = ((lim, gy + size * 0.9), INK)
    for j, m in enumerate(w.get("marks", [])):
        st = m.get("style", "circle")
        if st == "highlight":
            continue
        tm = max(T(c, m.get("cue"), 0.5), spans[m["line"]][0] + spans[m["line"]][1])
        k = P(c, tm, 0.55)
        if k <= 0:
            continue
        col = {"red": RED, "green": GREEN, "blue": BLUE}[m.get("color", "red")]
        gx, gy, s = geo[m["line"]]
        if m.get("sub") and m["sub"] in s:
            pre = s[:s.index(m["sub"])]
            sx0 = gx + F(MONO, size).getlength(pre)
            sx1 = sx0 + F(MONO, size).getlength(m["sub"])
        else:
            sx0, sx1 = gx, gx + tsize(s, MONO, size)[0]
        span = m.get("span", 1)
        cy = gy + size * 0.62 + (span - 1) * lh / 2
        if st == "circle":
            rcircle(c, (sx0 + sx1) / 2, cy, (sx1 - sx0) / 2 + 34, size * 0.62 + (span - 1) * lh / 2 + 18, eio(k), col, 30 + j, 9)
        else:
            stroke(c, wobble((sx0 - 6, gy + size * 1.25 + (span - 1) * lh), (sx1 + 6, gy + size * 1.2 + (span - 1) * lh), 40 + j, 4), eio(k), col, 9)
        if m.get("label"):
            fl = 54
            lx = m.get("label_x", sx1 + 60)
            ly = m.get("label_y", cy - 34)
            if m.get("arrow", True):
                rarrow(c, (lx - 10, ly + 30), (sx1 + 40, cy), P(c, tm + 0.25, 0.35), col, 50 + j, 8, 26)
            write(c, m["label"], lx, ly, MARKER, fl, col, P(c, tm + 0.45, 0.45))
    for j, s in enumerate(w.get("stickies", [])):
        tm = T(c, s.get("cue"), s.get("frac", 0.6))
        sticky(c, s["x"], s["y"], s.get("w", 560), s.get("h", 200), s["lines"], s.get("color", "yellow"), P(c, tm, 0.4), 70 + j,
               s.get("size", 46))
        if s.get("x_mark") and P(c, tm + 0.4, 0.4) > 0:
            cross(c, s["x"] + s.get("w", 560) - 50, s["y"] + 50, 34, P(c, tm + 0.4, 0.4), RED, 80 + j, 12)
        if s.get("check_mark") and P(c, tm + 0.4, 0.4) > 0:
            check(c, s["x"] + s.get("w", 560) - 60, s["y"] + 50, 38, P(c, tm + 0.4, 0.4), GREEN, 85 + j, 12)
    for j, n in enumerate(w.get("notes", [])):
        tm = T(c, n.get("cue"), n.get("frac", 0.7))
        col = {"red": RED, "green": GREEN, "blue": BLUE, "ink": INK}[n.get("color", "red")]
        bb = write(c, n["text"], n["x"], n["y"], MARKER if n.get("marker", True) else MONO, n.get("size", 58), col,
                   P(c, tm, 0.25 + len(n["text"]) / 38), center=n.get("center", False))
        if n.get("underline"):
            stroke(c, wobble((bb[0], bb[3] + 14), (bb[2], bb[3] + 10), 90 + j, 4), P(c, tm + 0.6, 0.4), col, 8, pen=False)
    b = w.get("bubble")
    if b:
        tm = T(c, b.get("cue"), 0.3)
        bubble(c, b["x0"], b["y0"], b["x1"], b["y1"], (b["tail_x"], tuple(b["tail_to"])), b["lines"], P(c, tm, 0.8), 95, b.get("size", 44))


def scene_bigtext(c, w):
    cx = w.get("cx", 860)
    y = 190
    if w.get("kicker"):
        write(c, w["kicker"], cx, y, KB, 66, INK2, P(c, 0.1, 0.6), center=True)
        y += 120
    tb = T(c, w.get("big_cue"), 0.08)
    s = fit(w["big"], MARKER, 230, 1250, 80)
    col = {"red": RED, "blue": BLUE, "green": GREEN}[w.get("color", "blue")]
    bb = write(c, w["big"], cx, y, MARKER, s, col, P(c, tb, 0.7), center=True)
    rcircle(c, cx, (bb[1] + bb[3]) / 2, (bb[2] - bb[0]) / 2 + 70, (bb[3] - bb[1]) / 2 + 40, eio(P(c, tb + 0.6, 0.7)), RED, 11, 11)
    y = bb[3] + 90
    if w.get("sub"):
        ts = T(c, w.get("sub_cue"), 0.5)
        s2 = fit(w["sub"], KB, 84, 1200)
        b2 = write(c, w["sub"], cx, y, KB, s2, INK, P(c, ts, 0.6), center=True)
        stroke(c, wobble((b2[0], b2[3] + 16), (b2[2], b2[3] + 12), 5, 4), P(c, ts + 0.6, 0.4), GREEN, 9, pen=False)


def scene_rule(c, w):
    n = w["n"]
    col = [RED, BLUE, GREEN][n % 3]
    k0 = P(c, 0.05, 0.25)
    write(c, w.get("label", "RULE"), 150, 150, KB, 76, INK2, k0)
    numk = P(c, 0.15, 0.55)
    nb = write(c, str(n), 170, 230, MARKER, 430, col, numk)
    rcircle(c, (nb[0] + nb[2]) / 2 + 6, (nb[1] + nb[3]) / 2 + 10, (nb[2] - nb[0]) / 2 + 80, (nb[3] - nb[1]) / 2 + 40,
            eio(P(c, 0.55, 0.6)), col, 300 + n, 13)
    # title, word by word, 2 lines max
    lines, s = wrap(w["title"].upper(), MARKER, 112, 860, max_lines=3, minsize=64)
    hl = set((w.get("highlight") or "").upper().split())
    y = 270 if len(lines) <= 2 else 220
    wi = 0
    lh = s * 1.22
    for li, ln in enumerate(lines):
        xx = 640
        for wd in ln.split():
            t0 = 0.45 + wi * 0.16
            wi += 1
            k = P(c, t0, 0.22)
            ww = tsize(wd, MARKER, s)[0]
            if wd.strip(".,!?") in hl:
                highlighter(c, xx - 8, y + li * lh + s * 0.25, xx + ww + 10, y + li * lh + s * 1.05, P(c, t0 + 0.2, 0.3))
            write(c, wd, xx, y + li * lh, MARKER, s, INK, k)
            xx += ww + tsize(" ", MARKER, s)[0] + 16
    # progress dots, hand drawn
    for j in range(w.get("total", 7)):
        x = 650 + j * 70
        kk = P(c, 0.8 + j * 0.05, 0.25)
        if j + 1 < n:
            if kk > 0:
                c.d.ellipse([x - 16, 760 - 16, x + 16, 760 + 16], fill=INK2)
        elif j + 1 == n:
            rcircle(c, x, 760, 22, 22, kk, col, 400 + j, 8)
            if kk >= 1:
                c.d.ellipse([x - 13, 747, x + 13, 773], fill=col)
        else:
            rcircle(c, x, 760, 16, 16, kk, INK2, 400 + j, 5)


def scene_list(c, w):
    title(c, w.get("title"))
    items = w["items"]
    two = len(items) > w.get("max_rows", 4)
    times = c.seq([{"cue": it.get("cue")} for it in items], start=0.12, span=0.85)
    rowh = w.get("rowh", 150 if not two else 140)
    size = w.get("size", 64 if not two else 52)
    for i, it in enumerate(items):
        col_i = 0 if (not two or i < 4) else 1
        r = i if col_i == 0 else i - 4
        x = 150 + col_i * 760
        y = w.get("y", 280) + r * rowh
        k = P(c, times[i], 0.6)
        if k <= 0:
            continue
        rbox(c, x, y, x + 70, y + 70, clamp(k * 2), INK, 200 + i, 7)
        mark = it.get("mark", "check")
        if mark == "check":
            check(c, x + 34, y + 30, 34, clamp(k * 2 - 0.8), GREEN, 210 + i, 11)
        elif mark == "num":
            write(c, str(i + 1), x + 35, y + 4, MARKER, 52, BLUE, clamp(k * 2 - 0.8), center=True, pen=False)
        maxw = (1500 if not two else 640) - 100
        s = fit(it["text"], KB, size, maxw, 30)
        kt = clamp(k * 1.5 - 0.3)
        bb = write(c, it["text"], x + 110, y + 35 - tsize("Ag", KB, s)[1] * 0.7, KB, s, INK, kt)
        if it.get("hi") and kt >= 1:
            stroke(c, wobble((bb[0], bb[3] + 10), (bb[2], bb[3] + 6), 230 + i, 3), P(c, times[i] + 0.9, 0.3), YEL, 14, pen=False)


def scene_versus(c, w):
    title(c, w.get("title"))
    mid = 960
    ys = 270
    stroke(c, wobble((mid, ys - 30), (mid, 850), 90, 5), P(c, 0.2, 0.6), INK2, 7, pen=False)
    for side, key, col in ((0, "left", RED), (1, "right", GREEN)):
        sd = w[key]
        cx = 520 if side == 0 else 1400
        th = T(c, sd.get("cue"), 0.05 if side == 0 else 0.4)
        hb = write(c, sd["head"], cx, ys - 40, MARKER, 70, col, P(c, th, 0.5), center=True)
        stroke(c, wobble((hb[0], hb[3] + 14), (hb[2], hb[3] + 10), 91 + side, 3), P(c, th + 0.45, 0.3), col, 8, pen=False)
        if sd.get("quote"):
            tq = T(c, sd.get("quote_cue"), 0.08)
            lines, s = wrap('"' + sd["quote"] + '"', KB, 84, 700, max_lines=3)
            for i, ln in enumerate(lines):
                write(c, ln, cx, ys + 90 + i * s * 1.25, KB, s, INK, P(c, tq + i * 0.4, 0.5), center=True)
        items = sd.get("items", [])
        times = c.seq([{"cue": it.get("cue")} for it in items], start=0.15, span=0.85)
        for i, it in enumerate(items):
            k = P(c, max(times[i], th), 0.5)
            if k <= 0:
                continue
            y = ys + 80 + i * sd.get("rowh", 108)
            x = cx - 380
            (cross if side == 0 else check)(c, x + 24, y + 30, 22, clamp(k * 2), col, 120 + i + side * 10, 9)
            s = fit(it["text"], KB, sd.get("size", 54), 690, 30)
            write(c, it["text"], x + 70, y, KB, s, INK, clamp(k * 1.5 - 0.3))
        r = sd.get("result")
        if r:
            tr = T(c, sd.get("result_cue"), 0.9)
            kr = P(c, tr, 0.6)
            if kr > 0:
                ry = sd.get("result_y", 760)
                rarrow(c, (cx - 330, ry + 30), (cx - 200, ry + 30), kr, col, 140 + side, 8, 28)
                write(c, r, cx - 170, ry, MARKER, 56, col, clamp(kr * 1.4 - 0.2))
    fn = w.get("footnote")
    if fn:
        tf = T(c, fn.get("cue"), 0.6)
        write(c, fn["text"], 960, fn.get("y", 815), KB, fn.get("size", 40), INK2, P(c, tf, 0.9), center=True)


def scene_flow(c, w):
    title(c, w.get("title"))
    nodes = w["nodes"]
    n = len(nodes)
    times = c.seq([{"cue": nd.get("cue")} for nd in nodes], start=0.05, span=0.6)
    bw, gap = 360, (1640 - n * 360) / (n - 1)
    y0, y1 = 330, 640
    for i, nd in enumerate(nodes):
        x = 140 + i * (bw + gap)
        k = P(c, times[i], 0.6)
        if k <= 0:
            continue
        col = [BLUE, INK, GREEN, BLUE, RED][i % 5]
        rbox(c, x, y0, x + bw, y1, k, col, 500 + i, 9, fill=mixc(BG, STICKY[["blue", "yellow", "green", "blue", "red"][i % 5]], 0.22))
        write(c, nd.get("glyph", str(i + 1)), x + bw / 2, y0 + 26, MARKER, 70, col, clamp(k * 2 - 0.6), center=True, pen=False)
        lines, s = wrap(nd["label"], KB, 56, bw - 40, max_lines=3)
        for j, ln in enumerate(lines):
            write(c, ln, x + bw / 2, y0 + 120 + j * s * 1.1, KB, s, INK, clamp(k * 2 - 1), center=True, pen=False)
        if i > 0:
            px = 140 + (i - 1) * (bw + gap) + bw
            rarrow(c, (px + 14, (y0 + y1) / 2), (x - 14, (y0 + y1) / 2), P(c, times[i] - 0.1, 0.35), INK2, 520 + i, 8, 26)
    if w.get("circle_last"):
        tc = T(c, w.get("circle_cue"), 0.7)
        x = 140 + (n - 1) * (bw + gap)
        rcircle(c, x + bw / 2, (y0 + y1) / 2, bw / 2 + 40, (y1 - y0) / 2 + 40, eio(P(c, tc, 0.6)), RED, 530, 10)
    for j, nt in enumerate(w.get("notes", [])):
        tm = T(c, nt.get("cue"), 0.7)
        col = {"red": RED, "green": GREEN, "ink": INK, "blue": BLUE}[nt.get("color", "red")]
        write(c, nt["text"], nt.get("x", 960), nt["y"], MARKER if nt.get("marker", True) else KB, nt.get("size", 56), col,
              P(c, tm, 0.3 + len(nt["text"]) / 40), center=nt.get("center", True))


def scene_end(c, w):
    y = 170
    for i, ln in enumerate(w["lines"]):
        write(c, ln, 120, y + i * 120, MARKER, 96, INK if i == 0 else RED, P(c, 0.1 + i * 0.5, 0.6))
    for j in range(w.get("dots", 7)):
        x = 170 + j * w.get("dot_gap", 110)
        k = P(c, 1.2 + j * 0.1, 0.3)
        if k <= 0:
            continue
        yy = 470 + 8 * math.sin(c.t * 3 + j)
        rcircle(c, x, yy, 42, 42, k, [RED, BLUE, GREEN][j % 3], 600 + j, 8)
        write(c, str(j + 1), x, yy - 36, MARKER, 60, INK, clamp(k * 2 - 1), center=True, pen=False)
    write(c, w.get("sub", ""), 120, 570, KB, 56, INK2, P(c, 2.0, 0.8))
    ex0, ey0, ex1, ey1 = 1150, 230, 1830, 612
    k = P(c, 2.4, 1.0)
    rbox(c, ex0, ey0, ex1, ey1, k, BLUE, 700, 8)
    write(c, "WATCH NEXT", ex0 + 10, ey0 - 80, MARKER, 60, BLUE, P(c, 2.6, 0.5))
    ax = 960 + 14 * math.sin(c.t * 4)
    rarrow(c, (ax, 420), (ax + 150, 420), P(c, 3.0, 0.5), RED, 710, 10, 34)


import doodle as _DD  # noqa: E402

SCENES = {"duel": None, "snippet": scene_snippet, "bigtext": scene_bigtext, "rule": scene_rule, "list": scene_list,
          "versus": scene_versus, "flow": scene_flow, "end": scene_end}


# ------------------------------------------------------------------ overlays
def captions(c, chunks):
    t = c.lt - c.v0
    cur = None
    for k, ch in enumerate(chunks):
        st = ch[0]["s"] - 0.06
        en = chunks[k + 1][0]["s"] - 0.06 if k + 1 < len(chunks) else ch[-1]["e"] + 0.45
        if st <= t < en:
            cur = ch
            break
    if cur is None:
        return
    words = [w["w"].strip(",;:.!?\"") for w in cur]
    hi = 0
    for i, w in enumerate(cur):
        if w["s"] <= t + 0.02:
            hi = i
    txt = " ".join(words).upper()
    size = fit(txt, MARKER, 66, 1600, 40)
    f = F(MARKER, size)
    sp = f.getlength(" ") + 6
    widths = [f.getlength(w.upper()) for w in words]
    total = sum(widths) + sp * (len(words) - 1)
    x = W / 2 - total / 2
    y = 968
    for i, w in enumerate(words):
        if i == hi:
            wd = cur[i]
            k = clamp((t - wd["s"]) / 0.12)
            highlighter(c, x - 12, y - size * 0.55, x + widths[i] + 12, y + size * 0.5, max(0.35, k), YEL, 230)
        c.text((x, y), w.upper(), f, ((14, 18, 30) if i == hi else INK) + (255,), anchor="lm", role="caption")
        x += widths[i] + sp


def pen_tip(c):
    tip = getattr(c, "pen", None)
    if not tip:
        return
    (x, y), col = tip
    a = math.radians(-50)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    Q = lambda t, s: (x + ux * t + vx * s, y + uy * t + vy * s)
    c.d.polygon([Q(0, 0), Q(30, -10), Q(30, 10)], fill=col)
    c.d.polygon([Q(30, -17), Q(170, -17), Q(170, 17), Q(30, 17)], fill=(250, 250, 250), outline=(60, 60, 70))
    c.d.polygon([Q(170, -19), Q(225, -19), Q(225, 19), Q(170, 19)], fill=col)


def page_turn(c):
    T0 = 0.28
    if c.lt >= T0 or c.idx == 0:
        return
    k = eo(c.lt / T0)
    x = W * (1 - k)
    c.d.rectangle([x, 0, W, H], fill=mixc(BG, (255, 255, 255), 0.5))
    c.d.rectangle([x - 22, 0, x, H], fill=mixc(BG, (0, 0, 0), 0.10))


def progress(c):
    k = clamp(c.t / c.total)
    c.d.line([(0, 5), (W * k, 5)], fill=BLUE, width=8)


SCENES["duel"] = lambda c, w: _DD.scene_duel(c, w)
SCENES["iconflow"] = lambda c, w: _DD.scene_iconflow(c, w)
import journey as _JY  # noqa: E402
SCENES["journey"] = lambda c, w: _JY.scene_journey(c, w)


def install(B):
    """Replace build_longform.render_frame with the whiteboard version."""
    G = B.G

    def render_frame(t):
        tl, script, L, pal, Fn = G["tl"], G["script"], G["L"], G["pal"], G["fonts"]
        i = B.scene_at(t, tl)
        sc = tl["scenes"][i]
        lt = t - sc["start"]
        s = dict(script["scenes"][i])
        img = paper().copy()
        c = R.Ctx(img, L, pal, Fn, s, i, lt, sc, G["words"][i], tl["total"], t)
        c.pen = None
        w = s["wb"]
        SCENES[w["kind"]](c, w)
        if w.get("ms"):
            _JY.timer(c, w)
        fi = min(len(G["env"]) - 1, int(round(t * B.FPS)))
        env = float(G["env"][fi])
        rb = w.get("robot", [1730, 560, 1.0])
        if rb:
            robot(c, rb[0], rb[1], rb[2], w.get("mood", s.get("mood", "neutral")), env, wave=w.get("wave", False))
        pen_tip(c)
        c.d.text((1810, 44), "@bytecodemedia", font=F(KB, 30), fill=INK2, anchor="rm")
        img2 = R.apply_ken_burns(img, c, amount=0.012)
        c.img = img2
        c.d = ImageDraw.Draw(img2, "RGBA")
        captions(c, G["chunks"][i])
        progress(c)
        page_turn(c)
        return img2, c

    B.render_frame = render_frame


# ---- live terminal demo scene (database-index long video) ----
def scene_term(c, w):
    """Dark terminal with real psql output. w: head (full sentence, shown at t=0), blocks: [{cue, lines:[[text,col]], timer, tlabel}]."""
    if w.get("head"):
        hs = fit(w["head"], MARKER, w.get("head_size", 64), 1280, 34)
        write(c, w["head"], 960, 40, MARKER, hs, INK, 1.0, center=True, pen=False)
    x0, y0, x1, y1 = 90, 150, 1830, 880
    c.d.rounded_rectangle([x0, y0, x1, y1], 22, fill=(22, 24, 32))
    c.d.rounded_rectangle([x0, y0, x1, y0 + 54], 22, fill=(44, 47, 60))
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        c.d.ellipse([x0 + 26 + i * 34, y0 + 17, x0 + 46 + i * 34, y0 + 37], fill=col)
    c.d.text((960, y0 + 27), w.get("tab", "psql  -  10,000,000 rows"), font=F(MONO, 26), fill=(170, 175, 190), anchor="mm")
    cols = {"w": (230, 232, 240), "r": (255, 92, 80), "g": (70, 220, 120), "y": (255, 214, 90), "d": (130, 136, 155), "b": (110, 170, 255)}
    size = w.get("size", 36)
    fnt = F(MONO, size)
    y = y0 + 84
    cur = None
    for b in w["blocks"]:
        tb = T(c, b.get("cue"), b.get("frac", 0.0)) if b.get("cue") else b.get("t", 0.0)
        if c.lt < tb:
            break
        cur = (b, tb)
    if cur:
        b, tb = cur
        tt = tb
        for ln in b["lines"]:
            txt, col = ln[0], ln[1]
            typed = len(ln) > 2 and ln[2]
            d = max(0.2, len(txt) / 75) if typed else 0.05
            k = clamp((c.lt - tt) / d)
            if k <= 0:
                break
            s = txt[:int(round(len(txt) * k))]
            if col in ("r", "g") and k >= 1 and len(ln) > 3 and ln[3]:
                tw_ = fnt.getlength(txt)
                hc = (90, 30, 30) if col == "r" else (20, 80, 45)
                c.d.rectangle([x0 + 28, y - 6, x0 + 46 + tw_, y + size * 1.25], fill=hc)
            c.d.text((x0 + 36, y), s, font=fnt, fill=cols[col])
            y += size * 1.45
            tt += d + 0.08
    # live timer (top-right of terminal)
    if cur and cur[0].get("timer") is not None:
        b, tb = cur
        t0 = tb + b.get("timer_delay", 0.3)
        dur = b.get("timer_dur", 1.6)
        v = b["timer"] * eio(clamp((c.lt - t0) / dur))
        running = c.lt - t0 < dur
        bx0, by0 = x1 - 600, y1 - 200
        col = cols["r"] if b.get("timer_col", "r") == "r" else cols["g"]
        c.d.rounded_rectangle([bx0, by0, x1 - 30, by0 + 120], 18, fill=(40, 42, 54), outline=col, width=5)
        cx, cy = bx0 + 60, by0 + 60
        if running:
            for i in range(10):
                a = c.t * 8 + i * math.pi / 5
                al = (i + 1) / 10
                c.d.ellipse([cx + 30 * math.cos(a) - 6, cy + 30 * math.sin(a) - 6, cx + 30 * math.cos(a) + 6, cy + 30 * math.sin(a) + 6], fill=mixc((40, 42, 54), col, al))
        else:
            c.d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=col, width=6)
        fmt = b.get("timer_fmt", "{:.1f} ms")
        c.d.text((bx0 + 120, cy), fmt.format(v), font=F(MONO, 64), fill=col, anchor="lm")
        c.d.text((bx0 + 120, by0 + 134), b.get("tlabel", "query time"), font=F(KB, 30), fill=(170, 175, 190), anchor="lm")
    for j, n in enumerate(w.get("notes", [])):
        tm = T(c, n.get("cue"), n.get("frac", 0.7))
        col = {"red": RED, "green": GREEN, "blue": BLUE, "ink": INK, "yel": YEL}[n.get("color", "yel")]
        write(c, n["text"], n["x"], n["y"], MARKER, n.get("size", 70), col, P(c, tm, 0.4), center=n.get("center", False), pen=False)


SCENES["term"] = scene_term


# ---- hook card (frame 0 fully drawn, big phone-readable topic + problem) ----
def scene_hook(c, w):
    l1, l2 = w["lines"]
    s1 = fit(l1, MARKER, 190, 1700, 90)
    s2 = fit(l2, MARKER, 170, 1700, 90)
    c.d.text((960, 300), l1, font=F(MARKER, s1), fill=INK, anchor="mm")
    f2 = F(MARKER, s2)
    tw_ = f2.getlength(l2)
    pulse = 1 + 0.03 * math.sin(c.lt * 6)
    c.d.rounded_rectangle([960 - tw_ / 2 - 50, 470, 960 + tw_ / 2 + 50, 470 + s2 * 1.35], 30, fill=(70, 16, 22), outline=RED, width=int(10 * pulse))
    c.d.text((960, 470 + s2 * 0.67), l2, font=f2, fill=RED, anchor="mm")
    if w.get("sub"):
        c.d.text((960, 820), w["sub"], font=F(KB, 54), fill=INK2, anchor="mm")


SCENES["hook"] = scene_hook
