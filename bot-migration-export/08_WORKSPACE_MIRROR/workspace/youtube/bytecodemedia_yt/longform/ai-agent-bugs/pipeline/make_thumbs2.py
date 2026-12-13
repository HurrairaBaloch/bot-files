"""Thumbs 3-6: louder variants of the approved no-face diagram style."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import make_thumbs as M
from make_thumbs import I, W, H, ROOT, node, arrow, finish, ANTON, RED, GR, CY, WHT

YEL = (255, 214, 10)


def bg(top, bot, glows):
    y, x = np.mgrid[0:H * 2, 0:W * 2].astype(np.float32)
    x /= W * 2; y /= H * 2
    img = np.array(top, np.float32) * (1 - y[..., None]) + np.array(bot, np.float32) * y[..., None]
    for cx, cy, r, c, a in glows:
        d2 = ((x - cx) * 16 / 9) ** 2 + (y - cy) ** 2
        img += np.exp(-d2 / (2 * r * r))[..., None] * (np.array(c, np.float32) * a)
    img *= np.clip(1 - 0.5 * (((x - 0.5) * 1.5) ** 2 + ((y - 0.5) * 1.3) ** 2), 0.3, 1)[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")


def headline(im, x, y, parts, size, anchor="l"):
    """parts: [(text, color)], thick dark outline + drop shadow."""
    f = ImageFont.truetype(ANTON, size)
    full = "".join(t for t, _ in parts)
    w = f.getlength(full)
    x0 = x - w / 2 if anchor == "m" else x
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((x0 + 8, y + 12), full, font=f, fill=(0, 0, 0, 230), stroke_width=14, stroke_fill=(0, 0, 0, 230))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im)
    xx = x0
    for t, c in parts:
        d.text((xx, y), t, font=f, fill=c, stroke_width=10, stroke_fill=(10, 10, 20))
        xx += f.getlength(t)
    return x0, x0 + w


def code_card(g, x, y, w, rows, flag=None):
    lh = 34
    h = 20 + len(rows) * lh
    g.glow(x + w / 2, y + h / 2, w, CY, 0.35)
    g.rr((x, y, x + w, y + h), 14, fill=(12, 16, 34, 250), outline=I.A(CY, 1), w=4)
    for i, (sg, _) in enumerate(rows):
        yy = y + 10 + i * lh
        c = RED if i == flag else ((40, 120, 60) if sg == "+" else None)
        if c:
            g.rr((x + 8, yy, x + w - 8, yy + lh - 4), 6, fill=I.A(c, 0.9))
    return h


def texts(im, x, y, rows, size=24):
    d = ImageDraw.Draw(im); f = I.F(I.MONO, size, 700)
    for i, (sg, t) in enumerate(rows):
        d.text((x + 18, y + 10 + i * 34 + 15), f"{sg} {t}", font=f, fill=WHT, anchor="lm")


def t3():
    big = bg((120, 20, 10), (30, 4, 4), [(0.75, 0.75, 0.3, (255, 120, 0), 0.9), (0.15, 0.7, 0.25, (0, 220, 255), 0.5)])
    g = I.G2(big)
    arrow(g, (250, 520), (930, 520), CY, w=6, pad0=120, pad1=170, packets=(0.3, 0.7))
    node(g, 210, 520, "bot", CY, s=230)
    g.glow(1030, 500, 300, (255, 230, 120), 0.9)
    node(g, 1030, 500, "server", RED, s=320, fail=True)
    rows = [("+", "deploy()"), ("+", "rm -rf"), ("+", "ship it")]
    code_card(g, 420, 420, 300, rows, flag=1)
    im = finish(big)
    texts(im, 420, 420, rows, 28)
    headline(im, 640, 20, [("AI BROKE ", WHT), ("PROD", YEL)], 200, "m")
    return im


def t4():
    big = bg((20, 6, 10), (4, 2, 6), [(0.72, 0.55, 0.32, (255, 30, 30), 0.9), (0.25, 0.75, 0.25, (0, 255, 120), 0.35)])
    g = I.G2(big)
    # approve button + cursor
    g.glow(330, 520, 260, GR, 0.6)
    g.rr((90, 450, 570, 590), 30, fill=(35, 134, 54, 255), outline=I.A((140, 255, 160), 1), w=5)
    I.check_mark(g, 160, 520, 40, WHT, 1, 10)
    cx, cy = 520, 560
    g.poly([(cx, cy), (cx, cy + 110), (cx + 28, cy + 84), (cx + 50, cy + 130), (cx + 70, cy + 120), (cx + 48, cy + 76), (cx + 85, cy + 74)], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
    # stop sign
    sx, sy, r = 960, 470, 220
    g.glow(sx, sy, 360, RED, 1.0)
    oct_ = [(sx + r * math.cos(math.radians(22.5 + 45 * i)), sy + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    g.poly(oct_, fill=(220, 20, 30, 255))
    oct2 = [(sx + (r - 16) * math.cos(math.radians(22.5 + 45 * i)), sy + (r - 16) * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    g.line(oct2 + [oct2[0]], (255, 255, 255, 255), 10)
    im = finish(big)
    d = ImageDraw.Draw(im)
    d.text((370, 521), "Approve", font=I.F(I.INTER, 64, 800), fill=WHT, anchor="mm")
    d.text((sx, sy + 8), "STOP", font=ImageFont.truetype(ANTON, 150), fill=WHT, anchor="mm")
    headline(im, 40, 10, [("DON'T ", WHT), ("MERGE", YEL)], 190)
    headline(im, 40, 225, [("THIS", WHT)], 150)
    return im


def bug(g, x, y, s, c):
    for i in (-1, 0, 1):
        for sd in (-1, 1):
            g.line([(x, y + i * s * 0.3), (x + sd * s * 0.75, y + i * s * 0.42 - s * 0.1)], I.A((20, 0, 0), 1), max(3, s * 0.1))
    g.circ(x, y, s * 0.5, fill=I.A(c, 1), outline=I.A((20, 0, 0), 1), w=4)
    g.circ(x, y - s * 0.55, s * 0.26, fill=I.A((30, 10, 10), 1))
    g.line([(x, y - s * 0.4), (x, y + s * 0.45)], I.A((30, 10, 10), 1), 4)


def t5():
    big = bg((24, 20, 6), (6, 5, 2), [(0.6, 0.55, 0.35, (255, 170, 0), 0.6)])
    g = I.G2(big)
    # hazard stripes band at bottom
    for i in range(-4, 40):
        x0 = i * 80
        g.poly([(x0, 720), (x0 + 40, 720), (x0 + 110, 630), (x0 + 70, 630)], fill=(255, 205, 0, 255))
    g.d.rectangle([0, 1250, 2560, 1260], fill=(0, 0, 0, 255))
    # laptop
    g.glow(900, 420, 330, CY, 0.6)
    g.rr((640, 230, 1180, 560), 20, fill=(10, 16, 34, 255), outline=I.A(CY, 1), w=6)
    g.poly([(580, 560), (1240, 560), (1280, 600), (540, 600)], fill=I.A((90, 110, 150), 1))
    for i, w_ in enumerate((300, 380, 220, 340)):
        g.rr((690, 280 + i * 55, 690 + w_, 300 + i * 55), 8, fill=I.A(GR if i != 2 else RED, 0.85))
    for (bx, by, s) in ((610, 470, 70), (520, 390, 60), (1230, 330, 75), (1150, 610, 60), (760, 615, 55)):
        g.glow(bx, by, 110, RED, 0.6)
        bug(g, bx, by, s, (255, 50, 40))
    im = finish(big)
    f = ImageFont.truetype(ANTON, 420)
    d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((60, 30), "5", font=f, fill=(0, 0, 0, 220), stroke_width=16, stroke_fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d.text((40, 10), "5", font=f, fill=(255, 40, 30), stroke_width=12, stroke_fill=(10, 10, 20))
    headline(im, 300, 20, [("AI ", WHT), ("BUGS", YEL)], 190)
    return im


def t6():
    big = bg((0, 150, 200), (70, 10, 140), [(0.2, 0.2, 0.3, (0, 255, 255), 0.6), (0.85, 0.75, 0.3, (200, 40, 255), 0.6)])
    g = I.G2(big)
    # terminal
    g.glow(560, 520, 420, (0, 0, 0), 0.0)
    g.rr((40, 400, 900, 640), 22, fill=(6, 8, 18, 250), outline=I.A((120, 220, 255), 1), w=5)
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        g.circ(80 + i * 34, 432, 10, fill=c + (255,))
    g.glow(560, 560, 260, RED, 0.8)
    g.rr((360, 525, 870, 600), 12, fill=(230, 30, 40, 255), outline=(255, 255, 255, 255), w=4)
    # cracked padlock
    lx, ly = 1080, 460
    g.glow(lx, ly, 260, RED, 0.9)
    g.arc((lx - 70 + 50, ly - 200, lx + 70 + 50, ly - 60), 180, 360, (230, 235, 245, 255), 26)
    g.line([(lx + 120, ly - 130), (lx + 120, ly - 90)], (230, 235, 245, 255), 26)
    g.rr((lx - 110, ly - 70, lx + 110, ly + 130), 26, fill=(255, 190, 30, 255), outline=(40, 20, 0, 255), w=6)
    g.line([(lx + 10, ly - 70), (lx - 20, ly - 10), (lx + 25, ly + 30), (lx - 15, ly + 80), (lx + 10, ly + 130)], (40, 10, 0, 255), 10)
    im = finish(big)
    d = ImageDraw.Draw(im)
    f = I.F(I.MONO, 36, 800)
    d.text((70, 490), "INFO login:", font=f, fill=(170, 220, 255), anchor="lm")
    d.text((70, 562), "'password':", font=f, fill=(170, 220, 255), anchor="lm")
    d.text((615, 563), "'hunter2!'", font=I.F(I.MONO, 42, 800), fill=WHT, anchor="mm")
    headline(im, 40, 10, [("PASSWORD", WHT)], 200)
    headline(im, 40, 210, [("LEAKED", YEL)], 170)
    return im


if __name__ == "__main__":
    sheet = Image.new("RGB", (1280, 720))
    for k, fn in ((3, t3), (4, t4), (5, t5), (6, t6)):
        im = fn().convert("RGB"); im.save(ROOT / f"thumb_{k}.png")
        sm = im.resize((320, 180), Image.LANCZOS); sm.save(ROOT / "out" / f"thumb_{k}_320.png")
        sheet.paste(im.resize((640, 360)), (((k - 3) % 2) * 640, ((k - 3) // 2) * 360))
    sheet.save(ROOT / "out" / "thumbs_3to6.png")
    sm = Image.new("RGB", (640, 360))
    for k in range(3, 7):
        sm.paste(Image.open(ROOT / "out" / f"thumb_{k}_320.png"), (((k - 3) % 2) * 320, ((k - 3) // 2) * 180))
    sm.save(ROOT / "out" / "thumbs_3to6_320.png")
    print("ok")
