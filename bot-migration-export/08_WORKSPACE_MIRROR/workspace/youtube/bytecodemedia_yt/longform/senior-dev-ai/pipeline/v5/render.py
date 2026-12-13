"""v5 frame renderer (Pillow). One function per scene type + shared overlays (bg, wipe, progress, logo, mascot, captions)."""
from __future__ import annotations

import math
import random
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import icons as IC
from theme import font, scene_colors


# ---------------- helpers ----------------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_back(x, s=1.7):
    x = clamp(x); x -= 1
    return x * x * ((s + 1) * x + s) + 1
def mix(a, b, k): k = clamp(k); return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def rgba(c, a): return (int(c[0]), int(c[1]), int(c[2]), int(clamp(a) * 255))
def lum(c): return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def ink_on(c): return (12, 14, 20) if lum(c) > 150 else (255, 255, 255)


class Ctx:
    def __init__(self, img, L, pal, fonts, scene, idx, lt, sc_t, words, total_t, t):
        self.img, self.L, self.pal, self.F, self.s, self.idx = img, L, pal, fonts, scene, idx
        self.d = ImageDraw.Draw(img, "RGBA")
        self.lt = lt                      # local time in scene
        self.v0, self.vdur, self.dur = sc_t["v0"], sc_t["vdur"], sc_t["dur"]
        self.words = words                # aligned words (scene-local times, relative to v0)
        self.t, self.total = t, total_t
        self.c1, self.c2, self.c3 = scene_colors(pal, idx)
        self.rec = []                     # (bbox, label, role, maxw_overflow)

    # narration fraction -> local time
    def at(self, frac): return self.v0 + self.vdur * frac

    def cue(self, word, default_frac, after=-1.0):
        """Local time of the spoken phrase `word` (1+ words), first occurrence after `after`."""
        if word:
            n = lambda x: "".join(ch for ch in x.lower() if ch.isalnum())
            toks = [n(x) for x in word.split() if n(x)]
            ws = self.words
            for i in range(len(ws)):
                if self.v0 + ws[i]["s"] <= after:
                    continue
                if all(i + j < len(ws) and n(ws[i + j]["w"]).startswith(tk) for j, tk in enumerate(toks)):
                    return self.v0 + ws[i]["s"]
        return self.at(default_frac)

    def seq(self, items, start=0.03, span=0.72):
        n = len(items)
        out = []
        for k, it in enumerate(items):
            fr = start + (span - start) * (k / (n - 1) if n > 1 else 0)
            cw = it.get("cue") if isinstance(it, dict) else None
            out.append(self.cue(cw, fr, after=(out[-1] - 0.01) if out else -1.0))
        for k in range(1, n):            # keep order
            out[k] = max(out[k], out[k - 1] + 0.12)
        return out

    def text(self, xy, s, f, fill, anchor="la", role="text", stroke=0, stroke_fill=None, maxw=None, label=None):
        if not s:
            return (xy[0], xy[1], xy[0], xy[1])
        self.d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)
        bb = self.d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)
        over = (bb[2] - bb[0]) - maxw if maxw else 0
        self.rec.append((bb, (label or s)[:50], role, over))
        return bb

    def paste(self, im, xy, alpha=1.0):
        im2 = im
        if alpha < 0.999:
            im2 = im.copy()
            a = im2.getchannel("A").point(lambda v: int(v * alpha))
            im2.putalpha(a)
        self.img.paste(im2, (int(xy[0]), int(xy[1])), im2)


def fit_size(text, fspec, size, maxw, minsize=20):
    s = size
    while s > minsize and font(fspec, s).getlength(text) > maxw:
        s -= 2
    return s


def wrap(text, fspec, size, maxw, max_lines=3, minsize=24):
    s = size
    while True:
        f = font(fspec, s)
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if f.getlength(t) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur); cur = w
        if cur:
            lines.append(cur)
        if (len(lines) <= max_lines and all(f.getlength(l) <= maxw for l in lines)) or s <= minsize:
            return lines, s
        s -= 3


def U(ctx, s):
    return s.upper() if ctx.F["upper"] else s


# ---------------- background ----------------
@lru_cache(maxsize=8)
def gradient(W, H, top, bot, glow):
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(top, np.float32)[None, None, :]
    b = np.array(bot, np.float32)[None, None, :]
    g = a * (1 - y) + b * y
    g = np.repeat(g, W, axis=1)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.32) / H) ** 2)
    glow_k = np.clip(1 - r / 0.55, 0, 1)[..., None] ** 2 * 0.22
    g = g * (1 - glow_k) + np.array(glow, np.float32)[None, None, :] * glow_k * 0.35 + g * glow_k * 0.65
    return Image.fromarray(np.clip(g, 0, 255).astype(np.uint8))


BG_STYLES = {"devops": ("circuit", "grid"), "databases": ("grid", "dots"), "frontend": ("waves", "bubbles"),
             "languages": ("waves", "bubbles"), "ai": ("rain", "circuit")}


@lru_cache(maxsize=4)
def _circuit_paths(W, H, seed=7):
    rnd = random.Random(seed)
    paths = []
    for _ in range(16):
        x, y = rnd.randrange(0, W, 40), rnd.randrange(0, H, 40)
        pts = [(x, y)]
        for _ in range(rnd.randint(4, 8)):
            if rnd.random() < 0.5:
                x += rnd.choice([-1, 1]) * rnd.randrange(80, 280, 40)
            else:
                y += rnd.choice([-1, 1]) * rnd.randrange(80, 280, 40)
            pts.append((x, y))
        paths.append(pts)
    return paths


def _along(pts, f):
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    lens = [math.dist(a, b) for a, b in segs]
    tot = sum(lens) or 1
    d = (f % 1) * tot
    for (a, b), l in zip(segs, lens):
        if d <= l:
            k = d / (l or 1)
            return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        d -= l
    return pts[-1]


