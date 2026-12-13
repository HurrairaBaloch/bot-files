#!/usr/bin/env python3
"""Context window explained — why bigger isn't always better. @bytecodemedia
Sparse text ONLY. No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+cyan.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-context-window")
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
PURPLE = (180, 140, 255)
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
# 0.050-5.135 hook | 5.135-8.165 name | 8.165-13.641 learn
# 13.641-18.043 share | 18.043-22.907 overflow | 22.907-27.812 cost
# 27.812-32.812 rag | 32.812-36.508 cta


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


def draw_badge(draw, label="CONTEXT WINDOW"):
    f = font(26, 700)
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


def node_box(draw, cx, cy, w, h, label, color, progress=1.0, pulse=0.0, font_size=None):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 24)
    glow = int(8 * pulse)
    outline = tuple(min(255, c + glow) for c in color)
    x0, y0 = cx - w // 2, cy - h // 2 + oy
    rr(draw, [x0, y0, x0 + w, y0 + h], r=18, fill=CARD, outline=outline, width=3)
    sz = font_size or (26 if len(label) > 16 else (28 if len(label) > 10 else 32))
    f = font(sz, 800)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2, cy - th // 2 + oy), label, font=f, fill=WHITE)


def budget_bar(draw, cx, cy, bw, bh, fill_frac, segments=None, label="TOKEN BUDGET"):
    """Horizontal token budget bar. segments = list of (frac, color, name)."""
    x0 = cx - bw // 2
    y0 = cy - bh // 2
    rr(draw, [x0 - 4, y0 - 4, x0 + bw + 4, y0 + bh + 4], r=18, fill=CARD, outline=ACCENT, width=2)
    # empty track
    rr(draw, [x0, y0, x0 + bw, y0 + bh], r=14, fill=(20, 30, 48), outline=None)
    if segments:
        x = x0
        for frac, col, _name in segments:
            wseg = int(bw * frac * fill_frac)
            if wseg > 4:
                draw.rounded_rectangle([x, y0, x + wseg, y0 + bh], radius=10, fill=col)
            x += wseg
    else:
        fw = int(bw * fill_frac)
        if fw > 4:
            draw.rounded_rectangle([x0, y0, x0 + fw, y0 + bh], radius=10, fill=ACCENT)
    f = font(28, 700)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2, y0 - 50), label, font=f, fill=SOFT)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 5.135:
        return "hook"
    if v < 8.165:
        return "name"
    if v < 13.641:
        return "learn"
    if v < 18.043:
        return "share"
    if v < 22.907:
        return "overflow"
    if v < 27.812:
        return "cost"
    if v < 32.812:
        return "rag"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "CONTEXT WINDOW")
        sparse_term(draw, "BIGGER = BETTER?", y=SAFE_TOP + 110, color=RED)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        # giant window myth
        node_box(draw, W // 2, 620 + oy, 520, 120, "128K CONTEXT", GOLD, min(1, local_t / 0.3), pulse=0.5)
        if local_t > 1.0:
            draw_arrow(draw, W // 2, 690 + oy, W // 2, 780, color=RED, width=4)
        if local_t > 1.4:
            node_box(draw, W // 2, 880, 480, 110, "FIXES EVERYTHING?", RED, min(1, (local_t - 1.4) / 0.3))
        if local_t > 3.5:
            # WRONG stamp
            chip(draw, "WRONG", W // 2, H - SAFE_BOTTOM - 100, RED, min(1, (local_t - 3.5) / 0.25))

    elif scene == "name":
        draw_badge(draw, "CONTEXT WINDOW")
        sparse_term(draw, "CONTEXT WINDOW", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-brain.tinted.svg", ((W - 160) // 2, 560 + oy), 160, alpha=p)
        draw = ImageDraw.Draw(img)
        f = font(40, 800)
        line = "here's what it actually is"
        tw, th = ts(draw, line, f)
        draw.text(((W - tw) // 2, 780 + oy), line, font=f, fill=WHITE)

    elif scene == "learn":
        draw_badge(draw, "CONTEXT WINDOW")
        sparse_term(draw, "TOKEN BUDGET", y=SAFE_TOP + 110, color=ACCENT)
        # filling budget bar
        fill = ease_in_out(min(1.0, local_t / 2.2))
        budget_bar(draw, W // 2, 640, 820, 70, fill, label="ONE MODEL CALL")
        # capacity chips
        items = [
            (1.5, "fits in one call", GREEN),
            (2.8, "hard limit", ORANGE),
            (4.0, "bigger isn't free", RED),
        ]
        for start, lab, col in items:
            if local_t > start:
                idx = [c[0] for c in items].index(start)
                chip(draw, lab, 220 + idx * 320, 860, col, min(1, (local_t - start) / 0.3))
        if local_t > 4.8:
            f = font(32, 700)
            line = "tokens in + tokens out = budget"
            tw, _ = ts(draw, line, f)
            draw.text(((W - tw) // 2, 1040), line, font=f, fill=SOFT)

    elif scene == "share":
        draw_badge(draw, "CONTEXT WINDOW")
        sparse_term(draw, "ONE WINDOW", y=SAFE_TOP + 110, color=ACCENT)
        # three segments sharing one window
        fill = ease_out(min(1.0, local_t / 0.8))
        segs = [
            (0.35, ACCENT, "PROMPT"),
            (0.35, PURPLE, "HISTORY"),
            (0.30, GREEN, "OUTPUT"),
        ]
        budget_bar(draw, W // 2, 580, 860, 80, fill, segments=segs, label="SHARED CONTEXT")
        # legend boxes
        yy = 720
        for i, (frac, col, name) in enumerate(segs):
            sp = ease_out(max(0, min(1, (local_t - 0.6 - i * 0.45) / 0.3)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 18)
            rr(draw, [100, yy + soy, W - 100, yy + soy + 110], r=20, fill=CARD, outline=col, width=3)
            f1 = font(40, 800)
            f2 = font(28, 600)
            draw.text((140, yy + soy + 20), name, font=f1, fill=col)
            pct = f"~{int(frac * 100)}% of window"
            tw2, _ = ts(draw, pct, f2)
            draw.text((W - 100 - 40 - tw2, yy + soy + 40), pct, font=f2, fill=WHITE)
            yy += 130
        if local_t > 3.5:
            chip(draw, "all compete for space", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "overflow":
        draw_badge(draw, "CONTEXT WINDOW")
        sparse_term(draw, "OVERFLOW", y=SAFE_TOP + 110, color=RED)
        # bar overflowing
        overflow = ease_in_out(min(1.0, local_t / 1.5))
        segs = [
            (0.40, ACCENT, "PROMPT"),
            (0.45, PURPLE, "HISTORY"),
            (0.30, GREEN, "OUTPUT"),  # intentionally over 1.0 when fill grows
        ]
        # force overfill visual
        fill = 0.7 + 0.5 * overflow
        budget_bar(draw, W // 2, 560, 860, 70, min(1.0, fill), segments=[
            (0.4, ACCENT, "P"),
            (0.45, PURPLE, "H"),
            (0.15, GREEN, "O"),
        ], label="WINDOW FULL")
        if overflow > 0.5:
            # cut-off slash
            x_cut = W // 2 + 200
            draw.line([(x_cut, 500), (x_cut, 620)], fill=RED, width=6)
            chip(draw, "CUT OFF", x_cut, 480, RED, min(1, (overflow - 0.5) / 0.3))
        # effects
        effects = [
            (1.8, "truncates", ORANGE),
            (2.8, "forgets oldest", RED),
        ]
        yy = 780
        for start, lab, col in effects:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 18)
            rr(draw, [120, yy + soy, W - 120, yy + soy + 120], r=20, fill=CARD, outline=col, width=3)
            f = font(44, 800)
            tw, th = ts(draw, lab, f)
            draw.text(((W - tw) // 2, yy + soy + (120 - th) // 2), lab, font=f, fill=col)
            yy += 150
        if local_t > 4.0:
            chip(draw, "oldest parts drop first", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 4.0) / 0.3))

    elif scene == "cost":
        draw_badge(draw, "CONTEXT WINDOW")
        sparse_term(draw, "COST + LATENCY", y=SAFE_TOP + 110, color=ORANGE)
        # rising cost bars
        sizes = [
            (0.0, "4K", 0.25, GREEN),
            (0.6, "32K", 0.50, ACCENT),
            (1.2, "128K", 0.85, ORANGE),
            (1.8, "1M", 1.0, RED),
        ]
        base_y = 1100
        max_h = 420
        for start, lab, hfrac, col in sizes:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.4)))
            if sp <= 0:
                continue
            idx = [s[0] for s in sizes].index(start)
            bw = 140
            gap = 60
            total_w = 4 * bw + 3 * gap
            x0 = (W - total_w) // 2 + idx * (bw + gap)
            hh = int(max_h * hfrac * sp)
            y0 = base_y - hh
            rr(draw, [x0, y0, x0 + bw, base_y], r=14, fill=CARD, outline=col, width=3)
            # fill (guard tiny heights during ease-in)
            if hh > 24:
                draw.rounded_rectangle([x0 + 6, y0 + 6, x0 + bw - 6, base_y - 6], radius=10, fill=col)
            elif hh > 8:
                draw.rectangle([x0 + 4, y0 + 4, x0 + bw - 4, base_y - 4], fill=col)
            f = font(28, 800)
            tw, th = ts(draw, lab, f)
            draw.text((x0 + (bw - tw) // 2, base_y + 20), lab, font=f, fill=col)
        if local_t > 3.2:
            chip(draw, "bigger isn't free", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 3.2) / 0.3))

    elif scene == "rag":
        draw_badge(draw, "CONTEXT WINDOW")
        sparse_term(draw, "RETRIEVE > STUFF", y=SAFE_TOP + 110, color=GREEN)
        # left: stuffing (bad) vs right: RAG (good)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)
        # STUFF box
        rr(draw, [70, 520 + oy, W // 2 - 20, 980 + oy], r=22, fill=CARD, outline=RED, width=3)
        f1 = font(36, 800)
        draw.text((100, 550 + oy), "STUFF ALL", font=f1, fill=RED)
        for i, lab in enumerate(["docs", "logs", "history", "…"]):
            chip(draw, lab, 200 + (i % 2) * 160, 680 + oy + (i // 2) * 90, MUTED, min(1, (local_t - 0.5 - i * 0.15) / 0.25))
        if local_t > 1.5:
            chip(draw, "overflow", (70 + W // 2 - 20) // 2, 920 + oy, RED, min(1, (local_t - 1.5) / 0.25))

        # RAG box
        if local_t > 1.8:
            sp = ease_out(min(1, (local_t - 1.8) / 0.35))
            soy = int((1 - sp) * 24)
            rr(draw, [W // 2 + 20, 520 + soy, W - 70, 980 + soy], r=22, fill=CARD, outline=GREEN, width=3)
            draw.text((W // 2 + 50, 550 + soy), "RAG", font=f1, fill=GREEN)
            steps = ["query", "retrieve", "relevant only"]
            for i, lab in enumerate(steps):
                if local_t > 2.2 + i * 0.4:
                    chip(draw, lab, W // 2 + 20 + (W - 70 - W // 2 - 20) // 2, 680 + soy + i * 85, GREEN, min(1, (local_t - 2.2 - i * 0.4) / 0.25))
        if local_t > 4.2:
            chip(draw, "smart retrieval wins", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 4.2) / 0.3))

    elif scene == "cta":
        draw_badge(draw, "CONTEXT WINDOW")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-brain.tinted.svg", ((W - 120) // 2, 600 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(48, 800)
        a = "Follow for more"
        b = "AI foundations"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 780 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 880 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 1020 + oy), hndl, font=f3, fill=SOFT)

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
    """Navy #0B1220 + cyan, huge title Context Window, Lucide brain SVG."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 200
    paste_icon(img, "lucide-brain.tinted.svg", ((W - sz) // 2, SAFE_TOP + 200), sz)
    draw = ImageDraw.Draw(img)

    text = "Context Window"
    szf = 88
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

    sub = "bigger isn't always better"
    f_sub = font(34, 600)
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
    named = OUT / "CONTEXT-WINDOW.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Context window — here's what it actually is.\n"
        "\n"
        "Just get a bigger context window — that fixes everything, right? Wrong.\n"
        "\n"
        "WHAT: The token budget that fits in one model call.\n"
        "\n"
        "HOW:\n"
        "• Prompt + chat history + output all share one window.\n"
        "• Overflow → the model truncates or forgets the oldest parts.\n"
        "• Cost and latency grow as the window grows — bigger isn't free.\n"
        "• Smart retrieval (RAG) beats stuffing everything into the prompt.\n"
        "\n"
        "Takeaway: Bigger context isn't free — retrieve what matters.\n"
        "\n"
        "Follow @bytecodemedia for more AI foundations.\n"
        "\n"
        "#llm #ai #backend #techtips #softwareengineer\n"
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
        OUT / "CONTEXT-WINDOW.mp4",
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
    print("SPARSE_TERMS=CONTEXT WINDOW,BIGGER=BETTER?,TOKEN BUDGET,ONE WINDOW,OVERFLOW,COST+LATENCY,RETRIEVE>STUFF,TAKEAWAY")
