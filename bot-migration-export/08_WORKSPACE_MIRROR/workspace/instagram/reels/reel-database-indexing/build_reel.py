#!/usr/bin/env python3
"""Database indexing — why queries get slow. @bytecodemedia
Sparse text ONLY. No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+teal/green DB palette.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-database-indexing")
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
ACCENT = (0x2D, 0xD4, 0xBF)  # teal
CYAN = (0x22, 0xD3, 0xEE)
WHITE = (245, 248, 255)
MUTED = (140, 160, 180)
DIM = (90, 110, 130)
CARD = (14, 22, 38)
GOLD = (255, 196, 90)
SOFT = (160, 220, 200)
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
# 0.050-3.274 name | 3.274-8.464 hook | 8.464-13.532 learn
# 13.532-19.538 scan | 19.538-25.625 index | 25.625-30.149 tradeoff
# 30.149-34.619 takeaway | 34.619-38.247 cta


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


def draw_badge(draw, label="DATABASE INDEX"):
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


def draw_table_rows(draw, x0, y0, n_rows, highlight_idx, scan_progress, found=False):
    """Simple table of rows; highlight_idx scanned so far. scan_progress 0-1 for pointer."""
    row_h = 54
    row_w = 520
    for i in range(n_rows):
        yy = y0 + i * (row_h + 10)
        scanned = i <= highlight_idx
        if found and i == highlight_idx:
            col = GREEN
            fill = (20, 48, 38)
        elif scanned:
            col = ORANGE if not found else MUTED
            fill = (40, 28, 20) if not found else CARD
        else:
            col = DIM
            fill = CARD
        rr(draw, [x0, yy, x0 + row_w, yy + row_h], r=10, fill=fill, outline=col, width=2)
        f = font(24, 700)
        label = f"row {i + 1}"
        if found and i == highlight_idx:
            label = f"row {i + 1}  ✓"
        tw, th = ts(draw, label, f)
        draw.text((x0 + 24, yy + (row_h - th) // 2), label, font=f, fill=WHITE if scanned else MUTED)
    # pointer
    if 0 <= highlight_idx < n_rows:
        py = y0 + highlight_idx * (row_h + 10) + row_h // 2
        px = x0 - 40
        draw_arrow(draw, px - 30, py, px, py, color=RED if not found else GREEN, width=5)


def draw_index_tree(draw, cx, cy, progress, target_hit=False):
    """Simple B-tree-ish: root -> 3 leaves, pointer to middle leaf."""
    p = ease_out(progress)
    if p <= 0:
        return
    # root
    node_box(draw, cx, cy, 200, 70, "INDEX", ACCENT, p, pulse=0.3)
    leaves = [
        (cx - 280, cy + 180, "A–G"),
        (cx, cy + 180, "H–N"),
        (cx + 280, cy + 180, "O–Z"),
    ]
    for i, (lx, ly, lab) in enumerate(leaves):
        sp = ease_out(max(0, min(1, (progress - 0.25 - i * 0.12) / 0.3)))
        if sp <= 0:
            continue
        col = GREEN if (target_hit and i == 1) else ACCENT
        draw_arrow(draw, cx, cy + 40, lx, ly - 40, color=col if target_hit and i == 1 else MUTED, width=3)
        node_box(draw, lx, ly, 180, 70, lab, col, sp, pulse=0.6 if target_hit and i == 1 else 0.0)
    if target_hit and progress > 0.7:
        chip(draw, "→ row page", cx, cy + 320, GREEN, min(1, (progress - 0.7) / 0.25))


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 3.274:
        return "name"
    if v < 8.464:
        return "hook"
    if v < 13.532:
        return "learn"
    if v < 19.538:
        return "scan"
    if v < 25.625:
        return "index"
    if v < 30.149:
        return "tradeoff"
    if v < 34.619:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "DATABASE INDEX")
        sparse_term(draw, "3 SECONDS?", y=SAFE_TOP + 110, color=RED)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        node_box(draw, W // 2, 600 + oy, 560, 120, "1M ROWS", GOLD, min(1, local_t / 0.3), pulse=0.4)
        if local_t > 1.2:
            draw_arrow(draw, W // 2, 670 + oy, W // 2, 760, color=RED, width=4)
        if local_t > 1.6:
            node_box(draw, W // 2, 860, 520, 110, "FULL TABLE SCAN", RED, min(1, (local_t - 1.6) / 0.3))
        if local_t > 4.5:
            chip(draw, "every row checked", W // 2, H - SAFE_BOTTOM - 100, RED, min(1, (local_t - 4.5) / 0.25))

    elif scene == "name":
        draw_badge(draw, "DATABASE INDEX")
        sparse_term(draw, "DATABASE INDEXING", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-database.tinted.svg", ((W - 160) // 2, 560 + oy), 160, alpha=p)
        draw = ImageDraw.Draw(img)
        f = font(40, 800)
        line = "why queries get slow"
        tw, th = ts(draw, line, f)
        draw.text(((W - tw) // 2, 780 + oy), line, font=f, fill=WHITE)

    elif scene == "learn":
        draw_badge(draw, "DATABASE INDEX")
        sparse_term(draw, "SCAN → LOOKUP", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)
        # left bad / right good
        rr(draw, [70, 520 + oy, W // 2 - 20, 980 + oy], r=22, fill=CARD, outline=RED, width=3)
        f1 = font(36, 800)
        draw.text((110, 560 + oy), "FULL SCAN", font=f1, fill=RED)
        if local_t > 0.8:
            chip(draw, "check every row", (70 + W // 2 - 20) // 2, 720 + oy, ORANGE, min(1, (local_t - 0.8) / 0.3))
        if local_t > 1.5:
            chip(draw, "SLOW", (70 + W // 2 - 20) // 2, 860 + oy, RED, min(1, (local_t - 1.5) / 0.3))

        if local_t > 2.0:
            sp = ease_out(min(1, (local_t - 2.0) / 0.35))
            soy = int((1 - sp) * 24)
            rr(draw, [W // 2 + 20, 520 + soy, W - 70, 980 + soy], r=22, fill=CARD, outline=GREEN, width=3)
            draw.text((W // 2 + 60, 560 + soy), "INDEX", font=f1, fill=GREEN)
            if local_t > 2.6:
                chip(draw, "jump to page", W // 2 + 20 + (W - 70 - W // 2 - 20) // 2, 720 + soy, ACCENT, min(1, (local_t - 2.6) / 0.3))
            if local_t > 3.4:
                chip(draw, "FAST", W // 2 + 20 + (W - 70 - W // 2 - 20) // 2, 860 + soy, GREEN, min(1, (local_t - 3.4) / 0.3))

    elif scene == "scan":
        draw_badge(draw, "DATABASE INDEX")
        sparse_term(draw, "FULL TABLE SCAN", y=SAFE_TOP + 110, color=RED)
        # animate scanning rows
        n_rows = 8
        # scan through all rows over ~4s
        scan_t = min(1.0, local_t / 4.0)
        highlight = min(n_rows - 1, int(scan_t * n_rows))
        x0 = (W - 520) // 2
        y0 = 520
        draw_table_rows(draw, x0, y0, n_rows, highlight, scan_t, found=False)
        if local_t > 4.5:
            chip(draw, "phone book, page by page", W // 2, H - SAFE_BOTTOM - 90, ORANGE, min(1, (local_t - 4.5) / 0.3))

    elif scene == "index":
        draw_badge(draw, "DATABASE INDEX")
        sparse_term(draw, "INDEX LOOKUP", y=SAFE_TOP + 110, color=GREEN)
        # show index tree then jump
        draw_index_tree(draw, W // 2, 560, min(1.0, local_t / 1.2), target_hit=local_t > 2.0)
        if local_t > 3.5:
            f = font(32, 700)
            line = "lookup structure — not the data"
            tw, _ = ts(draw, line, f)
            draw.text(((W - tw) // 2, 980), line, font=f, fill=SOFT)
        if local_t > 4.8:
            chip(draw, "straight to the page", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 4.8) / 0.3))

    elif scene == "tradeoff":
        draw_badge(draw, "DATABASE INDEX")
        sparse_term(draw, "TRADEOFF", y=SAFE_TOP + 110, color=GOLD)
        items = [
            (0.0, "faster reads", GREEN, W // 2, 560),
            (1.2, "writes cost more", ORANGE, W // 2, 720),
            (2.4, "extra storage", PURPLE, W // 2, 880),
        ]
        for start, lab, col, cx, cy in items:
            if local_t > start:
                node_box(draw, cx, cy, 620, 100, lab, col, min(1, (local_t - start) / 0.35), font_size=40)
        if local_t > 3.6:
            chip(draw, "not free — choose wisely", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.6) / 0.3))

    elif scene == "takeaway":
        draw_badge(draw, "DATABASE INDEX")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GREEN)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)
        paste_icon(img, "lucide-database.tinted.svg", ((W - 120) // 2, 540 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        lines = [
            (0.5, "Indexes make reads fast", WHITE, 44),
            (1.5, "Use them where you", SOFT, 36),
            (2.2, "filter and join", ACCENT, 48),
        ]
        yy = 720
        for start, lab, col, sz in lines:
            if local_t > start:
                sp = ease_out(min(1, (local_t - start) / 0.3))
                soy = int((1 - sp) * 16)
                f = font(sz, 800)
                tw, th = ts(draw, lab, f)
                draw.text(((W - tw) // 2, yy + soy), lab, font=f, fill=col)
            yy += 70

    elif scene == "cta":
        draw_badge(draw, "DATABASE INDEX")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-database.tinted.svg", ((W - 120) // 2, 600 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(48, 800)
        a = "Follow for more"
        b = "backend deep-dives"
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
    """Navy #0B1220 + teal, Database Indexing title, lucide-database icon."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 200
    paste_icon(img, "lucide-database.tinted.svg", ((W - sz) // 2, SAFE_TOP + 180), sz)
    draw = ImageDraw.Draw(img)

    lines = ["Database", "Indexing"]
    y = SAFE_TOP + 440
    for line in lines:
        szf = 88
        f = font(szf, 800)
        while szf >= 56:
            f = font(szf, 800)
            tw, th = ts(draw, line, f)
            if tw <= W - SAFE_X * 2 - 80:
                break
            szf -= 4
        tw, th = ts(draw, line, f)
        draw.text(((W - tw) // 2, y), line, font=f, fill=ACCENT)
        y += th + 8

    sub = "why queries get slow"
    f_sub = font(34, 600)
    tw, _ = ts(draw, sub, f_sub)
    draw.text(((W - tw) // 2, y + 30), sub, font=f_sub, fill=WHITE)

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
    named = OUT / "DATABASE-INDEXING.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Database indexing — why queries get slow.\n"
        "\n"
        "Your query takes three seconds on a million rows? That's often a full table scan.\n"
        "\n"
        "WHAT: An index is a lookup structure — not the data itself — that turns a scan into a jump.\n"
        "\n"
        "HOW:\n"
        "• No index → database checks every row (phone book, page by page).\n"
        "• With an index → jump straight to the page you need.\n"
        "• Tradeoff: faster reads, but writes and storage cost more.\n"
        "\n"
        "Takeaway: Indexes make reads fast — use them where you filter and join.\n"
        "\n"
        "Follow @bytecodemedia for more backend deep-dives.\n"
        "\n"
        "#indexing #database #backend #systemdesign #softwareengineer\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


def write_publish_docs(duration: float):
    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    publish = (
        f"# Database Indexing — READY for dual publish (2026-09-22 08:00 PKT)\n"
        f"\n"
        f"- Topic: Database indexing — why queries get slow (Day3 slot1)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Video: `/workspace/instagram/reels/reel-database-indexing/out/reel.mp4`\n"
        f"- Cover: `/workspace/instagram/reels/reel-database-indexing/out/cover.png`\n"
        f"- Caption: `/workspace/instagram/reels/reel-database-indexing/out/caption.txt`\n"
        f"- Status: READY — awaiting computerUse dual publish\n"
        f"- Tags: #indexing #database #backend #systemdesign #softwareengineer\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish Database Indexing Reel (08:00 PKT Sep 22, 2026)\n"
        "\n"
        "## Goal\n"
        "Publish ONE Reel to BOTH Instagram @bytecodemedia AND Facebook Page Bytecodemedia.\n"
        "Same video + same cover.png file + same caption on both. Return both public URLs.\n"
        "\n"
        "## Assets (absolute paths on the box)\n"
        "- Video: `/workspace/instagram/reels/reel-database-indexing/out/reel.mp4`\n"
        "- Cover (MUST use this exact file on BOTH platforms): `/workspace/instagram/reels/reel-database-indexing/out/cover.png`\n"
        "- Caption file: `/workspace/instagram/reels/reel-database-indexing/out/caption.txt`\n"
        "\n"
        "## Caption (paste exactly)\n"
        f"{caption}"
        "\n"
        "## Instagram steps (outcome)\n"
        "1. Open https://www.instagram.com/ as @bytecodemedia (already logged in if cookies present).\n"
        "2. Create a new Reel; upload `/workspace/instagram/reels/reel-database-indexing/out/reel.mp4`.\n"
        "3. Set custom cover/thumbnail to `/workspace/instagram/reels/reel-database-indexing/out/cover.png` (not a random frame).\n"
        "4. Paste the caption above exactly.\n"
        "5. Publish / Share.\n"
        "6. Capture the public Reel/post URL (profile → latest Reel or share sheet).\n"
        "7. Browser hygiene: close extra Instagram tabs — keep at most one IG tab.\n"
        "\n"
        "## Facebook steps (outcome)\n"
        "1. Open https://www.facebook.com/profile.php?id=61594163806336 as Page Bytecodemedia.\n"
        "2. Page → Reel → Create reel → Add video: same `/workspace/instagram/reels/reel-database-indexing/out/reel.mp4`.\n"
        "3. Set cover/thumbnail to the EXACT same `/workspace/instagram/reels/reel-database-indexing/out/cover.png`.\n"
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

    needs = (
        "# BLOCKER: executor has no Task/computerUse tool\n"
        "\n"
        "Video + cover + caption are READY. Parent must dispatch computerUse with:\n"
        "\n"
        "`/workspace/instagram/reels/reel-database-indexing/out/COMPUTERUSE_PUBLISH_PROMPT.md`\n"
        "\n"
        "- /workspace/instagram/reels/reel-database-indexing/out/reel.mp4\n"
        f"- Duration ~{duration:.2f}s, h264+aac, AndrewNeural -8%\n"
        "- Cover: /workspace/instagram/reels/reel-database-indexing/out/cover.png\n"
        "- Caption: /workspace/instagram/reels/reel-database-indexing/out/caption.txt\n"
        "\n"
        "After dual publish success, update calendar-progress.json:\n"
        "current_day=3, last_completed_slot=1, last_date=2026-09-22,\n"
        "last_topic=Database indexing — why queries get slow, ig+fb URLs,\n"
        "note next is Day3 slot2 RAG Part 3 Embeddings at 11:00.\n"
    )
    (OUT / "NEEDS_COMPUTERUSE.md").write_text(needs, encoding="utf-8")
    print("publish docs written")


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
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "DATABASE-INDEXING.mp4",
        OUT / "caption.txt",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print("SPARSE_TERMS=3 SECONDS?,DATABASE INDEXING,SCAN→LOOKUP,FULL TABLE SCAN,INDEX LOOKUP,TRADEOFF,TAKEAWAY")
