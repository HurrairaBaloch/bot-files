"""Thumbnails v2 (no stock face): big architecture diagram with the video's own vector icons (info.py),
dashed glowing arrows, deep navy gradient, one red failure focal point. Shapes at 2x, text at 1x."""
import math
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline" / "v5"))
import info as I  # noqa: E402

W, H = 1280, 720
ANTON = I.FD + "Anton/Anton-Regular.ttf"
JK = I.JK
CY, GR, RED, BL, TE, VI, AM = I.C["cyan"], I.C["green"], (255, 64, 64), I.C["blue"], I.C["teal"], I.C["violet"], I.C["amber"]
WHT = (255, 255, 255)


def background(tints=()):
    y, x = np.mgrid[0:H * 2, 0:W * 2].astype(np.float32)
    x /= W * 2; y /= H * 2
    img = np.array([8, 16, 52], np.float32) * (1 - y[..., None]) + np.array([2, 5, 20], np.float32) * y[..., None]
    def glow(cx, cy, r, c, a):
        d2 = ((x - cx) * 16 / 9) ** 2 + (y - cy) ** 2
        return np.exp(-d2 / (2 * r * r))[..., None] * (np.array(c, np.float32) * a)
    img += glow(0.5, 0.62, 0.42, (30, 90, 230), 0.55)
    img += glow(0.12, 0.15, 0.25, (40, 200, 255), 0.18)
    img += glow(0.92, 0.2, 0.25, (120, 80, 240), 0.22)
    for cx, cy, r, c, a in tints:
        img += glow(cx, cy, r, c, a)
    vig = 1 - 0.45 * (((x - 0.5) * 1.6) ** 2 + ((y - 0.5) * 1.4) ** 2)
    img *= np.clip(vig, 0.35, 1)[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im)
    for gx in range(0, W * 2, 64):
        for gy in range(0, H * 2, 64):
            d.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=(30, 48, 96))
    return im


def node(g, x, y, kind, c, s=120, fail=False, check=False):
    h = s / 2
    g.glow(x, y, s * (1.3 if fail else 1.0), c, 0.75 if fail else 0.45)
    g.rr((x - h, y - h, x + h, y + h), s * 0.22, fill=(14, 22, 52, 255), outline=I.A(c, 1), w=4)
    g.rr((x - h + 6, y - h + 6, x + h - 6, y - h + s * 0.26), s * 0.16, fill=(255, 255, 255, 14))
    I.icon(g, kind, x, y, s * 0.6, c if not fail else (255, 120, 110), 1)
    if fail:
        I.flames(g, x, y - h, 1.9, 1.0)
        I.x_mark(g, x, y, s * 0.78, RED, 1, s * 0.12)
    if check:
        bx, by = x + h - 4, y - h + 4
        g.circ(bx, by, s * 0.17, fill=I.A(GR, 1))
        I.check_mark(g, bx, by, s * 0.17, (8, 30, 18), 1, s * 0.04)


def arrow(g, p0, p1, c, w=4, pad0=70, pad1=78, packets=(0.35,)):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    a = (p0[0] + ux * pad0, p0[1] + uy * pad0)
    b = (p1[0] - ux * pad1, p1[1] - uy * pad1)
    LL = math.hypot(b[0] - a[0], b[1] - a[1])
    g.line([a, b], I.A(c, 0.16), w * 4)
    s = 0
    while s < LL - 6:
        e = min(LL, s + 15)
        g.line([(a[0] + ux * s, a[1] + uy * s), (a[0] + ux * e, a[1] + uy * e)], I.A(c, 0.95), w)
        s += 25
    hx, hy = b
    g.poly([(hx + ux * 8, hy + uy * 8), (hx - ux * 16 - uy * 11, hy - uy * 16 + ux * 11), (hx - ux * 16 + uy * 11, hy - uy * 16 - ux * 11)], fill=I.A(c, 1))
    for u in packets:
        px, py = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        g.glow(px, py, 26, c, 0.8)
        g.circ(px, py, 6, fill=I.A(I.mix(c, WHT, 0.6), 1))


def finish(big):
    return big.resize((W, H), Image.LANCZOS).convert("RGBA")


def T(d, xy, s, path, size, fill, anchor="la", stroke=0, sfill=(0, 0, 0)):
    f = ImageFont.truetype(path, size)
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)
    return d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)


def label(d, x, y, s, c, size=24):
    f = I.F(I.INTER, size, 800)
    w = f.getlength(s) + 26
    d.rounded_rectangle([x - w / 2, y - size * 0.85, x + w / 2, y + size * 0.85], int(size * 0.85), fill=(10, 16, 40, 235), outline=c + (255,), width=2)
    d.text((x, y + 1), s, font=f, fill=WHT, anchor="mm")


def badge503(d, x, y, s=1.0):
    f = ImageFont.truetype(ANTON, int(44 * s))
    d.rounded_rectangle([x - 62 * s, y - 32 * s, x + 62 * s, y + 32 * s], int(14 * s), fill=RED + (255,), outline=WHT + (255,), width=int(4 * s))
    d.text((x, y + 2), "503", font=f, fill=WHT, anchor="mm")


