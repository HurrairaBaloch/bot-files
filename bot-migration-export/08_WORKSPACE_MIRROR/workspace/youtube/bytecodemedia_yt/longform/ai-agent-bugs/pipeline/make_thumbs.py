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


# ------------------------------------------------------------- ai-agent-bugs thumbnails
MONO = I.MONO


def pr_card(g, d_ops, x0, y0, w, lines, flag, ci=None, title="auth.py"):
    """Draw at 2x into g; return text ops to draw at 1x after finish()."""
    S = 1
    lh = 46
    h = 70 + len(lines) * lh + 24
    g.glow((x0 + w / 2) * S, (y0 + h / 2) * S, w * 1.2, CY, 0.25)
    g.rr((x0 * S, y0 * S, (x0 + w) * S, (y0 + h) * S), 36, fill=(13, 17, 33, 250), outline=I.A((70, 84, 130), 1), w=4)
    g.rr((x0 * S, y0 * S, (x0 + w) * S, (y0 + 62) * S), 36, fill=(24, 30, 58, 255))
    g.d.rectangle([x0 * 2, (y0 + 40) * 2, (x0 + w) * 2, (y0 + 62) * 2], fill=(24, 30, 58, 255))
    d_ops.append(("t", (x0 + 24, y0 + 31), title, MONO, 26, (160, 172, 200), "lm"))
    if ci:
        cw = 230
        g.rr(((x0 + w - cw - 16) * S, (y0 + 13) * S, (x0 + w - 16) * S, (y0 + 49) * S), 36, fill=(18, 70, 44, 255), outline=I.A(GR, 1), w=3)
        I.check_mark(g, (x0 + w - cw + 6) * S, (y0 + 31) * S, 26, (120, 255, 170), 1, 6)
        d_ops.append(("t", (x0 + w - cw + 34, y0 + 31), ci, I.INTER, 24, WHT, "lm", 800))
    for i, (sg, tx) in enumerate(lines):
        yy = y0 + 70 + i * lh
        if i == flag:
            g.glow((x0 + w / 2) * S, (yy + lh / 2) * S, w * 0.9, RED, 0.55)
            g.rr(((x0 + 8) * S, yy * S, (x0 + w - 8) * S, (yy + lh) * S), 14, fill=(120, 20, 28, 255), outline=I.A(RED, 1), w=5)
        elif sg == "+":
            g.d.rectangle([(x0 + 4) * 2, yy * 2, (x0 + w - 4) * 2, (yy + lh) * 2], fill=(26, 70, 40, 255))
        elif sg == "-":
            g.d.rectangle([(x0 + 4) * 2, yy * 2, (x0 + w - 4) * 2, (yy + lh) * 2], fill=(90, 28, 32, 255))
        colr = (255, 235, 235) if i == flag else ((150, 240, 170) if sg == "+" else (220, 228, 240))
        d_ops.append(("t", (x0 + 22, yy + lh / 2), f"{sg} {tx}", MONO, 30, colr, "lm", 600))
    return y0 + h


def run_ops(im, ops):
    d = ImageDraw.Draw(im)
    for op in ops:
        _, xy, s, font, size, fill, anchor = op[:7]
        wt = op[7] if len(op) > 7 else None
        f = I.F(font, size, wt) if wt else ImageFont.truetype(font, size) if font.endswith(".ttf") else I.F(font, size, 600)
        d.text(xy, s, font=f, fill=fill, anchor=anchor)


def thumb1():
    big = background(tints=[(0.82, 0.6, 0.18, (255, 40, 40), 0.5)])
    g = I.G2(big)
    ops = []
    P = {"u": (850, 300), "a": (1060, 300), "l": (1120, 525)}
    arrow(g, (P["u"][0], P["u"][1]), (P["a"][0], P["a"][1]), CY, w=6, pad0=60, pad1=65)
    arrow(g, (P["a"][0], P["a"][1]), (P["l"][0], P["l"][1]), RED, w=6, pad0=60, pad1=100)
    node(g, P["u"][0], P["u"][1], "users", CY, s=130)
    node(g, P["a"][0], P["a"][1], "server", BL, s=130)
    node(g, P["l"][0], P["l"][1], "doc", RED, s=210, fail=True)
    pr_card(g, ops, 36, 200, 690, [(" ", "def login():"), (" ", "  body = request.get_json()"),
                                   ("+", '  log.info("login: %s", body)'), (" ", "  user = authenticate(...)")], 2, ci="3 passed")
    im = finish(big)
    run_ops(im, ops)
    grad_headline(im, 640, 14, "ALL TESTS PASSED", 150, WHITE_G, anchor="m")
    d = ImageDraw.Draw(im)
    # leaked line focal label
    f = I.F(MONO, 34, 800)
    s = "'password': '<PASSWORD>'"
    w = f.getlength(s) + 40
    d.rounded_rectangle([60, 560, 60 + w, 630], 18, fill=RED + (255,), outline=WHT + (255,), width=4)
    d.text((80, 596), s, font=f, fill=WHT, anchor="lm")
    label(d, 1150, 678, "LOGS", RED, 30)
    return im


def thumb2():
    big = background(tints=[(0.78, 0.62, 0.2, (255, 40, 40), 0.55)])
    g = I.G2(big)
    ops = []
    bot, srv = (170, 470), (1080, 470)
    node(g, bot[0], bot[1], "bot", CY, s=170)
    arrow(g, (bot[0], bot[1]), (330, 470), CY, w=7, pad0=75, pad1=5, packets=(0.5,))
    arrow(g, (860, 470), (srv[0], srv[1]), RED, w=7, pad0=5, pad1=115, packets=(0.5,))
    node(g, srv[0], srv[1], "server", RED, s=240, fail=True)
    pr_card(g, ops, 340, 300, 510, [("+", "try:"), ("+", "  charge(order)"), ("+", "except Exception:"), ("+", "  pass"),
                                    (" ", 'status = "paid"')], 3, ci="approved", title="AI pull request")
    im = finish(big)
    run_ops(im, ops)
    grad_headline(im, 36, 14, "WHO REVIEWED", 150, WHITE_G)
    bb = grad_headline(im, 905, 14, "THIS?", 150, RED_G, glow_col=(255, 60, 60))
    d = ImageDraw.Draw(im)
    label(d, 170, 640, "AI AGENT", CY, 30)
    label(d, 1080, 680, "PROD", RED, 30)
    return im


if __name__ == "__main__":
    out = ROOT
    for name, fn in (("thumb_1.png", thumb1), ("thumb_2.png", thumb2)):
        im = fn().convert("RGB")
        im.save(out / name)
        im.resize((320, 180), Image.LANCZOS).save(ROOT / "out" / f"{name[:-4]}_320.png")
        print("saved", name)
