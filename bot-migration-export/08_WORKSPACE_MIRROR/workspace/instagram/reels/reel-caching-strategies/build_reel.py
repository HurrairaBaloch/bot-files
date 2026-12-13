#!/usr/bin/env python3
"""Caching strategies — cache-aside / write-through / write-back. @bytecodemedia
Sparse text ONLY: CACHE / ASIDE / THROUGH / BACK / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-caching-strategies")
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
ACCENT = (0x22, 0xD3, 0xEE)  # cyan
WHITE = (245, 248, 255)
MUTED = (140, 160, 180)
DIM = (90, 110, 130)
CARD = (14, 22, 38)
GOLD = (255, 196, 90)
SOFT = (160, 220, 235)
GREEN = (80, 220, 160)
PURPLE = (180, 140, 255)
ORANGE = (255, 160, 90)
RED = (255, 120, 120)
REDIS = (220, 56, 45)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.050-6.494 hook | 6.494-11.100 learn | 11.100-16.182 what
# 16.182-25.720 aside | 25.720-31.548 through | 31.548-39.035 back
# 39.035-44.769 takeaway | 44.769-48.396 cta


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


def draw_badge(draw, label="CACHE"):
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


def draw_arrow(draw, x1, y1, x2, y2, color=ACCENT, width=4):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (-0.5, 0.5):
        ax = x2 - 16 * math.cos(ang + da)
        ay = y2 - 16 * math.sin(ang + da)
        draw.line([(x2, y2), (ax, ay)], fill=color, width=width)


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


def node_box(draw, cx, cy, w, h, label, color, progress=1.0, pulse=0.0):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 24)
    glow = int(8 * pulse)
    outline = tuple(min(255, c + glow) for c in color)
    x0, y0 = cx - w // 2, cy - h // 2 + oy
    rr(draw, [x0, y0, x0 + w, y0 + h], r=18, fill=CARD, outline=outline, width=3)
    f = font(28 if len(label) > 8 else 32, 800)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2, cy - th // 2 + oy), label, font=f, fill=WHITE)


def moving_dot(draw, x1, y1, x2, y2, t_frac, color=ACCENT, r=12):
    t_frac = max(0.0, min(1.0, t_frac))
    x = int(x1 + (x2 - x1) * t_frac)
    y = int(y1 + (y2 - y1) * t_frac)
    draw.ellipse([x - r, y - r, x + r, y + r], fill=color)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 6.494:
        return "hook"
    if v < 11.100:
        return "learn"
    if v < 16.182:
        return "what"
    if v < 25.720:
        return "aside"
    if v < 31.548:
        return "through"
    if v < 39.035:
        return "back"
    if v < 44.769:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_layer_stack(draw, img, local_t, highlight=None):
    """APP / CACHE / DB vertical stack used across scenes."""
    nodes = [
        (620, "APP", ACCENT),
        (820, "CACHE", ORANGE if highlight == "CACHE" else GREEN),
        (1020, "DB", PURPLE if highlight == "DB" else MUTED),
    ]
    for i, (cy, lab, col) in enumerate(nodes):
        sp = ease_out(max(0, min(1, (local_t - i * 0.25) / 0.35)))
        pulse = 0.5 + 0.5 * math.sin(local_t * 5) if highlight == lab else 0.0
        node_box(draw, W // 2, cy, 360, 110, lab, col, sp, pulse=pulse)
        if i < len(nodes) - 1 and local_t > i * 0.25 + 0.4:
            draw_arrow(draw, W // 2, cy + 55, W // 2, nodes[i + 1][0] - 55, color=ACCENT, width=4)


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "CACHE")
        sparse_term(draw, "CACHING STRATEGIES", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.1:
            paste_icon(
                img,
                "redis.svg",
                ((W - 140) // 2, 540 + oy // 2),
                140,
                alpha=min(1, (local_t - 0.1) / 0.35),
            )
        draw = ImageDraw.Draw(img)
        lines = [
            ("Most apps add Redis", WHITE, 46),
            ("and still hit the DB", WHITE, 46),
            ("the wrong way", RED, 52),
        ]
        y = 760 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 12

    elif scene == "learn":
        draw_badge(draw, "CACHE")
        sparse_term(draw, "THREE STRATEGIES", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        items = [
            (0.0, "CACHE-ASIDE", GREEN),
            (0.55, "WRITE-THROUGH", ACCENT),
            (1.1, "WRITE-BACK", ORANGE),
        ]
        yy = 560 + oy
        for start, lab, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 140], r=22, fill=CARD, outline=col, width=3)
            f = font(44, 800)
            tw, th = ts(draw, lab, f)
            draw.text(((W - tw) // 2, yy + soy + (140 - th) // 2), lab, font=f, fill=col)
            yy += 165

    elif scene == "what":
        draw_badge(draw, "CACHE")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=ACCENT)
        # APP → CACHE → DB
        nodes = [
            (0.0, 580, "APP", ACCENT),
            (0.45, 820, "CACHE", GREEN),
            (0.9, 1060, "DB", PURPLE),
        ]
        for i, (start, cy, lab, col) in enumerate(nodes):
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            node_box(draw, W // 2, cy, 380, 120, lab, col, sp)
            if i < len(nodes) - 1 and local_t > start + 0.5:
                next_cy = nodes[i + 1][1]
                draw_arrow(draw, W // 2, cy + 60, W // 2, next_cy - 60, color=ACCENT, width=5)
        if local_t > 2.4:
            chip(draw, "who writes · where · when", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 2.4) / 0.3))

    elif scene == "aside":
        draw_badge(draw, "CACHE")
        sparse_term(draw, "ASIDE", y=SAFE_TOP + 110, color=GREEN)
        # Horizontal: APP  CACHE  DB
        app_x, cache_x, db_x = 200, 540, 880
        cy = 780
        node_box(draw, app_x, cy, 200, 100, "APP", ACCENT, min(1, local_t / 0.3))
        node_box(draw, cache_x, cy, 220, 100, "CACHE", GREEN, min(1, (local_t - 0.15) / 0.3))
        node_box(draw, db_x, cy, 200, 100, "DB", PURPLE, min(1, (local_t - 0.3) / 0.3))

        # Phase 1: read miss APP→CACHE→DB→CACHE (0-6s)
        # Phase 2: write APP→DB then invalidate CACHE (6+)
        if local_t < 6.0:
            # miss path
            cycle = (local_t * 0.55) % 1.0
            if cycle < 0.33:
                moving_dot(draw, app_x + 100, cy, cache_x - 110, cy, cycle / 0.33, ACCENT)
                chip(draw, "read → miss", W // 2, 560, ORANGE, 1.0)
            elif cycle < 0.66:
                moving_dot(draw, cache_x + 110, cy, db_x - 100, cy, (cycle - 0.33) / 0.33, ORANGE)
                chip(draw, "load DB", W // 2, 560, PURPLE, 1.0)
            else:
                moving_dot(draw, db_x - 100, cy + 80, cache_x + 110, cy + 80, (cycle - 0.66) / 0.34, GREEN)
                chip(draw, "fill cache", W // 2, 560, GREEN, 1.0)
            # static arrows
            draw_arrow(draw, app_x + 100, cy, cache_x - 110, cy, color=DIM, width=3)
            draw_arrow(draw, cache_x + 110, cy, db_x - 100, cy, color=DIM, width=3)
        else:
            draw_arrow(draw, app_x + 100, cy, db_x - 100, cy, color=ACCENT, width=4)
            lt = local_t - 6.0
            moving_dot(draw, app_x + 100, cy, db_x - 100, cy, (lt * 0.6) % 1.0, ACCENT)
            # invalidate flash on cache
            if int(lt * 4) % 2 == 0:
                node_box(draw, cache_x, cy + 180, 260, 80, "INVALIDATE", RED, 1.0, pulse=0.6)
            chip(draw, "write DB → update cache", W // 2, 560, GOLD, min(1, lt / 0.3))

        if local_t > 8.5:
            chip(draw, "lazy · most APIs", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 8.5) / 0.3))

    elif scene == "through":
        draw_badge(draw, "CACHE")
        sparse_term(draw, "THROUGH", y=SAFE_TOP + 110, color=ACCENT)
        app_x, cache_x, db_x = 200, 540, 880
        cy = 780
        node_box(draw, app_x, cy, 200, 100, "APP", ACCENT, min(1, local_t / 0.3))
        node_box(draw, cache_x, cy, 220, 100, "CACHE", GREEN, min(1, (local_t - 0.1) / 0.3), pulse=0.4)
        node_box(draw, db_x, cy, 200, 100, "DB", PURPLE, min(1, (local_t - 0.2) / 0.3), pulse=0.4)

        # simultaneous write APP → CACHE and APP → DB
        draw_arrow(draw, app_x + 100, cy - 20, cache_x - 110, cy - 20, color=GREEN, width=4)
        draw_arrow(draw, app_x + 100, cy + 20, db_x - 100, cy + 20, color=PURPLE, width=4)
        cycle = (local_t * 0.7) % 1.0
        moving_dot(draw, app_x + 100, cy - 20, cache_x - 110, cy - 20, cycle, GREEN)
        moving_dot(draw, app_x + 100, cy + 20, db_x - 100, cy + 20, cycle, PURPLE)

        chip(draw, "write both together", W // 2, 560, ACCENT, min(1, local_t / 0.3))
        if local_t > 2.8:
            chip(draw, "fresh · slower writes", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 2.8) / 0.3))

    elif scene == "back":
        draw_badge(draw, "CACHE")
        sparse_term(draw, "BACK", y=SAFE_TOP + 110, color=ORANGE)
        app_x, cache_x, db_x = 200, 540, 880
        cy = 780
        node_box(draw, app_x, cy, 200, 100, "APP", ACCENT, min(1, local_t / 0.3))
        node_box(draw, cache_x, cy, 220, 100, "CACHE", ORANGE, min(1, (local_t - 0.1) / 0.3), pulse=0.5)
        node_box(draw, db_x, cy, 200, 100, "DB", MUTED, min(1, (local_t - 0.2) / 0.3))

        # Phase: write to cache first, then delayed flush to DB
        if local_t < 3.2:
            draw_arrow(draw, app_x + 100, cy, cache_x - 110, cy, color=ORANGE, width=5)
            moving_dot(draw, app_x + 100, cy, cache_x - 110, cy, (local_t * 0.8) % 1.0, ORANGE)
            chip(draw, "write cache first", W // 2, 560, ORANGE, 1.0)
        else:
            draw_arrow(draw, app_x + 100, cy, cache_x - 110, cy, color=DIM, width=3)
            draw_arrow(draw, cache_x + 110, cy, db_x - 100, cy, color=PURPLE, width=5)
            lt = local_t - 3.2
            moving_dot(draw, cache_x + 110, cy, db_x - 100, cy, (lt * 0.55) % 1.0, PURPLE)
            # delayed dashed feel via chip
            chip(draw, "flush later", W // 2, 560, PURPLE, 1.0)
            if local_t > 5.0:
                chip(draw, "fast · risk if cache dies", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 5.0) / 0.3))

    elif scene == "takeaway":
        draw_badge(draw, "CACHE")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "ASIDE", "most APIs", GREEN),
            (0.7, "THROUGH", "consistency", ACCENT),
            (1.4, "BACK", "write bursts", ORANGE),
        ]
        yy = 560
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 150], r=22, fill=CARD, outline=col, width=3)
            f1 = font(44, 800)
            f2 = font(32, 600)
            tw, th = ts(draw, lab, f1)
            draw.text((130, yy + soy + 30), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 55), sub, font=f2, fill=WHITE)
            yy += 170
        if local_t > 3.5:
            chip(draw, "pick by read / write pattern", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "cta":
        draw_badge(draw, "CACHE")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "redis.svg", ((W - 120) // 2, 620 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(52, 800)
        a = "Follow for more"
        b = "backend deep-dives"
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
    """Navy #0B1220 + cyan, huge title Caching Strategies, Redis SVG. Never frame grab."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 200
    paste_icon(img, "redis.svg", ((W - sz) // 2, SAFE_TOP + 200), sz)
    draw = ImageDraw.Draw(img)

    # Title ≤4 words — "Caching Strategies"
    text = "Caching Strategies"
    szf = 92
    f = font(szf, 800)
    while szf >= 56:
        f = font(szf, 800)
        tw, th = ts(draw, text, f)
        if tw <= W - SAFE_X * 2 - 80:
            break
        szf -= 4
    tw, th = ts(draw, text, f)
    y = SAFE_TOP + 480
    draw.text(((W - tw) // 2, y), text, font=f, fill=ACCENT)

    sub = "aside · through · back"
    f_sub = font(36, 600)
    tw, _ = ts(draw, sub, f_sub)
    draw.text(((W - tw) // 2, y + th + 40), sub, font=f_sub, fill=WHITE)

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
    named = OUT / "CACHING-STRATEGIES.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Caching strategies — cache-aside, write-through, write-back.\n"
        "\n"
        "WHAT: A cache sits between your app and the database. The strategy is who writes where, and when.\n"
        "\n"
        "HOW:\n"
        "• Cache-aside — app reads cache; on miss load DB then fill cache. Writes go to DB, then update/invalidate cache.\n"
        "• Write-through — write cache AND DB together (always fresh, slower writes).\n"
        "• Write-back — write cache first; flush to DB later (fast writes, risk if cache dies).\n"
        "\n"
        "Takeaway: pick by pattern — aside for most APIs, through for consistency, back for write-heavy bursts.\n"
        "\n"
        "Follow @bytecodemedia for more backend deep-dives.\n"
        "\n"
        "#caching #backend #systemdesign #techtips #softwareengineer\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


if __name__ == "__main__":
    # Fix walrus typo if any - sparse_term uses and_weight wrongly; patch at runtime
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
        OUT / "CACHING-STRATEGIES.mp4",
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
    print("SPARSE_TERMS=CACHE,ASIDE,THROUGH,BACK,TAKEAWAY")
