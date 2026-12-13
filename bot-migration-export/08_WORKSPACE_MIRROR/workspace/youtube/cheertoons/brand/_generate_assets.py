#!/usr/bin/env python3
"""Generate CheerToons logo (1080x1080) and YouTube banner (2560x1440)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
import os

OUT = "/workspace/youtube/cheertoons/brand"
CORAL = (255, 107, 107)
YELLOW = (255, 217, 61)
MINT = (107, 203, 119)
VIOLET = (167, 139, 250)
PINK = (255, 143, 171)
CHARCOAL = (45, 42, 50)
CREAM = (255, 248, 240)
WHITE = (255, 255, 255)
COCOA = (92, 78, 78)


def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf" if bold else "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw_soft_circle(draw, cx, cy, r, fill, outline=None, width=0):
    bbox = [cx - r, cy - r, cx + r, cy + r]
    draw.ellipse(bbox, fill=fill, outline=outline, width=width)


def draw_star(draw, cx, cy, r_outer, r_inner, fill, points=5):
    coords = []
    for i in range(points * 2):
        angle = math.pi / 2 + i * math.pi / points
        r = r_outer if i % 2 == 0 else r_inner
        coords.append((cx + r * math.cos(angle), cy - r * math.sin(angle)))
    draw.polygon(coords, fill=fill)


def draw_heart(draw, cx, cy, size, fill):
    # Simple heart from two circles + triangle
    r = size // 3
    draw.ellipse([cx - size // 2, cy - size // 3, cx, cy + size // 6], fill=fill)
    draw.ellipse([cx, cy - size // 3, cx + size // 2, cy + size // 6], fill=fill)
    draw.polygon(
        [
            (cx - size // 2, cy),
            (cx + size // 2, cy),
            (cx, cy + size // 2),
        ],
        fill=fill,
    )


def rounded_rect(draw, xy, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def make_logo():
    size = 1080
    img = Image.new("RGB", (size, size), CREAM)
    draw = ImageDraw.Draw(img)

    # Soft radial wash via concentric circles
    for i in range(40, 0, -1):
        t = i / 40
        color = lerp(CREAM, (255, 236, 220), 1 - t)
        r = int(520 * t)
        draw_soft_circle(draw, 540, 520, r, color)

    # Decorative dots / confetti
    confetti = [
        (180, 200, 18, YELLOW),
        (900, 220, 14, MINT),
        (160, 860, 16, VIOLET),
        (920, 840, 20, PINK),
        (240, 320, 10, CORAL),
        (860, 700, 12, YELLOW),
        (100, 540, 8, MINT),
        (980, 500, 9, VIOLET),
    ]
    for x, y, r, c in confetti:
        draw_soft_circle(draw, x, y, r, c)

    # Stars
    draw_star(draw, 200, 700, 28, 12, YELLOW)
    draw_star(draw, 880, 320, 24, 10, CORAL)
    draw_star(draw, 780, 880, 20, 8, VIOLET)

    # Central badge circle
    badge_r = 340
    # Soft shadow
    shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([540 - badge_r + 12, 500 - badge_r + 18, 540 + badge_r + 12, 500 + badge_r + 18], fill=(45, 42, 50, 40))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    img = Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB")
    draw = ImageDraw.Draw(img)

    draw_soft_circle(draw, 540, 500, badge_r, WHITE)
    draw_soft_circle(draw, 540, 500, badge_r, None, outline=CORAL, width=14)
    draw_soft_circle(draw, 540, 500, badge_r - 28, None, outline=YELLOW, width=6)

    # Small smile arc under text area
    draw.arc([400, 620, 680, 760], start=20, end=160, fill=CORAL, width=10)

    # Sparkle eyes (cute dots)
    draw_soft_circle(draw, 420, 380, 16, CORAL)
    draw_soft_circle(draw, 660, 380, 16, CORAL)
    draw_soft_circle(draw, 425, 375, 5, WHITE)
    draw_soft_circle(draw, 665, 375, 5, WHITE)

    # Wordmark
    font_big = load_font(118, bold=True)
    font_small = load_font(36, bold=True)
    text = "CheerToons"
    # Measure
    bbox = draw.textbbox((0, 0), text, font=font_big)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (size - tw) // 2
    ty = 450

    # Soft text shadow
    draw.text((tx + 3, ty + 4), text, font=font_big, fill=(255, 200, 200))
    draw.text((tx, ty), text, font=font_big, fill=CHARCOAL)

    # Accent underline bar
    bar_y = ty + th + 18
    draw.rounded_rectangle([tx + 40, bar_y, tx + tw - 40, bar_y + 10], radius=5, fill=CORAL)

    # Tagline
    tag = "laugh · lift · cheer"
    tb = draw.textbbox((0, 0), tag, font=font_small)
    ttw = tb[2] - tb[0]
    draw.text(((size - ttw) // 2, bar_y + 28), tag, font=font_small, fill=COCOA)

    # Tiny hearts near wordmark
    draw_heart(draw, 300, 480, 36, PINK)
    draw_heart(draw, 780, 480, 36, PINK)

    path = os.path.join(OUT, "logo_1080.png")
    img.save(path, "PNG", optimize=True)
    print(f"Wrote {path} {img.size}")
    return path


def make_banner():
    w, h = 2560, 1440
    img = Image.new("RGB", (w, h), CREAM)
    draw = ImageDraw.Draw(img)

    # Horizontal warm gradient bands
    for y in range(h):
        t = y / h
        if t < 0.45:
            c = lerp(CREAM, (255, 236, 210), t / 0.45)
        else:
            c = lerp((255, 236, 210), (255, 220, 230), (t - 0.45) / 0.55)
        draw.line([(0, y), (w, y)], fill=c)

    # Soft decorative blobs (safe zones: keep center 1546x423 clear-ish for TV)
    blobs = [
        (-80, 200, 280, CORAL + (0,)),  # left
        (w - 200, 150, 320, YELLOW),
        (-50, h - 350, 300, MINT),
        (w - 180, h - 280, 260, VIOLET),
        (200, h - 120, 100, PINK),
        (w - 350, 80, 90, PINK),
    ]
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for x, y, r, color in blobs:
        if len(color) == 3:
            fill = color + (90,)
        else:
            fill = color
        od.ellipse([x, y, x + r * 2, y + r * 2], fill=fill)
    overlay = overlay.filter(ImageFilter.GaussianBlur(40))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img)

    # Confetti / stars away from extreme TV crop edges but fine for desktop
    for cx, cy, ro, ri, col in [
        (220, 320, 36, 16, YELLOW),
        (2400, 400, 40, 18, CORAL),
        (280, 1100, 30, 12, VIOLET),
        (2350, 1050, 34, 14, MINT),
        (400, 200, 22, 9, PINK),
        (2100, 200, 26, 11, YELLOW),
    ]:
        draw_star(draw, cx, cy, ro, ri, col)

    # Center card / wordmark panel (within YouTube safe area ~1546x423 centered)
    card_w, card_h = 1400, 420
    cx, cy = w // 2, h // 2 - 20
    x0, y0 = cx - card_w // 2, cy - card_h // 2
    x1, y1 = cx + card_w // 2, cy + card_h // 2

    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle([x0 + 10, y0 + 14, x1 + 10, y1 + 14], radius=48, fill=(45, 42, 50, 45))
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    img = Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB")
    draw = ImageDraw.Draw(img)

    rounded_rect(draw, [x0, y0, x1, y1], 48, WHITE, outline=CORAL, width=8)
    # Inner yellow trim
    rounded_rect(draw, [x0 + 18, y0 + 18, x1 - 18, y1 - 18], 36, None, outline=YELLOW, width=4)

    font_title = load_font(140, bold=True)
    font_sub = load_font(48, bold=True)
    title = "CheerToons"
    bbox = draw.textbbox((0, 0), title, font=font_title)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = cx - tw // 2
    ty = cy - th // 2 - 40
    draw.text((tx + 3, ty + 4), title, font=font_title, fill=(255, 200, 200))
    draw.text((tx, ty), title, font=font_title, fill=CHARCOAL)

    # Accent bar
    bar_y = ty + th + 16
    draw.rounded_rectangle([cx - 180, bar_y, cx + 180, bar_y + 12], radius=6, fill=CORAL)

    sub = "Funny cartoons  ·  Motivational shorts"
    sb = draw.textbbox((0, 0), sub, font=font_sub)
    stw = sb[2] - sb[0]
    draw.text((cx - stw // 2, bar_y + 28), sub, font=font_sub, fill=COCOA)

    # Side hearts on card
    draw_heart(draw, x0 + 80, cy, 48, PINK)
    draw_heart(draw, x1 - 80, cy, 48, PINK)

    # Small smile under wordmark area already covered; add corner smile marks outside card
    draw.arc([180, 700, 320, 820], start=20, end=160, fill=CORAL, width=8)
    draw.arc([w - 320, 700, w - 180, 820], start=20, end=160, fill=MINT, width=8)

    path = os.path.join(OUT, "banner_2560x1440.png")
    img.save(path, "PNG", optimize=True)
    print(f"Wrote {path} {img.size}")
    return path


if __name__ == "__main__":
    make_logo()
    make_banner()
    print("Done.")
