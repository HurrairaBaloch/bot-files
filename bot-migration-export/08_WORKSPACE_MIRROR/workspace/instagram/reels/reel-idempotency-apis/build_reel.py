#!/usr/bin/env python3
"""Idempotency in APIs — why it matters — Day6 slot1 @bytecodemedia
Sparse text ONLY. No karaoke. AndrewNeural ~-8%. Theme from pick_next_theme (forest_mint committed).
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

ROOT = Path("/workspace/instagram/reels/reel-idempotency-apis")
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

THEME = get_theme("forest_mint")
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
# 0.050-6.195 hook | 6.195-9.945 name
# 9.945-16.032 learn | 16.032-29.211 what
# 29.211-43.111 how | 43.111-50.339 takeaway | 50.339-53.967 cta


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


def draw_badge(draw, label="API · IDEMPOTENCY"):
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
    if t < LEAD or v < 9.945:
        return "hook"
    if v < 16.032:
        return "learn"
    if v < 29.211:
        return "what"
    if v < 43.111:
        return "how"
    if v < 50.339:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_what_sequence(draw, img: Image.Image, local_t: float):
    """what local from voice 16.032: def 0-6.495 | put 6.495-10.177 | post 10.177+"""
    if local_t < 6.495:
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 28)
        paste_icon(img, "repeat.svg", ((W - 120) // 2, 520 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(36, 800)
        f2 = font(32, 600)
        lines = [
            ("SAME REQUEST", ACCENT, f1),
            ("SAME EFFECT", WHITE, f1),
            ("as doing it once", MUTED, f2),
        ]
        y = 700 + oy
        for text, col, f in lines:
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 12
        if local_t > 2.5:
            chip(draw, "SAFE RETRIES", W // 2, 1050 + oy, GREEN, min(1, (local_t - 2.5) / 0.3))
    elif local_t < 10.177:
        lt = local_t - 6.495
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 22)
        # PUT + DELETE cards
        for i, (lab, sub, col) in enumerate(
            (("PUT", "replace · same result", GREEN), ("DELETE", "gone · stay gone", ORANGE))
        ):
            x0 = 70 + i * 480
            rr(draw, [x0, 540 + oy, x0 + 440, 900 + oy], r=22, fill=CARD, outline=col, width=3)
            f1 = font(48, 800)
            f2 = font(28, 600)
            tw, _ = ts(draw, lab, f1)
            draw.text((x0 + (440 - tw) // 2, 600 + oy), lab, font=f1, fill=col)
            tw, _ = ts(draw, sub, f2)
            draw.text((x0 + (440 - tw) // 2, 720 + oy), sub, font=f2, fill=WHITE)
        chip(draw, "OFTEN NATURALLY IDEMPOTENT", W // 2, 1050 + oy, GREEN, min(1, max(0, lt - 0.8) / 0.3))
    else:
        lt = local_t - 10.177
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 22)
        rr(draw, [70, 540 + oy, W - 70, 980 + oy], r=24, fill=CARD, outline=RED, width=3)
        f1 = font(56, 800)
        f2 = font(32, 600)
        draw.text((120, 600 + oy), "POST", font=f1, fill=RED)
        draw.text((120, 720 + oy), "not idempotent by default", font=f2, fill=WHITE)
        draw.text((120, 800 + oy), "unless you design it", font=f2, fill=MUTED)
        chip(draw, "DESIGN FOR RETRIES", W // 2, 1100 + oy, GOLD, min(1, max(0, lt - 0.8) / 0.3))
    return draw


def draw_how_sequence(draw, img: Image.Image, local_t: float):
    """how local from 29.211: key 0-3.886 | store 3.886-7.229 | retry 7.229+"""
    if local_t < 3.886:
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)
        # Client box
        rr(draw, [70, 540 + oy, 420, 780 + oy], r=20, fill=CARD, outline=ACCENT, width=3)
        f = font(28, 700)
        draw.text((120, 580 + oy), "CLIENT", font=f, fill=ACCENT)
        paste_icon(img, "key-round.svg", (160, 640 + oy), 80, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        # Arrow
        draw.line([(440, 660 + oy), (640, 660 + oy)], fill=ACCENT, width=5)
        draw.polygon([(640, 640 + oy), (680, 660 + oy), (640, 680 + oy)], fill=ACCENT)
        # API box
        rr(draw, [700, 540 + oy, W - 70, 780 + oy], r=20, fill=CARD, outline=GREEN, width=3)
        draw.text((760, 580 + oy), "API", font=f, fill=GREEN)
        paste_icon(img, "server.svg", (800, 640 + oy), 80, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        chip(draw, "Idempotency-Key: abc-123", W // 2, 920 + oy, GOLD, min(1, max(0, local_t - 0.6) / 0.3))
        chip(draw, "UNIQUE KEY PER ATTEMPT", W // 2, 1060 + oy, ACCENT, min(1, max(0, local_t - 1.5) / 0.3))
    elif local_t < 7.229:
        lt = local_t - 3.886
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 22)
        # Server stores
        rr(draw, [90, 540 + oy, W - 90, 1000 + oy], r=24, fill=CARD, outline=ACCENT, width=3)
        paste_icon(img, "database.svg", ((W - 100) // 2, 580 + oy), 100, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(30, 600)
        a = "STORE FIRST RESULT"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 720 + oy), a, font=f1, fill=WHITE)
        b = "key → response cached"
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 800 + oy), b, font=f2, fill=MUTED)
        chip(draw, "abc-123  →  201 Created", W // 2, 1100 + oy, GREEN, min(1, max(0, lt - 0.8) / 0.3))
    else:
        lt = local_t - 7.229
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 22)
        # Duplicate request → same response
        # Two request chips + check
        paste_icon(img, "refresh-cw.svg", ((W - 110) // 2, 520 + oy), 110, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(36, 800)
        f2 = font(30, 600)
        a = "RETRY · SAME KEY"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 680 + oy), a, font=f1, fill=ACCENT)
        # result cards
        rr(draw, [90, 780 + oy, W - 90, 1040 + oy], r=22, fill=CARD, outline=GREEN, width=3)
        paste_icon(img, "check.svg", (130, 840 + oy), 70, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        draw.text((230, 830 + oy), "SAME RESPONSE", font=font(34, 800), fill=GREEN)
        draw.text((230, 900 + oy), "no second charge", font=f2, fill=WHITE)
        draw.text((230, 950 + oy), "no duplicate create", font=f2, fill=MUTED)
        if lt > 2.0:
            chip(draw, "IDEMPOTENT ✓", W // 2, 1160 + oy, GREEN, min(1, (lt - 2.0) / 0.3))
    return draw


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw)
        v = t - LEAD
        show_name = v >= 6.195
        if not show_name:
            sparse_term(draw, "DOUBLE CHARGE?", y=SAFE_TOP + 110, color=RED)
            p = ease_out(min(1.0, local_t / 0.35))
            oy = int((1 - p) * 40)
            paste_icon(img, "credit-card.svg", ((W - 130) // 2, 520 + oy // 2), 130, alpha=min(1, max(0.01, local_t / 0.4)))
            draw = ImageDraw.Draw(img)
            lines = [
                ("Double-tap Pay", WHITE, 44),
                ("customer charged", ORANGE, 40),
                ("TWICE", RED, 56),
            ]
            y = 700 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if local_t > 3.5:
                chip(draw, "UNLESS API IS IDEMPOTENT", W // 2, 1100, ACCENT, min(1, (local_t - 3.5) / 0.3))
        else:
            sparse_term(draw, "IDEMPOTENCY", y=SAFE_TOP + 110, color=ACCENT)
            p = ease_out(min(1.0, (v - 6.195) / 0.35))
            oy = int((1 - p) * 30)
            paste_icon(img, "shield-check.svg", ((W - 120) // 2, 540 + oy), 120, alpha=max(0.01, p))
            draw = ImageDraw.Draw(img)
            lines = [
                ("Idempotency in APIs", WHITE, 42),
                ("why it matters", GOLD, 40),
            ]
            y = 720 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if v > 8.5:
                chip(draw, "SAFE RETRIES", W // 2, 1100, GREEN, min(1, (v - 8.5) / 0.3))

    elif scene == "learn":
        draw_badge(draw)
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHAT", "same request · same effect", ORANGE),
            (2.0, "HOW", "Idempotency-Key flow", GREEN),
        ]
        yy = 580
        for start, lab, sub, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 170], r=22, fill=CARD, outline=col, width=3)
            f1 = font(48, 800)
            f2 = font(30, 600)
            draw.text((130, yy + soy + 40), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 70), sub, font=f2, fill=WHITE)
            yy += 200
        paste_icon(img, "key-round.svg", ((W - 80) // 2, 1080), 80, alpha=min(1, max(0.01, local_t / 0.5)))
        if local_t > 4.0:
            chip(draw, "RETRIES STAY SAFE", W // 2, 1220, GOLD, min(1, (local_t - 4.0) / 0.3))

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
        rows = [
            (0.0, "DESIGN FOR RETRIES", "networks will fail", ORANGE),
            (2.0, "IDEMPOTENT WRITES", "same key · same effect", GREEN),
            (4.0, "SAVE YOUR USERS", "no double charge", ACCENT),
        ]
        yy = 540
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 140], r=22, fill=CARD, outline=col, width=3)
            f1 = font(32, 800)
            f2 = font(26, 600)
            draw.text((130, yy + soy + 35), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 50), sub, font=f2, fill=WHITE)
            yy += 160
        if local_t > 5.5:
            chip(draw, "IDEMPOTENT ENDPOINTS SAVE YOU", W // 2, 1120, GOLD, min(1, (local_t - 5.5) / 0.3))

    elif scene == "cta":
        draw_badge(draw)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "sparkles.svg", ((W - 120) // 2, 560 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(42, 800)
        f2 = font(38, 800)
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
        chip(draw, "MORE API PATTERNS", W // 2, 1100 + oy, GOLD, min(1, max(0, local_t - 1.0) / 0.3))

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
        title="API Idempotency",
        topic_key="api",
        out_path=OUT / "cover.png",
        subline="Why Safe Retries Matter",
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
    named = OUT / "IDEMPOTENCY-APIS.mp4"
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
    base = "/workspace/instagram/reels/reel-idempotency-apis/out"
    publish = (
        f"# Idempotency in APIs — NOT_PUBLISHED (2026-09-25 08:00 PKT)\n"
        f"\n"
        f"- Topic: Idempotency in APIs — why it matters (Day6 slot1)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption SEO: `{base}/caption_seo.txt`\n"
        f"- Caption: `{base}/caption.txt`\n"
        f"- Status: NOT_PUBLISHED — awaiting computerUse dual IG+FB publish\n"
        f"- Tags: #softwareengineering #idempotency #apidesign #api #restapi\n"
        f"- QA: sparse labels only; no karaoke; safe zones respected; cover via make_cover (api/unplug SVG)\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish Idempotency in APIs Reel (08:00 PKT Sep 25, 2026)\n"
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
        "2. Before upload: open Reels tab and confirm Idempotency is NOT already posted.\n"
        f"3. Create a new Reel; upload `{base}/reel.mp4`.\n"
        f"4. Set custom cover/thumbnail to `{base}/cover.png` (not a random frame).\n"
        "5. Paste the caption above exactly (from caption_seo.txt). Confirm text is visible BEFORE Share.\n"
        "6. Set Alt text if offered: \"Idempotency in APIs explained — safe retries with Idempotency-Key\".\n"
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
        "hook_name": int((LEAD + 7.5) * FPS),
        "learn": int((LEAD + 12) * FPS),
        "what_def": int((LEAD + 18) * FPS),
        "what_put": int((LEAD + 24) * FPS),
        "what_post": int((LEAD + 27.5) * FPS),
        "how_key": int((LEAD + 31) * FPS),
        "how_store": int((LEAD + 34.5) * FPS),
        "how_retry": int((LEAD + 39) * FPS),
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
        OUT / "IDEMPOTENCY-APIS.mp4",
        OUT / "caption.txt",
        OUT / "caption_seo.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "theme.json",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
