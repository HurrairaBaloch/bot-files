#!/usr/bin/env python3
"""Prompt caching — how it saves money — Day5 slot4 @bytecodemedia
Sparse text ONLY. No karaoke. AndrewNeural ~-8%. Theme from palettes.pick_next_theme.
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
from palettes import pick_next_theme, theme_constants  # noqa: E402
from thumbnail import make_cover  # noqa: E402

ROOT = Path("/workspace/instagram/reels/reel-prompt-caching")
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

THEME = pick_next_theme(commit=True)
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
# 0.050-6.942 hook | 6.942-9.592 name
# 9.592-15.027 learn | 15.027-28.885 what
# 28.885-43.980 how | 43.980-50.421 takeaway
# 50.421-54.999 cta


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


def draw_badge(draw, label="PROMPT · CACHE"):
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
    if t < LEAD or v < 9.592:
        return "hook"
    if v < 15.027:
        return "learn"
    if v < 28.885:
        return "what"
    if v < 43.980:
        return "how"
    if v < 50.421:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_prefix_diagram(draw, img: Image.Image, local_t: float, mode: str = "hit"):
    """Show STATIC PREFIX block + DYNAMIC SUFFIX. HIT = green glow; MISS = red X."""
    # Static prefix card
    p1 = ease_out(min(1, local_t / 0.4))
    oy1 = int((1 - p1) * 24)
    x0, y0 = 90, 520 + oy1
    rr(draw, [x0, y0, W - 90, y0 + 220], r=22, fill=CARD, outline=GREEN if mode == "hit" else ACCENT, width=3)
    paste_icon(img, "layers.svg", (x0 + 36, y0 + 40), 64, alpha=max(0.01, p1))
    draw = ImageDraw.Draw(img)
    f1 = font(36, 800)
    f2 = font(26, 600)
    draw.text((x0 + 120, y0 + 45), "STATIC PREFIX", font=f1, fill=GREEN if mode == "hit" else ACCENT)
    draw.text((x0 + 120, y0 + 100), "system prompt + tool schemas", font=f2, fill=WHITE)
    draw.text((x0 + 120, y0 + 145), "byte-identical every call", font=f2, fill=MUTED)

    # Dynamic suffix
    p2 = ease_out(max(0, min(1, (local_t - 0.5) / 0.4)))
    if p2 > 0:
        oy2 = int((1 - p2) * 24)
        y1 = 780 + oy2
        rr(draw, [x0, y1, W - 90, y1 + 180], r=22, fill=CARD, outline=ORANGE, width=3)
        paste_icon(img, "file-text.svg", (x0 + 36, y1 + 40), 56, alpha=max(0.01, p2))
        draw = ImageDraw.Draw(img)
        draw.text((x0 + 120, y1 + 40), "DYNAMIC SUFFIX", font=f1, fill=ORANGE)
        draw.text((x0 + 120, y1 + 100), "user messages each turn", font=f2, fill=WHITE)

    # HIT / MISS badge
    if local_t > 1.2:
        sp = ease_out(min(1, (local_t - 1.2) / 0.35))
        label = "CACHE HIT" if mode == "hit" else "CACHE MISS"
        col = GREEN if mode == "hit" else RED
        ic = "circle-check.svg" if mode == "hit" else "circle-x.svg"
        chip(draw, label, W // 2, 1060, col, sp)
        paste_icon(img, ic, ((W - 56) // 2, 1120), 56, alpha=max(0.01, sp))
    return draw


def draw_what_sequence(draw, img: Image.Image, local_t: float):
    """what scene: prefix explanation → cache hit → still send dynamic."""
    # Phase A 0-3.8: introduce shared PREFIX
    # Phase B 3.8-10.4: cache HIT / cheaper
    # Phase C 10.4+: still send dynamic
    if local_t < 3.8:
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 28)
        paste_icon(img, "database.svg", ((W - 110) // 2, 520 + oy), 110, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(30, 600)
        a = "SHARED PREFIX"
        b = "cached by the provider"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 680 + oy), a, font=f1, fill=ACCENT)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 760 + oy), b, font=f2, fill=WHITE)
        if local_t > 1.5:
            chip(draw, "STATIC BYTES FIRST", W // 2, 980, GREEN, min(1, (local_t - 1.5) / 0.3))
    elif local_t < 10.4:
        lt = local_t - 3.8
        draw_prefix_diagram(draw, img, lt, mode="hit")
        if lt > 3.5:
            chip(draw, "CHEAPER INPUT", W // 2 - 180, 1280, GOLD, min(1, (lt - 3.5) / 0.3))
            chip(draw, "FASTER", W // 2 + 160, 1280, GREEN, min(1, (lt - 4.0) / 0.3))
    else:
        lt = local_t - 10.4
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 24)
        rr(draw, [90, 560 + oy, W - 90, 1000 + oy], r=22, fill=CARD, outline=ORANGE, width=3)
        paste_icon(img, "file-text.svg", ((W - 80) // 2, 600 + oy), 80, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(36, 800)
        f2 = font(28, 600)
        a = "DYNAMIC MESSAGES"
        b = "still sent every turn"
        c = "only the prefix is cached"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 720 + oy), a, font=f1, fill=ORANGE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 800 + oy), b, font=f2, fill=WHITE)
        tw, _ = ts(draw, c, f2)
        draw.text(((W - tw) // 2, 870 + oy), c, font=f2, fill=MUTED)
    return draw


def draw_how_sequence(draw, img: Image.Image, local_t: float):
    """how: system+tools FIRST → user LAST → byte-identical / miss → append-only."""
    # 0-4.3 FIRST | 4.3-7.0 LAST | 7.0-13.5 miss | 13.5+ append-only
    if local_t < 4.3:
        rows = [
            (0.0, "1 · FIRST", "system prompt + tools", "layers.svg", GREEN),
            (1.5, "STATIC", "byte-identical prefix", "copy.svg", ACCENT),
        ]
        yy = 540
        for start, lab, sub, ic, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 190], r=22, fill=CARD, outline=col, width=3)
            paste_icon(img, ic, (130, yy + soy + 50), 70, alpha=max(0.01, sp))
            draw = ImageDraw.Draw(img)
            f1 = font(36, 800)
            f2 = font(28, 600)
            draw.text((230, yy + soy + 45), lab, font=f1, fill=col)
            draw.text((230, yy + soy + 105), sub, font=f2, fill=WHITE)
            yy += 220
    elif local_t < 7.0:
        lt = local_t - 4.3
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 24)
        rr(draw, [90, 560 + oy, W - 90, 1000 + oy], r=22, fill=CARD, outline=ORANGE, width=3)
        paste_icon(img, "file-text.svg", ((W - 80) // 2, 600 + oy), 80, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(30, 600)
        a = "2 · LAST"
        b = "dynamic user messages"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 720 + oy), a, font=f1, fill=ORANGE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 800 + oy), b, font=f2, fill=WHITE)
        chip(draw, "APPEND HERE", W // 2, 1100 + oy, ORANGE, min(1, max(0, lt - 0.6) / 0.3))
    elif local_t < 13.5:
        lt = local_t - 7.0
        # miss warning + broken prefix visual
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 20)
        rr(draw, [70, 540 + oy, W - 70, 780 + oy], r=22, fill=CARD, outline=RED, width=3)
        paste_icon(img, "circle-alert.svg", (110, 580 + oy), 70, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(34, 800)
        f2 = font(28, 600)
        draw.text((210, 570 + oy), "SILENT CACHE MISS", font=f1, fill=RED)
        draw.text((210, 640 + oy), "reorder or mutate the prefix", font=f2, fill=WHITE)
        draw.text((210, 700 + oy), "→ full price input again", font=f2, fill=MUTED)
        if lt > 1.2:
            sp = ease_out(min(1, (lt - 1.2) / 0.35))
            soy = int((1 - sp) * 18)
            rr(draw, [90, 840 + soy, W - 90, 1100 + soy], r=22, fill=CARD, outline=RED, width=3)
            paste_icon(img, "circle-x.svg", (130, 880 + soy), 64, alpha=max(0.01, sp))
            draw = ImageDraw.Draw(img)
            draw.text((220, 880 + soy), "PREFIX CHANGED", font=f1, fill=RED)
            draw.text((220, 950 + soy), "cache cannot hit", font=f2, fill=WHITE)
            chip(draw, "CACHE MISS", W // 2, 1200 + soy, RED, sp)
    else:
        lt = local_t - 13.5
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 24)
        paste_icon(img, "zap.svg", ((W - 110) // 2, 540 + oy), 110, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(32, 600)
        a = "APPEND-ONLY"
        b = "remainder grows at the end"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 700 + oy), a, font=f1, fill=GOLD)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 790 + oy), b, font=f2, fill=WHITE)
        chip(draw, "PREFIX STAYS FROZEN", W // 2, 1000 + oy, GREEN, min(1, max(0, lt - 0.5) / 0.3))
    return draw


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "PROMPT · CACHE")
        show_name = local_t > 6.9  # voice 6.942 relative to scene start (~0)
        # local_t for hook starts at ~LEAD for first frames; voice-relative is t-LEAD
        # scene_at returns hook until v < 9.592, so when scene starts at LEAD,
        # local_t ≈ 0 at voice 0. Scene start for hook is 0 (or LEAD if first frame after lead).
        # Better: use voice-relative for name switch
        v = t - LEAD
        show_name = v >= 6.942
        if not show_name:
            sparse_term(draw, "WRONG ASSUMPTION", y=SAFE_TOP + 110, color=ORANGE)
            p = ease_out(min(1.0, local_t / 0.35))
            oy = int((1 - p) * 40)
            paste_icon(img, "banknote.svg", ((W - 130) // 2, 520 + oy // 2), 130, alpha=min(1, max(0.01, local_t / 0.4)))
            draw = ImageDraw.Draw(img)
            lines = [
                ("Same prompt every turn", WHITE, 38),
                ("bill still high?", ORANGE, 44),
            ]
            y = 720 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if local_t > 2.5:
                chip(draw, "YOU'RE PAYING FULL TOKENS", W // 2, 1100, RED, min(1, (local_t - 2.5) / 0.3))
        else:
            sparse_term(draw, "PROMPT CACHING", y=SAFE_TOP + 110, color=ACCENT)
            p = ease_out(min(1.0, (v - 6.942) / 0.35))
            oy = int((1 - p) * 30)
            paste_icon(img, "zap.svg", ((W - 120) // 2, 540 + oy), 120, alpha=max(0.01, p))
            draw = ImageDraw.Draw(img)
            lines = [
                ("How it saves money", WHITE, 42),
                ("tokens set ends", GOLD, 34),
            ]
            y = 720 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if v > 8.0:
                chip(draw, "CHEAPER INPUT TOKENS", W // 2, 1100, GREEN, min(1, (v - 8.0) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "PROMPT · CACHE")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHAT", "prompt caching is", ORANGE),
            (1.2, "HOW", "to structure for hits", GREEN),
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
        paste_icon(img, "brain.svg", ((W - 80) // 2, 1080), 80, alpha=min(1, max(0.01, local_t / 0.5)))

    elif scene == "what":
        draw_badge(draw, "PROMPT · CACHE")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=GREEN)
        draw_what_sequence(draw, img, local_t)

    elif scene == "how":
        draw_badge(draw, "PROMPT · CACHE")
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)
        draw_how_sequence(draw, img, local_t)

    elif scene == "takeaway":
        draw_badge(draw, "PROMPT · CACHE")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "STATIC PREFIX", "frozen at the start", GREEN),
            (1.2, "APPEND-ONLY", "remainder grows last", ORANGE),
            (2.5, "CUTS COST", "cache that saves tokens", GOLD),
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
        paste_icon(img, "zap.svg", ((W - 70) // 2, 1120), 70, alpha=min(1, max(0.01, local_t / 0.5)))

    elif scene == "cta":
        draw_badge(draw, "PROMPT · CACHE")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "sparkles.svg", ((W - 120) // 2, 560 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(42, 800)
        f2 = font(42, 800)
        a = "Follow Bytecodemedia"
        b = "backend + AI deep-dives"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 740 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 820 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 960 + oy), hndl, font=f3, fill=SOFT)
        chip(draw, "TOKENS SET COMPLETE", W // 2, 1100 + oy, GOLD, min(1, max(0, local_t - 1.0) / 0.3))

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
        title="Prompt Caching",
        topic_key="llm",
        out_path=OUT / "cover.png",
        subline="Saves Token Cost",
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
    named = OUT / "PROMPT-CACHING.mp4"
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
    base = "/workspace/instagram/reels/reel-prompt-caching/out"
    publish = (
        f"# Prompt Caching — NOT_PUBLISHED (2026-09-24 18:00 PKT)\n"
        f"\n"
        f"- Topic: Prompt caching — how it saves money (tokens set ends) (Day5 slot4)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption: `{base}/caption.txt`\n"
        f"- Status: NOT_PUBLISHED — awaiting computerUse dual IG+FB publish\n"
        f"- Tags: #llm #promptengineering #aiengineering #backend #softwareengineer\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish Prompt Caching Reel (18:00 PKT Sep 24, 2026)\n"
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
        "hook_name": int((LEAD + 7.5) * FPS),
        "learn": int((LEAD + 11) * FPS),
        "what_prefix": int((LEAD + 16) * FPS),
        "what_hit": int((LEAD + 20) * FPS),
        "what_dynamic": int((LEAD + 26) * FPS),
        "how_first": int((LEAD + 30) * FPS),
        "how_last": int((LEAD + 34) * FPS),
        "how_miss": int((LEAD + 38) * FPS),
        "how_append": int((LEAD + 42.5) * FPS),
        "takeaway": int((LEAD + 46) * FPS),
        "cta": int((LEAD + 52) * FPS),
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
        OUT / "PROMPT-CACHING.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "theme.json",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
    print("SPARSE_TERMS=WRONG ASSUMPTION,PROMPT CACHING,YOU'LL LEARN,WHAT,HOW,TAKEAWAY,CACHE HIT,CACHE MISS,APPEND-ONLY")
