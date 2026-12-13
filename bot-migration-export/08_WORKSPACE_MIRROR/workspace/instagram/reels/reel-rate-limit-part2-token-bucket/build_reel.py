#!/usr/bin/env python3
"""Rate limiting Part 2 — Token bucket algorithm. @bytecodemedia
Sparse text ONLY: RATE LIMIT / TOKEN BUCKET / HOLD / SPEND / REFILL / 429 / BURST / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s. Series style navy+cyan.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-rate-limit-part2-token-bucket")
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
# 0.050-8.043 hook | 8.043-12.907 learn | 12.907-15.326 holds
# 15.326-17.717 spend | 17.717-21.548 refill | 21.548-26.752 empty429
# 26.752-32.323 burst | 32.323-36.345 takeaway | 36.345-39.972 cta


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


def draw_bucket(draw, cx, cy, tokens: int, capacity: int = 8, empty_flash=False, label="BUCKET"):
    """Vertical bucket with token dots stacked from bottom."""
    bw, bh = 280, 420
    x0, y0 = cx - bw // 2, cy - bh // 2
    outline = RED if empty_flash else ACCENT
    rr(draw, [x0, y0, x0 + bw, y0 + bh], r=24, fill=CARD, outline=outline, width=4)
    # rim
    draw.line([(x0 + 20, y0 + 28), (x0 + bw - 20, y0 + 28)], fill=DIM, width=2)
    # token grid (2 cols x 4 rows)
    tokens = max(0, min(capacity, tokens))
    cols, rows = 2, 4
    pad = 36
    cell_w = (bw - pad * 2) // cols
    cell_h = (bh - 80) // rows
    for i in range(tokens):
        row = rows - 1 - (i // cols)  # fill from bottom
        col = i % cols
        tx = x0 + pad + col * cell_w + cell_w // 2
        ty = y0 + 60 + row * cell_h + cell_h // 2
        r = 22
        draw.ellipse([tx - r, ty - r, tx + r, ty + r], fill=ACCENT if not empty_flash else RED)
    # capacity label
    f = font(24, 600)
    lab = f"{tokens}/{capacity}"
    tw, th = ts(draw, lab, f)
    draw.text((cx - tw // 2, y0 + bh - 42), lab, font=f, fill=MUTED)
    # top label
    f2 = font(28, 800)
    tw2, _ = ts(draw, label, f2)
    draw.text((cx - tw2 // 2, y0 - 48), label, font=f2, fill=ACCENT)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 8.043:
        return "hook"
    if v < 12.907:
        return "learn"
    if v < 15.326:
        return "holds"
    if v < 17.717:
        return "spend"
    if v < 21.548:
        return "refill"
    if v < 26.752:
        return "empty429"
    if v < 32.323:
        return "burst"
    if v < 36.345:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "TOKEN BUCKET", y=SAFE_TOP + 110, color=ACCENT)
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
            ("Part 1: why it exists", WHITE, 40),
            ("Part 2: the token bucket", ACCENT, 46),
        ]
        y = 760 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 18
        if local_t > 5.5:
            chip(draw, "algorithm explained", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 5.5) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "WHAT YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        items = [
            (0.0, "HOLDS TOKENS", GREEN),
            (0.55, "SPENDS ON REQUEST", ORANGE),
            (1.1, "REFILLS STEADY", ACCENT),
            (1.65, "BURST + CAP", GOLD),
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

    elif scene == "holds":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "HOLD", y=SAFE_TOP + 110, color=GREEN)
        # fill tokens animating in
        n = int(min(8, ease_out(min(1, local_t / 1.6)) * 8))
        draw_bucket(draw, W // 2, 820, n, capacity=8, label="BUCKET")
        chip(draw, "capacity = burst size", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, local_t / 0.3))

    elif scene == "spend":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "SPEND", y=SAFE_TOP + 110, color=ORANGE)
        # start full, spend one
        spent = 1 if local_t > 0.6 else 0
        tokens = 8 - spent
        draw_bucket(draw, W // 2 - 120, 820, tokens, capacity=8, label="BUCKET")
        # request node
        node_box(draw, 820, 720, 220, 100, "REQUEST", ACCENT, min(1, local_t / 0.3))
        if local_t > 0.4:
            draw_arrow(draw, 820 - 110, 720, W // 2 - 120 + 140, 720, color=ORANGE, width=4)
            moving_dot(draw, 820 - 110, 720, W // 2 - 120 + 140, 720, min(1, (local_t - 0.4) / 0.5), ORANGE)
        if local_t > 1.0:
            chip(draw, "−1 token", W // 2 + 200, 920, ORANGE, min(1, (local_t - 1.0) / 0.25))
        chip(draw, "each request spends one", W // 2, H - SAFE_BOTTOM - 90, ORANGE, min(1, local_t / 0.3))

    elif scene == "refill":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "REFILL", y=SAFE_TOP + 110, color=ACCENT)
        # refill animation: tokens increasing
        base = 3
        add = int(min(5, (local_t * 1.4)))
        tokens = min(8, base + add)
        draw_bucket(draw, W // 2, 820, tokens, capacity=8, label="BUCKET")
        # refill drip from above
        drip_y = 480 + int((local_t * 80) % 120)
        draw.ellipse([W // 2 - 10, drip_y, W // 2 + 10, drip_y + 20], fill=ACCENT)
        draw_arrow(draw, W // 2, 460, W // 2, 580, color=ACCENT, width=4)
        chip(draw, "steady rate · e.g. 10/sec", W // 2, H - SAFE_BOTTOM - 90, ACCENT, min(1, local_t / 0.3))

    elif scene == "empty429":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "429", y=SAFE_TOP + 110, color=RED)
        empty = local_t > 0.8
        draw_bucket(draw, W // 2 - 140, 820, 0 if empty else 1, capacity=8, empty_flash=empty, label="BUCKET")
        node_box(draw, 820, 720, 220, 100, "REQUEST", RED if empty else ACCENT, min(1, local_t / 0.3), pulse=0.5 if empty else 0)
        if local_t > 0.5:
            draw_arrow(draw, 820 - 110, 720, W // 2 - 140 + 140, 720, color=RED, width=4)
        if empty:
            chip(draw, "REJECTED", 820, 880, RED, 1.0)
            # flash 429 big
            f = font(72, 800)
            msg = "429"
            tw, th = ts(draw, msg, f)
            pulse = 0.7 + 0.3 * math.sin(local_t * 8)
            col = tuple(int(c * pulse) for c in RED)
            draw.text(((W - tw) // 2 + 80, 1040), msg, font=f, fill=col)
        chip(draw, "empty → reject", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, local_t / 0.3))

    elif scene == "burst":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "BURST", y=SAFE_TOP + 110, color=GOLD)
        # show burst of requests vs hard window
        # left: token bucket allowing burst
        # right: hard window blocking
        left_x, right_x = 280, 800
        cy = 700
        rr(draw, [80, 560, 480, 1100], r=22, fill=CARD, outline=GREEN, width=3)
        rr(draw, [600, 560, 1000, 1100], r=22, fill=CARD, outline=RED, width=3)
        f = font(32, 800)
        a, b = "TOKEN BUCKET", "HARD WINDOW"
        tw, _ = ts(draw, a, f)
        draw.text((280 - tw // 2, 590), a, font=f, fill=GREEN)
        tw, _ = ts(draw, b, f)
        draw.text((800 - tw // 2, 590), b, font=f, fill=RED)

        # burst dots on left (allowed)
        for i in range(5):
            sp = ease_out(max(0, min(1, (local_t - i * 0.25) / 0.3)))
            if sp <= 0:
                continue
            y = 700 + i * 55
            draw.ellipse([240, y, 280, y + 40], fill=GREEN)
            chip_ok = "ok"
            f2 = font(22, 700)
            draw.text((300, y + 6), chip_ok, font=f2, fill=GREEN)

        # hard window blocks after 2
        for i in range(5):
            sp = ease_out(max(0, min(1, (local_t - i * 0.25) / 0.3)))
            if sp <= 0:
                continue
            y = 700 + i * 55
            col = GREEN if i < 2 else RED
            draw.ellipse([760, y, 800, y + 40], fill=col)
            lab = "ok" if i < 2 else "block"
            f2 = font(22, 700)
            draw.text((820, y + 6), lab, font=f2, fill=col)

        if local_t > 3.5:
            chip(draw, "burst OK · average capped", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "takeaway":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "REFILL", "steady rate", ACCENT),
            (0.55, "BURST", "when you need it", GOLD),
            (1.1, "CAP", "the average", GREEN),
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
            draw.text((130, yy + soy + 30), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 55), sub, font=f2, fill=WHITE)
            yy += 170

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
    """Navy #0B1220 + cyan, huge title Token Bucket, Lucide gauge SVG. Never frame grab."""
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

    text = "Token Bucket"
    szf = 96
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

    sub = "rate limiting · part 2"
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
    named = OUT / "TOKEN-BUCKET.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Token bucket — here's what it actually is.\n"
        "\n"
        "Part 1: why rate limiting exists. Part 2: the token bucket.\n"
        "\n"
        "WHAT: A bucket holds tokens. Each request spends one. Tokens refill at a steady rate. Empty bucket = 429 reject.\n"
        "\n"
        "HOW:\n"
        "• Capacity = how big a short burst you allow.\n"
        "• Refill rate = the long-term average you cap.\n"
        "• Unlike a hard window, short bursts are fine if the average stays under the cap.\n"
        "\n"
        "Takeaway: steady refill · burst when you need it · cap the average.\n"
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
        OUT / "TOKEN-BUCKET.mp4",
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
    print("SPARSE_TERMS=RATE LIMIT,TOKEN BUCKET,HOLD,SPEND,REFILL,429,BURST,TAKEAWAY")
