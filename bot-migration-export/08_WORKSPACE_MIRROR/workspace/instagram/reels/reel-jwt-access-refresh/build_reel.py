#!/usr/bin/env python3
"""Build JWT Access vs Refresh Reel — Hyperautomation Labs style."""
from __future__ import annotations

import json
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-jwt-access-refresh")
FRAMES = ROOT / "frames"
OUT = ROOT / "out"
WORDS = json.loads((ROOT / "words.json").read_text())

W, H = 1080, 1920
FPS = 30
SAFE_TOP = 340
SAFE_BOTTOM = 420
SAFE_X = 90
KARAOKE_Y = H - SAFE_BOTTOM - 90  # inside safe zone

# Palette — dark navy + violet/magenta (NOT redis green)
BG = (8, 10, 22)
BG2 = (12, 14, 32)
ACCENT = (196, 88, 255)       # magenta-violet
ACCENT2 = (255, 92, 196)      # hot magenta
ACCENT_SOFT = (160, 120, 255) # soft violet
WHITE = (245, 246, 255)
MUTED = (140, 145, 170)
DIM = (90, 95, 120)
GOLD = (255, 196, 90)
CYAN = (120, 220, 255)
CARD = (18, 20, 40)
CARD_BORDER = (90, 60, 160)
BOX_A = (88, 120, 255)   # client/access blue-violet
BOX_B = (196, 88, 255)   # API magenta
BOX_C = (255, 120, 180)  # refresh pink
BOX_D = (120, 220, 255)  # auth cyan

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
INTER_VAR = str(FONT_DIR / "Inter/Inter-VariableFont_opsz,wght.ttf")
GEIST_VAR = str(FONT_DIR / "Geist/Geist-VariableFont_wght.ttf")


MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

def font(size: int, weight: int = 700, use_geist: bool = False):
    if weight >= 800:
        path = MONTE
    elif weight >= 700:
        path = MONTE_B
    elif weight >= 600:
        path = BARLOW
    else:
        path = BARLOW_SB
    try:
        return ImageFont.truetype(path, size=size)
    except Exception:
        try:
            return ImageFont.truetype(INTER_VAR, size=size)
        except Exception:
            return ImageFont.load_default()


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def lerp(a, b, t):
    return a + (b - a) * t


