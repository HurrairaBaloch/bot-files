#!/usr/bin/env python3
"""Why your LLM API bill is high — Day4 slot5 @bytecodemedia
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

ROOT = Path("/workspace/instagram/reels/reel-llm-api-bill")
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
# 0.050-4.184 hook claim | 4.184-6.956 name topic
# 6.956-11.372 learn | 11.372-24.755 what
# 24.755-29.497 how io | 29.497-34.551 context
# 34.551-39.225 history | 39.225-44.429 retries
# 44.429-50.964 takeaway | 50.964-54.687 cta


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


def draw_badge(draw, label="LLM BILL"):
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
        for cand in (ASSETS / f"{name}.svg", ICON_DIR / f"{name}.svg", ICON_DIR / f"lucide-{name}.svg"):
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


def cost_bar(draw, x, y, max_w, h, fill_frac, color, label, sub, progress=1.0):
    p = ease_out(progress)
    if p <= 0:
        return
    rr(draw, [x, y, x + max_w, y + h], r=14, fill=CARD, outline=DIM, width=2)
    fw = int(max_w * fill_frac * p)
    if fw > 20:
        rr(draw, [x, y, x + fw, y + h], r=14, fill=color, outline=color, width=0)
    f1 = font(28, 800)
    f2 = font(24, 600)
    draw.text((x + 18, y + 14), label, font=f1, fill=WHITE)
    tw, _ = ts(draw, sub, f2)
    draw.text((x + max_w - 18 - tw, y + 18), sub, font=f2, fill=SOFT)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 6.956:
        return "hook"
    if v < 11.372:
        return "learn"
    if v < 24.755:
        return "what"
    if v < 29.497:
        return "how_io"
    if v < 34.551:
        return "how_context"
    if v < 39.225:
        return "how_history"
    if v < 44.429:
        return "how_retries"
    if v < 50.964:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_token_bars(draw, local_t: float):
    """Input vs output cost bars — output taller/more expensive."""
    cost_bar(draw, 90, 560, W - 180, 110, 0.45, ACCENT, "INPUT", "prompt $", min(1, local_t / 0.4))
    if local_t > 0.8:
        cost_bar(draw, 90, 720, W - 180, 110, 0.85, ORANGE, "OUTPUT", "reply $$$", min(1, (local_t - 0.8) / 0.4))
    if local_t > 1.8:
        chip(draw, "OUTPUT COSTS MORE", W // 2, 920, GOLD, min(1, (local_t - 1.8) / 0.3))
    if local_t > 2.6:
        # silent multipliers row
        items = [
            (0.0, "CONTEXT", RED),
            (0.35, "HISTORY", ORANGE),
            (0.7, "RETRIES", PURPLE),
        ]
        for start, lab, col in items:
            chip(draw, lab, 220 + items.index((start, lab, col)) * 280, 1080, col, min(1, (local_t - 2.6 - start) / 0.3))


def draw_io_charge(draw, img: Image.Image, local_t: float):
    """Every call = input tokens + output tokens."""
    node_box(draw, 270, 620, 280, 120, "YOU", GREEN, ease_out(min(1, local_t / 0.35)), font_size=32)
    paste_icon(img, "openai.svg", (810 - 40, 560), 80, alpha=max(0.01, ease_out(min(1, max(0, local_t - 0.2) / 0.35))))
    draw = ImageDraw.Draw(img)
    node_box(draw, 810, 620, 280, 120, "LLM API", ACCENT, ease_out(min(1, max(0, local_t - 0.2) / 0.35)), font_size=30)

    if local_t > 0.9:
        progress = ease_in_out(min(1, (local_t - 0.9) / 1.0))
        x1, x2 = 410, 670
        draw_arrow(draw, x1, 620, x1 + int((x2 - x1) * max(0.2, progress)), 620, color=GREEN, width=5)
        chip(draw, "INPUT TOKENS", W // 2, 740, GREEN, min(1, (local_t - 1.0) / 0.3))

    if local_t > 2.2:
        progress = ease_in_out(min(1, (local_t - 2.2) / 1.0))
        x1, x2 = 670, 410
        draw_arrow(draw, x1, 860, x1 - int((x1 - x2) * max(0.2, progress)), 860, color=ORANGE, width=5)
        chip(draw, "OUTPUT TOKENS", W // 2, 980, ORANGE, min(1, (local_t - 2.4) / 0.3))

    if local_t > 3.6:
        chip(draw, "BOTH ARE BILLED", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.6) / 0.3))
    return draw


def draw_context_stuff(draw, img: Image.Image, local_t: float):
    """Paste whole docs into context — pay for every token."""
    paste_icon(img, "file-text.svg", ((W - 100) // 2, 540), 100, alpha=max(0.01, ease_out(min(1, local_t / 0.4))))
    draw = ImageDraw.Draw(img)
    f = font(36, 800)
    title = "WHOLE DOCUMENT"
    tw, _ = ts(draw, title, f)
    draw.text(((W - tw) // 2, 670), title, font=f, fill=WHITE)

    if local_t > 0.8:
        # growing context stack
        for i in range(4):
            sp = ease_out(max(0, min(1, (local_t - 0.8 - i * 0.25) / 0.25)))
            if sp <= 0:
                continue
            yy = 780 + i * 70
            soy = int((1 - sp) * 16)
            rr(draw, [120, yy + soy, W - 120, yy + soy + 56], r=12, fill=CARD, outline=ORANGE if i > 1 else ACCENT, width=2)
            lab = ["README.md", "docs/*.md", "full PDF", "+ more…"][i]
            f2 = font(26, 700)
            draw.text((150, yy + soy + 12), lab, font=f2, fill=SOFT if i < 3 else RED)

    if local_t > 3.0:
        chip(draw, "PAY FOR EVERY TOKEN", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 3.0) / 0.3))
    return draw


def draw_history_loop(draw, img: Image.Image, local_t: float):
    """Chat history re-sent every turn."""
    # conversation bubbles growing
    turns = [
        (0.0, "Turn 1", "hi", ACCENT),
        (0.5, "Turn 2", "+ prior", GREEN),
        (1.0, "Turn 3", "+ all prior", ORANGE),
        (1.5, "Turn 4", "FULL HISTORY", RED),
    ]
    yy = 560
    for start, lab, sub, col in turns:
        sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
        if sp <= 0:
            continue
        soy = int((1 - sp) * 20)
        rr(draw, [90, yy + soy, W - 90, yy + soy + 120], r=18, fill=CARD, outline=col, width=3)
        f1 = font(34, 800)
        f2 = font(26, 600)
        draw.text((130, yy + soy + 28), lab, font=f1, fill=col)
        tw2, _ = ts(draw, sub, f2)
        draw.text((W - 90 - 40 - tw2, yy + soy + 40), sub, font=f2, fill=WHITE)
        yy += 140

    if local_t > 2.8:
        # loop arrow hint
        chip(draw, "RE-SENT EVERY TURN", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 2.8) / 0.3))
    return draw


def draw_retries(draw, img: Image.Image, local_t: float):
    """Retries / tool loops multiply calls."""
    paste_icon(img, "wrench.svg", ((W - 90) // 2, 540), 90, alpha=max(0.01, ease_out(min(1, local_t / 0.4))))
    draw = ImageDraw.Draw(img)

    calls = [
        (0.4, "CALL 1", ACCENT, 1),
        (1.0, "CALL 2", ORANGE, 2),
        (1.6, "CALL 3", RED, 3),
    ]
    for start, lab, col, mult in calls:
        sp = ease_out(max(0, min(1, (local_t - start) / 0.3)))
        if sp <= 0:
            continue
        cx = 220 + (mult - 1) * 280
        node_box(draw, cx, 780, 220, 100, lab, col, sp, font_size=28)
        chip(draw, f"×{mult}", cx, 920, col, sp)

    if local_t > 2.4:
        f = font(40, 800)
        msg = "SAME WORK"
        tw, _ = ts(draw, msg, f)
        draw.text(((W - tw) // 2, 1040), msg, font=f, fill=WHITE)
        chip(draw, "TRIPLE THE BILL", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 2.6) / 0.3))
    return draw


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "LLM BILL")
        sparse_term(draw, "LLM BILL", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        paste_icon(img, "openai.svg", ((W - 140) // 2, 520 + oy // 2), 140, alpha=min(1, max(0.01, local_t / 0.4)))
        draw = ImageDraw.Draw(img)
        show_name = local_t > 4.0  # ~voice 4.184 with lead
        if show_name:
            lines = [
                ("Why your LLM", ACCENT, 48),
                ("API bill is high", WHITE, 48),
            ]
            y = 740 + oy
        else:
            lines = [
                ("Your LLM bill exploded —", WHITE, 40),
                ("and it wasn't the model.", ORANGE, 40),
            ]
            y = 740 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 14
        if local_t > 1.8 and not show_name:
            chip(draw, "NOT THE MODEL", W // 2, 1100, RED, min(1, (local_t - 1.8) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "LLM BILL")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHAT", "drives the cost", GREEN),
            (0.6, "HOW", "tokens multiply", ORANGE),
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
        draw_badge(draw, "LLM BILL")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=GREEN)
        draw_token_bars(draw, local_t)

    elif scene == "how_io":
        draw_badge(draw, "LLM BILL")
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)
        draw_io_charge(draw, img, local_t)

    elif scene == "how_context":
        draw_badge(draw, "LLM BILL")
        sparse_term(draw, "CONTEXT", y=SAFE_TOP + 110, color=ORANGE)
        draw_context_stuff(draw, img, local_t)

    elif scene == "how_history":
        draw_badge(draw, "LLM BILL")
        sparse_term(draw, "HISTORY", y=SAFE_TOP + 110, color=GOLD)
        draw_history_loop(draw, img, local_t)

    elif scene == "how_retries":
        draw_badge(draw, "LLM BILL")
        sparse_term(draw, "RETRIES", y=SAFE_TOP + 110, color=RED)
        draw_retries(draw, img, local_t)

    elif scene == "takeaway":
        draw_badge(draw, "LLM BILL")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "TOKENS", "input + output", ACCENT),
            (0.7, "CONTEXT", "docs you paste", ORANGE),
            (1.4, "RETRIES", "loops multiply $", RED),
            (2.1, "NOT JUST", "the model name", GREEN),
        ]
        yy = 540
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 130], r=22, fill=CARD, outline=col, width=3)
            f1 = font(36, 800)
            f2 = font(26, 600)
            draw.text((130, yy + soy + 30), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 48), sub, font=f2, fill=WHITE)
            yy += 150

    elif scene == "cta":
        draw_badge(draw, "LLM BILL")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "openai.svg", ((W - 120) // 2, 600 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(44, 800)
        a = "Follow for clearer"
        b = "AI engineering"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 780 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 870 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 1000 + oy), hndl, font=f3, fill=SOFT)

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
        title="LLM API Bill",
        topic_key="openai",
        out_path=OUT / "cover.png",
        subline="tokens · context · retries",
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
    named = OUT / "LLM-API-BILL.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Why your LLM API bill is high — it's usually not the model.\n"
        "\n"
        "WHAT: APIs bill by tokens — your input prompt + the model's output reply. Output usually costs more. Long context, chat history, and retries add up silently.\n"
        "\n"
        "HOW:\n"
        "• Every call charges input tokens AND output tokens.\n"
        "• Paste whole docs into context → you pay for every token.\n"
        "• Chat history is re-sent every turn → billed again.\n"
        "• Retries / tool loops multiply calls → same work, bigger bill.\n"
        "\n"
        "Takeaway: tokens, context, and retries drive the spike — not just the model name.\n"
        "\n"
        "Follow @bytecodemedia for clearer AI engineering.\n"
        "\n"
        "#llm #apitokens #aiengineering #backend #techtips\n"
        "@bytecodemedia\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


def write_publish_docs(duration: float):
    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    base = "/workspace/instagram/reels/reel-llm-api-bill/out"
    publish = (
        f"# Why your LLM API bill is high — NOT_PUBLISHED (2026-09-23 20:30 PKT)\n"
        f"\n"
        f"- Topic: Why your LLM API bill is high (Day4 slot5)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption: `{base}/caption.txt`\n"
        f"- Status: NOT_PUBLISHED — awaiting computerUse dual IG+FB publish\n"
        f"- Tags: #llm #apitokens #aiengineering #backend #techtips\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish LLM API Bill Reel (20:30 PKT Sep 23, 2026)\n"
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
        "hook_name": int((LEAD + 5.0) * FPS),
        "learn": int((LEAD + 8.5) * FPS),
        "what": int((LEAD + 16) * FPS),
        "how_io": int((LEAD + 26.5) * FPS),
        "how_context": int((LEAD + 31.5) * FPS),
        "how_history": int((LEAD + 36.5) * FPS),
        "how_retries": int((LEAD + 41.5) * FPS),
        "takeaway": int((LEAD + 47) * FPS),
        "cta": int((LEAD + 52) * FPS),
        "logo": max(0, int(dur * FPS) - 10),
    }
    for name, idx in samples.items():
        src = FRAMES / f"f_{idx:05d}.png"
        if src.exists():
            shutil.copy(src, qa / f"{name}.png")
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "LLM-API-BILL.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "theme.json",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
    print("SPARSE_TERMS=LLM BILL,YOU'LL LEARN,WHAT,HOW,CONTEXT,HISTORY,RETRIES,TAKEAWAY")
