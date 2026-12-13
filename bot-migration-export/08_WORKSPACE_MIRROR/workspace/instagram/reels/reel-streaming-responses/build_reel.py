#!/usr/bin/env python3
"""Streaming responses — why and how — Day6 slot3 @bytecodemedia
Sparse text ONLY. No karaoke. AndrewNeural ~-8%. Theme: obsidian_lime (committed).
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

ROOT = Path("/workspace/instagram/reels/reel-streaming-responses")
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

THEME = get_theme("obsidian_lime")
_TC = theme_constants(THEME)
THEME_ID = _TC["THEME_ID"]
BG = _TC["BG"]
CARD = _TC["CARD"]
ACCENT = _TC["ACCENT"]
MUTED = _TC["MUTED"]
DIM = _TC["DIM"]
WHITE = _TC["WHITE"]
ACCENT_HEX = _TC["ACCENT_HEX"]

SOFT = tuple(min(255, c + 40) for c in ACCENT)
GOLD = (210, 230, 120)
GREEN = ACCENT
ORANGE = (255, 170, 90)
RED = (255, 120, 120)
CYAN = (140, 220, 180)
PURPLE = (180, 200, 120)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 1.20

# Voice-relative VTT cues (from AndrewNeural):
# 0.050-5.733 hook | 5.733-8.111 name
# 8.111-12.812 learn | 12.812-20.380 what
# 20.380-36.888 how | 36.888-45.027 takeaway | 45.027-49.415 cta
# how sub: open 20.380 | emit 26.861 | paint 28.749 | first 31.141 | cancel 34.972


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


def draw_badge(draw, label="AI · LLM APIs"):
    f = font(26, 700)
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
    if t < LEAD or v < 8.111:
        return "hook"
    if v < 12.812:
        return "learn"
    if v < 20.380:
        return "what"
    if v < 36.888:
        return "how"
    if v < 45.027:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_streaming_tokens(draw, img, cx, cy, progress, n=6):
    """Animated token chips flowing left→right."""
    tokens = ["Hello", "…", "here", "is", "your", "answer"]
    for i, tok in enumerate(tokens[:n]):
        start = i * 0.18
        sp = ease_out(max(0, min(1, (progress - start) / 0.35)))
        if sp <= 0:
            continue
        f = font(28, 700)
        tw, th = ts(draw, tok, f)
        x = cx - 280 + i * 95
        y = cy + int((1 - sp) * 18)
        rr(draw, [x, y, x + tw + 28, y + th + 20], r=12, fill=CARD, outline=ACCENT, width=2)
        draw.text((x + 14, y + 8), tok, font=f, fill=ACCENT if i < n - 1 else WHITE)


def draw_what_sequence(draw, img: Image.Image, local_t: float):
    """what local from 12.812 — explain streaming vs wait-for-full."""
    p = ease_out(min(1, local_t / 0.4))
    oy = int((1 - p) * 28)

    # Non-stream card (bad)
    rr(draw, [70, 520 + oy, W - 70, 780 + oy], r=22, fill=CARD, outline=ORANGE, width=3)
    paste_icon(img, "circle-stop.svg", (110, 560 + oy), 70, alpha=max(0.01, p))
    draw = ImageDraw.Draw(img)
    f1 = font(34, 800)
    f2 = font(28, 600)
    draw.text((210, 560 + oy), "WAIT FOR FULL", font=f1, fill=ORANGE)
    draw.text((210, 620 + oy), "blank UI until complete", font=f2, fill=MUTED)
    draw.text((210, 680 + oy), "10–30s of silence", font=f2, fill=WHITE)

    # Stream card (good)
    if local_t > 2.5:
        lt = local_t - 2.5
        sp = ease_out(min(1, lt / 0.35))
        soy = int((1 - sp) * 22)
        rr(draw, [70, 820 + soy, W - 70, 1120 + soy], r=22, fill=CARD, outline=ACCENT, width=3)
        paste_icon(img, "radio.svg", (110, 860 + soy), 70, alpha=max(0.01, sp))
        draw = ImageDraw.Draw(img)
        draw.text((210, 860 + soy), "STREAMING", font=f1, fill=ACCENT)
        draw.text((210, 920 + soy), "tokens / chunks as generated", font=f2, fill=WHITE)
        draw.text((210, 980 + soy), "no waiting for full completion", font=f2, fill=MUTED)
        if lt > 2.0:
            chip(draw, "SEND AS THEY'RE MADE", W // 2, 1200 + soy, ACCENT, min(1, (lt - 2.0) / 0.3))
    return draw


def draw_how_sequence(draw, img: Image.Image, local_t: float):
    """how local from 20.380:
    open stream 0-6.481 | emit 6.481-8.369 | paint 8.369-10.761 |
    first words 10.761-14.592 | cancel 14.592+
    """
    if local_t < 6.481:
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)
        # Client → Stream → Model flow
        boxes = [
            (90, "CLIENT", "opens stream", ORANGE),
            (390, "STREAM", "SSE / HTTP", ACCENT),
            (690, "MODEL", "generates", GREEN),
        ]
        f1 = font(28, 800)
        f2 = font(22, 600)
        for i, (x, lab, sub, col) in enumerate(boxes):
            sp = ease_out(max(0, min(1, (local_t - i * 0.5) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 18)
            rr(draw, [x, 560 + soy, x + 260, 780 + soy], r=18, fill=CARD, outline=col, width=3)
            tw, _ = ts(draw, lab, f1)
            draw.text((x + (260 - tw) // 2, 600 + soy), lab, font=f1, fill=col)
            tw, _ = ts(draw, sub, f2)
            draw.text((x + (260 - tw) // 2, 680 + soy), sub, font=f2, fill=WHITE)
            if i < 2:
                paste_icon(img, "arrow-right.svg", (x + 268, 640 + soy), 40, alpha=max(0.01, sp))
                draw = ImageDraw.Draw(img)
        paste_icon(img, "wifi.svg", ((W - 90) // 2, 860 + oy), 90, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        if local_t > 3.5:
            chip(draw, "SSE OR CHUNKED HTTP", W // 2, 1060 + oy, ACCENT, min(1, (local_t - 3.5) / 0.3))
    elif local_t < 8.369:
        lt = local_t - 6.481
        p = ease_out(min(1, lt / 0.3))
        oy = int((1 - p) * 20)
        paste_icon(img, "zap.svg", ((W - 110) // 2, 540 + oy), 110, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(42, 800)
        a = "MODEL EMITS TOKENS"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 700 + oy), a, font=f1, fill=ACCENT)
        draw_streaming_tokens(draw, img, W // 2, 820, lt * 1.5, n=4)
        chip(draw, "TOKEN BY TOKEN", W // 2, 1100, GOLD, min(1, max(0, lt - 0.8) / 0.3))
    elif local_t < 10.761:
        lt = local_t - 8.369
        p = ease_out(min(1, lt / 0.3))
        oy = int((1 - p) * 20)
        # Chat UI card painting live
        rr(draw, [100, 540 + oy, W - 100, 1080 + oy], r=24, fill=CARD, outline=ACCENT, width=3)
        f1 = font(32, 800)
        f2 = font(28, 600)
        draw.text((140, 580 + oy), "CHAT UI", font=f1, fill=ACCENT)
        # blinking cursor + growing text
        shown = min(5, int(lt * 3) + 1)
        words = ["Hello", "—", "here", "is", "your", "answer…"]
        line = " ".join(words[:shown])
        draw.text((140, 700 + oy), line, font=f2, fill=WHITE)
        if int(lt * 4) % 2 == 0:
            tw, th = ts(draw, line, f2)
            draw.rectangle([140 + tw + 8, 700 + oy, 140 + tw + 18, 700 + oy + th], fill=ACCENT)
        chip(draw, "PAINT EACH CHUNK LIVE", W // 2, 1160 + oy, GREEN, min(1, max(0, lt - 0.8) / 0.3))
    elif local_t < 14.592:
        lt = local_t - 10.761
        p = ease_out(min(1, lt / 0.3))
        oy = int((1 - p) * 20)
        # Timing comparison
        rows = [
            (0.0, "~1 SECOND", "first tokens on screen", ACCENT),
            (1.4, "vs 10–30s", "waiting for full reply", ORANGE),
        ]
        yy = 560
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (lt - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 180], r=22, fill=CARD, outline=col, width=3)
            f1 = font(48, 800)
            f2 = font(30, 600)
            draw.text((130, yy + soy + 45), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 70), sub, font=f2, fill=WHITE)
            yy += 210
        if lt > 2.8:
            chip(draw, "FEELS INSTANT", W // 2, 1120, GOLD, min(1, (lt - 2.8) / 0.3))
    else:
        lt = local_t - 14.592
        p = ease_out(min(1, lt / 0.3))
        oy = int((1 - p) * 20)
        paste_icon(img, "circle-stop.svg", ((W - 120) // 2, 540 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(42, 800)
        f2 = font(32, 600)
        a = "CANCEL MID-STREAM"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 720 + oy), a, font=f1, fill=ORANGE)
        b = "user stops → you stop generating"
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 820 + oy), b, font=f2, fill=WHITE)
        chip(draw, "SAVE TOKENS + LATENCY", W // 2, 1060 + oy, ACCENT, min(1, max(0, lt - 0.6) / 0.3))
    return draw


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw)
        v = t - LEAD
        show_name = v >= 5.733
        if not show_name:
            sparse_term(draw, "BLANK SCREEN?", y=SAFE_TOP + 110, color=ORANGE)
            p = ease_out(min(1.0, local_t / 0.35))
            oy = int((1 - p) * 40)
            # Empty chat bubble feeling broken
            rr(draw, [120, 560 + oy, W - 120, 900 + oy], r=24, fill=CARD, outline=ORANGE, width=3)
            f1 = font(36, 800)
            f2 = font(30, 600)
            a = "Waiting…"
            tw, _ = ts(draw, a, f1)
            draw.text(((W - tw) // 2, 640 + oy), a, font=f1, fill=ORANGE)
            b = "full answer not ready yet"
            tw, _ = ts(draw, b, f2)
            draw.text(((W - tw) // 2, 730 + oy), b, font=f2, fill=MUTED)
            paste_icon(img, "circle-stop.svg", ((W - 80) // 2, 820 + oy), 80, alpha=max(0.01, p))
            if local_t > 3.0:
                chip(draw, "FEELS BROKEN", W // 2, 1100, ORANGE, min(1, (local_t - 3.0) / 0.3))
        else:
            sparse_term(draw, "STREAMING", y=SAFE_TOP + 110, color=ACCENT)
            p = ease_out(min(1.0, (v - 5.733) / 0.35))
            oy = int((1 - p) * 30)
            paste_icon(img, "radio.svg", ((W - 130) // 2, 540 + oy), 130, alpha=max(0.01, p))
            draw = ImageDraw.Draw(img)
            lines = [
                ("Streaming responses", WHITE, 44),
                ("why and how", ACCENT, 48),
            ]
            y = 720 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if v > 7.2:
                chip(draw, "LLM API PATTERN", W // 2, 1100, GOLD, min(1, (v - 7.2) / 0.3))

    elif scene == "learn":
        draw_badge(draw)
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHAT", "streaming = live tokens", ORANGE),
            (1.8, "HOW", "SSE / chunks → UI", GREEN),
        ]
        yy = 580
        for start, lab, sub, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 170], r=22, fill=CARD, outline=col, width=3)
            f1 = font(48, 800)
            f2 = font(28, 600)
            draw.text((130, yy + soy + 40), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 70), sub, font=f2, fill=WHITE)
            yy += 200
        paste_icon(img, "brain.svg", ((W - 80) // 2, 1080), 80, alpha=min(1, max(0.01, local_t / 0.5)))
        if local_t > 3.5:
            chip(draw, "ONE CLEAR PATTERN", W // 2, 1220, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "what":
        draw_badge(draw)
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=GREEN)
        draw_what_sequence(draw, img, local_t)

    elif scene == "how":
        draw_badge(draw)
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)
        draw_how_sequence(draw, img, local_t)

    elif scene == "takeaway":
        draw_badge(draw)
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        # 0-4.144 stream for chat | 4.144+ buffer for JSON
        if local_t < 4.144:
            rows = [
                (0.0, "STREAM", "chat UIs · long answers", ACCENT),
                (1.8, "LIVE FEEL", "first tokens ≈ 1s", GREEN),
            ]
        else:
            rows = [
                (0.0, "STREAM", "chat UIs · long answers", ACCENT),
                (0.0, "BUFFER / WAIT", "need full JSON first", ORANGE),
            ]
            # second row animates from local start of this branch
            lt = local_t - 4.144
            rows = [
                (0.0, "STREAM", "chat UIs · long answers", ACCENT),
                (0.3, "BUFFER / WAIT", "need full JSON first", ORANGE),
            ]
            local_t_use = lt
            yy = 540
            for start, lab, sub, col in rows:
                sp = ease_out(max(0, min(1, (local_t_use - start) / 0.35)))
                if sp <= 0:
                    continue
                soy = int((1 - sp) * 22)
                rr(draw, [90, yy + soy, W - 90, yy + soy + 160], r=22, fill=CARD, outline=col, width=3)
                f1 = font(36, 800)
                f2 = font(28, 600)
                draw.text((130, yy + soy + 40), lab, font=f1, fill=col)
                tw2, _ = ts(draw, sub, f2)
                draw.text((W - 90 - 40 - tw2, yy + soy + 55), sub, font=f2, fill=WHITE)
                yy += 190
            if local_t_use > 2.5:
                chip(draw, "PICK THE RIGHT MODE", W // 2, 1080, GOLD, min(1, (local_t_use - 2.5) / 0.3))
            return

        yy = 540
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 160], r=22, fill=CARD, outline=col, width=3)
            f1 = font(36, 800)
            f2 = font(28, 600)
            draw.text((130, yy + soy + 40), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 55), sub, font=f2, fill=WHITE)
            yy += 190
        if local_t > 3.2:
            chip(draw, "STREAM FOR CHAT", W // 2, 1080, ACCENT, min(1, (local_t - 3.2) / 0.3))

    elif scene == "cta":
        draw_badge(draw)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "sparkles.svg", ((W - 120) // 2, 560 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(42, 800)
        f2 = font(38, 800)
        a = "Follow Bytecodemedia"
        b = "LLM API patterns"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 740 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 820 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 960 + oy), hndl, font=f3, fill=SOFT)
        chip(draw, "MORE AI ENGINEERING", W // 2, 1100 + oy, GOLD, min(1, max(0, local_t - 1.0) / 0.3))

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
        title="Streaming Responses",
        topic_key="llm",
        out_path=OUT / "cover.png",
        subline="Why And How",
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
    named = OUT / "STREAMING-RESPONSES.mp4"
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
    seo = (OUT / "caption_seo.txt").read_text(encoding="utf-8")
    base = "/workspace/instagram/reels/reel-streaming-responses/out"
    publish = (
        f"# Streaming responses — why and how — BUILD_READY (2026-09-25 15:00 PKT)\n"
        f"\n"
        f"- Topic: Streaming responses — why and how (Day6 slot3)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption SEO: `{base}/caption_seo.txt`\n"
        f"- Caption: `{base}/caption.txt`\n"
        f"- Status: BUILD_READY — assets verified; executor has NO computerUse — PARENT must dispatch computerUse publish\n"
        f"- Tags: #ai #llm #apidesign #largelanguagemodels #openai\n"
        f"- QA: sparse labels only; no karaoke; safe zones respected; cover via make_cover (llm/brain SVG, theme obsidian_lime)\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish Streaming responses Reel (15:00 PKT Sep 25, 2026)\n"
        "\n"
        "## Goal\n"
        "Publish ONE Reel to BOTH Instagram @bytecodemedia AND Facebook Page Bytecodemedia.\n"
        "Same video + same cover.png file + same caption_seo.txt on both. Return both public URLs.\n"
        "\n"
        "## Assets (absolute paths on the box)\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover (MUST use this exact file on BOTH platforms): `{base}/cover.png`\n"
        f"- Caption file (USE THIS — SEO + 5 hashtags): `{base}/caption_seo.txt`\n"
        "\n"
        "## Caption (paste exactly from caption_seo.txt)\n"
        f"{seo}"
        "\n"
        "## CRITICAL — CAPTION VERIFY (LOCKED)\n"
        "- Before Share on IG: confirm the full caption + 5 hashtags are VISIBLE in the caption box.\n"
        "- After publish: reload the live IG Reel and verify caption+hashtags show; if empty, Edit immediately from caption_seo.txt.\n"
        "- Same verify on FB. Slot is not done until both verified.\n"
        "\n"
        "## Instagram steps (outcome)\n"
        "1. Open https://www.instagram.com/ as @bytecodemedia (already logged in if cookies present).\n"
        "2. Before upload: open Reels tab and confirm Streaming responses is NOT already posted.\n"
        f"3. Create a new Reel; upload `{base}/reel.mp4`.\n"
        f"4. Set custom cover/thumbnail to `{base}/cover.png` (not a random frame).\n"
        "5. Paste the caption above exactly (from caption_seo.txt). Confirm text is visible BEFORE Share.\n"
        "6. Set Alt text if offered: \"Streaming LLM responses — why and how tokens reach the UI live\".\n"
        "7. Publish / Share.\n"
        "8. Reload the live Reel; verify caption+hashtags visible. Capture public URL.\n"
        "9. Browser hygiene: close extra Instagram tabs — keep at most one IG tab.\n"
        "\n"
        "## Facebook steps (outcome)\n"
        "1. Open https://www.facebook.com/profile.php?id=61594163806336 as Page Bytecodemedia.\n"
        f"2. Page → Reel → Create reel → Add video: same `{base}/reel.mp4`.\n"
        f"3. Set cover/thumbnail to the EXACT same `{base}/cover.png`.\n"
        "4. Paste the same caption_seo.txt content.\n"
        "5. Publish as the Page.\n"
        "6. Reload and verify caption; capture the public Facebook Reel URL.\n"
        "\n"
        "## Constraints\n"
        "- Only one computerUse at a time (you are that one).\n"
        "- If login / 2FA / captcha blocks, STOP and report clearly what the user must do (request_box_help). Do not invent success URLs.\n"
        "- Do not post IG-only.\n"
        "- Confirm in your final report that the same cover.png file path was used on both platforms AND that live-caption check passed on both.\n"
        "\n"
        "## Success report back\n"
        "1. Instagram public URL + caption verify PASS/FAIL\n"
        "2. Facebook Reel public URL + caption verify PASS/FAIL\n"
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
        "hook_name": int((LEAD + 6.5) * FPS),
        "learn": int((LEAD + 10) * FPS),
        "what": int((LEAD + 15) * FPS),
        "how_open": int((LEAD + 22) * FPS),
        "how_emit": int((LEAD + 28) * FPS),
        "how_paint": int((LEAD + 30) * FPS),
        "how_first": int((LEAD + 33) * FPS),
        "how_cancel": int((LEAD + 36) * FPS),
        "takeaway": int((LEAD + 40) * FPS),
        "takeaway2": int((LEAD + 43) * FPS),
        "cta": int((LEAD + 47) * FPS),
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
        OUT / "STREAMING-RESPONSES.mp4",
        OUT / "caption.txt",
        OUT / "caption_seo.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "theme.json",
    ]:
        if f.exists():
            print(f"OK {f} ({f.stat().st_size} bytes)")
        else:
            print(f"MISSING {f}")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
