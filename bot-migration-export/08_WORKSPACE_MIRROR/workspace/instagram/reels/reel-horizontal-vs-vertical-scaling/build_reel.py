#!/usr/bin/env python3
"""Horizontal vs vertical scaling. @bytecodemedia
Sparse text ONLY. No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+cyan system-design palette.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling")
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
TEAL = (0x2D, 0xD4, 0xBF)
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
# 0.050-5.013 hook/name | 5.013-10.407 learn
# 10.407-18.369 vertical | 18.369-26.779 horizontal
# 26.779-33.016 takeaway | 33.016-36.888 cta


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


def draw_badge(draw, label="SCALING"):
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


def draw_server(draw, cx, cy, w, h, color=ACCENT, progress=1.0, label=None):
    """Stacked rack look: two horizontal shelves."""
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 20)
    x0, y0 = cx - w // 2, cy - h // 2 + oy
    rr(draw, [x0, y0, x0 + w, y0 + h], r=14, fill=CARD, outline=color, width=3)
    # shelf lines
    mid = y0 + h // 2
    draw.line([(x0 + 16, mid), (x0 + w - 16, mid)], fill=DIM, width=2)
    # LED dots
    led = GREEN if p > 0.8 else ORANGE
    draw.ellipse([x0 + 22, y0 + 18, x0 + 34, y0 + 30], fill=led)
    draw.ellipse([x0 + 22, mid + 12, x0 + 34, mid + 24], fill=led)
    if label:
        f = font(22, 700)
        tw, th = ts(draw, label, f)
        draw.text((cx - tw // 2, y0 + h + 12), label, font=f, fill=MUTED)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 5.013:
        return "hook"
    if v < 10.407:
        return "learn"
    if v < 18.369:
        return "vertical"
    if v < 26.779:
        return "horizontal"
    if v < 33.016:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "SCALING")
        sparse_term(draw, "HORIZONTAL VS VERTICAL", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        paste_icon(img, "lucide-server.tinted.svg", ((W - 140) // 2, 560 + oy), 140, alpha=p)
        draw = ImageDraw.Draw(img)
        if local_t > 1.8:
            chip(draw, "most teams confuse these", W // 2, 780, GOLD, min(1, (local_t - 1.8) / 0.3))
        if local_t > 3.2:
            # mini vs preview
            node_box(draw, W // 2 - 200, 980, 280, 90, "SCALE UP", ORANGE, min(1, (local_t - 3.2) / 0.3), font_size=28)
            node_box(draw, W // 2 + 200, 980, 280, 90, "SCALE OUT", GREEN, min(1, (local_t - 3.5) / 0.3), font_size=28)

    elif scene == "learn":
        draw_badge(draw, "SCALING")
        sparse_term(draw, "ONE vs MANY", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)
        # left: one bigger
        rr(draw, [SAFE_X + 10, 520 + oy, W // 2 - 20, 1040 + oy], r=22, fill=CARD, outline=ORANGE, width=3)
        f1 = font(32, 800)
        draw.text((SAFE_X + 50, 560 + oy), "ONE MACHINE", font=f1, fill=ORANGE)
        if local_t > 0.6:
            draw_server(draw, (SAFE_X + 10 + W // 2 - 20) // 2, 760 + oy, 200, 160, ORANGE, min(1, (local_t - 0.6) / 0.3))
        if local_t > 1.4:
            chip(draw, "bigger box", (SAFE_X + 10 + W // 2 - 20) // 2, 960 + oy, GOLD, min(1, (local_t - 1.4) / 0.25))

        if local_t > 2.0:
            sp = ease_out(min(1, (local_t - 2.0) / 0.35))
            soy = int((1 - sp) * 24)
            rr(draw, [W // 2 + 20, 520 + soy, W - SAFE_X - 10, 1040 + soy], r=22, fill=CARD, outline=GREEN, width=3)
            draw.text((W // 2 + 50, 560 + soy), "MANY MACHINES", font=f1, fill=GREEN)
            if local_t > 2.6:
                cxr = W // 2 + 20 + (W - SAFE_X - 10 - W // 2 - 20) // 2
                for i, dx in enumerate((-90, 0, 90)):
                    draw_server(
                        draw,
                        cxr + dx,
                        760 + soy,
                        100,
                        100,
                        GREEN,
                        min(1, (local_t - 2.6 - i * 0.15) / 0.25),
                    )
            if local_t > 4.0:
                chip(draw, "share the load", W // 2 + 20 + (W - SAFE_X - 10 - W // 2 - 20) // 2, 960 + soy, TEAL, min(1, (local_t - 4.0) / 0.25))

    elif scene == "vertical":
        draw_badge(draw, "SCALING")
        sparse_term(draw, "SCALE UP", y=SAFE_TOP + 110, color=ORANGE)
        # grow one server taller over time
        grow = ease_in_out(min(1.0, local_t / 3.5))
        base_h, max_h = 140, 360
        sh = int(base_h + (max_h - base_h) * grow)
        sw = int(220 + 80 * grow)
        cy = 720
        draw_server(draw, W // 2, cy, sw, sh, ORANGE, min(1, local_t / 0.3), label="SERVER")
        # upward arrow pulse
        if local_t > 0.8:
            ay1 = cy - sh // 2 - 30
            ay0 = ay1 - 80
            pulse = 0.5 + 0.5 * math.sin(local_t * 4)
            col = tuple(int(ORANGE[i] * (0.7 + 0.3 * pulse)) for i in range(3))
            draw_arrow(draw, W // 2, ay0, W // 2, ay1 - 8, color=col, width=6)

        # CPU / RAM badges appear
        if local_t > 1.5:
            chip(draw, "CPU ↑", W // 2 - 160, 980, GOLD, min(1, (local_t - 1.5) / 0.3))
        if local_t > 2.2:
            chip(draw, "RAM ↑", W // 2 + 160, 980, GOLD, min(1, (local_t - 2.2) / 0.3))
        if local_t > 4.5:
            # ceiling / SPOF
            chip(draw, "CEILING", W // 2, H - SAFE_BOTTOM - 160, RED, min(1, (local_t - 4.5) / 0.3))
        if local_t > 5.8:
            chip(draw, "single point of failure", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 5.8) / 0.3))

    elif scene == "horizontal":
        draw_badge(draw, "SCALING")
        sparse_term(draw, "SCALE OUT", y=SAFE_TOP + 110, color=GREEN)
        # load balancer on top
        lb_p = ease_out(min(1, local_t / 0.4))
        node_box(draw, W // 2, 560, 420, 90, "LOAD BALANCER", ACCENT, lb_p, pulse=0.4, font_size=30)

        # servers appear one by one
        servers = [
            (W // 2 - 280, 860),
            (W // 2, 860),
            (W // 2 + 280, 860),
        ]
        for i, (sx, sy) in enumerate(servers):
            start = 0.8 + i * 0.55
            if local_t > start:
                draw_server(draw, sx, sy, 160, 140, GREEN, min(1, (local_t - start) / 0.3), label=f"S{i + 1}")
                # animated request arrow from LB to server
                if local_t > start + 0.25:
                    # dash progress along arrow
                    prog = ((local_t - start - 0.25) * 1.2) % 1.0
                    x1, y1 = W // 2, 610
                    x2, y2 = sx, sy - 80
                    mx = x1 + (x2 - x1) * prog
                    my = y1 + (y2 - y1) * prog
                    draw.line([(x1, y1), (x2, y2)], fill=DIM, width=3)
                    draw.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=ACCENT)

        if local_t > 4.5:
            chip(draw, "more traffic", W // 2 - 180, H - SAFE_BOTTOM - 120, GREEN, min(1, (local_t - 4.5) / 0.25))
        if local_t > 5.5:
            chip(draw, "more moving parts", W // 2 + 180, H - SAFE_BOTTOM - 120, GOLD, min(1, (local_t - 5.5) / 0.25))

    elif scene == "takeaway":
        draw_badge(draw, "SCALING")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GREEN)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)
        # side-by-side summary cards
        rr(draw, [SAFE_X + 10, 520 + oy, W // 2 - 20, 920 + oy], r=22, fill=CARD, outline=ORANGE, width=3)
        rr(draw, [W // 2 + 20, 520 + oy, W - SAFE_X - 10, 920 + oy], r=22, fill=CARD, outline=GREEN, width=3)
        f1 = font(36, 800)
        f2 = font(28, 700)
        draw.text((SAFE_X + 50, 560 + oy), "VERTICAL", font=f1, fill=ORANGE)
        draw.text((W // 2 + 50, 560 + oy), "HORIZONTAL", font=f1, fill=GREEN)
        if local_t > 0.8:
            draw.text((SAFE_X + 50, 660 + oy), "simpler early", font=f2, fill=WHITE)
            draw.text((W // 2 + 50, 660 + oy), "grow past one", font=f2, fill=WHITE)
        if local_t > 1.6:
            draw.text((SAFE_X + 50, 740 + oy), "one bigger box", font=f2, fill=MUTED)
            draw.text((W // 2 + 50, 740 + oy), "many boxes", font=f2, fill=MUTED)
        if local_t > 2.8:
            chip(draw, "start simple → scale out later", W // 2, H - SAFE_BOTTOM - 110, ACCENT, min(1, (local_t - 2.8) / 0.3))

    elif scene == "cta":
        draw_badge(draw, "SCALING")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-server.tinted.svg", ((W - 120) // 2, 600 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(44, 800)
        a = "Follow for more"
        b = "system design deep-dives"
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
    """Navy #0B1220 + cyan, Horizontal vs Vertical Scaling title, lucide-server icon."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 180
    paste_icon(img, "lucide-server.tinted.svg", ((W - sz) // 2, SAFE_TOP + 160), sz)
    draw = ImageDraw.Draw(img)

    lines = ["Horizontal vs", "Vertical Scaling"]
    y = SAFE_TOP + 400
    for line in lines:
        szf = 72
        f = font(szf, 800)
        while szf >= 48:
            f = font(szf, 800)
            tw, th = ts(draw, line, f)
            if tw <= W - SAFE_X * 2 - 80:
                break
            szf -= 4
        tw, th = ts(draw, line, f)
        draw.text(((W - tw) // 2, y), line, font=f, fill=ACCENT)
        y += th + 8

    sub = "scale up vs scale out"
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
    named = OUT / "HORIZONTAL-VS-VERTICAL-SCALING.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Horizontal vs vertical scaling — most teams confuse these two.\n"
        "\n"
        "WHAT: Scale up = one bigger machine. Scale out = many machines sharing the load.\n"
        "\n"
        "HOW:\n"
        "• Vertical → bigger CPU/RAM on one server. Simple, until you hit a ceiling.\n"
        "• Horizontal → add servers behind a load balancer. Handles more traffic, more moving parts.\n"
        "\n"
        "Takeaway: Vertical is simpler early; horizontal is how you grow past one machine.\n"
        "\n"
        "Follow @bytecodemedia for more system design deep-dives.\n"
        "\n"
        "#scaling #systemdesign #backend #devops #softwareengineer\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


def write_publish_docs(duration: float):
    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    publish = (
        f"# Horizontal vs Vertical Scaling — READY for dual publish (2026-09-23 08:00 PKT)\n"
        f"\n"
        f"- Topic: Horizontal vs vertical scaling (Day4 slot1)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Video: `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/reel.mp4`\n"
        f"- Cover: `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/cover.png`\n"
        f"- Caption: `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/caption.txt`\n"
        f"- Status: READY — awaiting computerUse dual publish\n"
        f"- Tags: #scaling #systemdesign #backend #devops #softwareengineer\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish Horizontal vs Vertical Scaling Reel (08:00 PKT Sep 23, 2026)\n"
        "\n"
        "## Goal\n"
        "Publish ONE Reel to BOTH Instagram @bytecodemedia AND Facebook Page Bytecodemedia.\n"
        "Same video + same cover.png file + same caption on both. Return both public URLs.\n"
        "\n"
        "## Assets (absolute paths on the box)\n"
        "- Video: `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/reel.mp4`\n"
        "- Cover (MUST use this exact file on BOTH platforms): `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/cover.png`\n"
        "- Caption file: `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/caption.txt`\n"
        "\n"
        "## Caption (paste exactly)\n"
        f"{caption}"
        "\n"
        "## Instagram steps (outcome)\n"
        "1. Open https://www.instagram.com/ as @bytecodemedia (already logged in if cookies present).\n"
        "2. Create a new Reel; upload `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/reel.mp4`.\n"
        "3. Set custom cover/thumbnail to `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/cover.png` (not a random frame).\n"
        "4. Paste the caption above exactly.\n"
        "5. Publish / Share.\n"
        "6. Capture the public Reel/post URL (profile → latest Reel or share sheet).\n"
        "7. Browser hygiene: close extra Instagram tabs — keep at most one IG tab.\n"
        "\n"
        "## Facebook steps (outcome)\n"
        "1. Open https://www.facebook.com/profile.php?id=61594163806336 as Page Bytecodemedia.\n"
        "2. Page → Reel → Create reel → Add video: same `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/reel.mp4`.\n"
        "3. Set cover/thumbnail to the EXACT same `/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/cover.png`.\n"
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
        "# BLOCKER: computerUse not available in executor subagent toolset\n"
        "\n"
        "Assets are READY. This executor subagent only has Shell/Read/Web*/CloudAgent/MCP — no Task/computerUse tool.\n"
        "\n"
        "Parent must dispatch ONE computerUse subagent with prompt file:\n"
        "`/workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/COMPUTERUSE_PUBLISH_PROMPT.md`\n"
        "\n"
        "- /workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/reel.mp4\n"
        f"- Duration ~{duration:.2f}s, h264+aac, AndrewNeural -8%\n"
        "- Cover: /workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/cover.png\n"
        "- Caption: /workspace/instagram/reels/reel-horizontal-vs-vertical-scaling/out/caption.txt\n"
        "\n"
        "After dual publish success, update calendar-progress.json:\n"
        "current_day=4, last_completed_slot=1, last_date=2026-09-23,\n"
        "last_topic=Horizontal vs vertical scaling, ig+fb URLs,\n"
        "note next is Day4 slot2 RAG series Part 4 — Vector databases at 11:00.\n"
        "\n"
        "Then update calendar-progress.json + memory log after URLs return.\n"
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
    # QA sample frames
    qa = OUT / "qa"
    qa.mkdir(parents=True, exist_ok=True)
    import shutil
    samples = {
        "hook": 30,       # ~1s
        "learn": 200,     # ~6.7s
        "vertical": 400,  # ~13.3s
        "horizontal": 650,  # ~21.7s
        "takeaway": 850,  # ~28.3s
        "cta": 1050,      # ~35s
        "logo": int(dur * FPS) - 15,
    }
    for name, idx in samples.items():
        src = FRAMES / f"f_{idx:05d}.png"
        if src.exists():
            shutil.copy(src, qa / f"{name}.png")
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "HORIZONTAL-VS-VERTICAL-SCALING.mp4",
        OUT / "caption.txt",
        OUT / "NEEDS_COMPUTERUSE.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "PUBLISH.md",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print("SPARSE_TERMS=HORIZONTAL VS VERTICAL,ONE vs MANY,SCALE UP,SCALE OUT,TAKEAWAY")