def rounded_rect(draw, xy, r, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def draw_bg(img: Image.Image):
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, H], fill=BG)
    # subtle vignette / top glow
    for i in range(180):
        a = int(18 * (1 - i / 180))
        c = (BG[0] + a // 3, BG[1], BG[2] + a)
        draw.line([(0, i), (W, i)], fill=c)


def draw_badge(draw, label="JWT · INTERMEDIATE"):
    f = font(28, 600)
    bb = draw.textbbox((0, 0), label, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x, y = SAFE_X, SAFE_TOP
    pad_x, pad_y = 22, 12
    rounded_rect(
        draw,
        [x, y, x + tw + pad_x * 2, y + th + pad_y * 2],
        r=18,
        fill=(22, 16, 40),
        outline=ACCENT,
        width=2,
    )
    draw.text((x + pad_x, y + pad_y - 2), label, font=f, fill=ACCENT)


def text_size(draw, text, f):
    bb = draw.textbbox((0, 0), text, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def draw_centered_lines(draw, lines, y_start, sizes, colors, gap=18):
    """lines: list of strings; sizes/colors parallel."""
    y = y_start
    for text, sz, col in zip(lines, sizes, colors):
        f = font(sz, 800)
        tw, th = text_size(draw, text, f)
        x = (W - tw) // 2
        draw.text((x, y), text, font=f, fill=col)
        y += th + gap
    return y


def draw_left_lines(draw, lines, x, y_start, sizes, colors, gap=14):
    y = y_start
    for text, sz, col in zip(lines, sizes, colors):
        f = font(sz, 800)
        _, th = text_size(draw, text, f)
        draw.text((x, y), text, font=f, fill=col)
        y += th + gap
    return y


def arrow(draw, x1, y1, x2, y2, color=WHITE, width=3):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
    # arrow head
    ang = math.atan2(y2 - y1, x2 - x1)
    size = 14
    for da in (2.6, -2.6):
        ax = x2 - size * math.cos(ang + da)
        ay = y2 - size * math.sin(ang + da)
        draw.line([(x2, y2), (ax, ay)], fill=color, width=width)


def box_node(draw, cx, cy, label, color, w=200, h=88, progress=1.0):
    progress = ease_out(progress)
    ww, hh = int(w * (0.85 + 0.15 * progress)), int(h * (0.85 + 0.15 * progress))
    x0, y0 = cx - ww // 2, cy - hh // 2
    fill = (color[0] // 8 + 10, color[1] // 8 + 10, color[2] // 8 + 18)
    rounded_rect(draw, [x0, y0, x0 + ww, y0 + hh], r=16, fill=fill, outline=color, width=3)
    f = font(34, 700)
    tw, th = text_size(draw, label, f)
    draw.text((cx - tw // 2, cy - th // 2 - 2), label, font=f, fill=color)
    return (x0, y0, x0 + ww, y0 + hh)


def karaoke_window(t: float, n_before=3, n_after=4):
    if not WORDS:
        return [], -1
    idx = 0
    for i, w in enumerate(WORDS):
        if w["start"] <= t < w["end"] + 0.05:
            idx = i
            break
        if w["start"] > t:
            idx = max(0, i - 1)
            break
        idx = i
    start = max(0, idx - n_before)
    end = min(len(WORDS), idx + n_after + 1)
    return WORDS[start:end], idx - start


def draw_karaoke(draw, t: float):
    window, local_idx = karaoke_window(t)
    if not window:
        return
    f = font(36, 600)
    parts = []
    total_w = 0
    gap = 12
    for i, w in enumerate(window):
        text = w["word"]
        tw, th = text_size(draw, text, f)
        parts.append((text, tw, th, i == local_idx))
        total_w += tw + (gap if i else 0)
    # wrap if too wide
    max_w = W - SAFE_X * 2 - 40
    if total_w > max_w:
        # shrink window
        window, local_idx = karaoke_window(t, n_before=2, n_after=2)
        parts = []
        total_w = 0
        for i, w in enumerate(window):
            text = w["word"]
            tw, th = text_size(draw, text, f)
            parts.append((text, tw, th, i == local_idx))
            total_w += tw + (gap if i else 0)

    bar_h = 70
    bar_w = min(W - SAFE_X * 2, max(total_w + 48, 400))
    bx = (W - bar_w) // 2
    by = KARAOKE_Y
    rounded_rect(draw, [bx, by, bx + bar_w, by + bar_h], r=14, fill=(16, 18, 34, 230) if False else (16, 18, 34), outline=(50, 45, 80), width=1)

    x = bx + (bar_w - total_w) // 2
    y = by + (bar_h - 36) // 2 - 2
    for i, (text, tw, th, active) in enumerate(parts):
        if active:
            pad = 6
            rounded_rect(
                draw,
                [x - pad, y - 4, x + tw + pad, y + th + 6],
                r=8,
                fill=ACCENT,
            )
            draw.text((x, y), text, font=f, fill=BG)
        else:
            draw.text((x, y), text, font=f, fill=WHITE if i < local_idx else DIM)
        x += tw + gap


def scene_at(t: float) -> str:
    # Scene timeline keyed to narration
    if t < 3.2:
        return "hook"
    if t < 7.2:
        return "problem_long"
    if t < 12.2:
        return "problem_short"
    if t < 15.0:
        return "two_tokens"
    if t < 22.0:
        return "access"
    if t < 29.5:
        return "refresh"
    if t < 37.5:
        return "flow"
    if t < 43.5:
        return "takeaway"
    if t < 46.2:
        return "cta"
    return "logo"


def draw_panel(draw, x, y, w, h, border=ACCENT):
    rounded_rect(draw, [x, y, x + w, y + h], r=22, fill=CARD, outline=border, width=3)


def render_scene(img, draw, t, scene, local_t):
    p = ease_out(min(1.0, local_t / 0.35))

    if scene == "hook":
        draw_badge(draw)
        y = SAFE_TOP + 110
        # slide up slightly
        oy = int((1 - p) * 40)
        draw_centered_lines(
            draw,
            ["Access tokens", "expire fast", "on purpose."],
            y + oy,
            [72, 78, 56],
            [WHITE, ACCENT2, MUTED],
            gap=16,
        )
        # small claim panel
        draw_panel(draw, 120, 980, 840, 160, ACCENT)
        f1 = font(40, 700)
        msg = "Short TTL by design"
        tw, th = text_size(draw, msg, f1)
        draw.text(((W - tw) // 2, 1020), msg, font=f1, fill=ACCENT_SOFT)
        f2 = font(32, 500)
        msg2 = "Not a bug — blast-radius control"
        tw2, _ = text_size(draw, msg2, f2)
        draw.text(((W - tw2) // 2, 1080), msg2, font=f2, fill=MUTED)

    elif scene == "problem_long":
        draw_badge(draw)
        draw_centered_lines(
            draw,
            ["Long-lived token", "= stolen key", "that lasts too long"],
            SAFE_TOP + 120,
            [64, 72, 48],
            [WHITE, GOLD, MUTED],
            gap=18,
        )
        draw_panel(draw, 130, 920, 820, 220, GOLD)
        lines = [
            ("Credential stolen", GOLD),
            ("Valid for months", WHITE),
            ("Huge blast radius", ACCENT2),
        ]
        yy = 960
        for text, col in lines:
            f = font(40, 700)
            tw, th = text_size(draw, text, f)
            draw.text(((W - tw) // 2, yy), text, font=f, fill=col)
            yy += 55

    elif scene == "problem_short":
        draw_badge(draw)
        draw_centered_lines(
            draw,
            ["Short-lived alone", "means constant", "re-login."],
            SAFE_TOP + 120,
            [64, 68, 64],
            [WHITE, ACCENT, MUTED],
            gap=16,
        )
        draw_panel(draw, 130, 940, 820, 180, ACCENT)
        f = font(42, 700)
        msg = "Security  ✓   UX  ✗"
        tw, _ = text_size(draw, msg, f)
        draw.text(((W - tw) // 2, 1000), msg, font=f, fill=WHITE)

    elif scene == "two_tokens":
        draw_badge(draw)
        draw_centered_lines(
            draw,
            ["Use TWO tokens"],
            SAFE_TOP + 140,
            [78],
            [WHITE],
        )
        # two cards
        for i, (title, sub, col, x0) in enumerate([
            ("ACCESS", "short TTL", BOX_A, 100),
            ("REFRESH", "longer TTL", BOX_C, 560),
        ]):
            yy = 780 + int((1 - p) * 30)
            draw_panel(draw, x0, yy, 420, 280, col)
            f = font(48, 800)
            tw, _ = text_size(draw, title, f)
            draw.text((x0 + (420 - tw) // 2, yy + 60), title, font=f, fill=col)
            f2 = font(36, 600)
            tw2, _ = text_size(draw, sub, f2)
            draw.text((x0 + (420 - tw2) // 2, yy + 150), sub, font=f2, fill=MUTED)

    elif scene == "access":
        draw_badge(draw)
        draw_left_lines(
            draw,
            ["ACCESS TOKEN", "Short-lived", "Bearer on every call"],
            SAFE_X + 20,
            SAFE_TOP + 110,
            [40, 72, 44],
            [ACCENT_SOFT, WHITE, MUTED],
            gap=12,
        )
        # flow: Client -> API
        cy = 980
        box_node(draw, 220, cy, "Client", BOX_A, 210, 100, p)
        box_node(draw, 540, cy, "API", BOX_B, 210, 100, p)
        box_node(draw, 860, cy, "Resource", BOX_D, 210, 100, p)
        if p > 0.4:
            arrow(draw, 330, cy, 430, cy, WHITE, 4)
            arrow(draw, 650, cy, 750, cy, WHITE, 4)
            f = font(28, 600)
            draw.text((360, cy - 70), "Bearer", font=f, fill=ACCENT2)

    elif scene == "refresh":
        draw_badge(draw)
        draw_left_lines(
            draw,
            ["REFRESH TOKEN", "Longer-lived", "Only mints new access"],
            SAFE_X + 20,
            SAFE_TOP + 110,
            [40, 72, 42],
            [BOX_C, WHITE, MUTED],
            gap=12,
        )
        draw_panel(draw, 120, 880, 840, 260, BOX_C)
        # Client -> Auth /refresh
        box_node(draw, 280, 1000, "Client", BOX_A, 220, 100, p)
        box_node(draw, 800, 1000, "Auth", CYAN, 220, 100, p)
        if p > 0.35:
            arrow(draw, 400, 1000, 680, 1000, WHITE, 4)
            f = font(30, 700)
            tw, _ = text_size(draw, "POST /refresh", f)
            draw.text(((W - tw) // 2, 920), "POST /refresh", font=f, fill=BOX_C)
            f2 = font(26, 600)
            tw2, _ = text_size(draw, "→ new access token", f2)
            draw.text(((W - tw2) // 2, 1085), "→ new access token", font=f2, fill=MUTED)

    elif scene == "flow":
        draw_badge(draw)
        draw_centered_lines(
            draw,
            ["The flow"],
            SAFE_TOP + 100,
            [64],
            [WHITE],
        )
        # multi-step diagram
        steps = [
            (0.0, "1. Client → API", "Authorization: Bearer <access>"),
            (0.25, "2. Expired → 401", "Access TTL hit"),
            (0.5, "3. Client → Auth", "Send refresh token"),
            (0.75, "4. New access", "Resume API calls"),
        ]
        base_y = 720
        for i, (thr, title, sub) in enumerate(steps):
            sp = ease_out(max(0, min(1, (local_t - thr * 2.5) / 0.4)))
            if sp <= 0:
                continue
            y = base_y + i * 110
            ox = int((1 - sp) * 60)
            col = [BOX_A, GOLD, BOX_C, ACCENT][i]
            draw_panel(draw, 100 + ox, y, 880, 95, col)
            f = font(36, 700)
            draw.text((140 + ox, y + 14), title, font=f, fill=col)
            f2 = font(28, 500)
            draw.text((140 + ox, y + 52), sub, font=f2, fill=MUTED)

    elif scene == "takeaway":
        draw_badge(draw)
        f_lab = font(32, 700)
        lab = "TAKEAWAY"
        tw, _ = text_size(draw, lab, f_lab)
        draw.text(((W - tw) // 2, SAFE_TOP + 100), lab, font=f_lab, fill=ACCENT)
        draw_centered_lines(
            draw,
            ["Steal access?", "Window = minutes.", "Protect refresh."],
            SAFE_TOP + 170,
            [68, 72, 58],
            [WHITE, GOLD, ACCENT2],
            gap=20,
        )
        draw_panel(draw, 140, 980, 800, 160, ACCENT)
        f = font(36, 700)
        for i, line in enumerate(["Store refresh carefully", "Rotate on use"]):
            tw, _ = text_size(draw, line, f)
            draw.text(((W - tw) // 2, 1010 + i * 50), line, font=f, fill=WHITE)

    elif scene == "cta":
        draw_badge(draw)
        draw_centered_lines(
            draw,
            ["Follow", "@bytecodemedia", "Daily backend + AI"],
            SAFE_TOP + 200,
            [56, 64, 44],
            [MUTED, ACCENT2, WHITE],
            gap=22,
        )

    elif scene == "logo":
        # brand end card — keep green brand accents for logo consistency? User said violet for JWT reel,
        # but logo card from redis uses brand green. Use brand cyan/violet mix matching bytecode.
        card_w, card_h = 720, 340
        cx, cy = W // 2, H // 2 - 40
        x0, y0 = cx - card_w // 2, cy - card_h // 2
        # slight scale-in
        s = 0.92 + 0.08 * ease_out(min(1, local_t / 0.4))
        cw, ch = int(card_w * s), int(card_h * s)
        x0, y0 = cx - cw // 2, cy - ch // 2
        rounded_rect(draw, [x0, y0, x0 + cw, y0 + ch], r=28, fill=CARD, outline=ACCENT, width=3)
        f1 = font(64, 800)
        f2 = font(64, 800)
        f3 = font(36, 600)
        f4 = font(28, 500)
        draw.text((x0 + 70, y0 + 55), "bytecode", font=f1, fill=WHITE)
        draw.text((x0 + 70, y0 + 125), "media", font=f2, fill=ACCENT2)
        draw.text((x0 + 70, y0 + 210), "@bytecodemedia", font=f3, fill=CYAN)
        draw.text((x0 + 70, y0 + 265), "backend · AI · engineering", font=f4, fill=MUTED)


def build_frames(duration: float):
    FRAMES.mkdir(parents=True, exist_ok=True)
    n = int(math.ceil(duration * FPS))
    # track scene local time
    last_scene = None
    scene_start = 0.0
    for i in range(n):
        t = i / FPS
        scene = scene_at(t)
        if scene != last_scene:
            scene_start = t
            last_scene = scene
        local_t = t - scene_start

        img = Image.new("RGB", (W, H), BG)
        draw_bg(img)
        draw = ImageDraw.Draw(img)
        render_scene(img, draw, t, scene, local_t)
        if scene != "logo":
            draw_karaoke(draw, t)

        path = FRAMES / f"f_{i:05d}.png"
        img.save(path, "PNG", optimize=True)
        if i % 90 == 0:
            print(f"frame {i}/{n} t={t:.1f}s scene={scene}")
    print(f"done {n} frames")
    return n


def build_cover():
    img = Image.new("RGB", (W, H), BG)
    draw_bg(img)
    draw = ImageDraw.Draw(img)
    # cover card
    card_w, card_h = 880, 980
    x0 = (W - card_w) // 2
    y0 = SAFE_TOP + 40
    rounded_rect(draw, [x0, y0, x0 + card_w, y0 + card_h], r=32, fill=CARD, outline=ACCENT, width=3)

    f_big = font(96, 800)
    draw.text((x0 + 60, y0 + 80), "JWT", font=f_big, fill=ACCENT2)
    draw.text((x0 + 60, y0 + 190), "AUTH", font=f_big, fill=WHITE)

    f_sub = font(42, 600)
    draw.text((x0 + 60, y0 + 340), "Access vs Refresh", font=f_sub, fill=ACCENT_SOFT)
    draw.text((x0 + 60, y0 + 400), "Short TTL + careful store", font=f_sub, fill=MUTED)

    # mini flow
    cy = y0 + 620
    box_node(draw, x0 + 160, cy, "Client", BOX_A, 200, 90, 1)
    box_node(draw, x0 + 440, cy, "API", BOX_B, 180, 90, 1)
    box_node(draw, x0 + 720, cy, "Auth", CYAN, 180, 90, 1)
    arrow(draw, x0 + 265, cy, x0 + 345, cy, WHITE, 3)
    arrow(draw, x0 + 535, cy, x0 + 625, cy, WHITE, 3)
    f = font(28, 600)
    tw, _ = text_size(draw, "Bearer → 401 → /refresh", f)
    draw.text(((W - tw) // 2, cy + 90), "Bearer → 401 → /refresh", font=f, fill=MUTED)

    # handle
    fh = font(32, 600)
    handle = "@bytecodemedia"
    tw, _ = text_size(draw, handle, fh)
    draw.text(((W - tw) // 2, H - SAFE_BOTTOM + 40), handle, font=fh, fill=DIM)

    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "cover.png"
    img.save(path, "PNG")
    print("cover", path)
    return path


if __name__ == "__main__":
    import subprocess

    # duration from padded audio
    probe = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "quiet",
            "-show_entries",
            "format=duration",
            "-of",
            "default=nk=1:nw=1",
            str(ROOT / "audio/voice_pad.mp3"),
        ],
        text=True,
    ).strip()
    duration = float(probe)
    print("duration", duration)
    # clear old frames
    for p in FRAMES.glob("f_*.png"):
        p.unlink()
    n = build_frames(duration)
    build_cover()
    OUT.mkdir(parents=True, exist_ok=True)
    # assemble
    cmd = [
        "ffmpeg",
        "-y",
        "-framerate",
        str(FPS),
        "-i",
        str(FRAMES / "f_%05d.png"),
        "-i",
        str(ROOT / "audio/voice_pad.mp3"),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-profile:v",
        "high",
        "-crf",
        "18",
        "-r",
        str(FPS),
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-shortest",
        "-movflags",
        "+faststart",
        str(OUT / "reel.mp4"),
    ]
    print("ffmpeg...")
    subprocess.check_call(cmd)
    print("wrote", OUT / "reel.mp4")
