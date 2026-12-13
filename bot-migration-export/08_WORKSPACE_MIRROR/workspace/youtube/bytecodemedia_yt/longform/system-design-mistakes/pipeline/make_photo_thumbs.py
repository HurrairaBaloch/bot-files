"""Thumbnails A/B: Pexels-licensed shocked person (rembg u2net_human_seg cutout) + red 'broken architecture'
diagram drawn with the video's own vector icons (pipeline/v5/info.py)."""
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline" / "v5"))
import info as I  # noqa: E402

SRC = ROOT / "thumb_src"
ANTON = I.FD + "Anton/Anton-Regular.ttf"
W, H = 1280, 720
RED, YEL, WHT, BLK = (240, 40, 40), (255, 214, 0), (255, 255, 255), (8, 8, 12)


def bg(base_top, base_bot, glow_col, glow_xy, ray_a):
    yy = np.linspace(0, 1, H)[:, None, None]
    img = np.array(base_top, float) * (1 - yy) + np.array(base_bot, float) * yy
    img = np.broadcast_to(img, (H, W, 3)).copy()
    y, x = np.mgrid[0:H, 0:W]
    d2 = ((x - glow_xy[0]) / 560.0) ** 2 + ((y - glow_xy[1]) / 420.0) ** 2
    img += np.exp(-d2)[..., None] * np.array(glow_col, float) * 0.9
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    rays = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(rays)
    cx, cy = glow_xy
    for j in range(28):
        a0 = j * 2 * math.pi / 28
        dr.polygon([(cx, cy), (cx + 1800 * math.cos(a0), cy + 1800 * math.sin(a0)),
                    (cx + 1800 * math.cos(a0 + 0.09), cy + 1800 * math.sin(a0 + 0.09))], fill=(255, 255, 255, ray_a))
    im.alpha_composite(rays)
    return im


def person(cut, height, outline=9, crop_bottom=None):
    im = Image.open(SRC / cut).convert("RGBA")
    im = im.crop(im.getbbox())
    if crop_bottom:
        im = im.crop((0, 0, im.width, int(im.height * crop_bottom)))
    s = height / im.height
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    a = im.getchannel("A")
    pad = outline * 3
    big = Image.new("L", (im.width + 2 * pad, im.height + 2 * pad), 0)
    big.paste(a, (pad, pad))
    ring = big.filter(ImageFilter.MaxFilter(outline * 2 + 1))
    shadow = Image.new("RGBA", big.size, (0, 0, 0, 255))
    shadow.putalpha(ring.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.6)))
    white = Image.new("RGBA", big.size, WHT + (255,))
    white.putalpha(ring)
    comp = Image.new("RGBA", (big.width + 24, big.height + 24), (0, 0, 0, 0))
    comp.alpha_composite(shadow, (18, 20))
    comp.alpha_composite(white, (0, 0))
    comp.alpha_composite(im, (pad, pad))
    return comp


