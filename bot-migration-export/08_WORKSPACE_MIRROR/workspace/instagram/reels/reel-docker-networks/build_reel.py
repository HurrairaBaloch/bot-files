#!/usr/bin/env python3
"""Docker Networks — Instagram Reel for @bytecodemedia.
ONE concept: containers isolated by default; Docker network lets them talk (bridge + DNS by name).
Sparse text ONLY: ISOLATED / DOCKER NETWORK / DEFAULT BRIDGE / DNS BY NAME / TAKEAWAY. No karaoke.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-docker-networks")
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

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.05-3.43 hook | 3.43-8.14 isolated | 8.14-9.85 network
# 9.85-12.93 IP/default bridge | 12.93-17.09 DNS | 17.09-20.33 takeaway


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


def arrow(draw, x1, y1, x2, y2, color=ACCENT, width=4):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    size = 16
    for da in (2.55, -2.55):
        ax = x2 - size * math.cos(ang + da)
        ay = y2 - size * math.sin(ang + da)
        draw.line([(x2, y2), (ax, ay)], fill=color, width=width)


def sparse_term(draw, term: str, y: int | None = None, color=ACCENT):
    f = font(48 if len(term) > 14 else (52 if len(term) > 12 else 58), 800)
    tw, th = ts(draw, term, f)
    yy = y if y is not None else (H - SAFE_BOTTOM - 110)
    pad_x, pad_y = 30, 14
    x0 = (W - tw) // 2 - pad_x
    y0 = yy - pad_y
    rr(draw, [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], r=22, fill=CARD, outline=color, width=2)
    draw.text(((W - tw) // 2, yy), term, font=f, fill=color)


def draw_mini_container(draw, cx, cy, progress=1.0, label="app", color=ACCENT, blocked=False):
    """Small container card."""
    p = ease_out(progress)
    if p <= 0:
        return
    w, h = int(280 * (0.88 + 0.12 * p)), int(180 * (0.88 + 0.12 * p))
    x0, y0 = cx - w // 2, cy - h // 2 + int((1 - p) * 24)
    outline = RED if blocked else color
    rr(draw, [x0, y0, x0 + w, y0 + h], r=20, fill=CARD, outline=outline, width=3)
    f = font(26, 800)
    tw, th = ts(draw, label.upper(), f)
    draw.text((cx - tw // 2, y0 + 28), label.upper(), font=f, fill=outline)
    # inner chip
    chip = "isolated" if blocked else "ready"
    chip_col = RED if blocked else GREEN
    ff = font(22, 700)
    ctw, cth = ts(draw, chip, ff)
    cy2 = y0 + 95
    rr(
        draw,
        [cx - ctw // 2 - 16, cy2 - 6, cx + ctw // 2 + 16, cy2 + cth + 10],
        r=10,
        fill=(outline[0] // 14 + 6, outline[1] // 14 + 10, outline[2] // 12 + 16),
        outline=chip_col,
        width=2,
    )
    draw.text((cx - ctw // 2, cy2), chip, font=ff, fill=chip_col)


def draw_blocked_link(draw, x1, y1, x2, y2, pulse=0.0):
    """Dashed red X between two containers."""
    # dashed line
    segs = 8
    for i in range(segs):
        if i % 2 == 1:
            continue
        t0 = i / segs
        t1 = (i + 1) / segs
        xa, ya = lerp(x1, x2, t0), lerp(y1, y2, t0)
        xb, yb = lerp(x1, x2, t1), lerp(y1, y2, t1)
        draw.line([(xa, ya), (xb, yb)], fill=RED, width=4)
    # big X in middle
    mx, my = (x1 + x2) // 2, (y1 + y2) // 2
    s = 28 + int(4 * math.sin(pulse * 10))
    draw.line([(mx - s, my - s), (mx + s, my + s)], fill=RED, width=6)
    draw.line([(mx + s, my - s), (mx - s, my + s)], fill=RED, width=6)


def draw_bridge_oval(draw, cx, cy, progress=1.0, label="BRIDGE", color=ACCENT):
    p = ease_out(progress)
    if p <= 0:
        return
    w, h = int(720 * (0.9 + 0.1 * p)), int(420 * (0.9 + 0.1 * p))
    x0, y0 = cx - w // 2, cy - h // 2
    # outer network ring
    for i in range(3):
        expand = int(8 * i)
        a = max(40, 120 - i * 30)
        col = (ACCENT_DIM[0] + a // 4, ACCENT_DIM[1] + a // 3, ACCENT_DIM[2] + a // 2)
        draw.ellipse([x0 - expand, y0 - expand, x0 + w + expand, y0 + h + expand], outline=col, width=2)
    rr(draw, [x0, y0, x0 + w, y0 + h], r=40, fill=(12, 20, 34), outline=color, width=3)
    f = font(28, 800)
    tw, _ = ts(draw, label, f)
    draw.text((cx - tw // 2, y0 + 24), label, font=f, fill=color)


def draw_packet(draw, x, y, label="", color=GREEN):
    rr(draw, [x - 28, y - 16, x + 28, y + 16], r=8, fill=CARD, outline=color, width=2)
    if label:
        f = font(18, 700)
        tw, th = ts(draw, label, f)
        draw.text((x - tw // 2, y - th // 2 - 1), label, font=f, fill=color)


def draw_dns_chip(draw, cx, cy, progress=1.0):
    p = ease_out(progress)
    if p <= 0:
        return
    lines = [
        ("api  →  172.18.0.2", GREEN),
        ("db   →  172.18.0.3", SOFT),
    ]
    w, h = 520, 160
    x0, y0 = cx - w // 2, cy - h // 2 + int((1 - p) * 30)
    rr(draw, [x0, y0, x0 + w, y0 + h], r=18, fill=CARD, outline=GOLD, width=3)
    f0 = font(24, 800)
    t0 = "DNS BY NAME"
    tw0, _ = ts(draw, t0, f0)
    draw.text((cx - tw0 // 2, y0 + 18), t0, font=f0, fill=GOLD)
    fy = y0 + 70
    ff = font(26, 700)
    for lab, col in lines:
        tw, _ = ts(draw, lab, ff)
        draw.text((cx - tw // 2, fy), lab, font=ff, fill=col)
        fy += 38


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 3.43:
        return "hook"
    if v < 8.14:
        return "isolated"
    if v < 9.85:
        return "network"
    if v < 12.93:
        return "ip"
    if v < 17.09:
        return "dns"
    if v < voice_end - 0.05:
        return "takeaway"
    return "logo"


def render_scene(draw, t, scene, local_t, voice_end):
    v = t - LEAD

    if scene == "hook":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "CAN'T TALK?", y=SAFE_TOP + 130, color=RED)
        # two containers same host, blocked
        p = min(1.0, local_t / 0.35)
        draw_mini_container(draw, W // 2 - 240, 980, progress=p, label="api", color=ACCENT, blocked=True)
        draw_mini_container(draw, W // 2 + 240, 980, progress=p, label="db", color=PURPLE, blocked=True)
        if local_t > 0.5:
            draw_blocked_link(draw, W // 2 - 100, 980, W // 2 + 100, 980, pulse=local_t)
        if local_t > 1.2:
            f = font(28, 700)
            lab = "same host · still isolated"
            tw, th = ts(draw, lab, f)
            yy = H - SAFE_BOTTOM - 120
            rr(draw, [(W - tw) // 2 - 24, yy - 10, (W + tw) // 2 + 24, yy + th + 14], r=16, fill=CARD, outline=RED, width=2)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=RED)

    elif scene == "isolated":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "ISOLATED", y=SAFE_TOP + 120, color=RED)
        p = 1.0
        draw_mini_container(draw, W // 2 - 260, 900, progress=p, label="api", color=ACCENT, blocked=True)
        draw_mini_container(draw, W // 2 + 260, 900, progress=p, label="db", color=PURPLE, blocked=True)
        draw_blocked_link(draw, W // 2 - 120, 900, W // 2 + 120, 900, pulse=local_t)
        # explain chips
        chips = [
            (0.3, "no shared network"),
            (1.5, "no connection"),
            (2.8, "default = isolated"),
        ]
        yy = 1180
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

    elif scene == "network":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "DOCKER NETWORK", y=SAFE_TOP + 120, color=GREEN)
        p = min(1.0, local_t / 0.45)
        draw_bridge_oval(draw, W // 2, 980, progress=p, label="DOCKER NETWORK", color=GREEN)
        # containers appear inside
        if local_t > 0.35:
            cp = min(1.0, (local_t - 0.35) / 0.4)
            draw_mini_container(draw, W // 2 - 200, 1000, progress=cp, label="api", color=ACCENT, blocked=False)
            draw_mini_container(draw, W // 2 + 200, 1000, progress=cp, label="db", color=PURPLE, blocked=False)

    elif scene == "ip":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "DEFAULT BRIDGE", y=SAFE_TOP + 120, color=ACCENT)
        draw_bridge_oval(draw, W // 2, 920, progress=1.0, label="DEFAULT BRIDGE", color=ACCENT)
        draw_mini_container(draw, W // 2 - 220, 940, progress=1.0, label="api", color=ACCENT, blocked=False)
        draw_mini_container(draw, W // 2 + 220, 940, progress=1.0, label="db", color=PURPLE, blocked=False)
        # animated packet by IP
        prog = (local_t % 1.4) / 1.4
        px = int(lerp(W // 2 - 80, W // 2 + 80, ease_in_out(prog)))
        draw_packet(draw, px, 940, label="IP", color=GREEN)
        arrow(draw, W // 2 - 70, 860, W // 2 + 70, 860, GREEN, 4)
        f = font(26, 700)
        lab = "reach by IP address"
        tw, th = ts(draw, lab, f)
        yy = H - SAFE_BOTTOM - 110
        rr(draw, [(W - tw) // 2 - 22, yy - 8, (W + tw) // 2 + 22, yy + th + 12], r=14, fill=CARD, outline=GREEN, width=2)
        draw.text(((W - tw) // 2, yy), lab, font=f, fill=GREEN)

    elif scene == "dns":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "DNS BY NAME", y=SAFE_TOP + 120, color=GOLD)
        draw_bridge_oval(draw, W // 2, 860, progress=1.0, label="USER-DEFINED BRIDGE", color=GOLD)
        draw_mini_container(draw, W // 2 - 220, 840, progress=1.0, label="api", color=ACCENT, blocked=False)
        draw_mini_container(draw, W // 2 + 220, 840, progress=1.0, label="db", color=PURPLE, blocked=False)
        # packet labeled with name
        prog = (local_t % 1.5) / 1.5
        px = int(lerp(W // 2 - 90, W // 2 + 90, ease_in_out(prog)))
        draw_packet(draw, px, 840, label="db", color=GOLD)
        if local_t > 0.4:
            draw_dns_chip(draw, W // 2, 1180, progress=min(1.0, (local_t - 0.4) / 0.45))
        if local_t > 2.0:
            f = font(26, 700)
            lab = "talk by container name"
            tw, th = ts(draw, lab, f)
            yy = H - SAFE_BOTTOM - 100
            pulse = 0.5 + 0.5 * math.sin(local_t * 4)
            outline = tuple(int(c * (0.7 + 0.3 * pulse)) for c in GOLD)
            rr(draw, [(W - tw) // 2 - 22, yy - 8, (W + tw) // 2 + 22, yy + th + 12], r=14, fill=CARD, outline=outline, width=2)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=GOLD)

    elif scene == "takeaway":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 120, color=ACCENT)
        cards = [
            ("Related services?", "put them on one network", ACCENT),
            ("Same Docker network", "IP + DNS by container name", GREEN),
        ]
        yy = 780
        for i, (a, b, col) in enumerate(cards):
            cp = ease_out(max(0, min(1, (local_t - i * 0.28) / 0.4)))
            if cp <= 0:
                continue
            oy = int((1 - cp) * 36)
            rr(draw, [90, yy + oy, W - 90, yy + oy + 200], r=24, fill=CARD, outline=col, width=3)
            f1 = font(40, 800)
            f2 = font(28, 600)
            tw1, _ = ts(draw, a, f1)
            tw2, _ = ts(draw, b, f2)
            draw.text(((W - tw1) // 2, yy + oy + 48), a, font=f1, fill=WHITE)
            draw.text(((W - tw2) // 2, yy + oy + 118), b, font=f2, fill=col)
            yy += 230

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
        "DOCKER NETWORKS",
        "docker",
        OUT / "cover.png",
        subline="Containers that talk",
    )
    make_cover(
        "DOCKER NETWORKS",
        "docker",
        OUT / "DOCKER-NETWORKS-cover.png",
        subline="Containers that talk",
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
    named = OUT / "DOCKER-NETWORKS.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Two containers. Same host. Still can’t talk?\n"
        "\n"
        "Containers are isolated by default. A Docker network is how they reach each other.\n"
        "\n"
        "Default bridge → talk by IP.\n"
        "User-defined bridge → DNS by container name too.\n"
        "\n"
        "Related services? Put them on the same Docker network.\n"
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
        OUT / "DOCKER-NETWORKS.mp4",
        OUT / "DOCKER-NETWORKS-cover.png",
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
    print("SPARSE_TERMS=CAN'T TALK?,ISOLATED,DOCKER NETWORK,DEFAULT BRIDGE,DNS BY NAME,TAKEAWAY")
