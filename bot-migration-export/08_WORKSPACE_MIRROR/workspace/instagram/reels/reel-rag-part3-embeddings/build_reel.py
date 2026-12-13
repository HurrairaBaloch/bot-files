#!/usr/bin/env python3
"""RAG Part 3 — Embeddings explained. @bytecodemedia
Sparse text ONLY: EMBEDDINGS / YOU'LL LEARN / VECTOR / SPACE / QUERY / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+cyan RAG series style.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-rag-part3-embeddings")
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
# 0.050-10.326 hook | 10.326-16.413 learn | 16.413-21.494 what
# 21.494-26.983 space | 26.983-31.684 query | 31.684-37.472 takeaway
# 37.472-42.051 cta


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


def draw_badge(draw, label="RAG"):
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
    f = font(26 if len(label) > 12 else (28 if len(label) > 10 else 32), 800)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2, cy - th // 2 + oy), label, font=f, fill=WHITE)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 10.326:
        return "hook"
    if v < 16.413:
        return "learn"
    if v < 21.494:
        return "what"
    if v < 26.983:
        return "space"
    if v < 31.684:
        return "query"
    if v < 37.472:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_vector_space(draw, local_t, highlight_pair=True, query_dot=None):
    """2D embedding space with clustered phrase dots."""
    # Axes box
    x0, y0 = 140, 560
    x1, y1 = W - 140, 1180
    rr(draw, [x0, y0, x1, y1], r=24, fill=CARD, outline=ACCENT, width=2)

    # Soft grid
    for gx in range(x0 + 60, x1, 80):
        draw.line([(gx, y0 + 20), (gx, y1 - 20)], fill=(22, 34, 52), width=1)
    for gy in range(y0 + 60, y1, 80):
        draw.line([(x0 + 20, gy), (x1 - 20, gy)], fill=(22, 34, 52), width=1)

    # Cluster A: auth/login (cyan) around left-center
    cluster_a = [
        (0.20, 0.42, "login bug", ACCENT),
        (0.34, 0.28, "auth error", GREEN),
        (0.24, 0.55, "password", SOFT),
    ]
    # Cluster B: unrelated (muted) right side
    cluster_b = [
        (0.72, 0.55, "recipe", MUTED),
        (0.78, 0.68, "weather", DIM),
        (0.68, 0.72, "invoice", MUTED),
    ]

    def plot(fx, fy, r=14, fill=ACCENT, label=None, label_above=False, alpha_label=1.0):
        px = int(x0 + 40 + fx * (x1 - x0 - 80))
        py = int(y0 + 50 + fy * (y1 - y0 - 100))
        draw.ellipse([px - r, py - r, px + r, py + r], fill=fill)
        if label and alpha_label > 0.3:
            f = font(22, 700)
            tw, th = ts(draw, label, f)
            ly = py - r - th - 10 if label_above else py + r + 10
            draw.text((px - tw // 2, ly), label, font=f, fill=fill)
        return px, py

    pts_a = []
    for i, (fx, fy, lab, col) in enumerate(cluster_a):
        sp = ease_out(max(0, min(1, (local_t - 0.15 - i * 0.15) / 0.35)))
        if sp <= 0:
            continue
        # slight pop-in
        r = int(10 + 6 * sp)
        show_lab = highlight_pair and i < 2 and local_t > 1.2
        px, py = plot(
            fx, fy, r=r, fill=col,
            label=lab if show_lab else None,
            label_above=(i == 1),
        )
        pts_a.append((px, py))

    for i, (fx, fy, lab, col) in enumerate(cluster_b):
        sp = ease_out(max(0, min(1, (local_t - 0.5 - i * 0.12) / 0.35)))
        if sp <= 0:
            continue
        plot(fx, fy, r=int(8 + 4 * sp), fill=col, label=None)

    # Connect similar pair
    if highlight_pair and len(pts_a) >= 2 and local_t > 1.6:
        p = ease_out(min(1, (local_t - 1.6) / 0.4))
        x_a, y_a = pts_a[0]
        x_b, y_b = pts_a[1]
        # dashed feel via short segments
        steps = 12
        for s in range(int(steps * p)):
            t0 = s / steps
            t1 = (s + 0.5) / steps
            draw.line(
                [
                    (int(x_a + (x_b - x_a) * t0), int(y_a + (y_b - y_a) * t0)),
                    (int(x_a + (x_b - x_a) * t1), int(y_a + (y_b - y_a) * t1)),
                ],
                fill=GOLD,
                width=3,
            )

    # Query dot flying in
    if query_dot is not None:
        qfx, qfy, qlab = query_dot
        qp = ease_out(max(0, min(1, (local_t - 0.3) / 0.5)))
        if qp > 0:
            # start from top of box then settle
            start_fy = -0.05
            fy = start_fy + (qfy - start_fy) * qp
            px, py = plot(qfx, fy, r=16, fill=GOLD, label=qlab if qp > 0.7 else None)
            # rings
            ring = int(20 + 10 * math.sin(local_t * 4))
            draw.ellipse([px - ring, py - ring, px + ring, py + ring], outline=GOLD, width=2)
            # lines to nearest (auth cluster)
            if qp > 0.85 and pts_a:
                for tx, ty in pts_a[:2]:
                    draw.line([(px, py), (tx, ty)], fill=GOLD, width=2)


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "RAG")
        sparse_term(draw, "EMBEDDINGS", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.1:
            paste_icon(
                img,
                "lucide-brain.tinted.svg",
                ((W - 140) // 2, 520 + oy // 2),
                140,
                alpha=min(1, (local_t - 0.1) / 0.35),
            )
        draw = ImageDraw.Draw(img)
        lines = [
            ("Part 2: chunking", MUTED, 40),
            ("Part 3: embeddings", ACCENT, 48),
            ("text to numbers", WHITE, 44),
        ]
        y = 740 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 16
        if local_t > 4.5:
            chip(draw, "model can compare", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 4.5) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "RAG")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "MEANING", "not just keywords", GREEN),
            (0.7, "VECTORS", "numbers for chunks", ACCENT),
            (1.4, "SIMILARITY", "nearby = related", PURPLE),
        ]
        yy = 540
        for start, lab, sub, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 150], r=22, fill=CARD, outline=col, width=3)
            f1 = font(44, 800)
            f2 = font(28, 600)
            draw.text((130, yy + soy + 28), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 55), sub, font=f2, fill=WHITE)
            yy += 170
        if local_t > 4.0:
            chip(draw, "similar meaning, not words", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 4.0) / 0.3))

    elif scene == "what":
        draw_badge(draw, "RAG")
        sparse_term(draw, "VECTOR", y=SAFE_TOP + 110, color=ACCENT)
        # CHUNK → EMBED MODEL → VECTOR
        nodes = [
            (0.0, 200, "CHUNK", ACCENT),
            (0.45, 540, "EMBED", GREEN),
            (0.9, 880, "VECTOR", PURPLE),
        ]
        cy = 780
        for i, (start, cx, lab, col) in enumerate(nodes):
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            node_box(draw, cx, cy, 220, 110, lab, col, sp)
            if i < len(nodes) - 1 and local_t > start + 0.45:
                next_cx = nodes[i + 1][1]
                draw_arrow(draw, cx + 110, cy, next_cx - 110, cy, color=ACCENT, width=5)
                frac = ((local_t - start - 0.45) * 0.7) % 1.0
                x = int(cx + 110 + (next_cx - 110 - cx - 110) * frac)
                draw.ellipse([x - 10, cy - 10, x + 10, cy + 10], fill=ACCENT)
        if local_t > 0.25:
            paste_icon(img, "lucide-layers.tinted.svg", ((W - 90) // 2, 560), 90, alpha=min(1, local_t / 0.4))
            draw = ImageDraw.Draw(img)
        # Show sample numbers under VECTOR
        if local_t > 2.2:
            nums = "[0.12, -0.44, 0.81, …]"
            f = font(32, 700)
            tw, th = ts(draw, nums, f)
            draw.text(((W - tw) // 2, 920), nums, font=f, fill=SOFT)
        if local_t > 3.5:
            chip(draw, "list of numbers", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "space":
        draw_badge(draw, "RAG")
        sparse_term(draw, "SPACE", y=SAFE_TOP + 110, color=ACCENT)
        draw_vector_space(draw, local_t, highlight_pair=True)
        if local_t > 3.5:
            chip(draw, "login bug near auth error", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "query":
        draw_badge(draw, "RAG")
        sparse_term(draw, "QUERY", y=SAFE_TOP + 110, color=GOLD)
        # Question near login cluster
        draw_vector_space(draw, local_t + 1.5, highlight_pair=True, query_dot=(0.28, 0.22, "question"))
        if local_t > 2.8:
            chip(draw, "retrieve closest chunks", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 2.8) / 0.3))

    elif scene == "takeaway":
        draw_badge(draw, "RAG")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "MEANING", "to geometry", ACCENT),
            (0.7, "NEARBY", "is similar", GREEN),
            (1.4, "RETRIEVE", "closest chunks", PURPLE),
        ]
        yy = 560
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 150], r=22, fill=CARD, outline=col, width=3)
            f1 = font(44, 800)
            f2 = font(30, 600)
            draw.text((130, yy + soy + 30), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 55), sub, font=f2, fill=WHITE)
            yy += 170
        if local_t > 3.5:
            chip(draw, "how RAG retrieval works", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "cta":
        draw_badge(draw, "RAG")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-brain.tinted.svg", ((W - 120) // 2, 600 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(48, 800)
        a = "Follow for more"
        b = "backend · AI deep-dives"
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
    """Navy #0B1220 + cyan, huge title RAG Embeddings, Lucide brain SVG. Never frame grab."""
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

    text = "RAG Embeddings"
    szf = 92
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

    sub = "meaning to geometry"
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
    named = OUT / "RAG-EMBEDDINGS.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Embeddings explained — here's what they actually are.\n"
        "\n"
        "Part 2 was chunking. Part 3: embeddings — turning text into numbers the model can compare.\n"
        "\n"
        "WHAT: An embedding model turns each chunk into a vector — a list of numbers that captures meaning.\n"
        "\n"
        "HOW:\n"
        "• Similar meaning lands nearby in vector space (login bug ↔ auth error).\n"
        "• At query time, embed the question and retrieve the closest chunks.\n"
        "• RAG finds similar meaning — not just matching words.\n"
        "\n"
        "Takeaway: Embeddings turn meaning into geometry — that's how RAG retrieval works.\n"
        "\n"
        "Follow @bytecodemedia for more backend and AI deep-dives.\n"
        "\n"
        "#rag #embeddings #llm #backend #softwareengineer\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


