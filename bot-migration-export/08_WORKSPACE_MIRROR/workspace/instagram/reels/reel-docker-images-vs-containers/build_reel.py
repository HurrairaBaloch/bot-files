#!/usr/bin/env python3
"""Docker Images vs Containers — Instagram Reel for @bytecodemedia.
Sparse text ONLY: IMAGE / CONTAINER / LAYERS / TAKEAWAY. No karaoke.
Visual: image as blueprint → containers spin up from it. Docker #2496ED.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-docker-images-vs-containers")
FRAMES = ROOT / "frames"
OUT = ROOT / "out"
AUDIO_RAW = ROOT / "audio/voice.mp3"
AUDIO_PAD = ROOT / "audio/voice_pad.mp3"

W, H = 1080, 1920
FPS = 30
SAFE_TOP = 320
SAFE_BOTTOM = 420
SAFE_X = 80

BG = (0x0B, 0x12, 0x20)
ACCENT = (0x24, 0x96, 0xED)  # Docker #2496ED
ACCENT_DIM = (20, 70, 120)
WHITE = (245, 248, 255)
MUTED = (140, 160, 180)
DIM = (90, 110, 130)
CARD = (14, 22, 38)
GOLD = (255, 196, 90)
SOFT = (160, 200, 235)
GREEN = (80, 220, 160)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05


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


def lerp(a, b, t):
    return a + (b - a) * t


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
    for gx in range(80, W, 90):
        for gy in range(SAFE_TOP + 40, H - SAFE_BOTTOM, 90):
            draw.point((gx, gy), fill=(18, 28, 42))


def draw_badge(draw, label="DOCKER"):
    f = font(28, 700)
    tw, th = ts(draw, label, f)
    x, y = SAFE_X, SAFE_TOP
    pad_x, pad_y = 22, 12
    rr(draw, [x, y, x + tw + pad_x * 2, y + th + pad_y * 2], r=16, fill=CARD, outline=ACCENT, width=2)
    draw.text((x + pad_x, y + pad_y - 2), label, font=f, fill=ACCENT)


def arrow(draw, x1, y1, x2, y2, color=ACCENT, width=4):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    size = 16
    for da in (2.55, -2.55):
        ax = x2 - size * math.cos(ang + da)
        ay = y2 - size * math.sin(ang + da)
        draw.line([(x2, y2), (ax, ay)], fill=color, width=width)


def box_node(draw, cx, cy, label, color=ACCENT, w=220, h=110, progress=1.0, sub=None):
    p = ease_out(progress)
    ww, hh = int(w * (0.86 + 0.14 * p)), int(h * (0.86 + 0.14 * p))
    x0, y0 = cx - ww // 2, cy - hh // 2
    fill = (color[0] // 12 + 8, color[1] // 12 + 12, color[2] // 10 + 18)
    rr(draw, [x0, y0, x0 + ww, y0 + hh], r=18, fill=fill, outline=color, width=3)
    f = font(34, 800)
    tw, th = ts(draw, label, f)
    ty = cy - th // 2 - (14 if sub else 2)
    draw.text((cx - tw // 2, ty), label, font=f, fill=color)
    if sub:
        f2 = font(22, 500)
        tw2, _ = ts(draw, sub, f2)
        draw.text((cx - tw2 // 2, cy + 22), sub, font=f2, fill=MUTED)
    return (x0, y0, x0 + ww, y0 + hh)


def sparse_term(draw, term: str, y: int | None = None, color=ACCENT):
    f = font(58, 800)
    tw, th = ts(draw, term, f)
    yy = y if y is not None else (H - SAFE_BOTTOM - 110)
    pad_x, pad_y = 30, 14
    x0 = (W - tw) // 2 - pad_x
    y0 = yy - pad_y
    rr(draw, [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], r=22, fill=CARD, outline=color, width=2)
    draw.text(((W - tw) // 2, yy), term, font=f, fill=color)


def draw_image_blueprint(draw, cx, cy, scale=1.0, progress=1.0, glow=False):
    """Stacked immutable layers = Docker image blueprint."""
    p = ease_out(progress)
    s = scale
    layers = [
        ("config", ACCENT),
        ("deps", SOFT),
        ("app", WHITE),
        ("base", MUTED),
    ]
    n = max(1, int(len(layers) * min(1.0, p * 1.4)))
    lw, lh = int(280 * s), int(52 * s)
    gap = int(14 * s)
    total_h = n * lh + (n - 1) * gap
    y0 = cy - total_h // 2
    for i, (lab, col) in enumerate(layers[:n]):
        yy = y0 + i * (lh + gap)
        # slight cascade reveal
        ip = ease_out(max(0, min(1, p * 1.5 - i * 0.18)))
        ox = int((1 - ip) * 40 * (1 if i % 2 else -1))
        fill = (col[0] // 14 + 6, col[1] // 14 + 10, col[2] // 12 + 16)
        rr(draw, [cx - lw // 2 + ox, yy, cx + lw // 2 + ox, yy + lh], r=12, fill=fill, outline=col, width=3)
        f = font(26, 700)
        tw, th = ts(draw, lab, f)
        draw.text((cx - tw // 2 + ox, yy + (lh - th) // 2 - 2), lab, font=f, fill=col)
    if glow and p > 0.6:
        pulse = 0.5 + 0.5 * math.sin(progress * 6)
        r = int(8 + 4 * pulse)
        draw.ellipse([cx - r, cy - total_h // 2 - 30 - r, cx + r, cy - total_h // 2 - 30 + r], fill=ACCENT)
    # lock badge = immutable
    if p > 0.75:
        f = font(22, 700)
        lab = "immutable"
        tw, th = ts(draw, lab, f)
        bx = cx - tw // 2 - 14
        by = cy + total_h // 2 + 28
        rr(draw, [bx, by, bx + tw + 28, by + th + 16], r=12, fill=CARD, outline=GOLD, width=2)
        draw.text((bx + 14, by + 6), lab, font=f, fill=GOLD)


def draw_container_instance(draw, cx, cy, scale=1.0, progress=1.0, writable=True, label="c1"):
    """Running container: image layers + writable top layer."""
    p = ease_out(progress)
    if p <= 0:
        return
    s = scale * (0.88 + 0.12 * p)
    # base image layers (dim)
    for i in range(3):
        yy = cy + int(40 * s) - i * int(28 * s)
        lw = int(160 * s)
        lh = int(22 * s)
        rr(
            draw,
            [cx - lw // 2, yy - lh // 2, cx + lw // 2, yy + lh // 2],
            r=8,
            fill=(12, 22, 36),
            outline=ACCENT_DIM,
            width=2,
        )
    # writable layer on top
    if writable:
        yy = cy - int(55 * s)
        lw = int(180 * s)
        lh = int(36 * s)
        fill = (GREEN[0] // 10 + 8, GREEN[1] // 10 + 14, GREEN[2] // 10 + 12)
        rr(draw, [cx - lw // 2, yy - lh // 2, cx + lw // 2, yy + lh // 2], r=10, fill=fill, outline=GREEN, width=3)
        f = font(20, 700)
        tw, th = ts(draw, "writable", f)
        draw.text((cx - tw // 2, yy - th // 2 - 1), "writable", font=f, fill=GREEN)
    # running pulse ring
    ring = int(95 * s * (0.9 + 0.1 * math.sin(progress * 8)))
    draw.ellipse([cx - ring, cy - ring, cx + ring, cy + ring], outline=ACCENT, width=2)
    f2 = font(24, 800)
    tw2, th2 = ts(draw, label, f2)
    draw.text((cx - tw2 // 2, cy + int(85 * s)), label, font=f2, fill=SOFT)


def draw_confusion(draw, cx, cy, progress=1.0):
    """Hook: IMAGE ?? CONTAINER — people mix them up."""
    p = ease_out(progress)
    # left IMAGE card
    lx = cx - 260
    rx = cx + 260
    oy = int((1 - p) * 50)
    box_node(draw, lx, cy + oy, "IMAGE", ACCENT, 260, 140, p, sub="blueprint")
    box_node(draw, rx, cy - oy, "CONTAINER", SOFT, 280, 140, max(0, p - 0.1), sub="runtime")
    # tangled question marks
    if p > 0.35:
        f = font(72, 800)
        for dx, dy, ch in [(-40, -90, "?"), (20, -110, "?"), (-10, 100, "?")]:
            tw, th = ts(draw, ch, f)
            draw.text((cx + dx - tw // 2, cy + dy - th // 2), ch, font=f, fill=GOLD)
        # crossed lines
        draw.line([(lx + 130, cy), (rx - 130, cy)], fill=DIM, width=3)
        # X mark center
        sz = 28
        draw.line([(cx - sz, cy - sz), (cx + sz, cy + sz)], fill=GOLD, width=5)
        draw.line([(cx + sz, cy - sz), (cx - sz, cy + sz)], fill=GOLD, width=5)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    # Timed to Andrew VTT (~22.9s voice)
    if t < LEAD or v < 3.5:
        return "hook"
    if v < 9.1:
        return "image"
    if v < 15.6:
        return "container"
    if v < 18.5:
        return "many"
    if v < voice_end - 0.05:
        return "takeaway"
    return "logo"


def render_scene(draw, t, scene, local_t, voice_end):
    p = ease_out(min(1.0, local_t / 0.45))
    v = t - LEAD

    if scene == "hook":
        draw_badge(draw, "DOCKER")
        draw_confusion(draw, W // 2, 980, progress=min(1.0, local_t / 0.7))
        if local_t > 0.55:
            sparse_term(draw, "IMAGE", y=SAFE_TOP + 140)

    elif scene == "image":
        draw_badge(draw, "DOCKER")
        draw_image_blueprint(draw, W // 2, 980, scale=1.35, progress=min(1.0, local_t / 0.65), glow=True)
        # side chips
        if local_t > 1.0:
            chips = ["app", "deps", "config"]
            f = font(26, 600)
            widths = [ts(draw, c, f)[0] for c in chips]
            total = sum(widths) + 40 * len(chips)
            x = (W - total) // 2 + 20
            y = 1320
            for c, tw in zip(chips, widths):
                rr(draw, [x - 12, y - 6, x + tw + 12, y + 32], r=12, fill=CARD, outline=ACCENT_DIM, width=2)
                draw.text((x, y), c, font=f, fill=SOFT)
                x += tw + 40
        sparse_term(draw, "IMAGE", y=H - SAFE_BOTTOM - 110)

    elif scene == "container":
        draw_badge(draw, "DOCKER")
        # blueprint on left → container spins up on right
        draw_image_blueprint(draw, 280, 960, scale=0.95, progress=min(1.0, local_t / 0.5), glow=False)
        if local_t > 0.35:
            arrow(draw, 430, 960, 620, 960, ACCENT, 5)
        if local_t > 0.5:
            spin = (local_t - 0.5) * 2.2
            draw_container_instance(
                draw, 820, 960, scale=1.15, progress=min(1.0, spin), writable=True, label="run"
            )
        if local_t > 2.2:
            # writable layer callout
            f = font(24, 700)
            lab = "writable layer"
            tw, th = ts(draw, lab, f)
            rr(draw, [720, 1180, 720 + tw + 36, 1180 + th + 20], r=12, fill=CARD, outline=GREEN, width=2)
            draw.text((738, 1188), lab, font=f, fill=GREEN)
        sparse_term(draw, "CONTAINER", y=H - SAFE_BOTTOM - 110)
        if local_t > 1.5:
            # secondary sparse for layers beat
            pass

    elif scene == "many":
        draw_badge(draw, "DOCKER")
        # one IMAGE → many containers
        draw_image_blueprint(draw, W // 2, 720, scale=0.85, progress=min(1.0, local_t / 0.4), glow=True)
        sparse_term(draw, "LAYERS", y=SAFE_TOP + 130, color=SOFT)
        # fan out containers
        positions = [(220, 1180), (540, 1220), (860, 1180)]
        labels = ["c1", "c2", "c3"]
        for i, ((cx, cy), lab) in enumerate(zip(positions, labels)):
            cp = ease_out(max(0, min(1, (local_t - 0.25 - i * 0.22) / 0.45)))
            if cp <= 0:
                continue
            # line from image center to container
            arrow(draw, W // 2, 820, cx, cy - 90, ACCENT_DIM, 3)
            draw_container_instance(draw, cx, cy, scale=0.95, progress=cp, writable=True, label=lab)
        # caption-like sparse at bottom
        sparse_term(draw, "CONTAINER", y=H - SAFE_BOTTOM - 110)

    elif scene == "takeaway":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 120, color=ACCENT)
        cards = [
            ("IMAGE", "the recipe — immutable"),
            ("CONTAINER", "the meal — running"),
            ("1 image → N containers", "share the blueprint"),
        ]
        yy = 760
        for i, (a, b) in enumerate(cards):
            cp = ease_out(max(0, min(1, (local_t - i * 0.18) / 0.4)))
            if cp <= 0:
                continue
            oy = int((1 - cp) * 30)
            rr(draw, [120, yy + oy, W - 120, yy + oy + 120], r=20, fill=CARD, outline=ACCENT, width=2)
            f1 = font(38, 800)
            f2 = font(28, 600)
            tw1, _ = ts(draw, a, f1)
            tw2, _ = ts(draw, b, f2)
            draw.text(((W - tw1) // 2, yy + oy + 22), a, font=f1, fill=WHITE if i < 2 else ACCENT)
            draw.text(((W - tw2) // 2, yy + oy + 70), b, font=f2, fill=ACCENT if i < 2 else SOFT)
            yy += 140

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
    lst.write_text(
        f"file '{silence_lead}'\nfile '{voice_norm}'\nfile '{silence_tail}'\n"
    )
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
        render_scene(draw, t, scene, local_t, voice_dur)

        path = FRAMES / f"f_{i:05d}.png"
        img.save(path, "PNG", optimize=True)
        if i % 60 == 0:
            print(f"frame {i}/{n} t={t:.1f}s scene={scene}", flush=True)
    print(f"done {n} frames", flush=True)
    return n


def build_cover():
    sys.path.insert(0, "/workspace/instagram/pipeline")
    from thumbnail import make_cover

    OUT.mkdir(parents=True, exist_ok=True)
    path = make_cover(
        "IMAGES VS CONTAINERS",
        "docker",
        OUT / "cover.png",
        subline="Blueprint → Runtime",
    )
    make_cover(
        "IMAGES VS CONTAINERS",
        "docker",
        OUT / "IMAGES-VS-CONTAINERS-cover.png",
        subline="Blueprint → Runtime",
    )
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
    named = OUT / "IMAGES-VS-CONTAINERS.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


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
    assemble()
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "IMAGES-VS-CONTAINERS.mp4",
        OUT / "IMAGES-VS-CONTAINERS-cover.png",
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
    print("SPARSE_TERMS=IMAGE,CONTAINER,LAYERS,TAKEAWAY")