def draw_background(ctx, style):
    d, W, H, t = ctx.d, ctx.L.W, ctx.L.H, ctx.t
    c1, c2 = ctx.c1, ctx.c2
    if style == "grid":
        step = 90
        off = (t * 18) % step
        for x in range(0, W + step, step):
            d.line((x, 0, x, H), fill=rgba(c1, 0.06), width=2)
        for y in range(-step, H + step, step):
            yy = y + off
            d.line((0, yy, W, yy), fill=rgba(c1, 0.06), width=2)
    elif style == "dots":
        step = 72
        for j, y in enumerate(range(36, H, step)):
            for i, x in enumerate(range(36, W, step)):
                ph = math.sin(t * 2.0 - (i * 0.45 + j * 0.3))
                r = 2.5 + 2.2 * (ph + 1) / 2
                d.ellipse((x - r, y - r, x + r, y + r), fill=rgba(c2 if (i + j) % 7 == 0 else c1, 0.10 + 0.08 * ph))
    elif style == "circuit":
        for k, pts in enumerate(_circuit_paths(W, H)):
            d.line(pts, fill=rgba(c1, 0.08), width=3, joint="curve")
            for p in (pts[0], pts[-1]):
                d.ellipse((p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6), outline=rgba(c1, 0.14), width=2)
            x, y = _along(pts, t * 0.12 + k * 0.137)
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=rgba(c2, 0.10))
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=rgba(c2, 0.45))
    elif style == "waves":
        for k in range(4):
            base = H * (0.2 + 0.2 * k)
            pts = [(x, base + 28 * math.sin(x / 170 + t * (0.8 + 0.2 * k) + k)) for x in range(0, W + 40, 40)]
            d.line(pts, fill=rgba(c1 if k % 2 == 0 else c2, 0.08), width=4, joint="curve")
    elif style == "bubbles":
        rnd = random.Random(3)
        for k in range(18):
            x0, sp, r = rnd.uniform(0, W), rnd.uniform(25, 60), rnd.uniform(10, 46)
            y = (H + 60) - ((t * sp + rnd.uniform(0, H)) % (H + 120))
            x = x0 + 18 * math.sin(t * 0.8 + k)
            d.ellipse((x - r, y - r, x + r, y + r), outline=rgba(c1 if k % 3 else c2, 0.12), width=3)
    elif style == "rain":
        f = font(ctx.F["mono"], 26)
        rnd = random.Random(5)
        chars = "01{}<>/=;$#"
        for k in range(22):
            x = rnd.uniform(20, W - 20)
            sp = rnd.uniform(60, 140)
            y0 = (t * sp + rnd.uniform(0, H)) % (H + 300) - 300
            for j in range(7):
                ch = chars[(k * 7 + j + int(t * 4)) % len(chars)]
                d.text((x, y0 + j * 32), ch, font=f, fill=rgba(c1, 0.04 + 0.025 * j))


# ---------------- shared overlays ----------------
def draw_progress(ctx):
    W = ctx.L.W
    k = clamp(ctx.t / ctx.total)
    ctx.d.rectangle((0, 0, W, 9), fill=(255, 255, 255, 30))
    ctx.d.rectangle((0, 0, int(W * k), 9), fill=rgba(ctx.pal["accent"], 1))


def draw_corner_logo(ctx, tech):
    x, y, s = ctx.L.logo
    if tech:
        ctx.paste(IC.logo_plate(tech, s), (x, y))
    f = font(ctx.F["body"], 28)
    ctx.text((x + s + 16, y + s / 2), "@bytecodemedia", f, rgba(ctx.pal["muted"], 0.85), anchor="lm", role="brand")


def draw_heading(ctx, s, y=None):
    if not s:
        return None
    x0, y0, x1, mh = ctx.L.head
    k = ease_out(ctx.lt / 0.45)
    size1 = fit_size(U(ctx, s), ctx.F["head"], ctx.L.head_size, x1 - x0, minsize=50)
    if font(ctx.F["head"], size1).getlength(U(ctx, s)) <= x1 - x0:
        lines, size = [U(ctx, s)], size1
    else:
        lines, size = wrap(U(ctx, s), ctx.F["head"], ctx.L.head_size, x1 - x0, max_lines=2)
    f = font(ctx.F["head"], size)
    yy = (y if y is not None else y0) + (1 - k) * 30
    lh = size * 1.08
    bb = None
    for i, ln in enumerate(lines):
        bb = ctx.text((x0, yy + i * lh), ln, f, rgba((255, 255, 255), k), role="heading", maxw=x1 - x0)
    # accent tick under heading
    if bb:
        w = 140 * ease_out((ctx.lt - 0.15) / 0.5)
        ctx.d.rounded_rectangle((x0, bb[3] + 14, x0 + max(8, w), bb[3] + 22), 4, fill=rgba(ctx.c1, k))
    return bb



def apply_ken_burns(img, ctx, amount=0.028):
    """Gentle continuous zoom/pan so frames never fully freeze."""
    W, H = ctx.L.W, ctx.L.H
    # progress across scene (and a slow global drift)
    k = clamp(ctx.lt / max(0.5, ctx.dur))
    z = 1.0 + amount * (0.35 + 0.65 * ease_io(k))
    # pan direction alternates by scene index
    dx = (1 if ctx.idx % 2 == 0 else -1) * amount * 0.55 * W * ease_io(k)
    dy = (1 if ctx.idx % 3 else -1) * amount * 0.25 * H * ease_io(k)
    nw, nh = int(W * z), int(H * z)
    big = img.resize((nw, nh), Image.BILINEAR)
    x0 = int((nw - W) / 2 + dx)
    y0 = int((nh - H) / 2 + dy)
    x0 = max(0, min(nw - W, x0)); y0 = max(0, min(nh - H, y0))
    return big.crop((x0, y0, x0 + W, y0 + H))

def draw_wipe(ctx):
    """Coloured diagonal wipe at the start of every scene (0.45 s)."""
    T = 0.45
    if ctx.lt >= T:
        return
    W, H = ctx.L.W, ctx.L.H
    k = ease_io(ctx.lt / T)
    slant = H * 0.45
    band = W * 0.9
    x = -band - slant + k * (W + band + 2 * slant)
    poly = [(x, H), (x + slant, 0), (x + slant + band, 0), (x + band, H)]
    ctx.d.polygon(poly, fill=rgba(ctx.c1, 0.96))
    off = 40
    poly2 = [(p[0] + (band if i in (2, 3) else band) - off * 0 + 0, p[1]) for i, p in enumerate(poly)]
    s2 = [(x + band, H), (x + slant + band, 0), (x + slant + band + 60, 0), (x + band + 60, H)]
    ctx.d.polygon(s2, fill=rgba(ctx.c2, 0.96))
    del poly2


