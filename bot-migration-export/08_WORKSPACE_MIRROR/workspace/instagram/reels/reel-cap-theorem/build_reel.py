#!/usr/bin/env python3
"""CAP theorem in plain terms — Day5 slot6 @bytecodemedia
Sparse text ONLY. No karaoke. AndrewNeural ~-8%. Theme from pick_next_theme (deep_rose committed).
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, "/workspace/instagram/pipeline")
from palettes import get_theme, theme_constants  # noqa: E402
from thumbnail import make_cover  # noqa: E402

ROOT = Path("/workspace/instagram/reels/reel-cap-theorem")
FRAMES = ROOT / "frames"
OUT = ROOT / "out"
AUDIO_RAW = ROOT / "audio/voice.mp3"
AUDIO_PAD = ROOT / "audio/voice_pad.mp3"
ASSETS = ROOT / "assets"
ICON_DIR = Path("/workspace/instagram/assets/icons")

W, H = 1080, 1920
FPS = 30
SAFE_TOP = 320
SAFE_BOTTOM = 420
SAFE_X = 80

# pick_next_theme(commit=True) already ran → deep_rose
THEME = get_theme("deep_rose")
_TC = theme_constants(THEME)
THEME_ID = _TC["THEME_ID"]
BG = _TC["BG"]
CARD = _TC["CARD"]
ACCENT = _TC["ACCENT"]
MUTED = _TC["MUTED"]
DIM = _TC["DIM"]
WHITE = _TC["WHITE"]
ACCENT_HEX = _TC["ACCENT_HEX"]

GOLD = (255, 196, 90)
SOFT = tuple(min(255, c + 40) for c in ACCENT)
GREEN = (80, 220, 160)
PURPLE = (180, 140, 255)
ORANGE = (255, 160, 90)
RED = (255, 120, 120)
CYAN = (80, 210, 230)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 1.20

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.050-7.975 hook | 7.975-10.434 name
# 10.434-18.070 learn | 18.070-35.747 what
# 35.747-54.687 how | 54.687-62.078 takeaway | 62.078-66.970 cta


def font(size: int, weight: int = 700):
    path = MONTE if weight >= 800 else (MONTE_B if weight >= 700 else (BARLOW if weight >= 600 else BARLOW_SB))
    try:
        return ImageFont.truetype(path, size=size)
    except Exception:
        return ImageFont.load_default()


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 3 * t * t - 2 * t * t * t


def ts(draw, text, f):
    bb = draw.textbbox((0, 0), text, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def rr(draw, xy, r, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def draw_bg(img: Image.Image, t: float = 0.0):
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, H], fill=BG)
    for i in range(200):
        a = int(18 * (1 - i / 200))
        c = (
            min(255, BG[0] + a // 6),
            min(255, BG[1] + a // 4),
            min(255, BG[2] + a),
        )
        draw.line([(0, i), (W, i)], fill=c)
    drift = int((t * 18) % 90)
    dot = tuple(min(255, c + 12) for c in BG)
    for gx in range(80 - drift, W, 90):
        for gy in range(SAFE_TOP + 40, H - SAFE_BOTTOM, 90):
            draw.point((gx, gy), fill=dot)


def draw_badge(draw, label="SYSTEM · CAP"):
    f = font(28, 700)
    tw, th = ts(draw, label, f)
    x, y = SAFE_X, SAFE_TOP
    pad_x, pad_y = 22, 12
    rr(draw, [x, y, x + tw + pad_x * 2, y + th + pad_y * 2], r=16, fill=CARD, outline=ACCENT, width=2)
    draw.text((x + pad_x, y + pad_y - 2), label, font=f, fill=ACCENT)


def sparse_term(draw, term: str, y: int | None = None, color=None):
    color = color or ACCENT
    size = 42 if len(term) > 18 else (48 if len(term) > 14 else (52 if len(term) > 12 else 58))
    f = font(size, 800)
    tw, th = ts(draw, term, f)
    yy = y if y is not None else (H - SAFE_BOTTOM - 110)
    pad_x, pad_y = 30, 14
    x0 = (W - tw) // 2 - pad_x
    y0 = yy - pad_y
    rr(draw, [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], r=22, fill=CARD, outline=color, width=2)
    draw.text(((W - tw) // 2, yy), term, font=f, fill=color)


_ICON_CACHE: dict[tuple[str, int], Image.Image] = {}


def load_svg_icon(name: str, size: int) -> Image.Image:
    path = ASSETS / name
    if not path.exists():
        path = ICON_DIR / name
    if not path.exists() and not name.endswith(".svg"):
        for cand in (
            ASSETS / f"{name}.svg",
            ICON_DIR / f"{name}.svg",
            ICON_DIR / f"lucide-{name}.svg",
            ASSETS / f"lucide-{name}.svg",
        ):
            if cand.exists():
                path = cand
                break
    raw = path.read_text(encoding="utf-8", errors="ignore")
    if "currentColor" in raw or "lucide" in str(path):
        hexcol = f"#{ACCENT_HEX}"
        raw = raw.replace("currentColor", hexcol)
        tinted = ASSETS / f"_tint_{Path(name).name}"
        tinted.write_text(raw, encoding="utf-8")
        path = tinted
    png = cairosvg.svg2png(url=str(path), output_width=size, output_height=size)
    return Image.open(BytesIO(png)).convert("RGBA")


def icon(name: str, size: int) -> Image.Image:
    key = (name, size)
    if key not in _ICON_CACHE:
        _ICON_CACHE[key] = load_svg_icon(name, size)
    return _ICON_CACHE[key]


def paste_icon(img: Image.Image, name: str, xy: tuple[int, int], size: int, alpha: float = 1.0):
    im = icon(name, size)
    if alpha < 0.99:
        im = im.copy()
        a = im.split()[-1].point(lambda p: int(p * alpha))
        im.putalpha(a)
    img.paste(im, xy, im)


def chip(draw, text, cx, cy, color, progress=1.0):
    p = ease_out(progress)
    if p <= 0:
        return
    f = font(26, 700)
    tw, th = ts(draw, text, f)
    oy = int((1 - p) * 20)
    pad_x, pad_y = 22, 12
    rr(
        draw,
        [cx - tw // 2 - pad_x, cy - pad_y + oy, cx + tw // 2 + pad_x, cy + th + pad_y + oy],
        r=14,
        fill=CARD,
        outline=color,
        width=2,
    )
    draw.text((cx - tw // 2, cy + oy), text, font=f, fill=color)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 10.434:
        return "hook"
    if v < 18.070:
        return "learn"
    if v < 35.747:
        return "what"
    if v < 54.687:
        return "how"
    if v < 62.078:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_cap_triangle(draw, cx, cy, size, highlight=None, progress=1.0):
    """Simple CAP triangle with C / A / P labels. highlight in {'C','A','P',None}."""
    p = ease_out(progress)
    if p <= 0:
        return
    # equilateral-ish triangle pointing up
    top = (cx, cy - int(size * 0.55))
    left = (cx - int(size * 0.55), cy + int(size * 0.45))
    right = (cx + int(size * 0.55), cy + int(size * 0.45))
    # fade-in via thinner then full
    w = 3 if p > 0.5 else 2
    col = ACCENT
    draw.line([top, left, right, top], fill=col, width=w)
    # vertex chips
    labels = [("C", top, RED if highlight == "C" else WHITE),
              ("A", left, GREEN if highlight == "A" else WHITE),
              ("P", right, ORANGE if highlight == "P" else WHITE)]
    f = font(36, 800)
    for lab, (x, y), c in labels:
        tw, th = ts(draw, lab, f)
        rr(draw, [x - tw // 2 - 16, y - th // 2 - 10, x + tw // 2 + 16, y + th // 2 + 10],
           r=14, fill=CARD, outline=c, width=2)
        draw.text((x - tw // 2, y - th // 2 - 2), lab, font=f, fill=c)


def draw_two_nodes(draw, img, linked: bool, pulse: float = 0.0, label_l="NODE A", label_r="NODE B"):
    """Two server nodes with optional broken link."""
    ny = 620
    nx1, nx2 = 220, 860
    box = 160
    for nx, lab in ((nx1, label_l), (nx2, label_r)):
        rr(draw, [nx - box // 2, ny - box // 2, nx + box // 2, ny + box // 2],
           r=22, fill=CARD, outline=ACCENT, width=3)
        paste_icon(img, "server.svg", (nx - 40, ny - 50), 80, alpha=1.0)
        draw = ImageDraw.Draw(img)
        f = font(24, 700)
        tw, _ = ts(draw, lab, f)
        draw.text((nx - tw // 2, ny + box // 2 + 18), lab, font=f, fill=WHITE)

    # link
    y_link = ny
    if linked:
        # solid link with pulse dots
        draw.line([(nx1 + box // 2 + 8, y_link), (nx2 - box // 2 - 8, y_link)], fill=GREEN, width=5)
        # traveling pulse
        span = (nx2 - box // 2 - 8) - (nx1 + box // 2 + 8)
        px = nx1 + box // 2 + 8 + int((pulse % 1.0) * span)
        draw.ellipse([px - 10, y_link - 10, px + 10, y_link + 10], fill=ACCENT)
        chip(draw, "LINKED", W // 2, ny + 160, GREEN, 1.0)
    else:
        # broken link — gap in middle with X
        mid = W // 2
        draw.line([(nx1 + box // 2 + 8, y_link), (mid - 40, y_link)], fill=RED, width=5)
        draw.line([(mid + 40, y_link), (nx2 - box // 2 - 8, y_link)], fill=RED, width=5)
        # X mark
        draw.line([(mid - 22, y_link - 22), (mid + 22, y_link + 22)], fill=RED, width=6)
        draw.line([(mid - 22, y_link + 22), (mid + 22, y_link - 22)], fill=RED, width=6)
        chip(draw, "PARTITION", W // 2, ny + 160, RED, 1.0)
    return draw


def draw_what_sequence(draw, img: Image.Image, local_t: float):
    """what: intro nodes → C → A → P → networks force P."""
    # local relative to what start (voice 18.070)
    # 0-3.315 intro | 3.315-7.106 C | 7.106-10.734 A | 10.734-14.633 P | 14.633+ networks
    if local_t < 3.315:
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 28)
        paste_icon(img, "network.svg", ((W - 120) // 2, 520 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(30, 600)
        a = "MULTIPLE NODES"
        b = "distributed system"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 700 + oy), a, font=f1, fill=ACCENT)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 780 + oy), b, font=f2, fill=WHITE)
        if local_t > 1.4:
            chip(draw, "ONE SYSTEM · MANY NODES", W // 2, 1000, GOLD, min(1, (local_t - 1.4) / 0.3))
    elif local_t < 7.106:
        lt = local_t - 3.315
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 22)
        rr(draw, [90, 520 + oy, W - 90, 900 + oy], r=22, fill=CARD, outline=RED, width=3)
        f1 = font(56, 800)
        f2 = font(32, 600)
        draw.text((130, 560 + oy), "C · CONSISTENCY", font=f1, fill=RED)
        draw.text((130, 680 + oy), "every read sees", font=f2, fill=WHITE)
        draw.text((130, 740 + oy), "the latest write", font=f2, fill=MUTED)
        chip(draw, "SAME ANSWER EVERYWHERE", W // 2, 1020 + oy, RED, min(1, max(0, lt - 1.0) / 0.3))
        draw_cap_triangle(draw, W // 2, 1180, 160, highlight="C", progress=p)
    elif local_t < 10.734:
        lt = local_t - 7.106
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 22)
        rr(draw, [90, 520 + oy, W - 90, 900 + oy], r=22, fill=CARD, outline=GREEN, width=3)
        f1 = font(56, 800)
        f2 = font(32, 600)
        draw.text((130, 560 + oy), "A · AVAILABILITY", font=f1, fill=GREEN)
        draw.text((130, 680 + oy), "every request gets", font=f2, fill=WHITE)
        draw.text((130, 740 + oy), "a response", font=f2, fill=MUTED)
        chip(draw, "ALWAYS ANSWERS", W // 2, 1020 + oy, GREEN, min(1, max(0, lt - 1.0) / 0.3))
        draw_cap_triangle(draw, W // 2, 1180, 160, highlight="A", progress=p)
    elif local_t < 14.633:
        lt = local_t - 10.734
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 22)
        rr(draw, [90, 520 + oy, W - 90, 900 + oy], r=22, fill=CARD, outline=ORANGE, width=3)
        f1 = font(48, 800)
        f2 = font(30, 600)
        draw.text((130, 555 + oy), "P · PARTITION TOLERANCE", font=f1, fill=ORANGE)
        draw.text((130, 670 + oy), "keep working when", font=f2, fill=WHITE)
        draw.text((130, 730 + oy), "nodes cannot talk", font=f2, fill=MUTED)
        chip(draw, "SURVIVE THE SPLIT", W // 2, 1020 + oy, ORANGE, min(1, max(0, lt - 1.0) / 0.3))
        draw_cap_triangle(draw, W // 2, 1180, 160, highlight="P", progress=p)
    else:
        lt = local_t - 14.633
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 22)
        paste_icon(img, "ban.svg", ((W - 100) // 2, 540 + oy), 100, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(42, 800)
        f2 = font(34, 700)
        a = "NETWORKS WILL"
        b = "PARTITION"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 700 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 780 + oy), b, font=f2, fill=RED)
        chip(draw, "P IS NOT OPTIONAL", W // 2, 1000 + oy, ORANGE, min(1, max(0, lt - 0.8) / 0.3))
        draw_cap_triangle(draw, W // 2, 1200, 150, highlight="P", progress=p)
    return draw


def draw_how_sequence(draw, img: Image.Image, local_t: float):
    """how: two nodes → partition → CP → AP → no C+A."""
    # local relative to how start (voice 35.747)
    # 0-1.780 two nodes | 1.780-4.185 partition | 4.185-9.891 CP
    # 9.891-15.516 AP | 15.516+ no CA
    if local_t < 1.780:
        p = ease_out(min(1, local_t / 0.35))
        draw_two_nodes(draw, img, linked=True, pulse=local_t * 0.6)
        draw = ImageDraw.Draw(img)
        sparse_term(draw, "TWO NODES", y=SAFE_TOP + 110, color=ACCENT)
    elif local_t < 4.185:
        lt = local_t - 1.780
        draw_two_nodes(draw, img, linked=False)
        draw = ImageDraw.Draw(img)
        if lt > 0.4:
            chip(draw, "LINK BREAKS", W // 2, 980, RED, min(1, (lt - 0.4) / 0.3))
    elif local_t < 9.891:
        lt = local_t - 4.185
        # CP choice card + nodes faded broken
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 20)
        # small nodes on top
        for nx, lab in ((280, "A"), (800, "B")):
            rr(draw, [nx - 50, 500 + oy, nx + 50, 600 + oy], r=14, fill=CARD, outline=DIM, width=2)
            f = font(28, 800)
            tw, _ = ts(draw, lab, f)
            draw.text((nx - tw // 2, 530 + oy), lab, font=f, fill=MUTED)
        mid = W // 2
        draw.line([(330, 550 + oy), (mid - 30, 550 + oy)], fill=RED, width=3)
        draw.line([(mid + 30, 550 + oy), (750, 550 + oy)], fill=RED, width=3)
        # CP card
        rr(draw, [70, 660 + oy, W - 70, 1080 + oy], r=24, fill=CARD, outline=RED, width=3)
        f1 = font(56, 800)
        f2 = font(30, 600)
        draw.text((120, 700 + oy), "CP CHOICE", font=f1, fill=RED)
        draw.text((120, 800 + oy), "block disagreeing writes", font=f2, fill=WHITE)
        draw.text((120, 860 + oy), "stay consistent", font=f2, fill=GREEN)
        draw.text((120, 920 + oy), "lose availability", font=f2, fill=ORANGE)
        if lt > 2.0:
            chip(draw, "SOME CLIENTS BLOCKED", W // 2, 1160 + oy, RED, min(1, (lt - 2.0) / 0.3))
    elif local_t < 15.516:
        lt = local_t - 9.891
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 20)
        for nx, lab, ans in ((280, "A", "v1"), (800, "B", "v2")):
            rr(draw, [nx - 70, 500 + oy, nx + 70, 640 + oy], r=16, fill=CARD, outline=GREEN, width=3)
            f = font(28, 800)
            tw, _ = ts(draw, lab, f)
            draw.text((nx - tw // 2, 520 + oy), lab, font=f, fill=WHITE)
            f2 = font(26, 700)
            tw, _ = ts(draw, ans, f2)
            draw.text((nx - tw // 2, 580 + oy), ans, font=f2, fill=GOLD)
        mid = W // 2
        draw.line([(350, 570 + oy), (mid - 30, 570 + oy)], fill=RED, width=3)
        draw.line([(mid + 30, 570 + oy), (730, 570 + oy)], fill=RED, width=3)
        rr(draw, [70, 700 + oy, W - 70, 1120 + oy], r=24, fill=CARD, outline=GREEN, width=3)
        f1 = font(56, 800)
        f2 = font(30, 600)
        draw.text((120, 740 + oy), "AP CHOICE", font=f1, fill=GREEN)
        draw.text((120, 840 + oy), "keep answering both sides", font=f2, fill=WHITE)
        draw.text((120, 900 + oy), "stay available", font=f2, fill=GREEN)
        draw.text((120, 960 + oy), "reads may disagree", font=f2, fill=ORANGE)
        if lt > 2.0:
            chip(draw, "HEAL LATER", W // 2, 1200 + oy, GOLD, min(1, (lt - 2.0) / 0.3))
    else:
        lt = local_t - 15.516
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 24)
        paste_icon(img, "circle-x.svg", ((W - 110) // 2, 540 + oy), 110, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(36, 700)
        a = "NO C + A"
        b = "across a real partition"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 720 + oy), a, font=f1, fill=RED)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 810 + oy), b, font=f2, fill=WHITE)
        # CP vs AP chips
        chip(draw, "CP  or  AP", W // 2, 1000 + oy, ACCENT, min(1, max(0, lt - 0.6) / 0.3))
        chip(draw, "PICK ONE ON PURPOSE", W // 2, 1120 + oy, GOLD, min(1, max(0, lt - 1.4) / 0.3))
    return draw


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "SYSTEM · CAP")
        v = t - LEAD
        show_name = v >= 7.975
        if not show_name:
            sparse_term(draw, "CAP THEOREM", y=SAFE_TOP + 110, color=ORANGE)
            p = ease_out(min(1.0, local_t / 0.35))
            oy = int((1 - p) * 40)
            paste_icon(img, "network.svg", ((W - 130) // 2, 520 + oy // 2), 130, alpha=min(1, max(0.01, local_t / 0.4)))
            draw = ImageDraw.Draw(img)
            lines = [
                ("Three letters.", WHITE, 40),
                ("What do you give up", ORANGE, 38),
                ("when the network splits?", ACCENT, 36),
            ]
            y = 720 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if local_t > 3.5:
                chip(draw, "MEMORIZED ≠ UNDERSTOOD", W // 2, 1100, RED, min(1, (local_t - 3.5) / 0.3))
        else:
            sparse_term(draw, "CAP EXPLAINED", y=SAFE_TOP + 110, color=ACCENT)
            p = ease_out(min(1.0, (v - 7.975) / 0.35))
            oy = int((1 - p) * 30)
            paste_icon(img, "git-branch.svg", ((W - 120) // 2, 540 + oy), 120, alpha=max(0.01, p))
            draw = ImageDraw.Draw(img)
            lines = [
                ("CAP theorem", WHITE, 48),
                ("in plain terms", GOLD, 40),
            ]
            y = 720 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if v > 9.2:
                chip(draw, "C · A · P", W // 2, 1100, ACCENT, min(1, (v - 9.2) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "SYSTEM · CAP")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHAT", "C · A · P mean", ORANGE),
            (1.6, "HOW", "only two when split", GREEN),
        ]
        yy = 580
        for start, lab, sub, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 170], r=22, fill=CARD, outline=col, width=3)
            f1 = font(48, 800)
            f2 = font(32, 600)
            draw.text((130, yy + soy + 40), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 70), sub, font=f2, fill=WHITE)
            yy += 200
        paste_icon(img, "network.svg", ((W - 80) // 2, 1080), 80, alpha=min(1, max(0.01, local_t / 0.5)))
        if local_t > 4.0:
            chip(draw, "KEEP TWO · DROP ONE", W // 2, 1220, GOLD, min(1, (local_t - 4.0) / 0.3))

    elif scene == "what":
        draw_badge(draw, "SYSTEM · CAP")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=GREEN)
        draw_what_sequence(draw, img, local_t)

    elif scene == "how":
        draw_badge(draw, "SYSTEM · CAP")
        if local_t >= 1.780:  # after two-nodes intro, keep HOW label
            sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)
        draw_how_sequence(draw, img, local_t)

    elif scene == "takeaway":
        draw_badge(draw, "SYSTEM · CAP")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "NETWORK SPLITS", "pick on purpose", ORANGE),
            (1.6, "CP", "consistent · some fail", RED),
            (3.2, "AP", "available · may disagree", GREEN),
        ]
        yy = 540
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 140], r=22, fill=CARD, outline=col, width=3)
            f1 = font(34, 800)
            f2 = font(26, 600)
            draw.text((130, yy + soy + 35), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 50), sub, font=f2, fill=WHITE)
            yy += 160
        if local_t > 4.5:
            chip(draw, "DON'T PRETEND YOU KEEP BOTH", W // 2, 1120, RED, min(1, (local_t - 4.5) / 0.3))

    elif scene == "cta":
        draw_badge(draw, "SYSTEM · CAP")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "sparkles.svg", ((W - 120) // 2, 560 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(42, 800)
        f2 = font(38, 800)
        a = "Follow Bytecodemedia"
        b = "backend + system design"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 740 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 820 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 960 + oy), hndl, font=f3, fill=SOFT)
        chip(draw, "MORE DEEP-DIVES", W // 2, 1100 + oy, GOLD, min(1, max(0, local_t - 1.0) / 0.3))

    elif scene == "logo":
        card_w, card_h = 740, 360
        cx, cy = W // 2, H // 2 - 40
        s = 0.92 + 0.08 * ease_out(min(1, local_t / 0.45))
        cw, ch = int(card_w * s), int(card_h * s)
        x0, y0 = cx - cw // 2, cy - ch // 2
        rr(draw, [x0, y0, x0 + cw, y0 + ch], r=28, fill=CARD, outline=ACCENT, width=3)
        f1 = font(64, 800)
        f2 = font(64, 800)
        f3 = font(36, 600)
        f4 = font(28, 500)
        draw.text((x0 + 70, y0 + 55), "bytecode", font=f1, fill=WHITE)
        draw.text((x0 + 70, y0 + 125), "media", font=f2, fill=ACCENT)
        draw.text((x0 + 70, y0 + 215), "@bytecodemedia", font=f3, fill=SOFT)
        draw.text((x0 + 70, y0 + 275), "backend · AI · engineering", font=f4, fill=MUTED)


def pad_audio(voice_dur: float) -> float:
    silence_lead = ROOT / "audio/silence_lead.mp3"
    silence_tail = ROOT / "audio/silence_tail.mp3"
    subprocess.check_call(
        [
            "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
            "-t", str(LEAD), "-q:a", "9", "-acodec", "libmp3lame", str(silence_lead),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    subprocess.check_call(
        [
            "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
            "-t", str(LOGO_DUR), "-q:a", "9", "-acodec", "libmp3lame", str(silence_tail),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    voice_norm = ROOT / "audio/voice_norm.mp3"
    subprocess.check_call(
        [
            "ffmpeg", "-y", "-i", str(AUDIO_RAW),
            "-ar", "24000", "-ac", "1", "-q:a", "4", str(voice_norm),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    lst = ROOT / "audio/concat.txt"
    lst.write_text(f"file '{silence_lead}'\nfile '{voice_norm}'\nfile '{silence_tail}'\n")
    subprocess.check_call(
        [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
            "-c", "copy", str(AUDIO_PAD),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    probe = subprocess.check_output(
        [
            "ffprobe", "-v", "quiet", "-show_entries", "format=duration",
            "-of", "default=nk=1:nw=1", str(AUDIO_PAD),
        ],
        text=True,
    ).strip()
    return float(probe)


def build_frames(duration: float, voice_dur: float):
    FRAMES.mkdir(parents=True, exist_ok=True)
    for p in FRAMES.glob("f_*.png"):
        p.unlink()
    n = int(math.ceil(duration * FPS))
    last_scene = None
    scene_start = 0.0
    for i in range(n):
        t = i / FPS
        scene = scene_at(t, voice_dur)
        if scene != last_scene:
            scene_start = t
            last_scene = scene
        local_t = t - scene_start

        img = Image.new("RGB", (W, H), BG)
        draw_bg(img, t)
        draw = ImageDraw.Draw(img)
        render_scene(draw, img, t, scene, local_t, voice_dur)

        path = FRAMES / f"f_{i:05d}.png"
        img.save(path, "PNG", optimize=True)
        if i % 60 == 0:
            print(f"frame {i}/{n} t={t:.1f}s scene={scene}", flush=True)
    print(f"done {n} frames theme={THEME_ID}", flush=True)
    return n


def build_cover():
    OUT.mkdir(parents=True, exist_ok=True)
    path = make_cover(
        title="CAP Theorem",
        topic_key="cap",
        out_path=OUT / "cover.png",
        subline="C · A · P Explained",
        theme=THEME,
    )
    (OUT / "theme.json").write_text(
        json.dumps({"id": THEME_ID, "label": THEME.get("label"), "accent_hex": ACCENT_HEX}, indent=2) + "\n"
    )
    print("cover", path, "theme", THEME_ID)
    return path


def assemble():
    OUT.mkdir(parents=True, exist_ok=True)
    out_mp4 = OUT / "reel.mp4"
    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(FPS),
        "-i", str(FRAMES / "f_%05d.png"),
        "-i", str(AUDIO_PAD),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-profile:v", "high",
        "-crf", "18",
        "-r", str(FPS),
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    print("ffmpeg assemble...", flush=True)
    subprocess.check_call(cmd)
    named = OUT / "CAP-THEOREM.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (ROOT / "caption.txt").read_text(encoding="utf-8")
    if not text.endswith("\n"):
        text += "\n"
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    print("caption", path)
    return path


def write_publish_docs(duration: float):
    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    base = "/workspace/instagram/reels/reel-cap-theorem/out"
    publish = (
        f"# CAP Theorem — NOT_PUBLISHED (2026-09-24 23:00 PKT)\n"
        f"\n"
        f"- Topic: CAP theorem in plain terms (Day5 slot6)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption: `{base}/caption.txt`\n"
        f"- Status: NOT_PUBLISHED — awaiting computerUse dual IG+FB publish\n"
        f"- Tags: #systemdesign #backend #distributedystems #softwareengineer #captheorem\n"
        f"- QA: sparse labels only; no karaoke; safe zones respected; cover via make_cover (network SVG)\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish CAP Theorem Reel (23:00 PKT Sep 24, 2026)\n"
        "\n"
        "## Goal\n"
        "Publish ONE Reel to BOTH Instagram @bytecodemedia AND Facebook Page Bytecodemedia.\n"
        "Same video + same cover.png file + same caption on both. Return both public URLs.\n"
        "\n"
        "## Assets (absolute paths on the box)\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover (MUST use this exact file on BOTH platforms): `{base}/cover.png`\n"
        f"- Caption file: `{base}/caption.txt`\n"
        "\n"
        "## Caption (paste exactly)\n"
        f"{caption}"
        "\n"
        "## Instagram steps (outcome)\n"
        "1. Open https://www.instagram.com/ as @bytecodemedia (already logged in if cookies present).\n"
        f"2. Create a new Reel; upload `{base}/reel.mp4`.\n"
        f"3. Set custom cover/thumbnail to `{base}/cover.png` (not a random frame).\n"
        "4. Paste the caption above exactly.\n"
        "5. Publish / Share.\n"
        "6. Capture the public Reel/post URL (profile → latest Reel or share sheet).\n"
        "7. Browser hygiene: close extra Instagram tabs — keep at most one IG tab.\n"
        "\n"
        "## Facebook steps (outcome)\n"
        "1. Open https://www.facebook.com/profile.php?id=61594163806336 as Page Bytecodemedia.\n"
        f"2. Page → Reel → Create reel → Add video: same `{base}/reel.mp4`.\n"
        f"3. Set cover/thumbnail to the EXACT same `{base}/cover.png`.\n"
        "4. Paste the same caption.\n"
        "5. Publish as the Page.\n"
        "6. Capture the public Facebook Reel URL.\n"
        "\n"
        "## Constraints\n"
        "- Only one computerUse at a time (you are that one).\n"
        "- If login / 2FA / captcha blocks, STOP and report clearly what the user must do (request_box_help). Do not invent success URLs.\n"
        "- Do not post IG-only.\n"
        "- Confirm in your final report that the same cover.png file path was used on both platforms.\n"
        "\n"
        "## Success report back\n"
        "1. Instagram public URL\n"
        "2. Facebook Reel public URL\n"
        "3. Confirm same cover file used on both\n"
        "4. Any blockers\n"
    )
    (OUT / "COMPUTERUSE_PUBLISH_PROMPT.md").write_text(prompt, encoding="utf-8")
    print("publish docs written")


if __name__ == "__main__":
    print("THEME", THEME_ID, THEME.get("label"), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "theme.json").write_text(
        json.dumps({"id": THEME_ID, "label": THEME.get("label"), "accent_hex": ACCENT_HEX}, indent=2) + "\n"
    )
    voice_dur = float(
        subprocess.check_output(
            [
                "ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                "-of", "default=nk=1:nw=1", str(AUDIO_RAW),
            ],
            text=True,
        ).strip()
    )
    print("voice_dur", voice_dur)
    total = pad_audio(voice_dur)
    print("total_dur", total)
    n = build_frames(total, voice_dur)
    build_cover()
    write_caption()
    assemble()
    dur = float(
        subprocess.check_output(
            [
                "ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                "-of", "default=nk=1:nw=1", str(OUT / "reel.mp4"),
            ],
            text=True,
        ).strip()
    )
    write_publish_docs(dur)
    qa = OUT / "qa"
    qa.mkdir(parents=True, exist_ok=True)
    samples = {
        "hook": int((LEAD + 2) * FPS),
        "hook_name": int((LEAD + 8.5) * FPS),
        "learn": int((LEAD + 14) * FPS),
        "what_nodes": int((LEAD + 19) * FPS),
        "what_c": int((LEAD + 23) * FPS),
        "what_a": int((LEAD + 27) * FPS),
        "what_p": int((LEAD + 31) * FPS),
        "what_force": int((LEAD + 34) * FPS),
        "how_nodes": int((LEAD + 36.5) * FPS),
        "how_partition": int((LEAD + 38.5) * FPS),
        "how_cp": int((LEAD + 42) * FPS),
        "how_ap": int((LEAD + 48) * FPS),
        "how_no_ca": int((LEAD + 53) * FPS),
        "takeaway": int((LEAD + 57) * FPS),
        "cta": int((LEAD + 64) * FPS),
        "logo": max(0, int(dur * FPS) - 10),
    }
    for name, idx in samples.items():
        src = FRAMES / f"f_{idx:05d}.png"
        if src.exists():
            shutil.copy(src, qa / f"{name}.png")
    shutil.copy(OUT / "cover.png", qa / "cover.png")
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "CAP-THEOREM.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "theme.json",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
