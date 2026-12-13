#!/usr/bin/env python3
"""Docker Compose — Instagram Reel for @bytecodemedia.
ONE concept: one YAML file defines + runs a multi-container app (services/networks/volumes)
with `docker compose up` instead of starting each container by hand.
Sparse text ONLY: BY HAND? / MULTI-SERVICE / COMPOSE.YAML / docker compose up / ONE STACK
No karaoke captions.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-docker-compose")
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
RED = (255, 110, 110)
PURPLE = (180, 140, 255)
ORANGE = (255, 160, 90)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.05-3.475 hook | 3.475-9.487 multi | 9.487-14.312 yaml
# 14.312-16.900 up | 16.900-19.550 down | 19.550-22.85 takeaway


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


def draw_service_card(draw, cx, cy, progress=1.0, label="app", color=ACCENT, messy=False):
    p = ease_out(progress)
    if p <= 0:
        return
    w, h = int(240 * (0.88 + 0.12 * p)), int(150 * (0.88 + 0.12 * p))
    x0, y0 = cx - w // 2, cy - h // 2 + int((1 - p) * 24)
    outline = RED if messy else color
    rr(draw, [x0, y0, x0 + w, y0 + h], r=18, fill=CARD, outline=outline, width=3)
    f = font(28, 800)
    tw, th = ts(draw, label.upper(), f)
    draw.text((cx - tw // 2, y0 + 28), label.upper(), font=f, fill=outline)
    chip = "docker run" if messy else "service"
    chip_col = RED if messy else GREEN
    ff = font(20, 700)
    ctw, cth = ts(draw, chip, ff)
    cy2 = y0 + 90
    rr(
        draw,
        [cx - ctw // 2 - 14, cy2 - 4, cx + ctw // 2 + 14, cy2 + cth + 8],
        r=10,
        fill=(outline[0] // 14 + 6, outline[1] // 14 + 10, outline[2] // 12 + 16),
        outline=chip_col,
        width=2,
    )
    draw.text((cx - ctw // 2, cy2), chip, font=ff, fill=chip_col)


def draw_yaml_card(draw, cx, cy, progress=1.0, highlight=None):
    """compose.yaml preview card."""
    p = ease_out(progress)
    if p <= 0:
        return
    w, h = 780, 520
    x0, y0 = cx - w // 2, cy - h // 2 + int((1 - p) * 40)
    rr(draw, [x0, y0, x0 + w, y0 + h], r=22, fill=CARD, outline=ACCENT, width=3)
    # title bar
    f0 = font(26, 800)
    title = "compose.yaml"
    tw0, _ = ts(draw, title, f0)
    draw.text((x0 + 36, y0 + 22), title, font=f0, fill=ACCENT)
    # fake window dots
    for i, col in enumerate([(255, 110, 110), (255, 196, 90), (80, 220, 160)]):
        draw.ellipse([x0 + w - 110 + i * 28, y0 + 28, x0 + w - 96 + i * 28, y0 + 42], fill=col)

    lines = [
        ("services:", WHITE, False),
        ("  app:", ACCENT, highlight == "services"),
        ("  db:", PURPLE, highlight == "services"),
        ("  cache:", ORANGE, highlight == "services"),
        ("networks:", SOFT, highlight == "networks"),
        ("  backend:", MUTED, highlight == "networks"),
        ("volumes:", GOLD, highlight == "volumes"),
        ("  db-data:", MUTED, highlight == "volumes"),
    ]
    fy = y0 + 80
    ff = font(30, 700)
    for lab, col, hi in lines:
        if hi:
            rr(draw, [x0 + 24, fy - 4, x0 + w - 24, fy + 40], r=10, fill=(20, 40, 60), outline=col, width=2)
        draw.text((x0 + 44, fy), lab, font=ff, fill=col)
        fy += 48


def draw_cli_chip(draw, cx, cy, cmd: str, progress=1.0, color=GREEN):
    p = ease_out(progress)
    if p <= 0:
        return
    f = font(36, 800)
    tw, th = ts(draw, cmd, f)
    pad_x, pad_y = 36, 22
    w = tw + pad_x * 2
    h = th + pad_y * 2
    x0 = cx - w // 2
    y0 = cy - h // 2 + int((1 - p) * 30)
    rr(draw, [x0, y0, x0 + w, y0 + h], r=18, fill=CARD, outline=color, width=3)
    # prompt $
    fp = font(36, 700)
    draw.text((x0 + pad_x - 8, y0 + pad_y), "$", font=fp, fill=MUTED)
    draw.text((x0 + pad_x + 28, y0 + pad_y), cmd, font=f, fill=color)


def draw_stack_running(draw, cy, progress=1.0, pulse=0.0):
    """Three services linked as one stack."""
    p = ease_out(progress)
    if p <= 0:
        return
    services = [
        (W // 2 - 300, "app", ACCENT),
        (W // 2, "db", PURPLE),
        (W // 2 + 300, "cache", ORANGE),
    ]
    for cx, lab, col in services:
        draw_service_card(draw, cx, cy, progress=p, label=lab, color=col, messy=False)
    # connecting lines
    if p > 0.5:
        mid_y = cy + 90
        for x1, x2 in [(W // 2 - 180, W // 2 - 120), (W // 2 + 120, W // 2 + 180)]:
            draw.line([(x1, cy), (x2, cy)], fill=GREEN, width=4)
        # status chip
        f = font(26, 800)
        lab = "stack running"
        tw, th = ts(draw, lab, f)
        yy = cy + 130
        pulse_c = tuple(int(c * (0.75 + 0.25 * (0.5 + 0.5 * math.sin(pulse * 5)))) for c in GREEN)
        rr(draw, [(W - tw) // 2 - 22, yy - 8, (W + tw) // 2 + 22, yy + th + 12], r=14, fill=CARD, outline=pulse_c, width=2)
        draw.text(((W - tw) // 2, yy), lab, font=f, fill=GREEN)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 3.475:
        return "hook"
    if v < 9.487:
        return "multi"
    if v < 14.312:
        return "yaml"
    if v < 16.900:
        return "up"
    if v < 19.550:
        return "down"
    if v < voice_end - 0.05:
        return "takeaway"
    return "logo"


def render_scene(draw, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "BY HAND?", y=SAFE_TOP + 130, color=RED)
        # five messy docker run cards stacked messily
        labels = [("app", ACCENT), ("db", PURPLE), ("cache", ORANGE), ("queue", GOLD), ("proxy", SOFT)]
        for i, (lab, col) in enumerate(labels):
            start = 0.15 + i * 0.22
            if local_t < start:
                continue
            cp = min(1.0, (local_t - start) / 0.3)
            # scatter them
            cx = W // 2 + int((-280 + i * 140) * (0.6 + 0.4 * cp))
            cy = 880 + (i % 2) * 80 + int(math.sin(local_t * 3 + i) * 8)
            # slight rotation via offset positions only
            draw_service_card(draw, cx, cy, progress=cp, label=lab, color=col, messy=True)
        if local_t > 1.8:
            f = font(26, 700)
            lab = "five separate docker runs"
            tw, th = ts(draw, lab, f)
            yy = H - SAFE_BOTTOM - 120
            rr(draw, [(W - tw) // 2 - 22, yy - 8, (W + tw) // 2 + 22, yy + th + 12], r=14, fill=CARD, outline=RED, width=2)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=RED)

    elif scene == "multi":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "MULTI-SERVICE", y=SAFE_TOP + 120, color=ORANGE)
        # app + db + cache needing connection
        p = min(1.0, local_t / 0.4)
        draw_service_card(draw, W // 2 - 300, 900, progress=p, label="app", color=ACCENT, messy=True)
        draw_service_card(draw, W // 2, 900, progress=p, label="db", color=PURPLE, messy=True)
        draw_service_card(draw, W // 2 + 300, 900, progress=p, label="cache", color=ORANGE, messy=True)
        chips = [
            (0.5, "separate docker runs"),
            (2.0, "gets messy fast"),
            (3.8, "easy to forget one"),
        ]
        yy = 1120
        for start, lab in chips:
            if local_t < start:
                continue
            cp = ease_out(min(1.0, (local_t - start) / 0.35))
            ff = font(30, 800)
            tw, th = ts(draw, lab, ff)
            ox = int((1 - cp) * 40)
            x0 = (W - tw) // 2 - 28 + ox
            rr(draw, [x0, yy, x0 + tw + 56, yy + th + 24], r=14, fill=CARD, outline=RED, width=3)
            draw.text((x0 + 28, yy + 8), lab, font=ff, fill=RED)
            yy += 72

    elif scene == "yaml":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "COMPOSE.YAML", y=SAFE_TOP + 120, color=ACCENT)
        # cycle highlight through services / networks / volumes
        if local_t < 1.6:
            hi = "services"
        elif local_t < 3.2:
            hi = "networks"
        else:
            hi = "volumes"
        draw_yaml_card(draw, W // 2, 1000, progress=min(1.0, local_t / 0.4), highlight=hi)
        if local_t > 0.8:
            f = font(26, 700)
            lab = "services · networks · volumes"
            tw, th = ts(draw, lab, f)
            yy = H - SAFE_BOTTOM - 100
            rr(draw, [(W - tw) // 2 - 22, yy - 8, (W + tw) // 2 + 22, yy + th + 12], r=14, fill=CARD, outline=ACCENT, width=2)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=ACCENT)

    elif scene == "up":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "docker compose up", y=SAFE_TOP + 120, color=GREEN)
        draw_cli_chip(draw, W // 2, 720, "docker compose up", progress=min(1.0, local_t / 0.35), color=GREEN)
        if local_t > 0.5:
            draw_stack_running(draw, 1050, progress=min(1.0, (local_t - 0.5) / 0.45), pulse=local_t)

    elif scene == "down":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "docker compose down", y=SAFE_TOP + 120, color=GOLD)
        draw_cli_chip(draw, W // 2, 780, "docker compose down", progress=min(1.0, local_t / 0.35), color=GOLD)
        # fade stack away
        fade = max(0.0, 1.0 - (local_t - 0.6) / 1.2) if local_t > 0.6 else 1.0
        if fade > 0.05 and local_t > 0.4:
            # show emptying
            f = font(32, 800)
            lab = "tears it down cleanly"
            tw, th = ts(draw, lab, f)
            yy = 1100
            pulse = 0.5 + 0.5 * math.sin(local_t * 4)
            outline = tuple(int(c * (0.7 + 0.3 * pulse)) for c in GOLD)
            rr(draw, [(W - tw) // 2 - 28, yy - 12, (W + tw) // 2 + 28, yy + th + 16], r=18, fill=CARD, outline=outline, width=3)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=GOLD)
        # empty boxes fading
        if local_t > 1.0:
            for i, (cx, lab) in enumerate([(W // 2 - 260, "app"), (W // 2, "db"), (W // 2 + 260, "cache")]):
                alpha_p = max(0.15, 1.0 - (local_t - 1.0) / 1.5)
                # draw dim outline only
                w, h = 200, 120
                x0, y0 = cx - w // 2, 1280 - h // 2
                col = tuple(int(c * alpha_p) for c in DIM)
                rr(draw, [x0, y0, x0 + w, y0 + h], r=16, fill=CARD, outline=col, width=2)

    elif scene == "takeaway":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "ONE STACK", y=SAFE_TOP + 120, color=ACCENT)
        cards = [
            ("One file", "compose.yaml", ACCENT),
            ("One command", "docker compose up", GREEN),
            ("Whole app stack", "services + networks + volumes", GOLD),
        ]
        yy = 720
        for i, (a, b, col) in enumerate(cards):
            cp = ease_out(max(0, min(1, (local_t - i * 0.22) / 0.35)))
            if cp <= 0:
                continue
            oy = int((1 - cp) * 36)
            rr(draw, [90, yy + oy, W - 90, yy + oy + 170], r=24, fill=CARD, outline=col, width=3)
            f1 = font(42, 800)
            f2 = font(28, 600)
            tw1, _ = ts(draw, a, f1)
            tw2, _ = ts(draw, b, f2)
            draw.text(((W - tw1) // 2, yy + oy + 40), a, font=f1, fill=WHITE)
            draw.text(((W - tw2) // 2, yy + oy + 100), b, font=f2, fill=col)
            yy += 190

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
        "DOCKER COMPOSE",
        "docker",
        OUT / "cover.png",
        subline="One file · whole stack",
    )
    make_cover(
        "DOCKER COMPOSE",
        "docker",
        OUT / "DOCKER-COMPOSE-cover.png",
        subline="One file · whole stack",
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
    named = OUT / "DOCKER-COMPOSE.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Tired of starting five containers by hand every time?\n"
        "\n"
        "Multi-service apps need app + database + cache — separate docker runs get messy fast.\n"
        "\n"
        "One compose.yaml lists services, networks, and volumes together.\n"
        "docker compose up starts the whole stack. docker compose down tears it down cleanly.\n"
        "\n"
        "One file. One command. The whole app stack.\n"
        "\n"
        "Follow @bytecodemedia for daily backend + DevOps lessons.\n"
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
        OUT / "DOCKER-COMPOSE.mp4",
        OUT / "DOCKER-COMPOSE-cover.png",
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
    print("SPARSE_TERMS=BY HAND?,MULTI-SERVICE,COMPOSE.YAML,docker compose up,docker compose down,ONE STACK")