def draw_mascot(ctx, env_val):
    cx, top, sc = ctx.L.mascot
    t = ctx.t
    d = ctx.d
    pal = ctx.pal
    # stronger idle bob + scene-local reaction pulse in first 0.8s
    bob = 7 * math.sin(t * 2 * math.pi / 1.5) + 3 * math.sin(ctx.lt * 2 * math.pi / 0.9)
    react = max(0.0, 1.0 - ctx.lt / 0.8) * 10 * math.sin(ctx.lt * 18)
    bob += react
    sway = 9 * math.sin(t * 2 * math.pi / 2.1)
    S = lambda v: v * sc
    body_c = pal["primary"]
    dark = (14, 18, 26)
    y = top + 34 * sc + bob
    # antenna
    ax0, ay0 = cx, y
    ax1, ay1 = cx + S(sway), y - S(30)
    d.line((ax0, ay0, ax1, ay1), fill=rgba((230, 235, 245), 1), width=int(S(5)))
    r = S(9) + 2 * math.sin(t * 6)
    d.ellipse((ax1 - r - 6, ay1 - r - 6, ax1 + r + 6, ay1 + r + 6), fill=rgba(pal["accent"], 0.25))
    d.ellipse((ax1 - r, ay1 - r, ax1 + r, ay1 + r), fill=rgba(pal["accent"], 1))
    # ears
    hw, hh = S(140), S(100)
    d.rounded_rectangle((cx - hw / 2 - S(12), y + S(32), cx - hw / 2 + S(4), y + S(68)), int(S(6)), fill=rgba(pal["third"], 1))
    d.rounded_rectangle((cx + hw / 2 - S(4), y + S(32), cx + hw / 2 + S(12), y + S(68)), int(S(6)), fill=rgba(pal["third"], 1))
    # head
    d.rounded_rectangle((cx - hw / 2, y, cx + hw / 2, y + hh), int(S(28)), fill=rgba(body_c, 1))
    d.rounded_rectangle((cx - hw / 2 + S(14), y + S(14), cx + hw / 2 - S(14), y + hh - S(14)), int(S(18)),
                        fill=rgba(dark, 1))
    # eyes (blink every ~3 s)
    cyc = t / 2.2
    ph = (cyc - math.floor(cyc)) * 2.2
    jitter = (math.floor(cyc) * 0.37) % 0.6
    blink = 1.0
    if jitter <= ph <= jitter + 0.14:
        blink = abs((ph - jitter) / 0.07 - 1)
    ey = y + S(40)
    eh = max(S(3), S(20) * blink)
    for ex in (cx - S(30), cx + S(30)):
        d.rounded_rectangle((ex - S(10), ey - eh / 2, ex + S(10), ey + eh / 2), int(min(S(10), eh / 2)),
                            fill=rgba(pal["accent"], 1))
    # mouth = real voice loudness
    mo = clamp(env_val)
    mh = S(4) + S(22) * mo
    mw = S(34) + S(10) * mo
    my = y + S(66)
    d.rounded_rectangle((cx - mw / 2, my - mh / 2, cx + mw / 2, my + mh / 2), int(min(S(8), mh / 2)),
                        fill=rgba((255, 255, 255), 1) if mo > 0.04 else rgba((200, 210, 225), 1))
    # body
    by = y + hh + S(6)
    bw, bh = S(96), S(56)
    d.rounded_rectangle((cx - bw / 2, by, cx + bw / 2, by + bh), int(S(18)), fill=rgba(body_c, 1))
    lc = S(9) + S(3) * math.sin(t * 4)
    d.ellipse((cx - lc, by + bh / 2 - lc, cx + lc, by + bh / 2 + lc), fill=rgba(pal["accent"], 1))
    # arms
    wave = math.sin(t * 2 * math.pi / 1.7 + 1) * S(6)
    d.line((cx - bw / 2, by + S(14), cx - bw / 2 - S(24), by + S(34) + wave), fill=rgba(body_c, 1), width=int(S(10)))
    d.line((cx + bw / 2, by + S(14), cx + bw / 2 + S(24), by + S(34) - wave), fill=rgba(body_c, 1), width=int(S(10)))


def caption_chunks(words, n):
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == n or w["w"][-1:] in ".?!":
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    return chunks


def draw_captions(ctx, chunks):
    """3 words (5 horizontal), big bold, black outline, current spoken word in accent."""
    t = ctx.lt - ctx.v0             # time relative to narration start
    cur = None
    for k, ch in enumerate(chunks):
        st = ch[0]["s"] - 0.06
        en = chunks[k + 1][0]["s"] - 0.06 if k + 1 < len(chunks) else ch[-1]["e"] + 0.45
        if st <= t < en:
            cur = ch
            break
    if cur is None:
        return
    words = [w["w"].strip(",;:.!") for w in cur]
    hi = 0
    for i, w in enumerate(cur):
        if w["s"] <= t + 0.02:
            hi = i
    L = ctx.L
    maxw = L.W - 2 * (L.safe["side"] + 30)
    fspec = ctx.F["head"]
    text_all = " ".join(words).upper()
    size = fit_size(text_all, fspec, L.cap_size, maxw, minsize=44)
    f = font(fspec, size)
    sp = f.getlength(" ")
    widths = [f.getlength(w.upper()) for w in words]
    total = sum(widths) + sp * (len(words) - 1)
    x = L.W / 2 - total / 2
    y = L.cap_y
    for i, w in enumerate(words):
        col = ctx.pal["accent"] if i == hi else (255, 255, 255)
        ctx.text((x, y), w.upper(), f, rgba(col, 1), anchor="lm", role="caption", stroke=max(5, size // 11),
                 stroke_fill=(0, 0, 0))
        x += widths[i] + sp


# ---------------- scene types ----------------
def _num_circle(ctx, cx, cy, r, n, col, k=1.0):
    ctx.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=rgba(col, k))
    f = font(ctx.F["head"], int(r * 1.1))
    ctx.text((cx, cy + 1), str(n), f, rgba(ink_on(col), k), anchor="mm", role="label")