def grad_headline(img, x, y, text, size, stops, anchor="l", font=ANTON, glow_col=None):
    f = ImageFont.truetype(font, size)
    bb = f.getbbox(text)
    w, h = bb[2] - bb[0] + 20, bb[3] - bb[1] + 20
    m = Image.new("L", (w, h)); ImageDraw.Draw(m).text((10 - bb[0], 10 - bb[1]), text, font=f, fill=255)
    xs = np.linspace(0, 1, w)
    cols = np.array([np.interp(xs * (len(stops) - 1), range(len(stops)), [s[i] for s in stops]) for i in range(3)]).T
    yy = np.linspace(0, 1, h)[:, None, None]
    arr = (cols[None] * (1 - 0.18 * yy)).astype(np.uint8)
    spr = Image.fromarray(np.ascontiguousarray(np.broadcast_to(arr, (h, w, 3))), "RGB").convert("RGBA")
    spr.putalpha(m)
    x0 = x - w / 2 if anchor == "m" else x
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.9)))
    img.alpha_composite(sh, (int(x0) + 4, int(y) + 8))
    if glow_col:
        gl = Image.new("RGBA", (w, h), glow_col + (0,)); gl.putalpha(m.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.5)))
        img.alpha_composite(gl, (int(x0), int(y)))
    img.alpha_composite(spr, (int(x0), int(y)))
    return (x0, y, x0 + w, y + h)


WHITE_G = [(255, 255, 255), (220, 236, 255)]
CYAN_G = [(120, 240, 255), (60, 170, 255), (150, 120, 255)]
RED_G = [(255, 220, 90), (255, 120, 60), (255, 60, 60)]


# ---------------------------------------------------------------- v1
def v1():
    big = background(tints=[(0.8, 0.62, 0.16, (255, 40, 40), 0.55)])
    g = I.G2(big)
    P = {"client": (95, 440), "lb": (285, 440), "s1": (485, 335), "s2": (485, 560),
         "cache": (720, 285), "queue": (720, 610), "db": (1010, 455)}
    for a, b, c in (("client", "lb", CY), ("lb", "s1", CY), ("lb", "s2", CY), ("s1", "cache", GR), ("s2", "cache", GR),
                    ("s2", "queue", TE), ("s1", "db", RED), ("cache", "db", RED)):
        arrow(g, P[a], P[b], c, pad1=(112 if b == "db" else 74))
    node(g, *P["client"], "phone", CY)
    node(g, *P["lb"], "lb", VI)
    node(g, *P["s1"], "server", BL)
    node(g, *P["s2"], "server", BL)
    node(g, *P["cache"], "cache", GR, check=True)
    node(g, *P["queue"], "queue", TE, check=True)
    node(g, *P["db"], "db", RED, s=190, fail=True)
    im = finish(big)
    d = ImageDraw.Draw(im)
    # 5 badge + headline
    d.rounded_rectangle([34, 22, 164, 152], 30, fill=RED + (255,), outline=WHT + (255,), width=5)
    T(d, (99, 90), "5", ANTON, 118, WHT, anchor="mm")
    grad_headline(im, 184, 20, "SYSTEM DESIGN MISTAKES", 106, WHITE_G)
    d = ImageDraw.Draw(im)
    badge503(d, 1010, 300)
    label(d, 720, 375, "CACHE", GR)
    label(d, 720, 700 - 0, "QUEUE", TE) if False else label(d, 860, 610, "QUEUE", TE)
    label(d, 1010, 580, "DATABASE", RED)
    return im


# ---------------------------------------------------------------- v2
def v2():
    big = background(tints=[(0.22, 0.6, 0.25, (255, 40, 40), 0.6), (0.78, 0.6, 0.25, (30, 220, 140), 0.38)])
    g = I.G2(big)
    # divider
    g.line([(640, 175), (640, 700)], (255, 255, 255, 60), 3)
    # left: broken
    L = {"c": (100, 455), "s": (300, 455), "db": (500, 455)}
    arrow(g, L["c"], L["s"], RED)
    arrow(g, L["s"], L["db"], RED, pad1=104)
    node(g, *L["c"], "phone", (255, 110, 110))
    node(g, *L["s"], "server", (255, 110, 110))
    node(g, *L["db"], "db", RED, s=170, fail=True)
    # right: fixed
    R = {"lb": (735, 455), "s1": (905, 340), "s2": (905, 570), "cache": (1150, 340), "db": (1150, 570)}
    for a, b, c in (("lb", "s1", CY), ("lb", "s2", CY), ("s1", "cache", GR), ("s2", "db", GR), ("s1", "db", GR)):
        arrow(g, R[a], R[b], c, pad0=62, pad1=68)
    node(g, *R["lb"], "lb", VI, s=110)
    node(g, *R["s1"], "server", BL, s=110)
    node(g, *R["s2"], "server", BL, s=110)
    node(g, *R["cache"], "cache", GR, s=110, check=True)
    node(g, *R["db"], "db", GR, s=110, check=True)
    im = finish(big)
    d = ImageDraw.Draw(im)
    grad_headline(im, 640, 10, "WHY YOUR APP CRASHES", 124, WHITE_G, anchor="m")
    d = ImageDraw.Draw(im)
    for x, s, c in ((320, "BROKEN", RED), (960, "FIXED", GR)):
        f = ImageFont.truetype(ANTON, 46)
        w = f.getlength(s) + 70
        d.rounded_rectangle([x - w / 2, 178, x + w / 2, 238], 30, fill=c + (255,))
        d.text((x, 207), s, font=f, fill=(255, 255, 255) if c == RED else (6, 30, 16), anchor="mm")
    badge503(d, 500, 625)
    # VS chip
    d.ellipse([608, 423, 672, 487], fill=(12, 20, 50, 255), outline=WHT + (255,), width=3)
    T(d, (640, 456), "VS", ANTON, 30, WHT, anchor="mm")
    return im


