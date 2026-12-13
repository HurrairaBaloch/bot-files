#!/usr/bin/env python3
"""Pagination done right — cursor vs offset. @bytecodemedia
Sparse text ONLY: PAGINATION / CURSOR VS OFFSET / OFFSET / FAILURE /
CURSOR / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+cyan.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-pagination-cursor-vs-offset")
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

BG = (0x0B, 0x12, 0x20)
ACCENT = (0x22, 0xD3, 0xEE)
WHITE = (245, 248, 255)
MUTED = (140, 160, 180)
DIM = (90, 110, 130)
CARD = (14, 22, 38)
GOLD = (255, 196, 90)
SOFT = (160, 220, 235)
GREEN = (80, 220, 160)
ORANGE = (255, 160, 90)
RED = (255, 120, 120)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.050-5.095 hook | 5.095-8.627 name | 8.627-13.872 learn
# 13.872-19.578 offset | 19.578-26.847 fail | 26.847-36.059 cursor
# 36.059-42.812 takeaway | 42.812-46.644 cta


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
        c = (BG[0], BG[1] + a // 4, BG[2] + a)
        draw.line([(0, i), (W, i)], fill=c)
    drift = int((t * 18) % 90)
    for gx in range(80 - drift, W, 90):
        for gy in range(SAFE_TOP + 40, H - SAFE_BOTTOM, 90):
            draw.point((gx, gy), fill=(18, 28, 42))


def draw_badge(draw, label="PAGINATION"):
    f = font(28, 700)
    tw, th = ts(draw, label, f)
    x, y = SAFE_X, SAFE_TOP
    pad_x, pad_y = 22, 12
    rr(draw, [x, y, x + tw + pad_x * 2, y + th + pad_y * 2], r=16, fill=CARD, outline=ACCENT, width=2)
    draw.text((x + pad_x, y + pad_y - 2), label, font=f, fill=ACCENT)


def sparse_term(draw, term: str, y: int | None = None, color=ACCENT):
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


def code_row(draw, text, y, color=ACCENT, progress=1.0, highlight=False):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 18)
    f = font(32, 700)
    tw, th = ts(draw, text, f)
    pad_x, pad_y = 28, 16
    x0 = (W - tw) // 2 - pad_x
    y0 = y + oy
    outline = GOLD if highlight else color
    rr(draw, [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], r=18, fill=CARD, outline=outline, width=3)
    draw.text(((W - tw) // 2, y0 + pad_y), text, font=f, fill=outline)


def draw_row_list(draw, items, y0, highlight_range=None, insert_at=None, insert_label=None, local_t=0.0):
    """Vertical list of id chips. highlight_range=(start,end) inclusive indices for page window.
    insert_at: index where a new row slides in (animated)."""
    row_h = 78
    gap = 10
    shown = list(items)
    insert_progress = 0.0
    if insert_at is not None and insert_label is not None:
        insert_progress = ease_out(max(0, min(1, (local_t - 0.8) / 0.55)))
        if insert_progress > 0:
            shown = shown[:insert_at] + [(insert_label, RED)] + shown[insert_at:]

    for i, (lab, col) in enumerate(shown):
        sp = ease_out(max(0, min(1, (local_t - i * 0.08) / 0.28)))
        if sp <= 0:
            continue
        soy = int((1 - sp) * 16)
        # Extra gap animation for insert
        extra = 0
        if insert_at is not None and i > insert_at:
            extra = int(insert_progress * (row_h + gap) * 0)  # already in list
        if insert_at is not None and i == insert_at:
            soy += int((1 - insert_progress) * 40)
            if insert_progress <= 0.02:
                continue
        y = y0 + i * (row_h + gap) + soy + extra
        x0, x1 = 140, W - 140
        in_page = highlight_range and highlight_range[0] <= i <= highlight_range[1]
        outline = ACCENT if in_page else (col if col != WHITE else DIM)
        fill = (20, 36, 48) if in_page else CARD
        rr(draw, [x0, y, x1, y + row_h], r=16, fill=fill, outline=outline, width=3 if in_page else 2)
        f = font(34, 800)
        tw, th = ts(draw, lab, f)
        draw.text(((W - tw) // 2, y + (row_h - th) // 2), lab, font=f, fill=col if not in_page else WHITE)
        if in_page:
            # small page marker on left
            draw.ellipse([x0 + 18, y + row_h // 2 - 8, x0 + 34, y + row_h // 2 + 8], fill=ACCENT)


def draw_offset_diagram(draw, local_t):
    """Show page jump: items 1..N with page 3 window highlighted + code."""
    code_row(draw, "?page=3&limit=20", 520, color=ORANGE, progress=min(1, local_t / 0.3))
    code_row(draw, "OFFSET 40  LIMIT 20", 620, color=GOLD, progress=min(1, (local_t - 0.5) / 0.3), highlight=True)

    # Compact id strip showing page jumps
    ids = [f"id {i}" for i in range(1, 9)]
    y0 = 760
    # animate which "page" is lit: pages of 3 for visualization
    page = 2  # page 3 visually (0-index page 2) = ids 7,8 and conceptually more
    # Show 8 items; highlight indices 6,7 as "page 3" slice of size 2 for viz (scaled)
    # Better: show 9 items in 3 pages of 3
    items = [(f"#{i}", WHITE) for i in range(1, 10)]
    # highlight page 3 = indices 6,7,8
    hl = (6, 8)
    for i, (lab, col) in enumerate(items):
        sp = ease_out(max(0, min(1, (local_t - 1.0 - i * 0.06) / 0.25)))
        if sp <= 0:
            continue
        soy = int((1 - sp) * 12)
        col_w = 90
        gap = 12
        total_w = 3 * col_w + 2 * gap
        # 3 columns x 3 rows
        col_i = i % 3
        row_i = i // 3
        bx = (W - total_w) // 2 + col_i * (col_w + gap)
        by = y0 + row_i * (70 + 12) + soy
        in_page = hl[0] <= i <= hl[1]
        outline = ORANGE if in_page else DIM
        fill = (36, 28, 18) if in_page else CARD
        rr(draw, [bx, by, bx + col_w, by + 66], r=12, fill=fill, outline=outline, width=3 if in_page else 2)
        f = font(28, 800)
        tw, th = ts(draw, lab, f)
        draw.text((bx + (col_w - tw) // 2, by + (66 - th) // 2), lab, font=f, fill=ORANGE if in_page else MUTED)

    # page labels
    if local_t > 1.4:
        f = font(24, 700)
        for pi, lab in enumerate(["page 1", "page 2", "page 3"]):
            tw, _ = ts(draw, lab, f)
            x = (W - (3 * 90 + 2 * 12)) // 2 + (pi % 3) * 0  # unused
        # label under page 3 row
        lab = "← page 3 window"
        tw, _ = ts(draw, lab, f)
        draw.text(((W - tw) // 2, y0 + 3 * 82 + 10), lab, font=f, fill=ORANGE)


def draw_fail_diagram(draw, local_t):
    """Insert mid-list: duplicate / skip visualization."""
    # Before / after style
    f = font(30, 800)
    title = "INSERT MID-SCROLL"
    tw, _ = ts(draw, title, f)
    draw.text(((W - tw) // 2, 520), title, font=f, fill=RED)

    # List before insert
    base = [("A", WHITE), ("B", WHITE), ("C", WHITE), ("D", WHITE), ("E", WHITE), ("F", WHITE)]
    # User was on "page 2" looking at C D — then NEW inserts at top → page 2 now shows B C (dupe C)
    y0 = 590
    row_h = 70
    gap = 8
    insert_p = ease_out(max(0, min(1, (local_t - 1.2) / 0.5)))

    shown = list(base)
    if insert_p > 0.05:
        shown = [("NEW", RED)] + base

    # Highlight "what page 2 returns" — originally C,D ; after insert B,C (dup C)
    if insert_p < 0.5:
        hl = {2, 3}  # C D
    else:
        hl = {2, 3}  # after insert: indices shift — B=2? Wait
        # shown: NEW, A, B, C, D, E, F
        # page 2 of size 2 starting at offset 2 = B, C
        hl = {2, 3}

    for i, (lab, col) in enumerate(shown):
        sp = ease_out(max(0, min(1, (local_t - i * 0.07) / 0.25)))
        if lab == "NEW":
            sp = insert_p
        if sp <= 0:
            continue
        soy = int((1 - sp) * 14)
        y = y0 + i * (row_h + gap) + soy
        if lab == "NEW":
            y = y0 + soy  # already at i=0
        x0, x1 = 160, W - 160
        in_hl = i in hl and local_t > 0.6
        outline = RED if lab == "NEW" else (ORANGE if in_hl else DIM)
        fill = (40, 20, 24) if lab == "NEW" else ((36, 28, 18) if in_hl else CARD)
        rr(draw, [x0, y, x1, y + row_h], r=14, fill=fill, outline=outline, width=3 if (in_hl or lab == "NEW") else 2)
        f2 = font(32, 800)
        tw, th = ts(draw, lab, f2)
        draw.text(((W - tw) // 2, y + (row_h - th) // 2), lab, font=f2, fill=col if lab != "NEW" else RED)

    if local_t > 2.2:
        msg = "duplicates / skips"
        f3 = font(36, 800)
        tw, _ = ts(draw, msg, f3)
        draw.text(((W - tw) // 2, y0 + 7 * (row_h + gap) + 20), msg, font=f3, fill=RED)

    if local_t > 4.5:
        chip(draw, "deep OFFSET = slow scan", W // 2, H - SAFE_BOTTOM - 90, ORANGE, min(1, (local_t - 4.5) / 0.3))


def draw_cursor_diagram(draw, local_t):
    """Cursor pointer at last seen id + after= code."""
    code_row(draw, "?after=id_C&limit=20", 520, color=GREEN, progress=min(1, local_t / 0.3))
    code_row(draw, "WHERE id > last_seen", 620, color=ACCENT, progress=min(1, (local_t - 0.45) / 0.3))

    items = [("A", MUTED), ("B", MUTED), ("C", GREEN), ("D", WHITE), ("E", WHITE), ("F", WHITE)]
    y0 = 760
    row_h = 72
    gap = 10
    for i, (lab, col) in enumerate(items):
        sp = ease_out(max(0, min(1, (local_t - 1.0 - i * 0.08) / 0.28)))
        if sp <= 0:
            continue
        soy = int((1 - sp) * 14)
        y = y0 + i * (row_h + gap) + soy
        x0, x1 = 160, W - 160
        is_cursor = lab == "C"
        is_next = lab in ("D", "E", "F")
        outline = GREEN if is_cursor else (ACCENT if is_next else DIM)
        fill = (18, 40, 32) if is_cursor else ((14, 28, 36) if is_next else CARD)
        rr(draw, [x0, y, x1, y + row_h], r=14, fill=fill, outline=outline, width=3 if (is_cursor or is_next) else 2)
        f = font(32, 800)
        tw, th = ts(draw, lab, f)
        draw.text(((W - tw) // 2, y + (row_h - th) // 2), lab, font=f, fill=col)
        if is_cursor and local_t > 1.6:
            # pointer badge
            f2 = font(22, 700)
            tag = "← cursor"
            tw2, th2 = ts(draw, tag, f2)
            draw.text((x1 - tw2 - 24, y + (row_h - th2) // 2), tag, font=f2, fill=GREEN)

    if local_t > 3.5:
        # show NEW insert above cursor — next page still D,E,F (stable)
        chip(draw, "insert above → still stable", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 3.5) / 0.3))


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 5.095:
        return "hook"
    if v < 13.872:
        return "learn"
    if v < 19.578:
        return "offset"
    if v < 26.847:
        return "fail"
    if v < 36.059:
        return "cursor"
    if v < 42.812:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "PAGINATION")
        sparse_term(draw, "CURSOR VS OFFSET", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.1:
            paste_icon(
                img,
                "lucide-layers.tinted.svg",
                ((W - 140) // 2, 560 + oy // 2),
                140,
                alpha=min(1, (local_t - 0.1) / 0.35),
            )
        draw = ImageDraw.Draw(img)
        lines = [
            ("Offset looks fine…", WHITE, 42),
            ("until page 50 breaks", RED, 44),
        ]
        y = 780 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 18
        if local_t > 3.5:
            chip(draw, "duplicates half your feed", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "PAGINATION")
        # Name topic clearly in first moments of this combined name+learn window
        if local_t < 3.6:
            sparse_term(draw, "CURSOR VS OFFSET", y=SAFE_TOP + 110, color=ACCENT)
        else:
            sparse_term(draw, "WHAT YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        if local_t < 3.6:
            # Title beat
            f1 = font(48, 800)
            a = "Pagination done right"
            tw, th = ts(draw, a, f1)
            draw.text(((W - tw) // 2, 620 + oy), a, font=f1, fill=WHITE)
            f2 = font(40, 700)
            b = "cursor  vs  offset"
            tw, _ = ts(draw, b, f2)
            draw.text(((W - tw) // 2, 720 + oy), b, font=f2, fill=ACCENT)
            paste_icon(img, "lucide-layers.tinted.svg", ((W - 100) // 2, 820 + oy), 100, alpha=p)
        else:
            items = [
                (0.0, "OFFSET", "page + LIMIT — simple", ORANGE),
                (0.8, "FAILURE", "inserts → dupes / skips", RED),
                (1.6, "CURSOR", "stable · feed-ready", GREEN),
            ]
            yy = 560 + oy
            lt = local_t - 3.6
            for start, lab, sub, col in items:
                sp = ease_out(max(0, min(1, (lt - start) / 0.35)))
                if sp <= 0:
                    continue
                soy = int((1 - sp) * 22)
                rr(draw, [90, yy + soy, W - 90, yy + soy + 140], r=22, fill=CARD, outline=col, width=3)
                f = font(40, 800)
                f2 = font(28, 600)
                draw.text((130, yy + soy + 28), lab, font=f, fill=col)
                draw.text((130, yy + soy + 82), sub, font=f2, fill=WHITE)
                yy += 160

    elif scene == "offset":
        draw_badge(draw, "PAGINATION")
        sparse_term(draw, "OFFSET", y=SAFE_TOP + 110, color=ORANGE)
        draw_offset_diagram(draw, local_t)
        chip(draw, "simple page math", W // 2, H - SAFE_BOTTOM - 90, ORANGE, min(1, local_t / 0.3))

    elif scene == "fail":
        draw_badge(draw, "PAGINATION")
        sparse_term(draw, "FAILURE", y=SAFE_TOP + 110, color=RED)
        draw_fail_diagram(draw, local_t)

    elif scene == "cursor":
        draw_badge(draw, "PAGINATION")
        sparse_term(draw, "CURSOR", y=SAFE_TOP + 110, color=GREEN)
        draw_cursor_diagram(draw, local_t)

    elif scene == "takeaway":
        draw_badge(draw, "PAGINATION")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "CURSOR", "feeds & large lists", GREEN),
            (1.2, "OFFSET", "small stable admin UIs", ORANGE),
        ]
        yy = 620
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 180], r=22, fill=CARD, outline=col, width=3)
            f1 = font(48, 800)
            f2 = font(34, 600)
            draw.text((130, yy + soy + 40), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 70), sub, font=f2, fill=WHITE)
            yy += 210

    elif scene == "cta":
        draw_badge(draw, "PAGINATION")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-layers.tinted.svg", ((W - 120) // 2, 620 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(48, 800)
        a = "Follow for more"
        b = "API deep-dives"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 800 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 900 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 1040 + oy), hndl, font=f3, fill=SOFT)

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
    print(f"done {n} frames", flush=True)
    return n


def build_cover():
    """Navy #0B1220 + cyan, title Pagination / Cursor vs Offset, Lucide layers SVG."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 200
    paste_icon(img, "lucide-layers.tinted.svg", ((W - sz) // 2, SAFE_TOP + 180), sz)
    draw = ImageDraw.Draw(img)

    text = "Pagination"
    szf = 92
    f = font(szf, 800)
    while szf >= 52:
        f = font(szf, 800)
        tw, th = ts(draw, text, f)
        if tw <= W - SAFE_X * 2 - 80:
            break
        szf -= 4
    tw, th = ts(draw, text, f)
    y = SAFE_TOP + 460
    draw.text(((W - tw) // 2, y), text, font=f, fill=ACCENT)

    sub = "Cursor vs Offset"
    f_sub = font(44, 700)
    tw2, th2 = ts(draw, sub, f_sub)
    draw.text(((W - tw2) // 2, y + th + 36), sub, font=f_sub, fill=WHITE)

    sub2 = "api design"
    f_sub2 = font(32, 600)
    tw3, _ = ts(draw, sub2, f_sub2)
    draw.text(((W - tw3) // 2, y + th + 36 + th2 + 28), sub2, font=f_sub2, fill=MUTED)

    fh = font(28, 600)
    handle = "@bytecodemedia"
    tw, _ = ts(draw, handle, fh)
    draw.text(((W - tw) // 2, H - SAFE_BOTTOM + 50), handle, font=fh, fill=DIM)

    path = OUT / "cover.png"
    img.save(path, "PNG", optimize=True)
    print("cover", path)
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
    named = OUT / "PAGINATION-CURSOR-VS-OFFSET.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Pagination done right — cursor vs offset.\n"
        "\n"
        "Offset pagination looks fine — until page 50 duplicates half your feed.\n"
        "\n"
        "WHAT: Two ways to page API lists — offset (page/LIMIT) vs cursor (after=last id).\n"
        "\n"
        "HOW:\n"
        "• Offset (?page=3&limit=20 / OFFSET 40) — simple, but inserts mid-scroll cause "
        "duplicates/skips; deep pages get slow.\n"
        "• Cursor (after=abc) — points at last seen id; stable under inserts; great for feeds.\n"
        "• Prefer cursor for feeds & large lists; offset OK for small stable admin UIs.\n"
        "\n"
        "Takeaway: Prefer cursor for feeds & large lists; offset for small stable admin UIs.\n"
        "\n"
        "Follow @bytecodemedia for more API deep-dives.\n"
        "\n"
        "#api #backend #systemdesign #techtips #softwareengineer\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


if __name__ == "__main__":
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
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "PAGINATION-CURSOR-VS-OFFSET.mp4",
        OUT / "caption.txt",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    dur = float(
        subprocess.check_output(
            [
                "ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                "-of", "default=nk=1:nw=1", str(OUT / "reel.mp4"),
            ],
            text=True,
        ).strip()
    )
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print("SPARSE_TERMS=PAGINATION,CURSOR VS OFFSET,OFFSET,FAILURE,CURSOR,TAKEAWAY")