def scene_title(ctx):
    s = ctx.s
    x0, y0, x1, y1 = ctx.L.box
    W = ctx.L.W
    techs = s.get("logos") or ctx.s.get("_techs") or []
    sz = 140 if not ctx.L.horizontal else 120
    gap = 40
    n = len(techs)
    tw = n * sz + (n - 1) * gap
    head = U(ctx, s.get("headline") or s.get("heading", ""))
    hl = set((s.get("highlight") or "").upper().split())
    hw = (x1 - x0) if ctx.L.horizontal else 2 * (ctx.L.safe["right_lower_x"] - 20 - ctx.L.W / 2)
    sub = s.get("sub")
    size0 = 128 if not ctx.L.horizontal else 110
    while True:                                   # shrink until logos + headline + underline + sub fit the box
        lines, size = wrap(head, ctx.F["head"], size0, hw, max_lines=3, minsize=60)
        need = sz + 60 + len(lines) * size * 1.05 + 40 + (90 if sub else 0)
        if need <= (y1 - y0) or size0 <= 64:
            break
        size0 -= 6
    ly = y0 + max(0, ((y1 - y0) - need) / 2) * 0.6
    for i, tch in enumerate(techs):
        k = ease_back((ctx.lt - 0.05 - i * 0.14) / 0.4)
        if k <= 0:
            continue
        ss = max(4, int(sz * k))
        im = IC.plate_for(tch, ss, ctx.c1)
        cx = W / 2 - tw / 2 + i * (sz + gap) + sz / 2
        ctx.paste(im, (cx - ss / 2, ly + sz / 2 - ss / 2))
    f = font(ctx.F["head"], size)
    lh = size * 1.05
    ty = ly + sz + 60
    kin = ease_out((ctx.lt - 0.0) / 0.35)
    last = None
    for i, ln in enumerate(lines):
        words = ln.split()
        sp = f.getlength(" ")
        tw2 = sum(f.getlength(w) for w in words) + sp * (len(words) - 1)
        xx = W / 2 - tw2 / 2
        yy = ty + i * lh + (1 - kin) * 40
        for w in words:
            col = ctx.c2 if w.upper().strip(".,!?") in hl else (255, 255, 255)
            last = ctx.text((xx, yy), w, f, rgba(col, max(0.0, kin)), role="heading", maxw=x1 - x0)
            xx += f.getlength(w) + sp
    if last:
        uy = ty + len(lines) * lh + 24
        uw = (x1 - x0) * 0.62 * ease_out((ctx.lt - 0.3) / 0.9)
        ctx.d.rounded_rectangle((W / 2 - uw / 2, uy, W / 2 + uw / 2, uy + 12), 6, fill=rgba(ctx.c2, 1))
    if sub:
        k = ease_out((ctx.lt - 0.6) / 0.4)
        f2 = font(ctx.F["body"], fit_size(sub, ctx.F["body"], 46, x1 - x0))
        ctx.text((W / 2, ty + len(lines) * lh + 62), sub, f2, rgba(ctx.pal["muted"], k), anchor="ma", role="text",
                 maxw=x1 - x0)


def scene_bullets(ctx):
    s = ctx.s
    draw_heading(ctx, s.get("heading"))
    items = s["items"][:4]
    x0, y0, x1, y1 = ctx.L.box
    times = ctx.seq(items)
    n = len(items)
    ch = (100 if n <= 3 else 90) if ctx.L.horizontal else (128 if n <= 3 else 118)
    gap = 18 if ctx.L.horizontal else 30
    top = y0 + 20 + max(0, (y1 - y0 - 40 - n * ch - (n - 1) * gap) / 2) * 0.5
    cols = [ctx.c1, ctx.c2, ctx.c3, ctx.c1]
    for i, it in enumerate(items):
        txt = it["text"] if isinstance(it, dict) else it
        k = ease_out((ctx.lt - times[i]) / 0.38)
        if k <= 0:
            continue
        side = -1 if i % 2 == 0 else 1
        dx = side * (1 - k) * (ctx.L.W * 0.7)
        y = top + i * (ch + gap)
        col = cols[i]
        ctx.d.rounded_rectangle((x0 + dx, y, x1 + dx, y + ch), 26, fill=rgba(ctx.pal["panel"], 0.92),
                                outline=rgba(col, 0.9), width=3)
        r = 36
        _num_circle(ctx, x0 + dx + 30 + r, y + ch / 2, r, i + 1, col)
        tx = x0 + dx + 30 + 2 * r + 28
        maxw = x1 - 30 - (x0 + 30 + 2 * r + 28)
        lines, size = wrap(U(ctx, txt), ctx.F["body"], 48, maxw, max_lines=2, minsize=30)
        f = font(ctx.F["body"], size)
        lh = size * 1.15
        yy = y + ch / 2 - lh * len(lines) / 2 + lh / 2
        for j, ln in enumerate(lines):
            ctx.text((tx, yy + j * lh), ln, f, (255, 255, 255, 255), anchor="lm", maxw=maxw)


def scene_steps(ctx):
    s = ctx.s
    draw_heading(ctx, s.get("heading"))
    items = s["steps"][:5]
    x0, y0, x1, y1 = ctx.L.box
    times = ctx.seq(items)
    n = len(items)
    row = min(150, (y1 - y0 - 30) / n)
    cx = x0 + 50
    r = 34
    cols = [ctx.c1, ctx.c2, ctx.c3]
    for i, it in enumerate(items):
        y = y0 + 30 + i * row + r
        k = ease_out((ctx.lt - times[i]) / 0.35)
        if i < n - 1:
            kk = ease_io((ctx.lt - times[i]) / max(0.2, (times[i + 1] - times[i])))
            if kk > 0:
                ctx.d.line((cx, y + r, cx, y + r + (row - 2 * r) * kk), fill=rgba(cols[i % 3], 0.9), width=8)
        if k <= 0:
            continue
        rr = r * ease_back((ctx.lt - times[i]) / 0.35)
        _num_circle(ctx, cx, y, max(2, rr), i + 1, cols[i % 3])
        label = it["label"] if isinstance(it, dict) else it
        desc = it.get("desc", "") if isinstance(it, dict) else ""
        tx = cx + r + 34 - (1 - k) * 30
        maxw = x1 - (cx + r + 34)
        size = fit_size(U(ctx, label), ctx.F["head"], 50, maxw, 30)
        ctx.text((tx, y - (16 if desc else 0)), U(ctx, label), font(ctx.F["head"], size), rgba((255, 255, 255), k),
                 anchor="lm", maxw=maxw)
        if desc:
            size2 = fit_size(desc, ctx.F["body"], 34, maxw, 22)
            ctx.text((tx, y + 30), desc, font(ctx.F["body"], size2), rgba(ctx.pal["muted"], k), anchor="lm", maxw=maxw)


def _tokens(code, lang):
    from pygments import lex
    from pygments.lexers import get_lexer_by_name
    from pygments.token import Token
    lx = get_lexer_by_name(lang or "text")
    out = []
    for tt, v in lex(code, lx):
        if tt in Token.Keyword or tt in Token.Operator.Word:
            role = "kw"
        elif tt in Token.Literal.String:
            role = "str"
        elif tt in Token.Literal.Number:
            role = "num"
        elif tt in Token.Comment:
            role = "com"
        elif tt in Token.Name.Function or tt in Token.Name.Builtin:
            role = "fn"
        else:
            role = "txt"
        out.append((role, v))
    return out


