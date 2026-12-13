#!/usr/bin/env python3
"""API versioning strategies — URI / header / query. @bytecodemedia
Sparse text ONLY: API VERSIONING / URI PATH / HEADER / QUERY / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+cyan.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-api-versioning")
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
# 0.050-6.535 hook | 6.535-9.741 name | 9.741-16.494 learn
# 16.494-26.739 uri | 26.739-32.133 header | 32.133-38.505 query
# 38.505-44.076 takeaway | 44.076-47.907 cta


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


def draw_badge(draw, label="API VERSIONING"):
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


def code_row(draw, text, y, color=ACCENT, progress=1.0, highlight=False):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 18)
    f = font(34, 700)
    tw, th = ts(draw, text, f)
    pad_x, pad_y = 28, 18
    x0 = (W - tw) // 2 - pad_x
    y0 = y + oy
    outline = GOLD if highlight else color
    rr(draw, [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], r=18, fill=CARD, outline=outline, width=3)
    draw.text(((W - tw) // 2, y0 + pad_y - 2), text, font=f, fill=outline if highlight else WHITE)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 6.535:
        return "hook"
    if v < 9.741:
        return "name"
    if v < 16.494:
        return "learn"
    if v < 26.739:
        return "uri"
    if v < 32.133:
        return "header"
    if v < 38.505:
        return "query"
    if v < 44.076:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "API VERSIONING")
        sparse_term(draw, "NO VERSION?", y=SAFE_TOP + 110, color=RED)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        # broken clients diagram
        node_box(draw, W // 2, 620 + oy, 420, 110, "API v? BREAKING", RED, min(1, local_t / 0.3), pulse=0.4)
        clients = ["CLIENT A", "CLIENT B", "CLIENT C"]
        for i, lab in enumerate(clients):
            sp = ease_out(max(0, min(1, (local_t - 0.5 - i * 0.35) / 0.3)))
            if sp <= 0:
                continue
            cx = 220 + i * 320
            cy = 920
            node_box(draw, cx, cy, 240, 90, lab, RED if local_t > 1.8 else MUTED, sp)
            if local_t > 1.2 + i * 0.2:
                draw_arrow(draw, W // 2, 675 + oy, cx, cy - 50, color=RED, width=3)
        if local_t > 3.5:
            chip(draw, "every client overnight", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 3.5) / 0.3))

    elif scene == "name":
        draw_badge(draw, "API VERSIONING")
        sparse_term(draw, "API VERSIONING", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-layers.tinted.svg", ((W - 160) // 2, 580 + oy), 160, alpha=p)
        draw = ImageDraw.Draw(img)
        f = font(40, 800)
        line = "here's what it actually is"
        tw, th = ts(draw, line, f)
        draw.text(((W - tw) // 2, 800 + oy), line, font=f, fill=WHITE)

    elif scene == "learn":
        draw_badge(draw, "API VERSIONING")
        sparse_term(draw, "3 STRATEGIES", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "URI PATH", "/v1/…", GREEN),
            (0.7, "HEADER", "Accept / version", ORANGE),
            (1.4, "QUERY", "?version=", PURPLE),
        ]
        yy = 540
        for start, lab, sub, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 140], r=22, fill=CARD, outline=col, width=3)
            f1 = font(44, 800)
            f2 = font(30, 600)
            draw.text((130, yy + soy + 28), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 50), sub, font=f2, fill=WHITE)
            yy += 160
        if local_t > 4.5:
            chip(draw, "when URI wins", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 4.5) / 0.3))

    elif scene == "uri":
        draw_badge(draw, "API VERSIONING")
        sparse_term(draw, "URI PATH", y=SAFE_TOP + 110, color=GREEN)
        # show /v1 vs /v2
        code_row(draw, "GET  /v1/users", 560, GREEN, min(1, local_t / 0.35), highlight=False)
        if local_t > 1.2:
            # arrow morph
            mid = ease_in_out(min(1, (local_t - 1.2) / 0.6))
            draw_arrow(draw, W // 2, 680, W // 2, 740 + int(20 * mid), color=ACCENT, width=4)
        if local_t > 1.8:
            code_row(draw, "GET  /v2/users", 780, ACCENT, min(1, (local_t - 1.8) / 0.35), highlight=True)
        # pros chips
        pros = [
            (3.2, "clearest", GREEN),
            (4.2, "cache-friendly", ACCENT),
            (5.2, "most common", GOLD),
        ]
        for start, lab, col in pros:
            if local_t > start:
                idx = pros.index((start, lab, col))
                chip(draw, lab, 220 + idx * 320, 1040, col, min(1, (local_t - start) / 0.25))
        if local_t > 7.0:
            chip(draw, "prefer for public APIs", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 7.0) / 0.3))

    elif scene == "header":
        draw_badge(draw, "API VERSIONING")
        sparse_term(draw, "HEADER", y=SAFE_TOP + 110, color=ORANGE)
        code_row(draw, "GET  /users", 560, WHITE, min(1, local_t / 0.35))
        if local_t > 0.8:
            # header box
            p = ease_out(min(1, (local_t - 0.8) / 0.35))
            oy = int((1 - p) * 20)
            rr(draw, [90, 720 + oy, W - 90, 960 + oy], r=22, fill=CARD, outline=ORANGE, width=3)
            f1 = font(28, 700)
            f2 = font(32, 800)
            draw.text((130, 750 + oy), "Accept:", font=f1, fill=MUTED)
            h1 = "application/vnd.api+json;"
            h2 = "version=2"
            tw, _ = ts(draw, h1, f2)
            draw.text(((W - tw) // 2, 810 + oy), h1, font=f2, fill=WHITE)
            tw, _ = ts(draw, h2, f2)
            draw.text(((W - tw) // 2, 870 + oy), h2, font=f2, fill=ORANGE)
        chips = [
            (2.5, "clean URLs", GREEN),
            (3.5, "harder to debug", ORANGE),
            (4.5, "harder to cache", RED),
        ]
        for start, lab, col in chips:
            if local_t > start:
                idx = [c[0] for c in chips].index(start)
                chip(draw, lab, 220 + idx * 320, H - SAFE_BOTTOM - 100, col, min(1, (local_t - start) / 0.25))

    elif scene == "query":
        draw_badge(draw, "API VERSIONING")
        sparse_term(draw, "QUERY", y=SAFE_TOP + 110, color=PURPLE)
        code_row(draw, "GET  /users?version=2", 600, PURPLE, min(1, local_t / 0.35), highlight=True)
        rows = [
            (1.2, "easy to try", GREEN),
            (2.4, "easy to forget", ORANGE),
            (3.6, "weak for caching", RED),
        ]
        yy = 820
        for start, lab, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 18)
            rr(draw, [120, yy + soy, W - 120, yy + soy + 100], r=20, fill=CARD, outline=col, width=3)
            f = font(38, 800)
            tw, th = ts(draw, lab, f)
            draw.text(((W - tw) // 2, yy + soy + (100 - th) // 2), lab, font=f, fill=col)
            yy += 120

    elif scene == "takeaway":
        draw_badge(draw, "API VERSIONING")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "URI PATH", "public APIs", GREEN),
            (1.2, "HEADERS", "stable URLs", ORANGE),
        ]
        yy = 580
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.4)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 180], r=24, fill=CARD, outline=col, width=3)
            f1 = font(48, 800)
            f2 = font(34, 600)
            draw.text((140, yy + soy + 40), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 50 - tw2, yy + soy + 70), sub, font=f2, fill=WHITE)
            yy += 220
        if local_t > 3.5:
            chip(draw, "URI wins most often", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "cta":
        draw_badge(draw, "API VERSIONING")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-layers.tinted.svg", ((W - 120) // 2, 620 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(52, 800)
        a = "Follow for more"
        b = "API deep-dives"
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
    """Navy #0B1220 + cyan, huge title API Versioning, Lucide layers SVG. Never frame grab."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 200
    paste_icon(img, "lucide-layers.tinted.svg", ((W - sz) // 2, SAFE_TOP + 200), sz)
    draw = ImageDraw.Draw(img)

    text = "API Versioning"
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

    sub = "URI · header · query"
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
    named = OUT / "API-VERSIONING.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "API versioning — here's what it actually is.\n"
        "\n"
        "Shipping a breaking API change with no version breaks every client overnight.\n"
        "\n"
        "WHAT: Three common strategies to ship API changes safely.\n"
        "\n"
        "HOW:\n"
        "• URI path (/v1/users vs /v2/users) — clearest, cache-friendly, most common.\n"
        "• Custom header (Accept … version=2) — clean URLs, harder to debug/cache.\n"
        "• Query param (?version=2) — easy to try, easy to forget, weak for caching.\n"
        "\n"
        "Takeaway: Prefer URI path for public APIs; headers when you need stable URLs.\n"
        "\n"
        "Follow @bytecodemedia for more API deep-dives.\n"
        "\n"
        "#api #backend #systemdesign #techtips #softwareengineer\n"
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
        OUT / "API-VERSIONING.mp4",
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
    print("SPARSE_TERMS=API VERSIONING,NO VERSION?,3 STRATEGIES,URI PATH,HEADER,QUERY,TAKEAWAY")
