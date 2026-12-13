#!/usr/bin/env python3
"""Message queues (Kafka/RabbitMQ) — why you need one — Day5 slot1 @bytecodemedia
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

ROOT = Path("/workspace/instagram/reels/reel-message-queues")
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

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 1.20

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.050-3.491 hook | 3.491-7.839 name
# 7.839-11.589 learn | 11.589-25.067 what
# 25.067-40.652 how_flow | 40.652-47.024 contrast
# 47.024-53.614 takeaway | 53.614-57.241 cta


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


def draw_badge(draw, label="QUEUES"):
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


def draw_arrow(draw, x1, y1, x2, y2, color=None, width=4):
    color = color or ACCENT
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
    sz = font_size or (26 if len(label) > 12 else (28 if len(label) > 10 else 32))
    f = font(sz, 800)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2, cy - th // 2 + oy), label, font=f, fill=WHITE)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 7.839:
        return "hook"
    if v < 11.589:
        return "learn"
    if v < 25.067:
        return "what"
    if v < 40.652:
        return "how_flow"
    if v < 47.024:
        return "contrast"
    if v < 53.614:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_what_diagram(draw, img: Image.Image, local_t: float):
    """Producer → Queue → Consumer."""
    # PRODUCER
    node_box(draw, 200, 700, 260, 100, "PRODUCER", GREEN, ease_out(min(1, local_t / 0.35)), font_size=28)
    if local_t > 0.5:
        paste_icon(img, "server.svg", (155, 560), 90, alpha=max(0.01, ease_out(min(1, (local_t - 0.5) / 0.3))))
        draw = ImageDraw.Draw(img)

    # QUEUE box (center)
    if local_t > 1.0:
        sp = ease_out(min(1, (local_t - 1.0) / 0.35))
        node_box(draw, W // 2, 700, 280, 120, "QUEUE", ACCENT, sp, font_size=30)
        paste_icon(img, "inbox.svg", ((W - 70) // 2, 540), 70, alpha=max(0.01, sp))
        draw = ImageDraw.Draw(img)
        # message chips in queue buffer
        chips = ["msg", "msg", "msg"]
        for i, lab in enumerate(chips):
            cp = ease_out(max(0, min(1, (local_t - 1.6 - i * 0.25) / 0.25)))
            if cp <= 0:
                continue
            chip(draw, lab, W // 2 - 70 + i * 70, 860, GOLD, cp)

    # CONSUMER
    if local_t > 2.4:
        sp = ease_out(min(1, (local_t - 2.4) / 0.35))
        node_box(draw, 880, 700, 260, 100, "CONSUMER", ORANGE, sp, font_size=28)
        paste_icon(img, "layers.svg", (835, 560), 90, alpha=max(0.01, sp))
        draw = ImageDraw.Draw(img)

    # arrows
    if local_t > 1.2:
        draw_arrow(draw, 340, 700, 400, 700, color=GREEN, width=5)
    if local_t > 2.8:
        draw_arrow(draw, 680, 700, 740, 700, color=ORANGE, width=5)

    if local_t > 4.0:
        chip(draw, "ASYNC", W // 2, 980, PURPLE, min(1, (local_t - 4.0) / 0.3))
    if local_t > 6.5:
        # brand tools
        paste_icon(img, "kafka.svg", (280, 1080), 80, alpha=min(1, max(0.01, (local_t - 6.5) / 0.4)))
        paste_icon(img, "rabbitmq.svg", (720, 1080), 80, alpha=min(1, max(0.01, (local_t - 7.0) / 0.4)))
        draw = ImageDraw.Draw(img)
        f = font(24, 600)
        draw.text((260, 1175), "Kafka", font=f, fill=MUTED)
        draw.text((690, 1175), "RabbitMQ", font=f, fill=MUTED)
    return draw


def draw_how_flow(draw, img: Image.Image, local_t: float):
    """API → queue → workers (email / charge / inventory)."""
    # API / producer
    node_box(draw, W // 2, 540, 280, 90, "API / ORDER", GREEN, ease_out(min(1, local_t / 0.3)), font_size=28)
    paste_icon(img, "send.svg", ((W - 60) // 2, 430), 60, alpha=max(0.01, ease_out(min(1, local_t / 0.35))))
    draw = ImageDraw.Draw(img)

    if local_t > 0.6:
        draw_arrow(draw, W // 2, 590, W // 2, 660, color=GREEN, width=5)
        node_box(
            draw,
            W // 2,
            740,
            320,
            100,
            "MESSAGE QUEUE",
            ACCENT,
            ease_out(min(1, (local_t - 0.6) / 0.35)),
            font_size=26,
        )
        # animated buffer chips sliding
        for i in range(4):
            cp = ease_out(max(0, min(1, (local_t - 1.2 - i * 0.2) / 0.25)))
            if cp <= 0:
                continue
            ox = int(math.sin(local_t * 2 + i) * 6)
            chip(draw, f"#{i+1}", W // 2 - 120 + i * 80 + ox, 880, GOLD, cp)

    if local_t > 3.5:
        # fan out to workers
        workers = [
            (220, "EMAIL", GREEN, "mail.svg"),
            (540, "CHARGE", ACCENT, "database.svg"),
            (860, "STOCK", ORANGE, "layers.svg"),
        ]
        for i, (cx, lab, col, ic) in enumerate(workers):
            sp = ease_out(max(0, min(1, (local_t - 3.5 - i * 0.25) / 0.3)))
            if sp <= 0:
                continue
            x1, y1 = W // 2, 790
            x2, y2 = cx, 1020
            progress = ease_in_out(sp)
            mx = x1 + int((x2 - x1) * progress)
            my = y1 + int((y2 - y1) * progress)
            draw.line([(x1, y1), (mx, my)], fill=col, width=4)
            node_box(draw, cx, 1100, 200, 80, lab, col, sp, font_size=24)
            paste_icon(img, ic, (cx - 30, 980), 60, alpha=max(0.01, sp))
            draw = ImageDraw.Draw(img)

    if local_t > 7.5:
        chip(draw, "PRODUCER DOESN'T WAIT", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 7.5) / 0.3))
    if local_t > 11.0:
        chip(draw, "RETRIES · BUFFERING", W // 2, H - SAFE_BOTTOM - 160, PURPLE, min(1, (local_t - 11.0) / 0.3))
    return draw


def draw_contrast(draw, img: Image.Image, local_t: float):
    """Sync chain vs queue decoupling."""
    sp1 = ease_out(min(1, local_t / 0.35))
    soy = int((1 - sp1) * 20)
    rr(draw, [70, 540 + soy, 500, 1120 + soy], r=22, fill=CARD, outline=ORANGE, width=3)
    f1 = font(32, 800)
    draw.text((140, 580 + soy), "SYNC CHAIN", font=f1, fill=ORANGE)
    paste_icon(img, "server.svg", (210, 680 + soy), 100, alpha=max(0.01, sp1))
    draw = ImageDraw.Draw(img)
    f2 = font(26, 600)
    draw.text((130, 820 + soy), "every step waits", font=f2, fill=WHITE)
    draw.text((130, 870 + soy), "timeouts cascade", font=f2, fill=MUTED)
    chip(draw, "BLOCKS API", 285, 1020 + soy, RED, sp1)

    if local_t > 1.0:
        sp2 = ease_out(min(1, (local_t - 1.0) / 0.35))
        soy2 = int((1 - sp2) * 20)
        rr(draw, [580, 540 + soy2, 1010, 1120 + soy2], r=22, fill=CARD, outline=GREEN, width=3)
        draw.text((650, 580 + soy2), "WITH QUEUE", font=f1, fill=GREEN)
        paste_icon(img, "inbox.svg", (720, 680 + soy2), 100, alpha=max(0.01, sp2))
        draw = ImageDraw.Draw(img)
        draw.text((640, 820 + soy2), "API stays fast", font=f2, fill=WHITE)
        draw.text((640, 870 + soy2), "workers catch up", font=f2, fill=MUTED)
        chip(draw, "DECOUPLED", 795, 1020 + soy2, GREEN, sp2)

    if local_t > 2.8:
        chip(draw, "SPIKES ABSORBED", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 2.8) / 0.3))
    return draw


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "BACKEND")
        sparse_term(draw, "TIMEOUT?", y=SAFE_TOP + 110, color=ORANGE)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        paste_icon(img, "mail.svg", ((W - 140) // 2, 520 + oy // 2), 140, alpha=min(1, max(0.01, local_t / 0.4)))
        draw = ImageDraw.Draw(img)
        show_name = local_t > 3.4  # ~voice 3.491 with lead
        if show_name:
            lines = [
                ("Message Queues", ACCENT, 52),
                ("Kafka · RabbitMQ", WHITE, 40),
            ]
            y = 740 + oy
            sparse_term(draw, "WHY YOU NEED ONE", y=SAFE_TOP + 110, color=ACCENT)
        else:
            lines = [
                ("Checkout timed out.", WHITE, 40),
                ("Email never sent.", ORANGE, 40),
            ]
            y = 740 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 14
        if local_t > 2.0 and not show_name:
            chip(draw, "SYNC HTTP BROKE", W // 2, 1100, RED, min(1, (local_t - 2.0) / 0.3))
        if show_name and local_t > 5.5:
            chip(draw, "KAFKA · RABBITMQ", W // 2, 1100, GOLD, min(1, (local_t - 5.5) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "BACKEND")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHAT", "a message queue is", GREEN),
            (0.6, "WHY", "backends use one", ORANGE),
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
        paste_icon(img, "inbox.svg", ((W - 80) // 2, 1080), 80, alpha=min(1, max(0.01, local_t / 0.5)))

    elif scene == "what":
        draw_badge(draw, "BACKEND")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=GREEN)
        if local_t < 4.5:
            p = ease_out(min(1, local_t / 0.35))
            oy = int((1 - p) * 24)
            paste_icon(img, "inbox.svg", ((W - 100) // 2, 520 + oy), 100, alpha=max(0.01, p))
            draw = ImageDraw.Draw(img)
            lines = [
                ("A queue sits between", WHITE, 40),
                ("producers & consumers", ACCENT, 42),
            ]
            y = 680 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 12
            if local_t > 2.0:
                chip(draw, "PUBLISH → PROCESS ASYNC", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 2.0) / 0.3))
        else:
            draw_what_diagram(draw, img, local_t - 4.5)

    elif scene == "how_flow":
        draw_badge(draw, "BACKEND")
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)
        draw_how_flow(draw, img, local_t)

    elif scene == "contrast":
        draw_badge(draw, "BACKEND")
        sparse_term(draw, "CONTRAST", y=SAFE_TOP + 110, color=ORANGE)
        draw_contrast(draw, img, local_t)

    elif scene == "takeaway":
        draw_badge(draw, "BACKEND")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "DECOUPLE", "producers ↔ consumers", ACCENT),
            (0.8, "ABSORB SPIKES", "buffer + retries", GREEN),
            (1.6, "KEEP API FAST", "don't wait on work", ORANGE),
        ]
        yy = 560
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 140], r=22, fill=CARD, outline=col, width=3)
            f1 = font(36, 800)
            f2 = font(28, 600)
            draw.text((130, yy + soy + 35), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 50), sub, font=f2, fill=WHITE)
            yy += 160
        paste_icon(img, "kafka.svg", (360, 1120), 70, alpha=min(1, max(0.01, local_t / 0.5)))
        paste_icon(img, "rabbitmq.svg", (650, 1120), 70, alpha=min(1, max(0.01, local_t / 0.5)))

    elif scene == "cta":
        draw_badge(draw, "BACKEND")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "inbox.svg", ((W - 120) // 2, 560 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(42, 800)
        f2 = font(42, 800)
        a = "Follow Bytecodemedia"
        b = "backend deep-dives"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 740 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 820 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 960 + oy), hndl, font=f3, fill=SOFT)
        chip(draw, "MESSAGE QUEUES", W // 2, 1100 + oy, GOLD, min(1, max(0, local_t - 1.0) / 0.3))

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
        title="Message Queues",
        topic_key="kafka",
        out_path=OUT / "cover.png",
        subline="Kafka · RabbitMQ",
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
    named = OUT / "MESSAGE-QUEUES.mp4"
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
    base = "/workspace/instagram/reels/reel-message-queues/out"
    publish = (
        f"# Message queues — NOT_PUBLISHED (2026-09-24 08:00 PKT)\n"
        f"\n"
        f"- Topic: Message queues (Kafka/RabbitMQ) — why you need one (Day5 slot1)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption: `{base}/caption.txt`\n"
        f"- Status: NOT_PUBLISHED — awaiting computerUse dual IG+FB publish\n"
        f"- Tags: #messagequeues #kafka #backend #systemdesign #softwareengineer\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish Message Queues Reel (08:00 PKT Sep 24, 2026)\n"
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
        "hook_name": int((LEAD + 5.5) * FPS),
        "learn": int((LEAD + 9.5) * FPS),
        "what": int((LEAD + 14) * FPS),
        "what_diagram": int((LEAD + 20) * FPS),
        "how_flow": int((LEAD + 30) * FPS),
        "how_workers": int((LEAD + 36) * FPS),
        "contrast": int((LEAD + 43) * FPS),
        "takeaway": int((LEAD + 49) * FPS),
        "cta": int((LEAD + 55) * FPS),
        "logo": max(0, int(dur * FPS) - 10),
        "cover_adjacent": int((LEAD + 5.5) * FPS),
    }
    for name, idx in samples.items():
        src = FRAMES / f"f_{idx:05d}.png"
        if src.exists():
            shutil.copy(src, qa / f"{name}.png")
    shutil.copy(OUT / "cover.png", qa / "cover.png")
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "MESSAGE-QUEUES.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "theme.json",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
    print("SPARSE_TERMS=TIMEOUT?,WHY YOU NEED ONE,YOU'LL LEARN,WHAT,HOW,CONTRAST,TAKEAWAY")
