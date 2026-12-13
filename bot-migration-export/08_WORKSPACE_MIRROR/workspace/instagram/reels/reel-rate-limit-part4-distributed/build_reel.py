#!/usr/bin/env python3
"""Rate limiting Part 4 — Distributed rate limiting (series ends). @bytecodemedia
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

ROOT = Path("/workspace/instagram/reels/reel-rate-limit-part4-distributed")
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
# 0.050-7.989 hook | 7.989-13.125 break | 13.125-17.676 learn
# 17.676-22.690 what | 22.690-32.567 how | 32.567-39.605 why
# 39.605-44.728 takeaway | 44.728-48.355 cta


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


def draw_badge(draw, label="RATE LIMIT"):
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
    if t < LEAD or v < 13.125:
        return "hook"
    if v < 17.676:
        return "learn"
    if v < 22.690:
        return "what"
    if v < 32.567:
        return "how"
    if v < 39.605:
        return "why"
    if v < 44.728:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def draw_broken_local(draw, local_t: float):
    """Three servers each with own counter -> 3x traffic."""
    servers = [(220, "A", ACCENT), (540, "B", ORANGE), (860, "C", PURPLE)]
    cy = 720
    for i, (cx, lab, col) in enumerate(servers):
        sp = ease_out(max(0, min(1, (local_t - i * 0.25) / 0.35)))
        node_box(draw, cx, cy, 200, 110, f"SRV {lab}", col, sp, font_size=32)
        if local_t > 0.8 + i * 0.2:
            cp = ease_out(min(1, (local_t - 0.8 - i * 0.2) / 0.3))
            chip(draw, "limit 100", cx, cy + 110, col, cp)
    if local_t > 2.2:
        f = font(44, 800)
        msg = "3 x LIMIT"
        tw, _ = ts(draw, msg, f)
        draw.text(((W - tw) // 2, 980), msg, font=f, fill=RED)
        chip(draw, "local memory = broken", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 2.2) / 0.3))


def draw_distributed_diagram(draw, img: Image.Image, local_t: float):
    """Client -> LB -> Server A/B/C -> Redis -> allow/deny."""
    sp0 = ease_out(min(1, local_t / 0.35))
    node_box(draw, W // 2, 520, 220, 90, "CLIENT", ACCENT, sp0, font_size=30)

    if local_t > 0.5:
        sp1 = ease_out(min(1, (local_t - 0.5) / 0.35))
        node_box(draw, W // 2, 680, 280, 90, "LOAD BALANCER", GOLD, sp1, font_size=26)
        if sp1 > 0.6:
            draw_arrow(draw, W // 2, 565, W // 2, 635, color=ACCENT, width=4)

    servers = [(220, "A"), (540, "B"), (860, "C")]
    if local_t > 1.2:
        for i, (cx, lab) in enumerate(servers):
            sp = ease_out(max(0, min(1, (local_t - 1.2 - i * 0.15) / 0.3)))
            node_box(draw, cx, 900, 180, 100, f"SRV {lab}", ACCENT, sp, font_size=30)
            if sp > 0.7:
                draw_arrow(draw, W // 2, 725, cx, 850, color=DIM, width=3)

    if local_t > 2.8:
        sp_r = ease_out(min(1, (local_t - 2.8) / 0.4))
        node_box(draw, W // 2, 1120, 320, 110, "REDIS", GREEN, sp_r, font_size=36)
        paste_icon(img, "redis.svg", ((W - 56) // 2 - 130, 1092), 56, alpha=max(0.01, sp_r))
        draw = ImageDraw.Draw(img)
        if sp_r > 0.6:
            for cx, _ in servers:
                draw_arrow(draw, cx, 950, W // 2 + int((cx - W // 2) * 0.25), 1065, color=GREEN, width=3)

    if local_t > 4.5:
        chip(draw, "ALLOW", 300, 1280, GREEN, min(1, (local_t - 4.5) / 0.3))
        chip(draw, "DENY", 780, 1280, RED, min(1, (local_t - 4.8) / 0.3))
    if local_t > 6.0:
        chip(draw, "shared counter / token bucket", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 6.0) / 0.3))
    return draw


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "DISTRIBUTED LIMITS", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.1:
            paste_icon(
                img,
                "redis.svg",
                ((W - 140) // 2, 520 + oy // 2),
                140,
                alpha=min(1, (local_t - 0.1) / 0.35),
            )
            draw = ImageDraw.Draw(img)
        lines = [
            ("Part 3: sliding vs fixed", MUTED, 36),
            ("Part 4: across servers", ACCENT, 46),
            ("series ends", WHITE, 36),
        ]
        y = 720 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 14
        if local_t > 8.5:
            for i, cx in enumerate([220, 540, 860]):
                node_box(
                    draw,
                    cx,
                    1100,
                    160,
                    80,
                    f"SRV {chr(65 + i)}",
                    RED if local_t > 10 else ORANGE,
                    1.0,
                    font_size=26,
                )
            chip(draw, "limits break at scale", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 8.5) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        items = [
            (0.0, "WHY", "local counters fail", RED),
            (0.6, "WHAT", "one shared limit", GREEN),
            (1.2, "HOW", "Redis across instances", ACCENT),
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
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "ONE SHARED LIMIT", y=SAFE_TOP + 110, color=GREEN)
        left = [90, 560, 490, 1100]
        right = [590, 560, 990, 1100]
        sp = ease_out(min(1, local_t / 0.4))
        if sp > 0:
            rr(draw, left, r=22, fill=CARD, outline=RED, width=3)
            rr(draw, right, r=22, fill=CARD, outline=GREEN, width=3)
            f = font(32, 800)
            a, b = "PER BOX", "SHARED"
            tw, _ = ts(draw, a, f)
            draw.text(((left[0] + left[2]) // 2 - tw // 2, 600), a, font=f, fill=RED)
            tw, _ = ts(draw, b, f)
            draw.text(((right[0] + right[2]) // 2 - tw // 2, 600), b, font=f, fill=GREEN)
            f2 = font(28, 600)
            for i, lab in enumerate(["A: 100", "B: 100", "C: 100"]):
                draw.text((140, 720 + i * 80), lab, font=f2, fill=ORANGE)
            draw.text((640, 780), "ALL -> 100", font=font(36, 800), fill=GREEN)
            draw.text((640, 860), "via Redis", font=f2, fill=MUTED)
        if local_t > 2.5:
            chip(draw, "not one limit per box", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 2.5) / 0.3))

    elif scene == "how":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "CLIENT -> REDIS", y=SAFE_TOP + 110, color=ACCENT)
        draw_distributed_diagram(draw, img, local_t)

    elif scene == "why":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "LOCAL MEMORY FAILS", y=SAFE_TOP + 110, color=RED)
        draw_broken_local(draw, local_t)

    elif scene == "takeaway":
        draw_badge(draw, "RATE LIMIT")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "SHARED STORE", "usually Redis", GREEN),
            (0.8, "ONE LIMIT", "across all instances", ACCENT),
        ]
        yy = 600
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 170], r=22, fill=CARD, outline=col, width=3)
            f1 = font(44, 800)
            f2 = font(30, 600)
            draw.text((130, yy + soy + 40), lab, font=f1, fill=col)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + soy + 70), sub, font=f2, fill=WHITE)
            yy += 200
        if local_t > 2.5:
            paste_icon(img, "redis.svg", ((W - 80) // 2, 1080), 80, alpha=min(1, (local_t - 2.5) / 0.4))

    elif scene == "cta":
        draw_badge(draw, "RATE LIMIT")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "redis.svg", ((W - 120) // 2, 600 + oy), 120, alpha=p)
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
    print(f"done {n} frames theme={THEME_ID}", flush=True)
    return n


def build_cover():
    """Themed cover via pipeline.thumbnail.make_cover — Redis SVG."""
    OUT.mkdir(parents=True, exist_ok=True)
    path = make_cover(
        title="Distributed Limits",
        topic_key="redis",
        out_path=OUT / "cover.png",
        subline="rate limiting · part 4",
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
    named = OUT / "DISTRIBUTED-RATE-LIMITING.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Distributed rate limiting — here's how it works across servers.\n"
        "\n"
        "Part 3 was sliding vs fixed window. Part 4 (series ends): one shared limit across all instances.\n"
        "\n"
        "WHAT: One shared rate limit across all servers — not one limit per box.\n"
        "\n"
        "HOW:\n"
        "• Client → load balancer → Server A/B/C.\n"
        "• Each checks Redis (shared counter or token bucket) → allow or deny.\n"
        "• Local memory counters fail: each server has its own limit → 3× traffic.\n"
        "\n"
        "Takeaway: distributed limits need a shared store — usually Redis.\n"
        "\n"
        "Follow @bytecodemedia for more backend deep-dives.\n"
        "\n"
        "#ratelimiting #backend #systemdesign #redis #techtips #softwareengineer\n"
        "@bytecodemedia\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


def write_publish_docs(duration: float):
    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    base = "/workspace/instagram/reels/reel-rate-limit-part4-distributed/out"
    publish = (
        f"# Rate limiting Part 4 — Distributed — NOT_PUBLISHED (2026-09-23 15:00 PKT)\n"
        f"\n"
        f"- Topic: Rate limiting series Part 4 — Distributed rate limiting (series ends)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Theme: {THEME_ID} ({THEME.get('label')})\n"
        f"- Video: `{base}/reel.mp4`\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption: `{base}/caption.txt`\n"
        f"- Status: NOT_PUBLISHED — awaiting computerUse dual IG+FB publish\n"
        f"- Tags: #ratelimiting #backend #systemdesign #redis #techtips #softwareengineer\n"
    )
    (OUT / "PUBLISH.md").write_text(publish, encoding="utf-8")

    prompt = (
        "# computerUse — Dual-publish Distributed Rate Limiting Reel (15:00 PKT Sep 23, 2026)\n"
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

    needs = (
        "# BLOCKER: executor has no Task/computerUse tool\n"
        "\n"
        "Video + cover + caption are READY. Parent must dispatch computerUse with:\n"
        "\n"
        f"`{base}/COMPUTERUSE_PUBLISH_PROMPT.md`\n"
        "\n"
        f"- {base}/reel.mp4\n"
        f"- Duration ~{duration:.2f}s, h264+aac, AndrewNeural -8%, theme={THEME_ID}\n"
        f"- Cover: {base}/cover.png\n"
        f"- Caption: {base}/caption.txt\n"
        "\n"
        "After dual publish success, update calendar-progress.json:\n"
        "current_day=4, last_completed_slot=3, last_date=2026-09-23,\n"
        "last_topic=Rate limiting series Part 4 — Distributed rate limiting (series ends), ig+fb URLs.\n"
        "\n"
        "Do NOT update calendar until both IG+FB URLs are confirmed published.\n"
        "Executor left last_completed_slot=2 (NOT published).\n"
    )
    # Fix f-string in needs - write properly
    needs = (
        "# BLOCKER: executor has no Task/computerUse tool\n"
        "\n"
        "Video + cover + caption are READY. Parent must dispatch computerUse with:\n"
        "\n"
        f"`{base}/COMPUTERUSE_PUBLISH_PROMPT.md`\n"
        "\n"
        f"- `{base}/reel.mp4`\n"
        f"- Duration ~{duration:.2f}s, h264+aac, AndrewNeural -8%, theme={THEME_ID}\n"
        f"- Cover: `{base}/cover.png`\n"
        f"- Caption: `{base}/caption.txt`\n"
        "\n"
        "After dual publish success, update calendar-progress.json:\n"
        "current_day=4, last_completed_slot=3, last_date=2026-09-23,\n"
        "last_topic=Rate limiting series Part 4 — Distributed rate limiting (series ends), ig+fb URLs.\n"
        "\n"
        "Do NOT update calendar until both IG+FB URLs are confirmed published.\n"
        "Executor left last_completed_slot=2 (NOT published).\n"
    )
    needs = needs.replace("f\"", "").replace("f`", "`")  # noop safety
    # Rewrite cleanly without nested f issues
    needs = (
        "# BLOCKER: executor has no Task/computerUse tool\n"
        "\n"
        "Video + cover + caption are READY. Parent must dispatch computerUse with:\n"
        "\n"
        "`" + base + "/COMPUTERUSE_PUBLISH_PROMPT.md`\n"
        "\n"
        "- " + base + "/reel.mp4\n"
        f"- Duration ~{duration:.2f}s, h264+aac, AndrewNeural -8%, theme={THEME_ID}\n"
        "- Cover: " + base + "/cover.png\n"
        "- Caption: " + base + "/caption.txt\n"
        "\n"
        "After dual publish success, update calendar-progress.json:\n"
        "current_day=4, last_completed_slot=3, last_date=2026-09-23,\n"
        "last_topic=Rate limiting series Part 4 — Distributed rate limiting (series ends), ig+fb URLs.\n"
        "\n"
        "Do NOT update calendar until both IG+FB URLs are confirmed published.\n"
        "Executor left last_completed_slot=2 (NOT published).\n"
    )
    (OUT / "NEEDS_COMPUTERUSE.md").write_text(needs, encoding="utf-8")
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
        "hook_break": int((LEAD + 10) * FPS),
        "learn": int((LEAD + 15) * FPS),
        "what": int((LEAD + 20) * FPS),
        "how": int((LEAD + 27) * FPS),
        "why": int((LEAD + 35) * FPS),
        "takeaway": int((LEAD + 41) * FPS),
        "cta": int((LEAD + 46) * FPS),
        "logo": max(0, int(dur * FPS) - 10),
    }
    for name, idx in samples.items():
        src = FRAMES / f"f_{idx:05d}.png"
        if src.exists():
            shutil.copy(src, qa / f"{name}.png")
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "DISTRIBUTED-RATE-LIMITING.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
        OUT / "NEEDS_COMPUTERUSE.md",
        OUT / "theme.json",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print(f"THEME_ID={THEME_ID}")
    print("SPARSE_TERMS=DISTRIBUTED LIMITS,YOU'LL LEARN,ONE SHARED LIMIT,CLIENT -> REDIS,LOCAL MEMORY FAILS,TAKEAWAY")
