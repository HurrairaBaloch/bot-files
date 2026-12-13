"""Photo thumbnails: Pexels-licensed shocked person (cut out with rembg u2net_human_seg) + laptop showing the AI bug."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "thumb_src"
G = "/usr/share/fonts/truetype/sand-box/google/"
ANTON = G + "Anton/Anton-Regular.ttf"
MONO = G + "JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"
W, H = 1280, 720
RED, YEL, BLK, WHT = (230, 30, 30), (255, 214, 0), (12, 12, 14), (255, 255, 255)

def F(p, s):
    f = ImageFont.truetype(p, s)
    if "Variable" in p:
        try: f.set_variation_by_name("Bold")
        except Exception: pass
    return f

def bg(c_in, c_out, ray):
    im = Image.new("RGB", (W, H), c_out)
    d = ImageDraw.Draw(im)
    cx, cy = 900, 330
    for r in range(900, 0, -6):
        k = r / 900
        col = tuple(int(c_in[i] * (1 - k) + c_out[i] * k) for i in range(3))
        d.ellipse([cx - r * 1.4, cy - r, cx + r * 1.4, cy + r], fill=col)
    rays = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(rays)
    for j in range(24):
        a0 = j * 2 * math.pi / 24
        dr.polygon([(cx, cy), (cx + 1600 * math.cos(a0), cy + 1600 * math.sin(a0)),
                    (cx + 1600 * math.cos(a0 + 0.12), cy + 1600 * math.sin(a0 + 0.12))], fill=ray)
    im.paste(rays, (0, 0), rays)
    return im.convert("RGBA")

def person(cut, height, outline=10):
    im = Image.open(SRC / cut).convert("RGBA")
    im = im.crop(im.getbbox())
    s = height / im.height
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    a = im.getchannel("A")
    pad = outline * 3
    big = Image.new("L", (im.width + 2 * pad, im.height + 2 * pad), 0)
    big.paste(a, (pad, pad))
    ring = big.filter(ImageFilter.MaxFilter(outline * 2 + 1))
    out = Image.new("RGBA", big.size, (0, 0, 0, 0))
    shadow = Image.new("RGBA", big.size, (0, 0, 0, 150)); shadow.putalpha(ring.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.55)))
    white = Image.new("RGBA", big.size, WHT + (255,)); white.putalpha(ring)
    out.alpha_composite(shadow, (10, 14)) if False else None
    comp = Image.new("RGBA", (big.width + 20, big.height + 20), (0, 0, 0, 0))
    comp.alpha_composite(shadow, (16, 18))
    comp.alpha_composite(white, (0, 0))
    comp.alpha_composite(im, (pad, pad))
    return comp

def text(d, xy, s, size, fill, stroke=9, sfill=BLK, anchor="la"):
    f = F(ANTON, size)
    d.text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill, anchor=anchor)
    return d.textbbox(xy, s, font=f, stroke_width=stroke, anchor=anchor)

def laptop(im, x, y, w, h, lines, bug_line, tilt=-4):
    lay = Image.new("RGBA", (w + 120, h + 140), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ox, oy = 60, 20
    d.rounded_rectangle([ox - 18, oy - 18, ox + w + 18, oy + h + 18], 26, fill=(40, 42, 48), outline=(15, 15, 18), width=4)
    d.rectangle([ox, oy, ox + w, oy + h], fill=(16, 20, 30))
    d.polygon([(ox - 50, oy + h + 22), (ox + w + 50, oy + h + 22), (ox + w + 90, oy + h + 70), (ox - 90, oy + h + 70)], fill=(70, 72, 80), outline=(15, 15, 18))
    fm = F(MONO, 27)
    lh = 52
    yy = oy + 34
    d.text((ox + 24, yy - 6), "ai_suggestion.py", font=F(MONO, 22), fill=(120, 140, 170))
    yy += 40
    cols = {"kw": (110, 180, 255), "txt": (235, 240, 245)}
    for i, ln in enumerate(lines):
        if i == bug_line:
            d.rectangle([ox + 8, yy - 6, ox + w - 8, yy + lh - 12], fill=(120, 20, 20))
        d.text((ox + 24, yy), ln, font=fm, fill=cols["kw"] if ln.lstrip().startswith(("def", "return")) else cols["txt"])
        yy += lh
    # red circle around the bug line
    by = oy + 74 + bug_line * lh + 16
    d.ellipse([ox - 10, by - 34, ox + w - 40, by + 36], outline=RED, width=10)
    lay = lay.rotate(tilt, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(lay, (int(x), int(y)))
    return (x, y, x + lay.width, y + lay.height)

def big_x(d, cx, cy, s, w=34):
    for a, b in (((cx - s, cy - s), (cx + s, cy + s)), ((cx + s, cy - s), (cx - s, cy + s))):
        d.line([a, b], fill=WHT, width=w + 16)
    for a, b in (((cx - s, cy - s), (cx + s, cy + s)), ((cx + s, cy - s), (cx - s, cy + s))):
        d.line([a, b], fill=RED, width=w)

def arrow(d, p0, p1, col=RED, w=22):
    d.line([p0, p1], fill=WHT, width=w + 12)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    hs = 58
    pts = [p1, (p1[0] - hs * math.cos(ang - 0.5), p1[1] - hs * math.sin(ang - 0.5)), (p1[0] - hs * math.cos(ang + 0.5), p1[1] - hs * math.sin(ang + 0.5))]
    d.polygon([(pts[0][0] + 10 * math.cos(ang), pts[0][1] + 10 * math.sin(ang))] + pts[1:], fill=WHT)
    d.line([p0, p1], fill=col, width=w)
    d.polygon(pts, fill=col)

CODE = ["def paginate(items, page, size):", "    start = page * size", "    return items[start:]"]

def thumb_a():
    im = bg((255, 236, 60), (255, 150, 0), (255, 255, 255, 34))
    p = person("cut_13581712.png", 800, 10)
    im.alpha_composite(p, (W - p.width + 150, 0))
    d = ImageDraw.Draw(im)
    text(d, (36, 14), "YOU'RE USING", 128, BLK, 6, WHT)
    d.polygon([(22, 190), (700, 172), (712, 372), (30, 388)], fill=RED)
    text(d, (48, 176), "AI WRONG", 196, WHT, 10, BLK)
    laptop(im, -40, 400, 560, 230, CODE, 1)
    d = ImageDraw.Draw(im)
    big_x(d, 590, 560, 62)
    return im.convert("RGB")

def thumb_b():
    im = bg((230, 40, 40), (90, 0, 10), (255, 255, 255, 22))
    p = person("cut_5621971.png", 720, 10)
    im.alpha_composite(p, (W - p.width + 60, 40))
    d = ImageDraw.Draw(im)
    text(d, (36, 10), "AI WROTE", 170, YEL, 9, BLK)
    text(d, (36, 190), "THIS BUG", 170, WHT, 9, BLK)
    laptop(im, 430, 420, 560, 230, CODE, 1, tilt=3)
    d = ImageDraw.Draw(im)
    arrow(d, (330, 470), (500, 560))
    big_x(d, 1050, 560, 58)
    return im.convert("RGB")

for name, fn in (("thumbnail_A.png", thumb_a), ("thumbnail_B.png", thumb_b)):
    img = fn()
    img.save(ROOT / name)
    img.resize((320, 180), Image.LANCZOS).save(ROOT / "out" / ("feed_" + name))
    print(name, img.size)
