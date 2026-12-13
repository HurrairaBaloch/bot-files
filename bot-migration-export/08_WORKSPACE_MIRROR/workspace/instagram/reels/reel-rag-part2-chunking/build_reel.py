#!/usr/bin/env python3
"""RAG Part 2 — Chunking strategies. @bytecodemedia
Sparse text ONLY: RAG / CHUNKING / FIXED / OVERLAP / SEMANTIC / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+cyan RAG series style.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-rag-part2-chunking")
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
# 0.050-9.307 hook | 9.307-14.972 learn | 14.972-20.163 what
# 20.163-24.076 fixed | 24.076-28.124 overlap | 28.124-32.921 semantic
# 32.921-38.301 takeaway | 38.301-42.880 cta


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
    f = font(28 if len(label) > 10 else 32, 800)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2, cy - th // 2 + oy), label, font=f, fill=WHITE)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 9.307:
        return "hook"
    if v < 14.972:
        return "learn"
    if v < 20.163:
        return "what"
    if v < 24.076:
        return "fixed"
    if v < 28.124:
        return "overlap"
    if v < 32.921:
        return "semantic"
    if v < 38.301:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_doc_block(draw, x, y, w, h, color=ACCENT, progress=1.0, cut_marks=False):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 18)
    rr(draw, [x, y + oy, x + w, y + h + oy], r=16, fill=CARD, outline=color, width=3)
    # fake text lines
    for i in range(5):
        ly = y + oy + 28 + i * 28
        lw = int(w * (0.72 - i * 0.06))
        draw.rounded_rectangle([x + 24, ly, x + 24 + lw, ly + 10], radius=4, fill=DIM)
    if cut_marks:
        # red scissors cuts mid-line
        cy = y + oy + h // 2
        draw.line([(x + 10, cy), (x + w - 10, cy)], fill=RED, width=3)
        draw.ellipse([x + w // 2 - 10, cy - 10, x + w // 2 + 10, cy + 10], outline=RED, width=3)


def draw_chunk_cards(draw, local_t, labels, colors, y=720, show_overlap=False):
    n = len(labels)
    gap = 18
    card_w = (W - SAFE_X * 2 - gap * (n - 1)) // n
    card_h = 160
    for i, (lab, col) in enumerate(zip(labels, colors)):
        sp = ease_out(max(0, min(1, (local_t - i * 0.2) / 0.35)))
        if sp <= 0:
            continue
        soy = int((1 - sp) * 24)
        x = SAFE_X + i * (card_w + gap)
        rr(draw, [x, y + soy, x + card_w, y + card_h + soy], r=18, fill=CARD, outline=col, width=3)
        f = font(30, 800)
        tw, th = ts(draw, lab, f)
        draw.text((x + (card_w - tw) // 2, y + soy + (card_h - th) // 2), lab, font=f, fill=col)
        if show_overlap and i < n - 1 and local_t > 0.8:
            # overlap bridge between cards
            bx = x + card_w - 20
            by = y + soy + card_h // 2 - 18
            rr(draw, [bx, by, bx + gap + 40, by + 36], r=10, fill=(30, 50, 60), outline=GOLD, width=2)
            f2 = font(18, 700)
            ot = "∩"
            tw2, th2 = ts(draw, ot, f2)
            draw.text((bx + (gap + 40 - tw2) // 2, by + 6), ot, font=f2, fill=GOLD)


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "RAG")
        sparse_term(draw, "RAG CHUNKING", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.1:
            paste_icon(
                img,
                "lucide-scissors.svg",
                ((W - 140) // 2, 540 + oy // 2),
                140,
                alpha=min(1, (local_t - 0.1) / 0.35),
            )
        draw = ImageDraw.Draw(img)
        lines = [
            ("Part 1: what RAG is", WHITE, 42),
            ("Part 2: chunking", ACCENT, 48),
            ("where most apps fail", RED, 46),
        ]
        y = 760 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 14

    elif scene == "learn":
        draw_badge(draw, "RAG")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "CHUNK SIZE", GREEN),
            (0.55, "OVERLAP", ORANGE),
            (1.1, "BOUNDARIES", PURPLE),
        ]
        yy = 560
        for start, lab, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 140], r=22, fill=CARD, outline=col, width=3)
            f = font(44, 800)
            tw, th = ts(draw, lab, f)
            draw.text(((W - tw) // 2, yy + soy + (140 - th) // 2), lab, font=f, fill=col)
            yy += 165
        if local_t > 3.5:
            chip(draw, "decides what the model finds", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.5) / 0.3))

    elif scene == "what":
        draw_badge(draw, "RAG")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=ACCENT)
        # DOC → CHUNKS → EMBED
        nodes = [
            (0.0, 200, "DOC", ACCENT),
            (0.45, 540, "CHUNKS", GREEN),
            (0.9, 880, "EMBED", PURPLE),
        ]
        cy = 780
        for i, (start, cx, lab, col) in enumerate(nodes):
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            node_box(draw, cx, cy, 220, 110, lab, col, sp)
            if i < len(nodes) - 1 and local_t > start + 0.45:
                next_cx = nodes[i + 1][1]
                draw_arrow(draw, cx + 110, cy, next_cx - 110, cy, color=ACCENT, width=5)
                # moving dots
                frac = ((local_t - start - 0.45) * 0.7) % 1.0
                x = int(cx + 110 + (next_cx - 110 - cx - 110) * frac)
                draw.ellipse([x - 10, cy - 10, x + 10, cy + 10], fill=ACCENT)
        if local_t > 0.3:
            paste_icon(img, "lucide-file-text.svg", ((W - 90) // 2, 560), 90, alpha=min(1, local_t / 0.4))
            draw = ImageDraw.Draw(img)
        if local_t > 3.2:
            chip(draw, "split before embedding", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.2) / 0.3))

    elif scene == "fixed":
        draw_badge(draw, "RAG")
        sparse_term(draw, "FIXED SIZE", y=SAFE_TOP + 110, color=ORANGE)
        # One document with cut mid-sentence
        draw_doc_block(draw, 140, 560, W - 280, 220, color=ORANGE, progress=min(1, local_t / 0.35), cut_marks=local_t > 1.2)
        # Three equal chunks below
        labels = ["C1", "C2", "C3"]
        colors = [ORANGE, ORANGE, ORANGE]
        draw_chunk_cards(draw, max(0, local_t - 1.0), labels, colors, y=860)
        if local_t > 2.0:
            chip(draw, "can cut mid-sentence", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 2.0) / 0.3))

    elif scene == "overlap":
        draw_badge(draw, "RAG")
        sparse_term(draw, "OVERLAP", y=SAFE_TOP + 110, color=GOLD)
        labels = ["C1", "C2", "C3"]
        colors = [GREEN, ACCENT, PURPLE]
        draw_chunk_cards(draw, local_t, labels, colors, y=620, show_overlap=True)
        # context bridge explanation
        if local_t > 1.2:
            chip(draw, "shared context at edges", W // 2, 880, GOLD, min(1, (local_t - 1.2) / 0.3))
        if local_t > 2.4:
            chip(draw, "carries meaning across cuts", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 2.4) / 0.3))

    elif scene == "semantic":
        draw_badge(draw, "RAG")
        sparse_term(draw, "SEMANTIC", y=SAFE_TOP + 110, color=GREEN)
        # Structure-aware: H1 / para / H2
        rows = [
            (0.0, "H1  Introduction", ACCENT, 120),
            (0.4, "¶  Paragraph A", GREEN, 100),
            (0.8, "¶  Paragraph B", GREEN, 100),
            (1.2, "H2  API Design", PURPLE, 120),
        ]
        yy = 560
        for start, lab, col, hh in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 20)
            rr(draw, [110, yy + soy, W - 110, yy + soy + hh], r=18, fill=CARD, outline=col, width=3)
            f = font(36, 800)
            tw, th = ts(draw, lab, f)
            draw.text((150, yy + soy + (hh - th) // 2), lab, font=f, fill=col)
            yy += hh + 18
        if local_t > 2.8:
            chip(draw, "by heading / paragraph", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 2.8) / 0.3))

    elif scene == "takeaway":
        draw_badge(draw, "RAG")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "SIZE", "what fits", ORANGE),
            (0.55, "OVERLAP", "context bridge", GOLD),
            (1.1, "BOUNDARIES", "beats fancy model", GREEN),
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
        if local_t > 3.2:
            chip(draw, "chunks > fancier model", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.2) / 0.3))

    elif scene == "cta":
        draw_badge(draw, "RAG")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-layers.svg", ((W - 120) // 2, 600 + oy), 120, alpha=p)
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
    """Navy #0B1220 + cyan, huge title RAG Chunking, Lucide scissors SVG. Never frame grab."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    # Tint scissors cyan-ish by compositing white then overlay — use layers for RAG look
    sz = 200
    paste_icon(img, "lucide-scissors.svg", ((W - sz) // 2, SAFE_TOP + 200), sz)
    draw = ImageDraw.Draw(img)

    text = "RAG Chunking"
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

    sub = "size · overlap · boundaries"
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
    named = OUT / "RAG-CHUNKING.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "RAG chunking — here's what it actually is.\n"
        "\n"
        "Part 1 was what RAG is. Part 2: chunking — where most RAG apps fail.\n"
        "\n"
        "WHAT: After you load docs for RAG, you split source text into chunks before embedding. Chunk size, overlap, and boundaries decide what the model can find.\n"
        "\n"
        "HOW:\n"
        "• Fixed-size — simple, but can cut mid-sentence.\n"
        "• Overlap — carry context across chunk boundaries.\n"
        "• Semantic / structure-aware — split by heading or paragraph for better retrieval.\n"
        "\n"
        "Takeaway: chunk size + overlap + boundaries matter more than picking a fancier model.\n"
        "\n"
        "Follow @bytecodemedia for more backend and AI deep-dives.\n"
        "\n"
        "#rag #llm #backend #techtips #softwareengineer\n"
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
        OUT / "RAG-CHUNKING.mp4",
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
    print("SPARSE_TERMS=RAG,CHUNKING,FIXED,OVERLAP,SEMANTIC,TAKEAWAY")
