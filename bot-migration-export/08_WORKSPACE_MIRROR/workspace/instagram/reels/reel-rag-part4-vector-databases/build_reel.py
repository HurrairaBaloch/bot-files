#!/usr/bin/env python3
"""RAG Part 4 — Vector databases. @bytecodemedia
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
import thumbnail as thumb_mod  # noqa: E402

ROOT = Path("/workspace/instagram/reels/reel-rag-part4-vector-databases")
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

# Theme set once at import/main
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
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.050-7.282 hook | 7.282-13.274 learn | 13.274-18.777 what
# 18.777-25.394 how | 25.394-31.358 why | 31.358-37.826 takeaway
# 37.826-42.404 cta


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


def draw_badge(draw, label="RAG"):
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
    raw = path.read_text(encoding="utf-8", errors="ignore")
    if "currentColor" in raw or "lucide" in name:
        hexcol = f"#{ACCENT_HEX}"
        raw = raw.replace("currentColor", hexcol)
        tinted = ASSETS / f"_tint_{name}"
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
    if t < LEAD or v < 7.282:
        return "hook"
    if v < 13.274:
        return "learn"
    if v < 18.777:
        return "what"
    if v < 25.394:
        return "how"
    if v < 31.358:
        return "why"
    if v < 37.826:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_vector_db(draw, local_t, mode="store"):
    """Abstract vector DB: index grid + stored vectors + query nearest-neighbor."""
    x0, y0 = 120, 540
    x1, y1 = W - 120, 1160
    rr(draw, [x0, y0, x1, y1], r=24, fill=CARD, outline=ACCENT, width=3)

    # Header bar
    f = font(28, 800)
    title = "VECTOR DB"
    tw, th = ts(draw, title, f)
    draw.text((x0 + 36, y0 + 24), title, font=f, fill=ACCENT)
    # brand-ish chips (abstract)
    if local_t > 0.4:
        chip(draw, "index", x1 - 200, y0 + 36, MUTED, min(1, (local_t - 0.4) / 0.25))
        chip(draw, "ANN", x1 - 80, y0 + 36, GOLD, min(1, (local_t - 0.6) / 0.25))

    # Grid of vector slots
    cols, rows = 5, 4
    margin_x, margin_y = 50, 100
    cell_w = (x1 - x0 - margin_x * 2) // cols
    cell_h = (y1 - y0 - margin_y - 40) // rows
    vectors = [
        (0, 0, ACCENT), (1, 0, GREEN), (2, 0, PURPLE), (3, 1, ACCENT),
        (0, 1, SOFT), (1, 2, GREEN), (4, 0, ORANGE), (2, 2, ACCENT),
        (3, 3, PURPLE), (4, 2, GREEN), (0, 3, MUTED), (1, 1, GOLD),
    ]
    for i, (cx, cy, col) in enumerate(vectors):
        sp = ease_out(max(0, min(1, (local_t - 0.2 - i * 0.08) / 0.3)))
        if sp <= 0:
            continue
        px = x0 + margin_x + cx * cell_w + cell_w // 2
        py = y0 + margin_y + cy * cell_h + cell_h // 2
        r = int(10 + 8 * sp)
        draw.ellipse([px - r, py - r, px + r, py + r], fill=col)
        # tiny vector bars
        if sp > 0.7:
            for bi in range(3):
                bh = 6 + (i + bi) % 4 * 4
                bx = px - 18 + bi * 12
                draw.rectangle([bx, py + r + 8, bx + 8, py + r + 8 + bh], fill=col)

    if mode == "query" and local_t > 1.0:
        # Query vector flying in + nearest highlight
        qp = ease_out(min(1, (local_t - 1.0) / 0.5))
        qx = x0 + margin_x + 2 * cell_w + cell_w // 2
        qy_start = y0 + 50
        qy = int(qy_start + (y0 + margin_y + 0 * cell_h + cell_h // 2 - qy_start) * qp)
        draw.ellipse([qx - 16, qy - 16, qx + 16, qy + 16], fill=GOLD, outline=WHITE, width=2)
        ring = int(22 + 8 * math.sin(local_t * 5))
        draw.ellipse([qx - ring, qy - ring, qx + ring, qy + ring], outline=GOLD, width=2)
        if qp > 0.85:
            # lines to nearest neighbors (around col 1-2, row 0-1)
            targets = [
                (x0 + margin_x + 1 * cell_w + cell_w // 2, y0 + margin_y + 0 * cell_h + cell_h // 2),
                (x0 + margin_x + 2 * cell_w + cell_w // 2, y0 + margin_y + 0 * cell_h + cell_h // 2),
                (x0 + margin_x + 1 * cell_w + cell_w // 2, y0 + margin_y + 1 * cell_h + cell_h // 2),
            ]
            for tx, ty in targets:
                draw.line([(qx, qy), (tx, ty)], fill=GOLD, width=2)


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "RAG")
        sparse_term(draw, "VECTOR DATABASES", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.1:
            paste_icon(
                img,
                "lucide-database.svg",
                ((W - 140) // 2, 520 + oy // 2),
                140,
                alpha=min(1, (local_t - 0.1) / 0.35),
            )
            draw = ImageDraw.Draw(img)
        lines = [
            ("Part 3: embeddings", MUTED, 40),
            ("Part 4: vector DBs", ACCENT, 48),
            ("store · search vectors", WHITE, 40),
        ]
        y = 740 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 16
        if local_t > 4.5:
            chip(draw, "where vectors live", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 4.5) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "RAG")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHAT", "a vector database is", GREEN),
            (0.7, "HOW", "store + nearest neighbors", ACCENT),
            (1.4, "WHY", "RAG needs it at scale", PURPLE),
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

    elif scene == "what":
        draw_badge(draw, "RAG")
        sparse_term(draw, "WHAT IT IS", y=SAFE_TOP + 110, color=ACCENT)
        draw_vector_db(draw, local_t, mode="store")
        if local_t > 3.2:
            chip(draw, "nearest neighbors fast", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.2) / 0.3))

    elif scene == "how":
        draw_badge(draw, "RAG")
        sparse_term(draw, "STORE · INDEX · QUERY", y=SAFE_TOP + 110, color=ACCENT)
        # Pipeline: CHUNK → VECTOR → INDEX → QUERY
        nodes = [
            (0.0, 160, "CHUNK", ACCENT),
            (0.5, 380, "VECTOR", GREEN),
            (1.0, 600, "INDEX", PURPLE),
            (1.5, 820, "QUERY", GOLD),
        ]
        cy = 700
        for i, (start, cx, lab, col) in enumerate(nodes):
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            node_box(draw, cx, cy, 200, 100, lab, col, sp, font_size=28)
            if i < len(nodes) - 1 and local_t > start + 0.4:
                next_cx = nodes[i + 1][1]
                draw_arrow(draw, cx + 100, cy, next_cx - 100, cy, color=ACCENT, width=5)
                frac = ((local_t - start - 0.4) * 0.8) % 1.0
                x = int(cx + 100 + (next_cx - 100 - cx - 100) * frac)
                draw.ellipse([x - 10, cy - 10, x + 10, cy + 10], fill=ACCENT)
        if local_t > 2.8:
            paste_icon(img, "lucide-database.svg", ((W - 90) // 2, 860), 90, alpha=min(1, (local_t - 2.8) / 0.4))
            draw = ImageDraw.Draw(img)
        if local_t > 4.0:
            chip(draw, "pull similar docs", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 4.0) / 0.3))

    elif scene == "why":
        draw_badge(draw, "RAG")
        sparse_term(draw, "WHY RAG NEEDS IT", y=SAFE_TOP + 110, color=GOLD)
        draw_vector_db(draw, local_t + 0.8, mode="query")
        if local_t > 2.5:
            chip(draw, "thousands → millions", W // 2, H - SAFE_BOTTOM - 160, ACCENT, min(1, (local_t - 2.5) / 0.3))
        if local_t > 3.8:
            chip(draw, "retrieval stays fast", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 3.8) / 0.3))

    elif scene == "takeaway":
        draw_badge(draw, "RAG")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "EMBEDDINGS", "create meaning", ACCENT),
            (0.7, "VECTOR DB", "finds nearest", GREEN),
            (1.4, "AT SCALE", "fast retrieval", PURPLE),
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
            chip(draw, "meaning → nearest neighbors", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "cta":
        draw_badge(draw, "RAG")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-database.svg", ((W - 120) // 2, 600 + oy), 120, alpha=p)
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
    print(f"done {n} frames theme={THEME_ID}", flush=True)
    return n


def build_cover():
    """Themed cover via pipeline.thumbnail.make_cover — lucide database SVG."""
    OUT.mkdir(parents=True, exist_ok=True)
    thumb_mod.LUCIDE_FALLBACK["vectordb"] = "database"
    path = make_cover(
        title="Vector Databases",
        topic_key="vectordb",
        out_path=OUT / "cover.png",
        subline="store · index · search",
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
    named = OUT / "RAG-VECTOR-DATABASES.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Vector databases explained — Part 4 of the RAG series.\n"
        "\n"
        "Part 3 was embeddings. Part 4: vector databases — where those vectors live and get searched.\n"
        "\n"
        "WHAT: A vector database stores embedding vectors and finds the nearest neighbors fast.\n"
        "\n"
        "HOW:\n"
        "• Insert chunks as vectors, index them for similarity search.\n"
        "• Query with a new vector to pull the most similar docs.\n"
        "• RAG needs this so retrieval stays fast at thousands or millions of chunks.\n"
        "\n"
        "Takeaway: Embeddings create meaning — the vector DB finds the nearest ones at scale.\n"
        "\n"
        "Follow @bytecodemedia for more backend and AI deep-dives.\n"
        "\n"
        "#rag #vectordatabase #llm #backend #softwareengineer\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


def write_publish_docs(duration: float):
    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    publish = (
        f"# RAG Vector Databases — READY for dual publish (2026-09-23 11:00 PKT)\n"
        f"\n"
        f"- Topic: RAG series Part 4 — Vector databases (Day4 slot2)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/reel.mp4`\n"
        f"- Cover: `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/cover.png`\n"
        f"- Caption: `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/caption.txt`\n"
        f"- Status: READY — awaiting computerUse dual publish\n"
        f"- Tags: #rag #vectordatabase #llm #backend #softwareengineer\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish RAG Vector Databases Reel (11:00 PKT Sep 23, 2026)\n"
        "\n"
        "## Goal\n"
        "Publish ONE Reel to BOTH Instagram @bytecodemedia AND Facebook Page Bytecodemedia.\n"
        "Same video + same cover.png file + same caption on both. Return both public URLs.\n"
        "\n"
        "## Assets (absolute paths on the box)\n"
        "- Video: `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/reel.mp4`\n"
        "- Cover (MUST use this exact file on BOTH platforms): `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/cover.png`\n"
        "- Caption file: `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/caption.txt`\n"
        "\n"
        "## Caption (paste exactly)\n"
        f"{caption}"
        "\n"
        "## Instagram steps (outcome)\n"
        "1. Open https://www.instagram.com/ as @bytecodemedia (already logged in if cookies present).\n"
        "2. Create a new Reel; upload `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/reel.mp4`.\n"
        "3. Set custom cover/thumbnail to `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/cover.png` (not a random frame).\n"
        "4. Paste the caption above exactly.\n"
        "5. Publish / Share.\n"
        "6. Capture the public Reel/post URL (profile → latest Reel or share sheet).\n"
        "7. Browser hygiene: close extra Instagram tabs — keep at most one IG tab.\n"
        "\n"
        "## Facebook steps (outcome)\n"
        "1. Open https://www.facebook.com/profile.php?id=61594163806336 as Page Bytecodemedia.\n"
        "2. Page → Reel → Create reel → Add video: same `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/reel.mp4`.\n"
        "3. Set cover/thumbnail to the EXACT same `/workspace/instagram/reels/reel-rag-part4-vector-databases/out/cover.png`.\n"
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
        "`/workspace/instagram/reels/reel-rag-part4-vector-databases/out/COMPUTERUSE_PUBLISH_PROMPT.md`\n"
        "\n"
        "- /workspace/instagram/reels/reel-rag-part4-vector-databases/out/reel.mp4\n"
        f"- Duration ~{duration:.2f}s, h264+aac, AndrewNeural -8%, theme={THEME_ID}\n"
        "- Cover: /workspace/instagram/reels/reel-rag-part4-vector-databases/out/cover.png\n"
        "- Caption: /workspace/instagram/reels/reel-rag-part4-vector-databases/out/caption.txt\n"
        "\n"
        "After dual publish success, update calendar-progress.json:\n"
        "current_day=4, last_completed_slot=2, last_date=2026-09-23,\n"
        "last_topic=RAG series Part 4 — Vector databases, ig+fb URLs,\n"
        "note next is Day4 slot3 Rate limiting series Part 4 — Distributed rate limiting at 15:00.\n"
    )
    (OUT / "NEEDS_COMPUTERUSE.md").write_text(needs, encoding="utf-8")
    print("publish docs written")


if __name__ == "__main__":
    print("THEME", THEME_ID, THEME.get("label"), flush=True)
    (OUT).mkdir(parents=True, exist_ok=True)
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
        "learn": int((LEAD + 9) * FPS),
        "what": int((LEAD + 15) * FPS),
        "how": int((LEAD + 21) * FPS),
        "why": int((LEAD + 27) * FPS),
        "takeaway": int((LEAD + 33) * FPS),
        "cta": int((LEAD + 39) * FPS),
        "logo": int(dur * FPS) - 15,
    }
    for name, idx in samples.items():
        src = FRAMES / f"f_{idx:05d}.png"
        if src.exists():
            shutil.copy(src, qa / f"{name}.png")
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "RAG-VECTOR-DATABASES.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "NEEDS_COMPUTERUSE.md",
        OUT / "theme.json",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
    print("SPARSE_TERMS=VECTOR DATABASES,YOU'LL LEARN,WHAT IT IS,STORE · INDEX · QUERY,WHY RAG NEEDS IT,TAKEAWAY")
