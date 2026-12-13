#!/usr/bin/env python3
"""What is Docker — Instagram Reel for @bytecodemedia.
Sparse text ONLY: DOCKER / IMAGE / CONTAINER / TAKEAWAY. No karaoke.
Smooth App → Image → Container flow. Docker brand blue #2496ED.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-what-is-docker")
FRAMES = ROOT / "frames"
OUT = ROOT / "out"
AUDIO_RAW = ROOT / "audio/voice.mp3"
AUDIO_PAD = ROOT / "audio/voice_pad.mp3"

W, H = 1080, 1920
FPS = 30
SAFE_TOP = 320
SAFE_BOTTOM = 420
SAFE_X = 80

# Palette — navy + Docker brand blue (NOT cyan)
BG = (0x0B, 0x12, 0x20)
ACCENT = (0x24, 0x96, 0xED)  # Docker #2496ED
ACCENT_DIM = (20, 70, 120)
WHITE = (245, 248, 255)
MUTED = (140, 160, 180)
DIM = (90, 110, 130)
CARD = (14, 22, 38)
GOLD = (255, 196, 90)
SOFT = (160, 200, 235)
RED = (255, 110, 110)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05  # ~2s end card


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
    """ONLY sparse key terms — DOCKER / IMAGE / CONTAINER / TAKEAWAY."""
    f = font(58, 800)
    tw, th = ts(draw, term, f)
    yy = y if y is not None else (H - SAFE_BOTTOM - 110)
    pad_x, pad_y = 30, 14
    x0 = (W - tw) // 2 - pad_x
    y0 = yy - pad_y
    rr(draw, [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], r=22, fill=CARD, outline=color, width=2)
    draw.text(((W - tw) // 2, yy), term, font=f, fill=color)


def draw_whale(draw, cx, cy, scale=1.0, progress=1.0):
    p = ease_out(progress)
    s = scale * (0.9 + 0.1 * p)
    body = [
        (cx - int(150 * s), cy),
        (cx - int(110 * s), cy - int(65 * s)),
        (cx + int(35 * s), cy - int(75 * s)),
        (cx + int(130 * s), cy - int(35 * s)),
        (cx + int(160 * s), cy + int(8 * s)),
        (cx + int(95 * s), cy + int(65 * s)),
        (cx - int(75 * s), cy + int(70 * s)),
        (cx - int(150 * s), cy + int(28 * s)),
    ]
    draw.polygon(body, fill=(16, 28, 44))
    for i in range(len(body)):
        draw.line([body[i], body[(i + 1) % len(body)]], fill=ACCENT, width=5)
    draw.ellipse(
        [cx + int(85 * s), cy - int(22 * s), cx + int(108 * s), cy],
        fill=ACCENT,
    )
    flip = [
        (cx - int(15 * s), cy + int(38 * s)),
        (cx + int(38 * s), cy + int(85 * s)),
        (cx - int(5 * s), cy + int(65 * s)),
    ]
    draw.polygon(flip, fill=(16, 28, 44))
    for i in range(len(flip)):
        draw.line([flip[i], flip[(i + 1) % len(flip)]], fill=ACCENT, width=4)
    boxes = [
        (cx - int(85 * s), cy - int(125 * s), 50, 42),
        (cx - int(25 * s), cy - int(125 * s), 50, 42),
        (cx + int(35 * s), cy - int(120 * s), 46, 38),
    ]
    n_show = max(1, int(len(boxes) * min(1.0, p * 1.5)))
    for bx, by, bw, bh in boxes[:n_show]:
        rr(draw, [bx, by, bx + int(bw * s), by + int(bh * s)], r=6, fill=(12, 24, 40), outline=ACCENT, width=3)


def draw_broken_machine(draw, cx, cy, progress=1.0):
    """Hook visual: env drift across machines — no extra text labels beyond status."""
    p = ease_out(progress)
    labels = ["dev", "CI", "prod"]
    statuses = ["ok", "???", "fail"]
    colors_ok = [ACCENT, GOLD, RED]
    for i, (lab, col, status) in enumerate(zip(labels, colors_ok, statuses)):
        x = cx + (i - 1) * 280
        y = cy
        # slight stagger
        yp = y + int((1 - p) * 40 * (1 if i % 2 else -1))
        rr(draw, [x - 100, yp - 70, x + 100, yp + 70], r=16, fill=CARD, outline=col, width=3)
        f = font(30, 700)
        tw, th = ts(draw, lab, f)
        draw.text((x - tw // 2, yp - 42), lab, font=f, fill=col)
        f2 = font(36, 800)
        tw2, _ = ts(draw, status, f2)
        draw.text((x - tw2 // 2, yp + 8), status, font=f2, fill=col)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 6.1:
        return "hook"
    if v < 10.2:
        return "image"
    if v < 17.1:
        return "container"
    if v < 21.5:
        return "flow"
    if v < voice_end - 0.05:
        return "takeaway"
    return "logo"


def render_scene(draw, t, scene, local_t, voice_end):
    p = ease_out(min(1.0, local_t / 0.45))
    v = t - LEAD

    if scene == "hook":
        draw_badge(draw, "DOCKER")
        # visual-first hook — no karaoke / no long captions
        draw_broken_machine(draw, W // 2, 980, progress=min(1.0, local_t / 0.75))
        if local_t > 0.5:
            sparse_term(draw, "DOCKER", y=SAFE_TOP + 140)

    elif scene == "image":
        draw_badge(draw, "DOCKER")
        cy = 980
        # App → Runtime → IMAGE packaging
        box_node(draw, 220, cy, "App", WHITE, 200, 120, p, sub="code + deps")
        if p > 0.3:
            arrow(draw, 330, cy, 430, cy, ACCENT, 4)
        box_node(draw, 560, cy, "Runtime", SOFT, 210, 120, max(0, p - 0.12), sub="libs · OS")
        if p > 0.5:
            arrow(draw, 675, cy, 775, cy, ACCENT, 4)
        box_node(draw, 890, cy, "IMAGE", ACCENT, 200, 120, max(0, p - 0.28), sub="immutable")
        # packing pulse
        pulse = ease_in_out((local_t % 1.6) / 1.6)
        px = int(lerp(220, 890, pulse))
        draw.ellipse([px - 8, cy - 100, px + 8, cy - 84], fill=ACCENT)
        sparse_term(draw, "IMAGE", y=H - SAFE_BOTTOM - 110)

    elif scene == "container":
        draw_badge(draw, "DOCKER")
        # whale metaphor — IMAGE becomes running CONTAINER
        draw_whale(draw, W // 2, 960, scale=1.4, progress=min(1.0, local_t / 0.7))
        # side chips (short, visual only)
        if local_t > 0.9:
            chips = ["isolation", "same FS", "portable"]
            f = font(26, 600)
            widths = [ts(draw, c, f)[0] for c in chips]
            total = sum(widths) + 40 * len(chips)
            x = (W - total) // 2 + 20
            y = 1260
            for c, tw in zip(chips, widths):
                rr(draw, [x - 12, y - 6, x + tw + 12, y + 32], r=12, fill=CARD, outline=ACCENT_DIM, width=2)
                draw.text((x, y), c, font=f, fill=SOFT)
                x += tw + 40
        sparse_term(draw, "CONTAINER", y=H - SAFE_BOTTOM - 110)

    elif scene == "flow":
        draw_badge(draw, "DOCKER")
        nodes = [
            (220, "App", WHITE, "source"),
            (540, "IMAGE", ACCENT, "build"),
            (860, "CONTAINER", SOFT, "run"),
        ]
        cy = 920
        flow_t = ease_in_out(min(1.0, local_t / 3.4))
        for i, (cx, lab, col, sub) in enumerate(nodes):
            np = ease_out(max(0, min(1, (flow_t * 3 - i) / 0.85)))
            box_node(draw, cx, cy, lab, col, 230, 130, np, sub=sub)
            if i < 2 and flow_t > (i + 0.3) / 3:
                arrow(draw, cx + 120, cy, nodes[i + 1][0] - 120, cy, ACCENT, 4)
        # traveling highlight
        pulse_x = lerp(220, 860, flow_t)
        r = 11
        draw.ellipse([pulse_x - r, cy - 100 - r, pulse_x + r, cy - 100 + r], fill=ACCENT)
        # underline path
        draw.line([(220, cy + 90), (860, cy + 90)], fill=ACCENT_DIM, width=2)
        # sparse term cycles with flow
        if flow_t < 0.4:
            sparse_term(draw, "IMAGE", y=H - SAFE_BOTTOM - 110)
        else:
            sparse_term(draw, "CONTAINER", y=H - SAFE_BOTTOM - 110)

    elif scene == "takeaway":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 120, color=ACCENT)
        # three crisp cards — engineer takeaway
        cards = [
            ("Same image", "same behavior"),
            ("dev · CI · prod", "parity"),
            ("Ship the runtime", "not hope"),
        ]
        yy = 780
        for i, (a, b) in enumerate(cards):
            cp = ease_out(max(0, min(1, (local_t - i * 0.18) / 0.4)))
            if cp <= 0:
                continue
            oy = int((1 - cp) * 30)
            rr(draw, [140, yy + oy, W - 140, yy + oy + 110], r=20, fill=CARD, outline=ACCENT, width=2)
            f1 = font(36, 800)
            f2 = font(30, 600)
            tw1, _ = ts(draw, a, f1)
            tw2, _ = ts(draw, b, f2)
            draw.text(((W - tw1) // 2, yy + oy + 18), a, font=f1, fill=WHITE)
            draw.text(((W - tw2) // 2, yy + oy + 62), b, font=f2, fill=ACCENT)
            yy += 130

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
    path = make_cover("WHAT IS DOCKER", "docker", OUT / "cover.png", subline="Image → Container")
    make_cover("WHAT IS DOCKER", "docker", OUT / "WHAT-IS-DOCKER-cover.png", subline="Image → Container")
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
    named = OUT / "WHAT-IS-DOCKER.mp4"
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
    for f in [OUT / "reel.mp4", OUT / "cover.png", OUT / "WHAT-IS-DOCKER.mp4", OUT / "WHAT-IS-DOCKER-cover.png"]:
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
    print("SPARSE_TERMS=DOCKER,IMAGE,CONTAINER,TAKEAWAY")
