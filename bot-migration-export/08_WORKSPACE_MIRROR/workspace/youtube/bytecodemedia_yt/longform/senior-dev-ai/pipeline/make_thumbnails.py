"""Two 1280x720 thumbnails (A: DON'T TRUST IT, B: VERIFY EVERYTHING). Brand-original: generated mascot + text only."""
import sys, math
from pathlib import Path
from types import SimpleNamespace
PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE)); sys.path.insert(0, str(PIPE / "v5"))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import render as R
import extra as X
from theme import font
OUT = PIPE.parent
W, H = 1280, 720
F = {"head": ("Montserrat", 800), "body": ("Inter", 500), "mono": ("JetBrains Mono", 600), "mono_regular": ("JetBrains Mono", 400)}
PAL = {"primary": (14, 134, 192), "accent": (34, 211, 230), "third": (27, 79, 143), "bad": (248, 113, 113),
       "good": (74, 222, 128), "muted": (160, 190, 210)}

def bg(c_top, c_bot, glow):
    y = np.linspace(0, 1, H)[:, None, None]
    g = np.array(c_top, float) * (1 - y) + np.array(c_bot, float) * y
    g = np.repeat(g, W, axis=1)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W * 0.78) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
    k = np.clip(1 - r / 0.5, 0, 1)[..., None] ** 1.5
    g = g * (1 - k * 0.7) + np.array(glow, float) * k * 0.7
    return Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")

def mascot(img, cx, top, sc, mood, badge):
    d = ImageDraw.Draw(img, "RGBA")
    ctx = SimpleNamespace(s={"mascot": (cx, top, sc), "mood": mood, "badge": badge}, L=SimpleNamespace(mascot=(cx, top, sc)),
                          t=0.55, lt=2.0, d=d, pal=PAL, F=F)
    X.draw_mascot(ctx, 0.0)

def stroke_text(d, xy, txt, size, fill, sw=10, anchor="ls"):
    f = font(F["head"], size)
    d.text(xy, txt, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))
    return d.textbbox(xy, txt, font=f, anchor=anchor, stroke_width=sw)

def code_card(img, x, y, w, lines, hi, hi_col, tag):
    d = ImageDraw.Draw(img, "RGBA")
    lh = 58
    h = 70 + lh * len(lines) + 24
    d.rounded_rectangle((x + 10, y + 14, x + w + 10, y + h + 14), 26, fill=(0, 0, 0, 120))
    d.rounded_rectangle((x, y, x + w, y + h), 24, fill=(10, 22, 40, 250), outline=(*hi_col, 255), width=5)
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse((x + 24 + i * 34, y + 22, x + 46 + i * 34, y + 44), fill=c)
    f = font(F["mono"], 40)
    for i, (ln, col) in enumerate(lines):
        yy = y + 70 + i * lh
        if i == hi:
            d.rounded_rectangle((x + 12, yy - 6, x + w - 12, yy + lh - 6), 10, fill=(*hi_col, 70), outline=(*hi_col, 255), width=3)
        d.text((x + 28, yy + 36), ln, font=f, fill=(255, 255, 255) if i == hi else col, anchor="ls")
    if tag:
        ft = font(F["head"], 34)
        tw = ft.getlength(tag) + 36
        yy = y - 4
        d.rounded_rectangle((x + w - tw - 20, yy - 26, x + w - 20, yy + 26), 26, fill=(*hi_col, 255))
        d.text((x + w - 20 - tw / 2, yy + 1), tag, font=ft, fill=(255, 255, 255), anchor="mm")
    return h

def thumb_a():
    img = bg((10, 30, 66), (4, 10, 24), (14, 134, 192))
    d = ImageDraw.Draw(img, "RGBA")
    # red diagonal accent
    d.polygon([(0, 560), (1280, 470), (1280, 720), (0, 720)], fill=(248, 113, 113, 40))
    mascot(img, 950, 170, 2.6, "suspicious", "!")
    d = ImageDraw.Draw(img, "RGBA")
    stroke_text(d, (54, 170), "DON'T", 150, (255, 255, 255))
    stroke_text(d, (54, 330), "TRUST IT", 150, (255, 214, 10))
    code_card(img, 54, 400, 700, [("def paginate(items, page):", (96, 180, 255)),
                                  ("    start = page * size", (236, 240, 245)),
                                  ("    return items[start:...]", (236, 240, 245))], 1, (248, 113, 113), "BUG")
    return img

def thumb_b():
    img = bg((8, 60, 90), (4, 14, 30), (34, 211, 230))
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon([(0, 560), (1280, 470), (1280, 720), (0, 720)], fill=(74, 222, 128, 36))
    mascot(img, 950, 170, 2.6, "happy", "✓")
    d = ImageDraw.Draw(img, "RGBA")
    stroke_text(d, (54, 170), "VERIFY", 160, (255, 255, 255))
    stroke_text(d, (54, 320), "EVERYTHING", 108, (74, 222, 128))
    code_card(img, 54, 400, 700, [("$ pytest -q", (236, 240, 245)),
                                  ("3 failed  ->  fix  ->", (248, 113, 113)),
                                  ("3 passed", (74, 222, 128))], 2, (74, 222, 128), "PASS")
    return img

for name, fn in (("thumbnail_A.png", thumb_a), ("thumbnail_B.png", thumb_b)):
    im = fn().convert("RGB")
    im.save(OUT / name)
    im.resize((320, 180), Image.LANCZOS).save(OUT / "out" / ("feed_" + name))
    print(name, im.size)
