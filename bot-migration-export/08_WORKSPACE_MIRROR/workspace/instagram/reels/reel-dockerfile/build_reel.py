#!/usr/bin/env python3
"""What a Dockerfile actually does — Instagram Reel for @bytecodemedia.
ONE concept: Dockerfile = recipe that builds an image layer by layer.
Sparse text ONLY: DOCKERFILE / FROM / RUN / COPY / TAKEAWAY. No karaoke.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-dockerfile")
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
PURPLE = (180, 140, 255)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.05-4.35 hook | 4.35-6.70 open | 6.70-8.29 FROM | 8.29-10.11 RUN
# 10.11-11.71 COPY | 11.71-13.40 each line | 13.40-16.86 build | 16.86-21.90 takeaway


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
    # subtle drifting grid
    drift = int((t * 18) % 90)
    for gx in range(80 - drift, W, 90):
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


def sparse_term(draw, term: str, y: int | None = None, color=ACCENT):
    f = font(58, 800)
    tw, th = ts(draw, term, f)
    yy = y if y is not None else (H - SAFE_BOTTOM - 110)
    pad_x, pad_y = 30, 14
    x0 = (W - tw) // 2 - pad_x
    y0 = yy - pad_y
    rr(draw, [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], r=22, fill=CARD, outline=color, width=2)
    draw.text(((W - tw) // 2, yy), term, font=f, fill=color)


def draw_dockerfile_card(draw, cx, cy, progress=1.0, pulse=0.0):
    """Big Dockerfile file card — the recipe."""
    p = ease_out(progress)
    if p <= 0:
        return
    w, h = int(420 * (0.88 + 0.12 * p)), int(520 * (0.88 + 0.12 * p))
    x0, y0 = cx - w // 2, cy - h // 2 + int((1 - p) * 40)
    # soft glow ring
    if pulse > 0:
        glow = int(8 + 6 * (0.5 + 0.5 * math.sin(pulse * 5)))
        rr(draw, [x0 - glow, y0 - glow, x0 + w + glow, y0 + h + glow], r=28, outline=ACCENT_DIM, width=2)
    rr(draw, [x0, y0, x0 + w, y0 + h], r=24, fill=CARD, outline=ACCENT, width=3)
    # fold corner
    fold = 48
    draw.polygon(
        [(x0 + w - fold, y0), (x0 + w, y0 + fold), (x0 + w - fold, y0 + fold)],
        fill=(10, 18, 32),
    )
    draw.line([(x0 + w - fold, y0), (x0 + w - fold, y0 + fold), (x0 + w, y0 + fold)], fill=ACCENT, width=2)
    # title bar
    f = font(36, 800)
    title = "Dockerfile"
    tw, th = ts(draw, title, f)
    draw.text((cx - tw // 2, y0 + 36), title, font=f, fill=ACCENT)
    # fake recipe lines
    lines = [
        ("FROM", "node:20-alpine"),
        ("RUN", "npm ci"),
        ("COPY", ". /app"),
        ("CMD", '["node","server"]'),
    ]
    fy = y0 + 110
    fkw = font(26, 800)
    farg = font(24, 500)
    for i, (kw, arg) in enumerate(lines):
        lp = ease_out(max(0, min(1, p * 1.6 - i * 0.15)))
        if lp <= 0:
            continue
        ox = int((1 - lp) * 30)
        draw.text((x0 + 36 + ox, fy), kw, font=fkw, fill=GOLD if i < 3 else MUTED)
        kw_w, _ = ts(draw, kw + " ", fkw)
        draw.text((x0 + 36 + ox + kw_w, fy), arg, font=farg, fill=SOFT)
        fy += 58
    # recipe badge
    if p > 0.7:
        fb = font(22, 700)
        lab = "RECIPE"
        twb, thb = ts(draw, lab, fb)
        bx = cx - twb // 2 - 14
        by = y0 + h - 56
        rr(draw, [bx, by, bx + twb + 28, by + thb + 14], r=12, fill=(20, 40, 60), outline=GOLD, width=2)
        draw.text((bx + 14, by + 5), lab, font=fb, fill=GOLD)


def draw_instruction_line(draw, cx, y, keyword, arg, color, progress=1.0):
    """Single Dockerfile instruction row that slides in."""
    p = ease_out(progress)
    if p <= 0:
        return y
    ox = int((1 - p) * 80)
    alpha_scale = p
    w = 780
    h = 86
    x0 = cx - w // 2 + ox
    fill = (color[0] // 14 + 6, color[1] // 14 + 10, color[2] // 12 + 16)
    rr(draw, [x0, y, x0 + w, y + h], r=16, fill=fill, outline=color, width=3)
    fkw = font(36, 800)
    farg = font(30, 600)
    draw.text((x0 + 28, y + 22), keyword, font=fkw, fill=color)
    kw_w, _ = ts(draw, keyword + "  ", fkw)
    draw.text((x0 + 28 + kw_w, y + 26), arg, font=farg, fill=WHITE)
    return y + h + 22


def draw_layer_stack(draw, cx, cy, n_layers: float, labels=None, colors=None, scale=1.0, highlight=-1):
    """Animated stacked layers building an image."""
    labels = labels or ["base", "deps", "app", "cmd"]
    colors = colors or [MUTED, ACCENT, SOFT, GREEN]
    n_show = max(0, min(len(labels), n_layers))
    if n_show <= 0:
        return
    lw, lh = int(320 * scale), int(58 * scale)
    gap = int(16 * scale)
    # bottom-up: index 0 is bottom of stack visually at bottom
    total = int(n_show) * lh + max(0, int(n_show) - 1) * gap
    frac = n_show - int(n_show)
    y_bottom = cy + total // 2
    for i in range(int(n_show)):
        # build from bottom (base) upward
        lab = labels[i]
        col = colors[i % len(colors)]
        yy = y_bottom - (i + 1) * lh - i * gap
        # cascade slide
        ip = 1.0
        if i == int(n_show) - 1 and frac > 0:
            ip = ease_out(frac)
            yy = y_bottom - (i + 1) * lh - i * gap + int((1 - ip) * 50)
        ox = int((1 - ip) * 40 * (1 if i % 2 else -1))
        fill = (col[0] // 14 + 6, col[1] // 14 + 10, col[2] // 12 + 16)
        width = 4 if i == highlight else 3
        rr(draw, [cx - lw // 2 + ox, yy, cx + lw // 2 + ox, yy + lh], r=12, fill=fill, outline=col, width=width)
        f = font(28, 700)
        tw, th = ts(draw, lab, f)
        draw.text((cx - tw // 2 + ox, yy + (lh - th) // 2 - 2), lab, font=f, fill=col)


def draw_image_result(draw, cx, cy, progress=1.0):
    """Final built image package."""
    p = ease_out(progress)
    if p <= 0:
        return
    w, h = int(360 * (0.9 + 0.1 * p)), int(280 * (0.9 + 0.1 * p))
    x0, y0 = cx - w // 2, cy - h // 2 + int((1 - p) * 30)
    rr(draw, [x0, y0, x0 + w, y0 + h], r=22, fill=CARD, outline=ACCENT, width=4)
    # mini layers inside
    for i, col in enumerate([MUTED, ACCENT, SOFT, GREEN]):
        ly = y0 + 40 + i * 36
        rr(draw, [x0 + 40, ly, x0 + w - 40, ly + 28], r=8, fill=(col[0] // 12 + 8, col[1] // 12 + 12, col[2] // 10 + 16), outline=col, width=2)
    f = font(32, 800)
    lab = "IMAGE"
    tw, th = ts(draw, lab, f)
    draw.text((cx - tw // 2, y0 + h - 48), lab, font=f, fill=ACCENT)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 4.35:
        return "hook"
    if v < 13.40:
        return "instructions"
    if v < 16.86:
        return "build"
    if v < voice_end - 0.05:
        return "takeaway"
    return "logo"


def render_scene(draw, t, scene, local_t, voice_end):
    v = t - LEAD

    if scene == "hook":
        draw_badge(draw, "DOCKER")
        # Hard hook: DOCKERFILE term + recipe card
        sparse_term(draw, "DOCKERFILE", y=SAFE_TOP + 130)
        draw_dockerfile_card(draw, W // 2, 980, progress=min(1.0, local_t / 0.55), pulse=local_t)
        if local_t > 1.8:
            f = font(30, 700)
            lab = "not boilerplate — a recipe"
            tw, th = ts(draw, lab, f)
            yy = H - SAFE_BOTTOM - 120
            rr(draw, [(W - tw) // 2 - 24, yy - 10, (W + tw) // 2 + 24, yy + th + 14], r=16, fill=CARD, outline=GOLD, width=2)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=GOLD)

    elif scene == "instructions":
        draw_badge(draw, "DOCKER")
        # Left: instruction lines appearing; Right: layers stacking
        # Timeline within voice: open 4.35-6.70, FROM 6.70, RUN 8.29, COPY 10.11, each-line 11.71
        instructions = [
            (6.70, "FROM", "node:20-alpine", ACCENT, "base"),
            (8.29, "RUN", "npm ci", GOLD, "deps"),
            (10.11, "COPY", ". /app", SOFT, "app"),
        ]
        # Determine which sparse term to show
        if v < 8.29:
            sparse_term(draw, "FROM", y=SAFE_TOP + 120, color=ACCENT)
        elif v < 10.11:
            sparse_term(draw, "RUN", y=SAFE_TOP + 120, color=GOLD)
        else:
            sparse_term(draw, "COPY", y=SAFE_TOP + 120, color=SOFT)

        # Instruction panel (left-ish center)
        y_line = 620
        n_layers = 0.0
        for start, kw, arg, col, layer_lab in instructions:
            if v >= start:
                prog = min(1.0, (v - start) / 0.45)
                draw_instruction_line(draw, W // 2, y_line, kw, arg, col, progress=prog)
                n_layers += ease_out(prog)
            y_line += 108

        # Layer stack below / lower mid
        if n_layers > 0.05:
            draw_layer_stack(
                draw,
                W // 2,
                1280,
                n_layers,
                labels=["base", "deps", "app"],
                colors=[ACCENT, GOLD, SOFT],
                scale=1.05,
                highlight=int(n_layers) - 1 if n_layers >= 1 else -1,
            )

        if v >= 11.71:
            f = font(28, 700)
            lab = "each line → a layer"
            tw, th = ts(draw, lab, f)
            yy = H - SAFE_BOTTOM - 100
            pulse = 0.5 + 0.5 * math.sin(local_t * 4)
            outline = tuple(int(c * (0.7 + 0.3 * pulse)) for c in GREEN)
            rr(draw, [(W - tw) // 2 - 22, yy - 8, (W + tw) // 2 + 22, yy + th + 12], r=14, fill=CARD, outline=outline, width=2)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=GREEN)

    elif scene == "build":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "DOCKERFILE", y=SAFE_TOP + 120)
        # Layers compress into IMAGE
        p = min(1.0, local_t / 1.2)
        # stack rises / compresses toward center
        stack_y = int(lerp(1100, 780, ease_in_out(p)))
        scale = lerp(1.1, 0.75, ease_in_out(p))
        draw_layer_stack(
            draw,
            W // 2,
            stack_y,
            3.0 + min(1.0, local_t / 0.6),
            labels=["base", "deps", "app", "cmd"],
            colors=[MUTED, ACCENT, SOFT, GREEN],
            scale=scale,
        )
        if local_t > 0.9:
            arrow(draw, W // 2, stack_y + 160, W // 2, 1280, ACCENT, 5)
            draw_image_result(draw, W // 2, 1400, progress=min(1.0, (local_t - 0.9) / 0.5))

    elif scene == "takeaway":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 120, color=ACCENT)
        cards = [
            ("1. Change the recipe", "edit the Dockerfile", ACCENT),
            ("2. Rebuild the image", "docker build -> new layers", GOLD),
            ("3. Run new containers", "same recipe -> many runs", GREEN),
        ]
        yy = 720
        for i, (a, b, col) in enumerate(cards):
            cp = ease_out(max(0, min(1, (local_t - i * 0.22) / 0.4)))
            if cp <= 0:
                continue
            oy = int((1 - cp) * 36)
            rr(draw, [100, yy + oy, W - 100, yy + oy + 150], r=22, fill=CARD, outline=col, width=3)
            f1 = font(36, 800)
            f2 = font(28, 600)
            tw1, _ = ts(draw, a, f1)
            tw2, _ = ts(draw, b, f2)
            draw.text(((W - tw1) // 2, yy + oy + 28), a, font=f1, fill=WHITE)
            draw.text(((W - tw2) // 2, yy + oy + 82), b, font=f2, fill=col)
            yy += 170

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
        "DOCKERFILE",
        "docker",
        OUT / "cover.png",
        subline="Recipe → Image",
    )
    make_cover(
        "DOCKERFILE",
        "docker",
        OUT / "DOCKERFILE-cover.png",
        subline="Recipe → Image",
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
    named = OUT / "DOCKERFILE.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "That Dockerfile isn’t boilerplate — it’s the recipe for your image.\n"
        "\n"
        "Each instruction (FROM, RUN, COPY) adds a layer.\n"
        "Docker stacks those layers and builds one image.\n"
        "Change the recipe → rebuild → run new containers.\n"
        "\n"
        "Follow Bytecodemedia for Docker & systems.\n"
        "\n"
        "#docker #devops #containers #techtips #softwareengineer\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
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
        OUT / "DOCKERFILE.mp4",
        OUT / "DOCKERFILE-cover.png",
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
    print("SPARSE_TERMS=DOCKERFILE,FROM,RUN,COPY,TAKEAWAY")