@lru_cache(maxsize=32)
def _code_chars(code, lang):
    """Per-char roles (newline-aware)."""
    roles = []
    for role, v in _tokens(code, lang):
        for ch in v:
            roles.append((ch, role))
    # pygments appends a trailing newline
    while roles and roles[-1][0] == "\n" and not code.endswith("\n"):
        roles.pop()
    return tuple(roles)


def _code_palette(ctx):
    return {"kw": ctx.pal["primary"], "str": ctx.pal["accent"], "num": ctx.pal["third"],
            "com": mix(ctx.pal["muted"], (90, 100, 110), 0.4), "fn": mix(ctx.pal["primary"], (255, 255, 255), 0.45),
            "txt": (236, 240, 245)}


def _window(ctx, x0, y0, x1, y1, title, title_col=None):
    d = ctx.d
    d.rounded_rectangle((x0 + 8, y0 + 12, x1 + 8, y1 + 12), 26, fill=(0, 0, 0, 90))
    d.rounded_rectangle((x0, y0, x1, y1), 24, fill=rgba(ctx.pal["code_bg"], 0.97), outline=rgba(ctx.c1, 0.55), width=2)
    d.rounded_rectangle((x0, y0, x1, y0 + 58), 24, fill=rgba(ctx.pal["panel2"], 1))
    d.rectangle((x0, y0 + 34, x1, y0 + 58), fill=rgba(ctx.pal["panel2"], 1))
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse((x0 + 24 + i * 32, y0 + 20, x0 + 42 + i * 32, y0 + 38), fill=c)
    f = font(ctx.F["mono_regular"], 26)
    ctx.text(((x0 + x1) / 2, y0 + 29), title, f, rgba(title_col or ctx.pal["muted"], 1), anchor="mm", role="label")
    return y0 + 58


def _typed_code(ctx, code, lang, x, y, f, lh, nshow, cursor=True):
    pal = _code_palette(ctx)
    chars = _code_chars(code, lang)
    cx, cy = x, y
    shown = chars[:nshow]
    # group runs per line for speed
    run, run_role, run_x = "", None, cx
    for ch, role in shown:
        if ch == "\n":
            if run:
                ctx.text((run_x, cy), run, f, pal[run_role] + (255,), anchor="ls", role="code")
            run, run_role = "", None
            cy += lh; cx = x; run_x = x
            continue
        if role != run_role and run:
            ctx.text((run_x, cy), run, f, pal[run_role] + (255,), anchor="ls", role="code")
            run_x = cx; run = ""
        if not run:
            run_x = cx
        run += ch; run_role = role
        cx += f.getlength(ch)
    if run:
        ctx.text((run_x, cy), run, f, pal[run_role] + (255,), anchor="ls", role="code")
    if cursor and (int(ctx.lt * 2.4) % 2 == 0 or nshow < len(chars)):
        ctx.d.rectangle((cx + 2, cy - f.size * 0.82, cx + 2 + f.size * 0.5, cy + f.size * 0.12),
                        fill=rgba(ctx.pal["accent"], 0.9))
    return len(chars)


def scene_code(ctx):
    """Code window + OUTPUT. On horizontal: OUTPUT sits BESIDE the code (never on top),
    both above the caption band. Lines type in, then a highlight bar steps through them."""
    s = ctx.s
    draw_heading(ctx, s.get("heading"))
    x0, y0, x1, y1 = ctx.L.box
    code_lines = s["code"]
    code = "\n".join(code_lines)
    lang = s.get("lang", "python")
    nlines = len(code_lines)
    outl = s.get("output", [])
    horiz = ctx.L.horizontal
    fsz = 28 if horiz else 35
    # shrink font until code + optional side output fit in the box
    for _try in range(8):
        f = font(ctx.F["mono"], fsz)
        lh = int(fsz * 1.32)
        eh = 52 + 22 + nlines * lh + 14
        oh = (36 + max(1, len(outl)) * lh + 18) if outl else 0
        if horiz and outl:
            code_w = int((x1 - x0) * 0.62)
            out_w = (x1 - x0) - code_w - 20
            need_h = max(eh, oh + 52)
        else:
            code_w = x1 - x0
            out_w = code_w
            need_h = eh + (16 + oh if outl else 0)
        if need_h <= (y1 - y0 - 8) or fsz <= 20:
            break
        fsz -= 2
    f = font(ctx.F["mono"], fsz)
    lh = int(fsz * 1.32)
    eh = 52 + 22 + nlines * lh + 14
    oh = (36 + max(1, len(outl)) * lh + 18) if outl else 0
    if horiz and outl:
        code_w = int((x1 - x0) * 0.62)
    else:
        code_w = x1 - x0
    need_h = max(eh, (oh + 52) if (horiz and outl) else eh + (16 + oh if outl else 0))
    top = y0 + max(0, (y1 - y0 - need_h) / 2) * 0.25
    kin = ease_out(ctx.lt / 0.35)
    top += (1 - kin) * 28
    # keep inside box
    if top + need_h > y1:
        top = max(y0, y1 - need_h)

    cx1 = x0 + code_w
    body = _window(ctx, x0, top, cx1, top + eh, s.get("filename", "main.py"))
    n = len(_code_chars(code, lang))
    t0, t1 = ctx.at(0.03), ctx.at(0.55)
    k = clamp((ctx.lt - t0) / max(0.1, t1 - t0))
    nshow = int(round(n * k))
    _typed_code(ctx, code, lang, x0 + 22, body + 14 + fsz, f, lh, nshow, cursor=ctx.lt < t1 + 0.45)

    # after typing: step a highlight bar through lines (~every 0.55s) so nothing freezes
    if ctx.lt > t1 + 0.2 and nlines:
        hi = int(((ctx.lt - t1 - 0.2) / 0.55)) % nlines
        hy0 = body + 14 + hi * lh
        ctx.d.rounded_rectangle((x0 + 10, hy0, cx1 - 10, hy0 + lh), 8,
                                fill=rgba(ctx.pal["accent"], 0.14))

    if outl:
        if horiz:
            # BESIDE code, never overlapping
            ox0 = cx1 + 20
            ox1 = x1
            oy = top
            oh2 = max(oh + 40, min(eh, y1 - oy - 4))
            ko = ease_out((ctx.lt - (t1 + 0.08)) / 0.35)
            if ko > 0:
                ctx.d.rounded_rectangle((ox0, oy + (1 - ko) * 24, ox1, oy + oh2), 20,
                                        fill=rgba((6, 10, 14), 0.95 * ko),
                                        outline=rgba(ctx.pal["good"], 0.85 * ko), width=3)
                fl = font(ctx.F["head"], 24)
                ctx.text((ox0 + 20, oy + 28 + (1 - ko) * 24), "OUTPUT", fl,
                         rgba(ctx.pal["good"], ko), anchor="lm", role="label")
                hi = s.get("highlight_output", [])
                fo = font(ctx.F["mono"], max(18, fsz - 2))
                max_out = ox1 - ox0 - 40
                yy = oy + 56 + (1 - ko) * 24
                for i, ln in enumerate(outl):
                    col = ctx.pal["accent"] if any(h in ln for h in hi) else (236, 240, 245)
                    # wrap if needed
                    words = ln.split(" ")
                    cur = ""
                    for w in words:
                        trial = (cur + " " + w).strip()
                        if fo.getlength(trial) <= max_out or not cur:
                            cur = trial
                        else:
                            ctx.text((ox0 + 20, yy), cur, fo, rgba(col, ko), anchor="ls", role="code", maxw=max_out)
                            yy += int(fo.size * 1.25)
                            cur = w
                    if cur:
                        ctx.text((ox0 + 20, yy), cur, fo, rgba(col, ko), anchor="ls", role="code", maxw=max_out)
                        yy += int(fo.size * 1.35)
                # pulse border after settle
                if ctx.lt > t1 + 1.0:
                    pulse = 0.55 + 0.45 * abs(math.sin(ctx.lt * 2.2))
                    ctx.d.rounded_rectangle((ox0, oy, ox1, oy + oh2), 20,
                                            outline=rgba(ctx.pal["good"], 0.35 * pulse), width=2)
        else:
            ko = ease_out((ctx.lt - (t1 + 0.12)) / 0.35)
            if ko > 0:
                oy = top + eh + 14 + (1 - ko) * 24
                if oy + oh > y1:
                    oy = y1 - oh
                ctx.d.rounded_rectangle((x0, oy, x1, oy + oh), 22, fill=rgba((6, 8, 12), 0.95 * ko),
                                        outline=rgba(ctx.pal["good"], 0.8 * ko), width=3)
                fl = font(ctx.F["head"], 26)
                ctx.text((x0 + 26, oy + 26), "OUTPUT", fl, rgba(ctx.pal["good"], ko), anchor="lm", role="label")
                hi = s.get("highlight_output", [])
                for i, ln in enumerate(outl):
                    col = ctx.pal["accent"] if any(h in ln for h in hi) else (236, 240, 245)
                    ctx.text((x0 + 30, oy + 40 + (i + 1) * lh - 10), ln, f, rgba(col, ko), anchor="ls",
                             role="code", maxw=(x1 - x0) - 60)