def broken_diagram(t=1.7, scale=1.0, show_503=True):
    """Users -> server (on fire) -x-> DB (melting) drawn at 2x with the video's icon set. Returns RGBA 1x."""
    w2, h2 = int(760 * scale), int(330 * scale)
    can = Image.new("RGBA", (w2 * 2, h2 * 2), (0, 0, 0, 0))
    g = I.G2(can)
    s = scale
    B = 150 * s
    nodes = [("users", 95 * s, 200 * s, I.C["cyan"]), ("server", 385 * s, 200 * s, I.C["red"]), ("db", 660 * s, 200 * s, I.C["red"])]
    # dashed red arrows
    for (x0, x1) in ((95 * s + B / 2 + 8, 385 * s - B / 2 - 14), (385 * s + B / 2 + 8, 660 * s - B / 2 - 14)):
        x = x0
        while x < x1 - 4:
            g.line([(x, 200 * s), (min(x1, x + 18 * s), 200 * s)], I.A(RED, 1), 7 * s)
            x += 30 * s
        g.poly([(x1 + 10, 200 * s), (x1 - 16 * s, 186 * s), (x1 - 16 * s, 214 * s)], fill=I.A(RED, 1))
    for i, (ic, x, y, c_) in enumerate(nodes):
        h = B / 2
        if i:
            g.glow(x, y, B * 1.25, RED, 0.85)
        g.rr((x - h, y - h, x + h, y + h), 34 * s, fill=(18, 22, 40, 255), outline=I.A(c_, 1), w=6 * s)
        I.icon(g, ic, x, y, 88 * s, c_ if i == 0 else (255, 120, 110), 1)
    I.flames(g, 385 * s, 200 * s - B / 2, t, 1.0)
    I.flames(g, 660 * s, 200 * s - B / 2, t + 0.7, 1.0, small=True)
    I.x_mark(g, 660 * s, 200 * s, 110 * s, RED, 1, 16 * s)
    im = can.resize((w2, h2), Image.LANCZOS)
    if show_503:
        d = ImageDraw.Draw(im)
        f = ImageFont.truetype(ANTON, int(46 * s))
        x, y = 95 * s, 60 * s
        d.rounded_rectangle([x - 64 * s, y - 32 * s, x + 64 * s, y + 32 * s], 14 * s, fill=RED, outline=WHT, width=int(4 * s))
        d.text((x, y + 2), "503", font=f, fill=WHT, anchor="mm")
    return im


def big_text(d, xy, s, size, fill, stroke=10):
    f = ImageFont.truetype(ANTON, size)
    d.text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BLK)
    return d.textbbox(xy, s, font=f, stroke_width=stroke)


def arrow(d, p0, p1, col=RED, w=20):
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    hs = 54
    pts = [p1, (p1[0] - hs * math.cos(ang - 0.5), p1[1] - hs * math.sin(ang - 0.5)),
           (p1[0] - hs * math.cos(ang + 0.5), p1[1] - hs * math.sin(ang + 0.5))]
    d.line([p0, p1], fill=WHT, width=w + 12)
    d.polygon([(p1[0] + 9 * math.cos(ang), p1[1] + 9 * math.sin(ang))] + pts[1:], fill=WHT)
    d.line([p0, p1], fill=col, width=w)
    d.polygon(pts, fill=col)


def thumb_a():
    im = bg((14, 18, 40), (4, 6, 16), (200, 30, 30), (380, 520), 16)
    p = person("cut_3762371.png", 700)
    im.alpha_composite(p, (W - p.width + 40, H - p.height + 34))
    d = ImageDraw.Draw(im)
    big_text(d, (40, 6), "DON'T", 190, WHT)
    big_text(d, (40, 196), "DO THIS", 160, YEL)
    dg = broken_diagram(scale=0.86)
    im.alpha_composite(dg, (8, 420))
    d = ImageDraw.Draw(im)
    d.ellipse([205, 452, 473, 714], outline=RED, width=10)
    return im.convert("RGB")


def thumb_b():
    im = bg((70, 6, 10), (12, 2, 4), (255, 60, 40), (400, 520), 20)
    p = person("cut_3209639.png", 760, crop_bottom=0.62)
    im.alpha_composite(p, (W - p.width + 30, H - p.height + 34))
    d = ImageDraw.Draw(im)
    big_text(d, (40, 6), "DOWN IN", 170, WHT)
    big_text(d, (40, 186), "4 MIN", 170, YEL)
    dg = broken_diagram(t=2.3, scale=0.86)
    im.alpha_composite(dg, (8, 420))
    d = ImageDraw.Draw(im)
    arrow(d, (590, 330), (420, 500), col=YEL, w=24)
    return im.convert("RGB")


if __name__ == "__main__":
    for name, fn in (("thumbnail_A.png", thumb_a), ("thumbnail_B.png", thumb_b)):
        img = fn()
        img.save(ROOT / name)
        img.resize((320, 180), Image.LANCZOS).save(ROOT / "out" / ("feed_" + name))
        print(name, img.size)