# ---------------------------------------------------------------- v3 (isometric feel)
def iso_tile(kind, c, s=150, fail=False):
    can = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0))
    g = I.G2(can)
    h = s / 2
    g.rr((4, 4, s - 4, s - 4), s * 0.2, fill=(16, 26, 60, 255), outline=I.A(c, 1), w=4)
    I.icon(g, kind, h, h, s * 0.58, c if not fail else (255, 120, 110), 1)
    top = can.resize((s, s), Image.LANCZOS).rotate(45, resample=Image.BICUBIC, expand=True)
    tw_, th = top.size
    top = top.resize((tw_, int(th * 0.58)), Image.LANCZOS)
    thick = int(s * 0.16)
    out = Image.new("RGBA", (top.width, top.height + thick), (0, 0, 0, 0))
    side = Image.new("RGBA", top.size, I.mix(c, (6, 10, 30), 0.55) + (255,))
    side.putalpha(top.getchannel("A"))
    for k in range(thick, 0, -1):
        out.alpha_composite(side, (0, k))
    out.alpha_composite(top, (0, 0))
    return out


def v3():
    big = background(tints=[(0.6, 0.78, 0.14, (255, 40, 40), 0.5)])
    # perspective floor grid
    d2 = ImageDraw.Draw(big, "RGBA")
    vx, vy = W, -200
    for i in range(-14, 30):
        x0 = i * 90
        d2.line([(x0 * 2, H * 2), ((x0 + (vx - x0) * 0.62) * 2, (H + (vy - H) * 0.62) * 2)], fill=(60, 120, 255, 26), width=2)
    for j in range(9):
        yy = 300 + j * j * 6 + j * 22
        d2.line([(0, yy * 2), (W * 2, yy * 2)], fill=(60, 120, 255, 20), width=2)
    g = I.G2(big)
    P = {"client": (140, 545), "lb": (370, 445), "srv": (610, 530), "cache": (880, 380), "db": (840, 600), "queue": (1120, 470)}
    for a, b, c in (("client", "lb", CY), ("lb", "srv", CY), ("srv", "cache", GR), ("srv", "db", RED), ("cache", "queue", TE), ("srv", "queue", TE)):
        arrow(g, (P[a][0], P[a][1] - 20), (P[b][0], P[b][1] - 20), c, pad0=105, pad1=112)
    for k, (cx, cy) in P.items():
        g.glow(cx, cy, 150, RED if k == "db" else CY, 0.75 if k == "db" else 0.28)
    im = finish(big)
    kinds = {"client": ("phone", CY), "lb": ("lb", VI), "srv": ("server", BL), "cache": ("cache", GR), "db": ("db", RED), "queue": ("queue", TE)}
    for k in ("client", "lb", "cache", "srv", "queue", "db"):
        kind, c = kinds[k]
        t = iso_tile(kind, c, 170, fail=(k == "db"))
        cx, cy = P[k]
        im.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2 - 20)))
    # big red X + flames on DB
    big2 = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    g2 = I.G2(big2)
    I.flames(g2, P["db"][0], P["db"][1] - 70, 2.4, 1.0)
    I.x_mark(g2, P["db"][0], P["db"][1] - 25, 150, RED, 1, 22)
    im.alpha_composite(big2.resize((W, H), Image.LANCZOS))
    grad_headline(im, 44, 4, "5 MISTAKES", 200, WHITE_G)
    grad_headline(im, 52, 242, "System Design", 76, CYAN_G, font=JK)
    d = ImageDraw.Draw(im)
    label(d, 880, 278, "CACHE", GR)
    label(d, 1120, 368, "QUEUE", TE)
    label(d, 370, 342, "LOAD BALANCER", VI)
    badge503(d, 1010, 640)
    return im


if __name__ == "__main__":
    for i, fn in ((1, v1), (2, v2), (3, v3)):
        img = fn().convert("RGB")
        img.save(ROOT / f"thumb_v2_{i}.png")
        img.resize((320, 180), Image.LANCZOS).save(ROOT / "out" / f"feed_thumb_v2_{i}.png")
        print(i, img.size)