def scene_terminal(ctx):
    s = ctx.s
    draw_heading(ctx, s.get("heading"))
    x0, y0, x1, y1 = ctx.L.box
    lines = s["lines"][:10]
    fsz = 26 if ctx.L.horizontal else 31
    for _ in range(6):
        f = font(ctx.F["mono"], fsz)
        lh = int(fsz * 1.40)
        eh = 52 + 24 + len(lines) * lh + 16
        if eh <= (y1 - y0 - 8) or fsz <= 18:
            break
        fsz -= 2
    f = font(ctx.F["mono"], fsz)
    lh = int(fsz * 1.40)
    eh = 52 + 24 + len(lines) * lh + 16
    top = y0 + max(0, (y1 - y0 - eh) / 2) * 0.2
    if top + eh > y1:
        top = max(y0, y1 - eh)
    body = _window(ctx, x0, top, x1, top + eh, s.get("title", "bash"))
    cmds = [i for i, l in enumerate(lines) if "cmd" in l]
    tot_chars = sum(len(lines[i]["cmd"]) for i in cmds) or 1
    # type across most of the narration so it stays alive
    t0, t1 = ctx.at(0.04), ctx.at(0.78)
    typed = (ctx.lt - t0) / max(0.1, t1 - t0) * tot_chars
    acc = 0
    y = body + 22 + fsz
    pal = ctx.pal
    for i, l in enumerate(lines):
        if y + 4 > top + eh - 8:
            break
        if "cmd" in l:
            c = l["cmd"]
            if typed <= acc:
                break
            nn = int(clamp((typed - acc) / max(1, len(c))) * len(c))
            acc += len(c)
            bb = ctx.text((x0 + 22, y), "$", f, rgba(pal["accent"], 1), anchor="ls", role="code")
            # draw full available width; do not clip mid-token env var names
            bb2 = ctx.text((bb[2] + 14, y), c[:nn], f, (240, 244, 248, 255), anchor="ls", role="code")
            if nn < len(c) or (int(ctx.lt * 2.4) % 2 == 0 and i == max(cmds)):
                cx = bb2[2] if c[:nn] else bb[2] + 14
                ctx.d.rectangle((cx + 3, y - fsz * 0.8, cx + 3 + fsz * 0.5, y + 4), fill=rgba(pal["accent"], 0.9))
            if nn < len(c):
                break
        else:
            # reveal output only after cmds typed
            if typed < tot_chars - 0.5:
                break
            ko = ease_out((ctx.lt - t1) / 0.35)
            txt = l.get("out", "")
            col = pal["good"] if l.get("ok") else (pal["bad"] if l.get("err") else (190, 198, 210))
            ctx.text((x0 + 22, y), txt, f, rgba(col, ko), anchor="ls", role="code")
        y += lh



def _arrow(ctx, a, b, k, col, w=6):
    if k <= 0:
        return
    x = a[0] + (b[0] - a[0]) * k
    y = a[1] + (b[1] - a[1]) * k
    ctx.d.line((a[0], a[1], x, y), fill=rgba(col, 0.95), width=w)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    hs = 18
    p1 = (x - hs * math.cos(ang - 0.5), y - hs * math.sin(ang - 0.5))
    p2 = (x - hs * math.cos(ang + 0.5), y - hs * math.sin(ang + 0.5))
    ctx.d.polygon([(x, y), p1, p2], fill=rgba(col, 0.95))


