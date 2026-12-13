#!/usr/bin/env python3
"""Rebuild YouTube thumbnail 1280x720 — no overlapping text, high contrast."""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE / "v5"))
import render as R  # noqa: E402
import theme as TH  # noqa: E402
from layout import HORIZONTAL  # noqa: E402

W, H = 1280, 720
PRIMARY = (14, 134, 192)   # #0E86C0
ACCENT = (34, 211, 230)    # #22D3E6
THIRD = (27, 79, 143)      # #1B4F8F
BG_TOP = (8, 18, 36)
BG_BOT = (4, 10, 22)
WHITE = (255, 255, 255)
DARK = (8, 14, 28)


def font(family: str, weight: int, size: int):
    return TH.font((family, weight), size)


def rounded(draw, box, r, fill):
    draw.rounded_rectangle(box, r, fill=fill)


def draw_json_card(img: Image.Image, x: int, y: int, w: int, h: int):
    """Small code/JSON card to fill empty middle — readable at thumbnail size."""
    d = ImageDraw.Draw(img, "RGBA")
    # window chrome
    rounded(d, (x, y, x + w, y + h), 18, (*DARK, 245))
    d.rounded_rectangle((x, y, x + w, y + h), 18, outline=(*PRIMARY, 200), width=3)
    # traffic lights
    for i, col in enumerate([(248, 113, 113), (250, 204, 21), (74, 222, 128)]):
        cx = x + 22 + i * 22
        d.ellipse((cx - 6, y + 14, cx + 6, y + 26), fill=col)
    # filename
    f_fn = font("JetBrains Mono", 600, 18)
    d.text((x + 100, y + 12), "decide.json", font=f_fn, fill=(140, 180, 200))
    # body lines — chunky so legible at 320px
    f = font("JetBrains Mono", 600, 22)
    lines = [
        ('{ "state": "ticket…",', WHITE),
        ('  "questions": {', WHITE),
        ('    "route": { "type":', WHITE),
        ('      "choice" },', ACCENT),
        ('    "urgent": { "type":', WHITE),
        ('      "noul" } } }', ACCENT),
    ]
    yy = y + 44
    for text, col in lines:
        d.text((x + 18, yy), text, font=f, fill=col)
        yy += 28
    # OUTPUT chip
    chip_y = y + h - 52
    rounded(d, (x + 14, chip_y, x + w - 14, chip_y + 38), 10, (12, 40, 28, 255))
    d.rounded_rectangle((x + 14, chip_y, x + w - 14, chip_y + 38), 10,
                        outline=(74, 222, 128), width=2)
    f_out = font("JetBrains Mono", 700, 20)
    d.text((x + 28, chip_y + 8), "→ route = billing  ·  urgent 0.99",
           font=f_out, fill=(74, 222, 128))


def build(path: Path, preview: Path):
    pal = {
        "primary": PRIMARY, "accent": ACCENT, "third": THIRD,
        "bg_top": BG_TOP, "bg_bot": BG_BOT,
        "panel": (16, 36, 64), "panel2": (20,.44, 72),
        "text": WHITE, "muted": (160, 190, 210),
        "good": (74, 222, 128), "bad": (248, 113, 113),
        "code_bg": (10, 22, 40),
    }
    # fix typo if any
    pal["panel2"] = (20, 44, 72)

    img = R.gradient(W, H, BG_TOP, BG_BOT, PRIMARY).copy()
    # subtle circuit bg via render helper
    from dataclasses import replace
    fonts = {"head": ("Montserrat", 800), "body": ("Inter", 500),
             "mono": ("JetBrains Mono", 600), "mono_regular": ("JetBrains Mono", 400),
             "upper": False, "category": "ai"}
    L = replace(HORIZONTAL, W=W, H=H,
                mascot=(W - 200, H - 320, 1.45),
                logo=(36, 24, 44),
                head=(60, 60, 700, 80),
                box=(60, 140, 700, 560),
                cap_y=640,
                safe={"top": 20, "bottom": 700, "side": 30,
                      "right_lower_x": 9999, "right_lower_y": 9999,
                      "cap_top": 600, "cap_bottom": 700},
                horizontal=True)
    scene = {"type": "title", "heading": "JEV AI"}
    ctx = R.Ctx(img, L, pal, fonts, scene, 0, 5.0,
                {"v0": 0, "vdur": 1, "dur": 1}, [], 10, 2.3)
    R.draw_background(ctx, "circuit")

    # soft glow behind headline
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((40, 80, 780, 520), fill=(*PRIMARY, 55))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    img.paste(glow, (0, 0), glow)

    d = ImageDraw.Draw(img, "RGBA")
    ctx.d = d

    # --- KICKER PILL (clearly ABOVE headline, no overlap) ---
    kicker = "TYPESAFE SYSTEM ONE"
    f_k = font("Montserrat", 700, 28)
    kw = int(f_k.getlength(kicker)) + 48
    kh = 44
    kx, ky = 56, 56
    rounded(d, (kx, ky, kx + kw, ky + kh), 22, ACCENT)
    # dark text on cyan for max contrast at small size
    ink = (6, 24, 40)
    d.text((kx + kw / 2, ky + kh / 2), kicker, font=f_k, fill=ink, anchor="mm")

    # --- HEADLINE: JEV AI / SETUP  (generous gap under pill) ---
    gap_after_pill = 28
    hy = ky + kh + gap_after_pill
    f_h = font("Montserrat", 800, 118)
    # stroke for legibility
    for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        d.text((56 + dx, hy + dy), "JEV AI", font=f_h, fill=(0, 0, 0))
    d.text((56, hy), "JEV AI", font=f_h, fill=WHITE)

    # second line SETUP in accent
    f_s = font("Montserrat", 800, 118)
    sy = hy + 118 + 8
    for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 4)):
        d.text((56 + dx, sy + dy), "SETUP", font=f_s, fill=(0, 0, 0))
    d.text((56, sy), "SETUP", font=f_s, fill=ACCENT)

    # underline accent bar under SETUP
    bar_y = sy + 118 + 10
    d.rounded_rectangle((56, bar_y, 56 + 220, bar_y + 10), 5, fill=PRIMARY)

    # --- JSON card in empty middle (left-center, below headline block) ---
    card_x, card_y = 56, bar_y + 28
    card_w, card_h = 520, 260
    # keep card above bottom safe / handle
    if card_y + card_h > H - 70:
        card_h = H - 70 - card_y
    draw_json_card(img, card_x, card_y, card_w, card_h)

    # --- MASCOT right ---
    R.draw_mascot(ctx, 0.55)

    # --- handle ---
    f_hnd = font("Inter", 600, 26)
    d.text((56, H - 36), "@bytecodemedia", font=f_hnd, fill=(160, 190, 210), anchor="ls")

    # Sanity: no text boxes overlap (pill vs headline)
    # pill bottom = ky+kh, headline top = hy; require hy >= pill_bottom + 16
    assert hy >= ky + kh + 16, f"overlap: pill bottom {ky+kh} headline top {hy}"

    img = img.convert("RGB")
    img.save(path, optimize=True)
    # 320x180 preview
    prev = img.resize((320, 180), Image.LANCZOS)
    prev.save(preview, optimize=True)
    print(f"wrote {path} ({W}x{H})")
    print(f"wrote {preview} (320x180)")
    print(f"pill y={ky}..{ky+kh}, headline y={hy}, SETUP y={sy}, card y={card_y}")


if __name__ == "__main__":
    build(ROOT / "thumbnail_1280x720.png", ROOT / "thumbnail_preview_320x180.png")
