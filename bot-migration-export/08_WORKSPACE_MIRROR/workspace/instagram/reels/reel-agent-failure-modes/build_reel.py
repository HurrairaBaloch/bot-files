#!/usr/bin/env python3
"""Common agent failure modes — Day5 slot5 (agentic set ends) @bytecodemedia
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
from palettes import get_theme, pick_next_theme, theme_constants  # noqa: E402  # pick_next_theme available; locked below
from thumbnail import make_cover  # noqa: E402

ROOT = Path("/workspace/instagram/reels/reel-agent-failure-modes")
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

THEME = get_theme('ink_emerald')  # pick_next_theme(commit=True) already ran once → ink_emerald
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
# 0.050-8.410 hook | 8.410-12.282 name
# 12.282-17.989 learn | 17.989-29.361 what
# 29.361-37.269 how_loop | 37.269-44.293 how_args | 44.293-51.902 how_blind
# 51.902-59.021 takeaway | 59.021-63.600 cta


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


def draw_badge(draw, label="AGENT · FAIL"):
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
    if t < LEAD or v < 12.282:
        return "hook"
    if v < 17.989:
        return "learn"
    if v < 29.361:
        return "what"
    if v < 51.902:
        return "how"
    if v < 59.021:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_what_sequence(draw, img: Image.Image, local_t: float):
    """what: predictable failures → big three cards."""
    # Phase A 0-4.2: predictable (voice 17.989-22.214)
    # Phase B 4.2+: big three (22.214-29.361)
    if local_t < 4.2:
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 28)
        paste_icon(img, "circle-alert.svg", ((W - 120) // 2, 520 + oy), 120, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(30, 600)
        a = "PREDICTABLE"
        b = "not random failures"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 700 + oy), a, font=f1, fill=ORANGE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 780 + oy), b, font=f2, fill=WHITE)
        if local_t > 1.8:
            chip(draw, "SAME PATTERNS REPEAT", W // 2, 1000, RED, min(1, (local_t - 1.8) / 0.3))
    else:
        lt = local_t - 4.2
        rows = [
            (0.0, "1 · LOOPS", "infinite tool calls", "refresh-cw.svg", RED),
            (1.6, "2 · BAD ARGS", "hallucinated params", "circle-x.svg", ORANGE),
            (3.2, "3 · BLIND", "ignores tool results", "eye.svg", GOLD),
        ]
        yy = 520
        for start, lab, sub, ic, col in rows:
            sp = ease_out(max(0, min(1, (lt - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 160], r=22, fill=CARD, outline=col, width=3)
            paste_icon(img, ic, (120, yy + soy + 40), 64, alpha=max(0.01, sp))
            draw = ImageDraw.Draw(img)
            f1 = font(34, 800)
            f2 = font(26, 600)
            draw.text((210, yy + soy + 35), lab, font=f1, fill=col)
            draw.text((210, yy + soy + 90), sub, font=f2, fill=WHITE)
            yy += 180
    return draw


def draw_how_sequence(draw, img: Image.Image, local_t: float):
    """how: loop → bad args → blind, each with FIX chip."""
    # 0-7.908 loop | 7.908-14.932 args | 14.932+ blind
    if local_t < 7.908:
        # explain then fix at ~4.905 (34.266-29.361)
        show_fix = local_t >= 4.905
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)
        rr(draw, [70, 520 + oy, W - 70, 900 + oy], r=22, fill=CARD, outline=RED, width=3)
        paste_icon(img, "refresh-cw.svg", (120, 560 + oy), 80, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(28, 600)
        draw.text((230, 555 + oy), "1 · LOOP", font=f1, fill=RED)
        draw.text((230, 630 + oy), "no stop condition", font=f2, fill=WHITE)
        draw.text((230, 690 + oy), "tools called forever", font=f2, fill=MUTED)
        if local_t > 1.5 and not show_fix:
            chip(draw, "INFINITE TOOL LOOP", W // 2, 1020 + oy, RED, min(1, (local_t - 1.5) / 0.3))
        if show_fix:
            lt = local_t - 4.905
            sp = ease_out(min(1, lt / 0.35))
            soy = int((1 - sp) * 18)
            rr(draw, [90, 960 + soy, W - 90, 1200 + soy], r=22, fill=CARD, outline=GREEN, width=3)
            paste_icon(img, "shield-check.svg", (130, 1000 + soy), 64, alpha=max(0.01, sp))
            draw = ImageDraw.Draw(img)
            draw.text((220, 990 + soy), "FIX", font=f1, fill=GREEN)
            draw.text((220, 1060 + soy), "max steps + stop rules", font=f2, fill=WHITE)
            chip(draw, "SET A HARD STOP", W // 2, 1280 + soy, GREEN, sp)
    elif local_t < 14.932:
        lt = local_t - 7.908
        show_fix = lt >= 4.103
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 24)
        rr(draw, [70, 520 + oy, W - 70, 900 + oy], r=22, fill=CARD, outline=ORANGE, width=3)
        paste_icon(img, "circle-x.svg", (120, 560 + oy), 80, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(28, 600)
        draw.text((230, 555 + oy), "2 · BAD ARGS", font=f1, fill=ORANGE)
        draw.text((230, 630 + oy), "invents parameters", font=f2, fill=WHITE)
        draw.text((230, 690 + oy), "that do not exist", font=f2, fill=MUTED)
        if lt > 1.2 and not show_fix:
            chip(draw, "HALLUCINATED PARAMS", W // 2, 1020 + oy, ORANGE, min(1, (lt - 1.2) / 0.3))
        if show_fix:
            ft = lt - 4.103
            sp = ease_out(min(1, ft / 0.35))
            soy = int((1 - sp) * 18)
            rr(draw, [90, 960 + soy, W - 90, 1200 + soy], r=22, fill=CARD, outline=GREEN, width=3)
            paste_icon(img, "list-checks.svg", (130, 1000 + soy), 64, alpha=max(0.01, sp))
            draw = ImageDraw.Draw(img)
            draw.text((220, 990 + soy), "FIX", font=f1, fill=GREEN)
            draw.text((220, 1060 + soy), "schema validation first", font=f2, fill=WHITE)
            chip(draw, "VALIDATE BEFORE CALL", W // 2, 1280 + soy, GREEN, sp)
    else:
        lt = local_t - 14.932
        show_fix = lt >= 5.285
        p = ease_out(min(1, lt / 0.35))
        oy = int((1 - p) * 24)
        rr(draw, [70, 520 + oy, W - 70, 900 + oy], r=22, fill=CARD, outline=GOLD, width=3)
        paste_icon(img, "eye.svg", (120, 560 + oy), 80, alpha=max(0.01, p))
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(28, 600)
        draw.text((230, 555 + oy), "3 · BLIND", font=f1, fill=GOLD)
        draw.text((230, 630 + oy), "skips the observation", font=f2, fill=WHITE)
        draw.text((230, 690 + oy), "retries the wrong action", font=f2, fill=MUTED)
        if lt > 1.2 and not show_fix:
            chip(draw, "IGNORES TOOL RESULT", W // 2, 1020 + oy, GOLD, min(1, (lt - 1.2) / 0.3))
        if show_fix:
            ft = lt - 5.285
            sp = ease_out(min(1, ft / 0.35))
            soy = int((1 - sp) * 18)
            rr(draw, [90, 960 + soy, W - 90, 1200 + soy], r=22, fill=CARD, outline=GREEN, width=3)
            paste_icon(img, "check.svg", (130, 1000 + soy), 64, alpha=max(0.01, sp))
            draw = ImageDraw.Draw(img)
            draw.text((220, 990 + soy), "FIX", font=f1, fill=GREEN)
            draw.text((220, 1060 + soy), "force observe-then-act", font=f2, fill=WHITE)
            chip(draw, "READ BEFORE RETRY", W // 2, 1280 + soy, GREEN, sp)
    return draw


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "AGENT · FAIL")
        v = t - LEAD
        show_name = v >= 8.410
        if not show_name:
            sparse_term(draw, "FAILURE MODE", y=SAFE_TOP + 110, color=ORANGE)
            p = ease_out(min(1.0, local_t / 0.35))
            oy = int((1 - p) * 40)
            paste_icon(img, "refresh-cw.svg", ((W - 130) // 2, 520 + oy // 2), 130, alpha=min(1, max(0.01, local_t / 0.4)))
            draw = ImageDraw.Draw(img)
            lines = [
                ("After multi-agent Part 4", WHITE, 34),
                ("still looping forever?", ORANGE, 42),
            ]
            y = 720 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if local_t > 3.0:
                chip(draw, "NOT THINKING HARDER", W // 2, 1100, RED, min(1, (local_t - 3.0) / 0.3))
        else:
            sparse_term(draw, "AGENT FAILURES", y=SAFE_TOP + 110, color=ACCENT)
            p = ease_out(min(1.0, (v - 8.410) / 0.35))
            oy = int((1 - p) * 30)
            paste_icon(img, "circle-alert.svg", ((W - 120) // 2, 540 + oy), 120, alpha=max(0.01, p))
            draw = ImageDraw.Draw(img)
            lines = [
                ("Common failure modes", WHITE, 40),
                ("agentic series ends", GOLD, 34),
            ]
            y = 720 + oy
            for text, col, sz in lines:
                f = font(sz, 800)
                tw, th = ts(draw, text, f)
                draw.text(((W - tw) // 2, y), text, font=f, fill=col)
                y += th + 14
            if v > 10.3:
                chip(draw, "3 MODES THAT KILL RELIABILITY", W // 2, 1100, RED, min(1, (v - 10.3) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "AGENT · FAIL")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHAT", "3 failure modes", ORANGE),
            (1.4, "HOW", "to spot each one", GREEN),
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
        paste_icon(img, "bot.svg", ((W - 80) // 2, 1080), 80, alpha=min(1, max(0.01, local_t / 0.5)))

    elif scene == "what":
        draw_badge(draw, "AGENT · FAIL")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=GREEN)
        draw_what_sequence(draw, img, local_t)

    elif scene == "how":
        draw_badge(draw, "AGENT · FAIL")
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)
        draw_how_sequence(draw, img, local_t)

    elif scene == "takeaway":
        draw_badge(draw, "AGENT · FAIL")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "LOOPS", "max steps + stop rules", RED),
            (1.4, "BAD ARGS", "schema validation", ORANGE),
            (2.8, "IGNORED RESULTS", "observe-then-act", GOLD),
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
        paste_icon(img, "shield-check.svg", ((W - 70) // 2, 1120), 70, alpha=min(1, max(0.01, local_t / 0.5)))

    elif scene == "cta":
        draw_badge(draw, "AGENT · FAIL")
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
        chip(draw, "AGENTIC SERIES COMPLETE", W // 2, 1100 + oy, GOLD, min(1, max(0, local_t - 1.0) / 0.3))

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
        title="Agent Failures",
        topic_key="agent",
        out_path=OUT / "cover.png",
        subline="3 Modes · Series Ends",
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
    named = OUT / "AGENT-FAILURE-MODES.mp4"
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
    base = "/workspace/instagram/reels/reel-agent-failure-modes/out"
    publish = (
        f"# Agent Failure Modes — NOT_PUBLISHED (2026-09-24 20:30 PKT)\n"
        f"\n"
        f"- Topic: Common agent failure modes (agentic set ends) (Day5 slot5)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption: `{base}/caption.txt`\n"
        f"- Status: NOT_PUBLISHED — awaiting computerUse dual IG+FB publish\n"
        f"- Tags: #aiagents #llm #backend #softwareengineer #aiengineering\n"
        f"- QA: sparse labels only; no karaoke; safe zones respected; cover via make_cover (bot SVG)\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish Agent Failure Modes Reel (20:30 PKT Sep 24, 2026)\n"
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
        "hook_name": int((LEAD + 9.5) * FPS),
        "learn": int((LEAD + 14) * FPS),
        "what_predict": int((LEAD + 19) * FPS),
        "what_three": int((LEAD + 25) * FPS),
        "how_loop": int((LEAD + 31) * FPS),
        "how_loop_fix": int((LEAD + 35) * FPS),
        "how_args": int((LEAD + 39) * FPS),
        "how_args_fix": int((LEAD + 42.5) * FPS),
        "how_blind": int((LEAD + 46) * FPS),
        "how_blind_fix": int((LEAD + 50.5) * FPS),
        "takeaway": int((LEAD + 54) * FPS),
        "cta": int((LEAD + 60) * FPS),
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
        OUT / "AGENT-FAILURE-MODES.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "theme.json",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