def write_publish_docs(duration: float):
    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    publish = (
        f"# RAG Embeddings — READY for dual publish (2026-09-22 11:00 PKT)\n"
        f"\n"
        f"- Topic: RAG series Part 3 — Embeddings explained (Day3 slot2)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Video: `/workspace/instagram/reels/reel-rag-part3-embeddings/out/reel.mp4`\n"
        f"- Cover: `/workspace/instagram/reels/reel-rag-part3-embeddings/out/cover.png`\n"
        f"- Caption: `/workspace/instagram/reels/reel-rag-part3-embeddings/out/caption.txt`\n"
        f"- Status: READY — awaiting computerUse dual publish\n"
        f"- Tags: #rag #embeddings #llm #backend #softwareengineer\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish RAG Embeddings Reel (11:00 PKT Sep 22, 2026)\n"
        "\n"
        "## Goal\n"
        "Publish ONE Reel to BOTH Instagram @bytecodemedia AND Facebook Page Bytecodemedia.\n"
        "Same video + same cover.png file + same caption on both. Return both public URLs.\n"
        "\n"
        "## Assets (absolute paths on the box)\n"
        "- Video: `/workspace/instagram/reels/reel-rag-part3-embeddings/out/reel.mp4`\n"
        "- Cover (MUST use this exact file on BOTH platforms): `/workspace/instagram/reels/reel-rag-part3-embeddings/out/cover.png`\n"
        "- Caption file: `/workspace/instagram/reels/reel-rag-part3-embeddings/out/caption.txt`\n"
        "\n"
        "## Caption (paste exactly)\n"
        f"{caption}"
        "\n"
        "## Instagram steps (outcome)\n"
        "1. Open https://www.instagram.com/ as @bytecodemedia (already logged in if cookies present).\n"
        "2. Create a new Reel; upload `/workspace/instagram/reels/reel-rag-part3-embeddings/out/reel.mp4`.\n"
        "3. Set custom cover/thumbnail to `/workspace/instagram/reels/reel-rag-part3-embeddings/out/cover.png` (not a random frame).\n"
        "4. Paste the caption above exactly.\n"
        "5. Publish / Share.\n"
        "6. Capture the public Reel/post URL (profile → latest Reel or share sheet).\n"
        "7. Browser hygiene: close extra Instagram tabs — keep at most one IG tab.\n"
        "\n"
        "## Facebook steps (outcome)\n"
        "1. Open https://www.facebook.com/profile.php?id=61594163806336 as Page Bytecodemedia.\n"
        "2. Page → Reel → Create reel → Add video: same `/workspace/instagram/reels/reel-rag-part3-embeddings/out/reel.mp4`.\n"
        "3. Set cover/thumbnail to the EXACT same `/workspace/instagram/reels/reel-rag-part3-embeddings/out/cover.png`.\n"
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
        "`/workspace/instagram/reels/reel-rag-part3-embeddings/out/COMPUTERUSE_PUBLISH_PROMPT.md`\n"
        "\n"
        "- /workspace/instagram/reels/reel-rag-part3-embeddings/out/reel.mp4\n"
        f"- Duration ~{duration:.2f}s, h264+aac, AndrewNeural -8%\n"
        "- Cover: /workspace/instagram/reels/reel-rag-part3-embeddings/out/cover.png\n"
        "- Caption: /workspace/instagram/reels/reel-rag-part3-embeddings/out/caption.txt\n"
        "\n"
        "After dual publish success, update calendar-progress.json:\n"
        "current_day=3, last_completed_slot=2, last_date=2026-09-22,\n"
        "last_topic=RAG series Part 3 — Embeddings explained, ig+fb URLs,\n"
        "note next is Day3 slot3 Rate limiting series Part 3 — Sliding vs fixed window at 15:00.\n"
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
    # QA keyframes
    qa = OUT / "qa"
    qa.mkdir(exist_ok=True)
    for label, idx in [
        ("hook", int(LEAD * FPS) + 15),
        ("learn", int((LEAD + 12) * FPS)),
        ("what", int((LEAD + 18) * FPS)),
        ("space", int((LEAD + 23) * FPS)),
        ("query", int((LEAD + 28) * FPS)),
        ("takeaway", int((LEAD + 34) * FPS)),
        ("cta", int((LEAD + 39) * FPS)),
    ]:
        src = FRAMES / f"f_{idx:05d}.png"
        if src.exists():
            subprocess.check_call(["cp", "-f", str(src), str(qa / f"{label}.png")])
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "RAG-EMBEDDINGS.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "NEEDS_COMPUTERUSE.md",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print("SPARSE_TERMS=EMBEDDINGS,YOU'LL LEARN,VECTOR,SPACE,QUERY,TAKEAWAY")
