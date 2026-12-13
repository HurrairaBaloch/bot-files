#!/usr/bin/env python3
"""Rate limiting Part 3 — Sliding vs fixed window. @bytecodemedia
Sparse text ONLY: RATE LIMIT / SLIDING VS FIXED / FIXED WINDOW / SLIDING WINDOW /
BURST EDGE / SMOOTH / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s. Series style navy+cyan.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-rate-limit-part3-sliding-window")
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
# 0.050-9.130 hook | 9.130-15.692 learn | 15.692-19.633 fixed_reset
# 19.633-24.021 burst_edge | 24.021-28.885 sliding | 28.885-31.779 smooth
# 31.779-37.051 takeaway | 37.051-40.679 cta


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


def draw_badge(draw, label="RATE LIMIT"):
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


def draw_window_bar(draw, x0, y0, x1, y1, fill_frac, outline, fill_color):
    """Horizontal window bar with fill from left."""
    rr(draw, [x0, y0, x1, y1], r=16, fill=CARD, outline=outline, width=3)
    inner_pad = 8
    usable = (x1 - x0) - inner_pad * 2
    fw = int(usable * max(0.0, min(1.0, fill_frac)))
    if fw > 8:
        rr(
            draw,
            [x0 + inner_pad, y0 + inner_pad, x0 + inner_pad + fw, y1 - inner_pad],
            r=10,
            fill=fill_color,
        )


def draw_fixed_windows(draw, local_t, highlight_burst=False):
    """Two adjacent fixed windows on a timeline; show reset + optional stack burst."""
    # Timeline axis
    ax0, ax1 = 120, W - 120
    ay = 780
    draw.line([(ax0, ay), (ax1, ay)], fill=DIM, width=4)
    # Window A and B
    mid = (ax0 + ax1) // 2
    win_h = 90
    # progress through a cycle: 0..1 reset mid-way then refill
    cycle = (local_t % 3.2) / 3.2
    # Window A fill builds then snaps to 0 at cycle~0.5 if reset scene
    if highlight_burst:
        # Near boundary: both windows nearly full
        fill_a = 0.85 + 0.1 * math.sin(local_t * 3)
        fill_b = min(1.0, 0.3 + local_t * 0.25)
        outline_a, outline_b = ORANGE, RED
        col_a, col_b = ORANGE, RED
    else:
        # Reset every N: fill grows then resets
        if cycle < 0.85:
            fill_a = cycle / 0.85
        else:
            fill_a = 0.0
        fill_b = 0.0
        outline_a, outline_b = ACCENT, DIM
        col_a, col_b = ACCENT, DIM

    # Window A
    rr(draw, [ax0, ay - win_h - 20, mid - 10, ay - 10], r=18, fill=CARD, outline=outline_a, width=3)
    ia = ax0 + 12
    usable_a = (mid - 10) - ax0 - 24
    fw = int(usable_a * fill_a)
    if fw > 6:
        rr(draw, [ia, ay - win_h - 8, ia + fw, ay - 22], r=10, fill=col_a)
    f = font(28, 800)
    lab = "WINDOW 1"
    tw, _ = ts(draw, lab, f)
    draw.text(((ax0 + mid - 10) // 2 - tw // 2, ay - win_h - 70), lab, font=f, fill=outline_a)

    # Window B
    rr(draw, [mid + 10, ay - win_h - 20, ax1, ay - 10], r=18, fill=CARD, outline=outline_b, width=3)
    ib = mid + 22
    usable_b = ax1 - mid - 10 - 24
    fw2 = int(usable_b * fill_b)
    if fw2 > 6:
        rr(draw, [ib, ay - win_h - 8, ib + fw2, ay - 22], r=10, fill=col_b)
    lab2 = "WINDOW 2"
    tw, _ = ts(draw, lab2, f)
    draw.text(((mid + 10 + ax1) // 2 - tw // 2, ay - win_h - 70), lab2, font=f, fill=outline_b)

    # Boundary marker
    draw.line([(mid, ay - win_h - 100), (mid, ay + 30)], fill=GOLD if highlight_burst else MUTED, width=3)
    f2 = font(24, 700)
    btxt = "BOUNDARY" if highlight_burst else "reset"
    tw, _ = ts(draw, btxt, f2)
    draw.text((mid - tw // 2, ay + 40), btxt, font=f2, fill=GOLD if highlight_burst else MUTED)

    # Request dots stacking near boundary when burst
    if highlight_burst:
        for i in range(6):
            sp = ease_out(max(0, min(1, (local_t - i * 0.18) / 0.25)))
            if sp <= 0:
                continue
            x = mid - 60 + i * 28
            y = ay + 100
            r = 14
            draw.ellipse([x - r, y - r, x + r, y + r], fill=RED if i >= 3 else ORANGE)
        # stacked count label
        f3 = font(36, 800)
        msg = "2× LIMIT"
        tw, _ = ts(draw, msg, f3)
        draw.text(((W - tw) // 2, ay + 160), msg, font=f3, fill=RED)


def draw_sliding_window(draw, local_t):
    """Continuous lookback window sliding across a request timeline."""
    ax0, ax1 = 120, W - 120
    ay = 860
    draw.line([(ax0, ay), (ax1, ay)], fill=DIM, width=4)

    # Place request dots along timeline
    n_dots = 12
    span = ax1 - ax0
    for i in range(n_dots):
        x = ax0 + int(span * (i + 0.5) / n_dots)
        # animate appearance
        if local_t < i * 0.12:
            continue
        draw.ellipse([x - 12, ay - 12, x + 12, ay + 12], fill=ACCENT)

    # Sliding window of width ~40% moving continuously
    win_w = int(span * 0.42)
    # position oscillates / slides right then wraps
    slide = (local_t * 0.22) % 1.0
    wx0 = ax0 + int((span - win_w) * slide)
    wx1 = wx0 + win_w
    # translucent window overlay via outline rect
    rr(draw, [wx0, ay - 110, wx1, ay + 70], r=18, fill=None, outline=GREEN, width=4)
    # inner soft fill bars (draw as darker card)
    rr(draw, [wx0 + 4, ay - 106, wx1 - 4, ay + 66], r=14, fill=(20, 40, 36))
    # redraw dots inside in green
    for i in range(n_dots):
        x = ax0 + int(span * (i + 0.5) / n_dots)
        if local_t < i * 0.12:
            continue
        if wx0 + 20 <= x <= wx1 - 20:
            draw.ellipse([x - 14, ay - 14, x + 14, ay + 14], fill=GREEN)
        else:
            draw.ellipse([x - 12, ay - 12, x + 12, ay + 12], fill=DIM)

    f = font(30, 800)
    lab = "last N seconds"
    tw, _ = ts(draw, lab, f)
    draw.text(((wx0 + wx1) // 2 - tw // 2, ay - 160), lab, font=f, fill=GREEN)

    # count inside window
    count = sum(
        1
        for i in range(n_dots)
        if local_t >= i * 0.12
        and wx0 + 20 <= ax0 + int(span * (i + 0.5) / n_dots) <= wx1 - 20
    )
    f2 = font(40, 800)
    ctxt = f"count = {count}"
    tw, _ = ts(draw, ctxt, f2)
    draw.text(((W - tw) // 2, ay + 110), ctxt, font=f2, fill=WHITE)


def draw_compare(draw, local_t):
    """Side-by-side FIXED (spiky) vs SLIDING (smooth) rate graphs."""
    left = [90, 560, 500, 1100]
    right = [580, 560, 990, 1100]
    rr(draw, left, r=22, fill=CARD, outline=ORANGE, width=3)
    rr(draw, right, r=22, fill=CARD, outline=GREEN, width=3)
    f = font(32, 800)
    a, b = "FIXED", "SLIDING"
    tw, _ = ts(draw, a, f)
    draw.text(((left[0] + left[2]) // 2 - tw // 2, 590), a, font=f, fill=ORANGE)
    tw, _ = ts(draw, b, f)
    draw.text(((right[0] + right[2]) // 2 - tw // 2, 590), b, font=f, fill=GREEN)

    # Draw simple bar charts: fixed has spike at edge, sliding flat
    # Fixed bars
    base_y = 1020
    for i, hgt in enumerate([80, 90, 70, 200, 60]):  # spike near boundary
        sp = ease_out(max(0, min(1, (local_t - i * 0.15) / 0.3)))
        if sp <= 0:
            continue
        x = 140 + i * 65
        hh = int(hgt * sp)
        col = RED if hgt >= 180 else ORANGE
        rr(draw, [x, base_y - hh, x + 48, base_y], r=8, fill=col)

    # Sliding bars — smoother
    for i, hgt in enumerate([95, 100, 105, 100, 98]):
        sp = ease_out(max(0, min(1, (local_t - i * 0.15) / 0.3)))
        if sp <= 0:
            continue
        x = 630 + i * 65
        hh = int(hgt * sp)
        rr(draw, [x, base_y - hh, x + 48, base_y], r=8, fill=GREEN)

    f2 = font(24, 700)
    draw.text((160, 1040), "spiky edge", font=f2, fill=RED)
    draw.text((680, 1040), "smooth cap", font=f2, fill=GREEN)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 9.130:
        return "hook"
    if v < 15.692:
        return "learn"
    if v < 19.633:
        return "fixed_reset"
    if v < 24.021:
        return "burst_edge"
    if v < 28.885:
        return "sliding"
    if v < 31.779:
        return "smooth"
    if v < 37.051:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "SLIDING VS FIXED", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.1:
            paste_icon(
                img,
                "lucide-gauge.tinted.svg",
                ((W - 140) // 2, 540 + oy // 2),
                140,
                alpha=min(1, (local_t - 0.1) / 0.35),
            )
        draw = ImageDraw.Draw(img)
        lines = [
            ("Part 2: the token bucket", WHITE, 40),
            ("Part 3: window counters", ACCENT, 46),
        ]
        y = 760 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 18
        if local_t > 6.5:
            chip(draw, "two common counters", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 6.5) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "WHAT YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        items = [
            (0.0, "FIXED WINDOW", ORANGE),
            (0.7, "BURST AT EDGE", RED),
            (1.5, "SLIDING WINDOW", GREEN),
            (2.3, "SMOOTH CAP", ACCENT),
        ]
        yy = 540 + oy
        for start, lab, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 120], r=22, fill=CARD, outline=col, width=3)
            f = font(40, 800)
            tw, th = ts(draw, lab, f)
            draw.text(((W - tw) // 2, yy + soy + (120 - th) // 2), lab, font=f, fill=col)
            yy += 140

    elif scene == "fixed_reset":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "FIXED WINDOW", y=SAFE_TOP + 110, color=ORANGE)
        draw_fixed_windows(draw, local_t, highlight_burst=False)
        chip(draw, "count resets every N sec", W // 2, H - SAFE_BOTTOM - 90, ORANGE, min(1, local_t / 0.3))

    elif scene == "burst_edge":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "BURST EDGE", y=SAFE_TOP + 110, color=RED)
        draw_fixed_windows(draw, local_t, highlight_burst=True)
        chip(draw, "two windows stack → burst", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, local_t / 0.3))

    elif scene == "sliding":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "SLIDING WINDOW", y=SAFE_TOP + 110, color=GREEN)
        draw_sliding_window(draw, local_t)
        chip(draw, "look back last N seconds", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, local_t / 0.3))

    elif scene == "smooth":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "SMOOTH", y=SAFE_TOP + 110, color=ACCENT)
        draw_compare(draw, local_t)
        chip(draw, "no edge spike", W // 2, H - SAFE_BOTTOM - 90, ACCENT, min(1, local_t / 0.3))

    elif scene == "takeaway":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "FIXED", "simple · spiky at edges", ORANGE),
            (0.7, "SLIDING", "smoother · fairer", GREEN),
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
        draw_badge(draw, "RATE LIMIT")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-gauge.tinted.svg", ((W - 120) // 2, 620 + oy), 120, alpha=p)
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
    """Navy #0B1220 + cyan, title Sliding vs Fixed, Lucide gauge SVG. Never frame grab."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 200
    paste_icon(img, "lucide-gauge.tinted.svg", ((W - sz) // 2, SAFE_TOP + 200), sz)
    draw = ImageDraw.Draw(img)

    text = "Sliding vs Fixed"
    szf = 84
    f = font(szf, 800)
    while szf >= 52:
        f = font(szf, 800)
        tw, th = ts(draw, text, f)
        if tw <= W - SAFE_X * 2 - 80:
            break
        szf -= 4
    tw, th = ts(draw, text, f)
    y = SAFE_TOP + 480
    draw.text(((W - tw) // 2, y), text, font=f, fill=ACCENT)

    sub = "rate limiting · part 3"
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
    named = OUT / "SLIDING-VS-FIXED.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Sliding window vs fixed window — here's the difference.\n"
        "\n"
        "Part 2 was the token bucket. Part 3: two common window counters.\n"
        "\n"
        "WHAT: Fixed window resets every N seconds — near the boundary two windows can stack into a burst. Sliding window looks back over the last N seconds continuously.\n"
        "\n"
        "HOW:\n"
        "• Fixed = simple counter, but spiky at edges.\n"
        "• Sliding = continuous lookback, smoother cap.\n"
        "• Choose sliding when fairness matters more than simplicity.\n"
        "\n"
        "Takeaway: Fixed is simple but spiky at edges; sliding is smoother and fairer.\n"
        "\n"
        "Follow @bytecodemedia for more backend deep-dives.\n"
        "\n"
        "#ratelimiting #backend #systemdesign #techtips #softwareengineer\n"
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
        OUT / "SLIDING-VS-FIXED.mp4",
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
    print("SPARSE_TERMS=RATE LIMIT,SLIDING VS FIXED,FIXED WINDOW,SLIDING WINDOW,BURST EDGE,SMOOTH,TAKEAWAY")