def scene_flow(ctx):
    s = ctx.s
    draw_heading(ctx, s.get("heading"))
    nodes = s["nodes"][:5]
    n = len(nodes)
    x0, y0, x1, y1 = ctx.L.box
    times = ctx.seq(nodes)
    cols = [ctx.c1, ctx.c2, ctx.c3]
    boxes = []
    if not ctx.L.horizontal:
        bh = min(118, (y1 - y0 - 40 - (n - 1) * 46) / n)
        gap = (y1 - y0 - 40 - n * bh) / max(1, n - 1)
        gap = min(gap, 70)
        tot = n * bh + (n - 1) * gap
        top = y0 + 20 + (y1 - y0 - 40 - tot) / 2 * 0.5
        bw = (x1 - x0) * 0.78
        for i in range(n):
            cx = (x0 + x1) / 2 + (-1 if i % 2 == 0 else 1) * (x1 - x0) * 0.06
            boxes.append((cx - bw / 2, top + i * (bh + gap), cx + bw / 2, top + i * (bh + gap) + bh))
    else:
        bw = min(260, (x1 - x0 - (n - 1) * 60) / n)
        gap = (x1 - x0 - n * bw) / max(1, n - 1)
        bh = min(200, max(140, (y1 - y0) - 30))
        cy = y0 + (y1 - y0) / 2
        for i in range(n):
            bx = x0 + i * (bw + gap)
            boxes.append((bx, cy - bh / 2, bx + bw, cy + bh / 2))
    anchors = []
    for i in range(n - 1):
        a, b = boxes[i], boxes[i + 1]
        if not ctx.L.horizontal:
            anchors.append((((a[0] + a[2]) / 2, a[3] + 6), ((b[0] + b[2]) / 2, b[1] - 8)))
        else:
            anchors.append(((a[2] + 6, (a[1] + a[3]) / 2), (b[0] - 8, (b[1] + b[3]) / 2)))
    for i in range(n - 1):
        kk = ease_io((ctx.lt - times[i] - 0.15) / max(0.25, times[i + 1] - times[i] - 0.1))
        _arrow(ctx, anchors[i][0], anchors[i][1], kk, cols[(i + 1) % 3])
    for i, nd in enumerate(nodes):
        k = ease_back((ctx.lt - times[i]) / 0.4)
        if k <= 0:
            continue
        bx0, by0, bx1, by1 = boxes[i]
        cxm, cym = (bx0 + bx1) / 2, (by0 + by1) / 2
        sc = 0.6 + 0.4 * k
        hw, hh = (bx1 - bx0) / 2 * sc, (by1 - by0) / 2 * sc
        col = cols[i % 3]
        ctx.d.rounded_rectangle((cxm - hw, cym - hh, cxm + hw, cym + hh), 26, fill=rgba(ctx.pal["panel"], 0.95),
                                outline=rgba(col, 1), width=4)
        if k < 0.98:
            continue
        ps = int(min(84, (by1 - by0) - 26)) if not ctx.L.horizontal else 96
        plate = IC.plate_for(nd.get("icon", ""), ps, col)
        lbl = U(ctx, nd["label"])
        if not ctx.L.horizontal:
            ctx.paste(plate, (bx0 + 18, cym - ps / 2))
            maxw = (bx1 - bx0) - ps - 50
            size = fit_size(lbl, ctx.F["head"], 46, maxw, 26)
            ctx.text((bx0 + ps + 36, cym), lbl, font(ctx.F["head"], size), (255, 255, 255, 255), anchor="lm", maxw=maxw)
        else:
            ctx.paste(plate, (cxm - ps / 2, by0 + 24))
            maxw = (bx1 - bx0) - 24
            size = fit_size(lbl, ctx.F["head"], 38, maxw, 22)
            ctx.text((cxm, by1 - 40), lbl, font(ctx.F["head"], size), (255, 255, 255, 255), anchor="mm", maxw=maxw)
    # glowing dot travels the chain after all nodes are in
    tdot = times[-1] + 0.5
    if ctx.lt > tdot and n > 1:
        per = 0.55
        prog = ((ctx.lt - tdot) / per) % (n - 1 + 0.6)
        seg = int(prog)
        if seg < n - 1:
            f = prog - seg
            a, b = anchors[seg]
            x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
            for rr, al in ((30, 0.12), (20, 0.22), (12, 0.5)):
                ctx.d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=rgba(ctx.pal["accent"], al))
            ctx.d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 255, 255, 255))


def scene_layers(ctx):
    s = ctx.s
    draw_heading(ctx, s.get("heading"))
    layers = s["layers"][:5]
    n = len(layers)
    x0, y0, x1, y1 = ctx.L.box
    times = ctx.seq(layers)
    bh = min(100 if ctx.L.horizontal else 124, (y1 - y0 - 24 - (n - 1) * 14) / n)
    cols = [ctx.c1, ctx.c2, ctx.c3]
    top = y0 + 20 + (y1 - y0 - 40 - n * bh - (n - 1) * 20) / 2 * 0.5
    for i, ly in enumerate(layers):
        k = ease_out((ctx.lt - times[i]) / 0.4)
        if k <= 0:
            continue
        y = top + i * (bh + (14 if ctx.L.horizontal else 20))
        dx = (1 - k) * ctx.L.W * 0.8
        col = cols[i % 3]
        ctx.d.rounded_rectangle((x0 + dx, y, x1 + dx, y + bh), 22, fill=rgba(mix(ctx.pal["panel"], col, 0.22), 0.97))
        ctx.d.rounded_rectangle((x0 + dx, y, x0 + dx + 16, y + bh), 8, fill=rgba(col, 1))
        ps = int(bh - 34)
        ctx.paste(IC.plate_for(ly.get("icon", ""), ps, col), (x0 + dx + 34, y + 17))
        tx = x0 + dx + 34 + ps + 24
        maxw = x1 - (x0 + 34 + ps + 24) - 20
        lbl = U(ctx, ly["label"])
        desc = ly.get("desc", "")
        size = fit_size(lbl, ctx.F["head"], 44, maxw, 26)
        ctx.text((tx, y + bh / 2 - (18 if desc else 0)), lbl, font(ctx.F["head"], size), (255, 255, 255, 255),
                 anchor="lm", maxw=maxw)
        if desc:
            s2 = fit_size(desc, ctx.F["body"], 30, maxw, 20)
            ctx.text((tx, y + bh / 2 + 26), desc, font(ctx.F["body"], s2), rgba(ctx.pal["muted"], 1), anchor="lm",
                     maxw=maxw)


def scene_compare(ctx):
    s = ctx.s
    draw_heading(ctx, s.get("heading"))
    x0, y0, x1, y1 = ctx.L.box
    L_, R_ = s["left"], s["right"]
    gap = 40
    pw = (x1 - x0 - gap) / 2
    kin = ease_out(ctx.lt / 0.4)
    top = y0 + 10
    npts = max(len(L_["points"]), len(R_["points"]))
    bot = min(y1 - 8, top + 100 + npts * min(120, max(70, (y1 - top - 110) / max(1, npts))))
    pts = []
    for i in range(max(len(L_["points"]), len(R_["points"]))):
        if i < len(L_["points"]):
            pts.append(("L", i, L_["points"][i]))
        if i < len(R_["points"]):
            pts.append(("R", i, R_["points"][i]))
    times = ctx.seq([{} for _ in pts], start=0.10, span=0.74)
    for k, p in enumerate(pts):
        if isinstance(p[2], dict) and p[2].get("cue"):
            times[k] = ctx.cue(p[2]["cue"], 0.5)
    for side, data, col in (("L", L_, ctx.pal["bad"] if s.get("left_bad", True) else ctx.c1),
                            ("R", R_, ctx.pal["good"] if s.get("right_good", True) else ctx.c2)):
        px0 = x0 if side == "L" else x0 + pw + gap
        dy = (1 - kin) * 60
        ctx.d.rounded_rectangle((px0, top + dy, px0 + pw, bot + dy), 26, fill=rgba(ctx.pal["panel"], 0.95),
                                outline=rgba(col, 0.9), width=3)
        hdr_h = 78 if ctx.L.horizontal else 104
        ctx.d.rounded_rectangle((px0, top + dy, px0 + pw, top + dy + hdr_h), 22, fill=rgba(col, 1))
        ctx.d.rectangle((px0, top + dy + hdr_h - 34, px0 + pw, top + dy + hdr_h), fill=rgba(col, 1))
        ttl = U(ctx, data["title"])
        icon = data.get("icon")
        tx = px0 + pw / 2
        maxw = pw - 40 - (70 if icon else 0)
        if icon:
            ctx.paste(IC.plate_for(icon, 60, mix(col, (0, 0, 0), 0.35)), (px0 + 20, top + dy + 22))
            tx += 35
        sz = fit_size(ttl, ctx.F["head"], 44, maxw, 24)
        ctx.text((tx, top + dy + hdr_h / 2), ttl, font(ctx.F["head"], sz), rgba(ink_on(col), 1), anchor="mm", maxw=maxw)
    # points
    slot_h = (bot - top - (90 if ctx.L.horizontal else 130)) / max(len(L_["points"]), len(R_["points"]))
    for (side, i, p), tm in zip(pts, times):
        k = ease_out((ctx.lt - tm) / 0.35)
        if k <= 0:
            continue
        txt = p["text"] if isinstance(p, dict) else p
        px0 = x0 if side == "L" else x0 + pw + gap
        y = top + (90 if ctx.L.horizontal else 130) + i * slot_h + (1 - k) * 24
        col = ctx.pal["bad"] if side == "L" else ctx.pal["good"]
        mark = "cross" if side == "L" else "check"
        ctx.paste(IC.icon_plate(mark, 44, col), (px0 + 18, y + 6), alpha=k)
        maxw = pw - 18 - 44 - 18 - 18
        lines, size = wrap(U(ctx, txt), ctx.F["body"], 38, maxw, max_lines=3, minsize=24)
        f = font(ctx.F["body"], size)
        for j, ln in enumerate(lines):
            ctx.text((px0 + 18 + 44 + 16, y + 4 + j * size * 1.18), ln, f, rgba((255, 255, 255), k), maxw=maxw)
    # VS badge
    kv = ease_back((ctx.lt - 0.25) / 0.4)
    if kv > 0:
        cx, cy = (x0 + x1) / 2, top + 52
        r = 46 * kv
        ctx.d.ellipse((cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6), fill=rgba(ctx.pal["bg_top"], 1))
        ctx.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=rgba(ctx.pal["accent"], 1))
        if kv > 0.5:
            ctx.text((cx, cy + 2), "VS", font(ctx.F["head"], int(40 * kv)), rgba(ink_on(ctx.pal["accent"]), 1),
                     anchor="mm", role="label")


def scene_table(ctx):
    s = ctx.s
    draw_heading(ctx, s.get("heading"))
    x0, y0, x1, y1 = ctx.L.box
    sql = "\n".join(s.get("code") or s.get("sql") or [])
    fsz = 30
    f = font(ctx.F["mono"], fsz)
    lh = int(fsz * 1.38)
    top = y0
    sq_lines = sql.count("\n") + 1 if sql else 0
    after = top
    t_sql = ctx.at(0.35)
    if sql:
        eh = 58 + 22 + sq_lines * lh + 14
        body = _window(ctx, x0, top, x1, top + eh, s.get("filename", "query.sql"))
        n = len(_code_chars(sql, "sql"))
        k = clamp((ctx.lt - ctx.at(0.03)) / max(0.1, t_sql - ctx.at(0.03)))
        _typed_code(ctx, sql, "sql", x0 + 28, body + 14 + fsz, f, lh, int(n * k), cursor=ctx.lt < t_sql + 0.4)
        after = top + eh + 24
    cols = s["columns"]
    rows = s["rows"][:6]
    nc = len(cols)
    cw = (x1 - x0) / nc
    rh = min(70, (y1 - after - 70) / max(1, len(rows)))
    kh = ease_out((ctx.lt - t_sql) / 0.3)
    if kh > 0:
        ctx.d.rounded_rectangle((x0, after, x1, after + 64), 16, fill=rgba(ctx.c1, kh))
        fh = font(ctx.F["head"], 30)
        for j, c in enumerate(cols):
            ctx.text((x0 + j * cw + 22, after + 32), U(ctx, c), fh, rgba(ink_on(ctx.c1), kh), anchor="lm",
                     maxw=cw - 30)
    times = [ctx.at(0.40 + 0.35 * (i / max(1, len(rows) - 1))) for i in range(len(rows))]
    hi = s.get("highlight_row")
    fb = font(ctx.F["mono_regular"], 30)
    for i, r in enumerate(rows):
        k = ease_out((ctx.lt - times[i]) / 0.3)
        if k <= 0:
            continue
        y = after + 72 + i * rh
        dx = (1 - k) * 200
        fill = rgba(ctx.pal["accent"], 0.28) if hi == i else rgba(ctx.pal["panel"], 0.9 if i % 2 == 0 else 0.6)
        ctx.d.rounded_rectangle((x0 + dx, y, x1 + dx, y + rh - 8), 12, fill=fill,
                                outline=rgba(ctx.pal["accent"], 1) if hi == i else None, width=3)
        for j, v in enumerate(r):
            ctx.text((x0 + dx + j * cw + 22, y + (rh - 8) / 2), str(v), fb, rgba((240, 244, 248), k), anchor="lm",
                     role="code", maxw=cw - 30)


RENDERERS = {"title": scene_title, "bullets": scene_bullets, "recap": scene_bullets, "steps": scene_steps,
             "code": scene_code, "terminal": scene_terminal, "flow": scene_flow, "layers": scene_layers,
             "compare": scene_compare, "table": scene_table}
