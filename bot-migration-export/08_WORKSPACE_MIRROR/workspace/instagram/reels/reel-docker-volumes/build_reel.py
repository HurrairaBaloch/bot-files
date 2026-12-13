#!/usr/bin/env python3
"""Docker Volumes — Instagram Reel for @bytecodemedia.
ONE concept: container FS is ephemeral; volumes persist data outside lifecycle.
Sparse text ONLY: EPHEMERAL / VOLUME / NAMED VOLUME / BIND MOUNT / TAKEAWAY. No karaoke.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-docker-volumes")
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
# 0.05-2.74 hook | 2.74-9.14 ephemeral | 9.14-12.50 volumes
# 12.50-15.04 named | 15.04-17.74 bind | 17.74-20.96 takeaway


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
    f = font(52 if len(term) > 12 else 58, 800)
    tw, th = ts(draw, term, f)
    yy = y if y is not None else (H - SAFE_BOTTOM - 110)
    pad_x, pad_y = 30, 14
    x0 = (W - tw) // 2 - pad_x
    y0 = yy - pad_y
    rr(draw, [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], r=22, fill=CARD, outline=color, width=2)
    draw.text(((W - tw) // 2, yy), term, font=f, fill=color)


def draw_container_box(draw, cx, cy, progress=1.0, dying=False, pulse=0.0, label="CONTAINER"):
    """Container box with optional 'data' files inside that vanish when dying."""
    p = ease_out(progress)
    if p <= 0:
        return
    w, h = int(380 * (0.88 + 0.12 * p)), int(300 * (0.88 + 0.12 * p))
    x0, y0 = cx - w // 2, cy - h // 2 + int((1 - p) * 30)
    outline = RED if dying else ACCENT
    if dying:
        # shake / fade outline intensity
        shake = int(4 * math.sin(pulse * 18))
        x0 += shake
        glow = int(6 + 4 * (0.5 + 0.5 * math.sin(pulse * 8)))
        rr(draw, [x0 - glow, y0 - glow, x0 + w + glow, y0 + h + glow], r=24, outline=(80, 30, 30), width=2)
    rr(draw, [x0, y0, x0 + w, y0 + h], r=22, fill=CARD, outline=outline, width=3)
    f = font(28, 800)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2 + (x0 + w // 2 - cx), y0 + 22), label, font=f, fill=outline)
    # fake files / data chips inside
    files = [("db.sqlite", GOLD), ("uploads/", SOFT), ("cache.json", MUTED)]
    fy = y0 + 80
    for i, (name, col) in enumerate(files):
        if dying and pulse > 0.4 + i * 0.25:
            # vanish with X
            continue
        fw = 260
        fh = 44
        fx = cx - fw // 2 + (x0 + w // 2 - cx)
        fill = (col[0] // 14 + 6, col[1] // 14 + 10, col[2] // 12 + 16)
        rr(draw, [fx, fy, fx + fw, fy + fh], r=10, fill=fill, outline=col, width=2)
        ff = font(22, 700)
        ntw, _ = ts(draw, name, ff)
        draw.text((fx + (fw - ntw) // 2, fy + 10), name, font=ff, fill=col)
        fy += 54
    if dying and pulse > 1.2:
        # big X overlay
        f2 = font(72, 800)
        lab = "GONE"
        tw2, th2 = ts(draw, lab, f2)
        draw.text((cx - tw2 // 2, cy - th2 // 2 + 20), lab, font=f2, fill=RED)


def draw_volume_cylinder(draw, cx, cy, progress=1.0, color=ACCENT, label="VOLUME", sub="persists"):
    """Simple cylinder-ish volume card."""
    p = ease_out(progress)
    if p <= 0:
        return
    w, h = int(300 * (0.9 + 0.1 * p)), int(220 * (0.9 + 0.1 * p))
    x0, y0 = cx - w // 2, cy - h // 2 + int((1 - p) * 24)
    # ellipse top
    draw.ellipse([x0, y0, x0 + w, y0 + 50], outline=color, width=3, fill=(color[0] // 10 + 8, color[1] // 10 + 12, color[2] // 8 + 18))
    # body
    rr(draw, [x0, y0 + 25, x0 + w, y0 + h - 10], r=8, fill=CARD, outline=color, width=3)
    # bottom ellipse
    draw.ellipse([x0, y0 + h - 40, x0 + w, y0 + h], outline=color, width=3, fill=(color[0] // 12 + 6, color[1] // 12 + 10, color[2] // 10 + 14))
    f = font(30, 800)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2, cy - 18), label, font=f, fill=color)
    f2 = font(22, 600)
    tw2, _ = ts(draw, sub, f2)
    draw.text((cx - tw2 // 2, cy + 28), sub, font=f2, fill=SOFT)


def draw_named_vs_bind(draw, local_t, show_named=True, show_bind=False):
    """Two cards: named volume vs bind mount."""
    mid_y = 980
    if show_named:
        p = ease_out(min(1.0, local_t / 0.45))
        # left card
        x0, y0 = 70, mid_y - 200
        w, h = 440, 400
        oy = int((1 - p) * 40)
        rr(draw, [x0, y0 + oy, x0 + w, y0 + h + oy], r=22, fill=CARD, outline=ACCENT, width=3)
        f = font(32, 800)
        t1 = "NAMED VOLUME"
        tw, _ = ts(draw, t1, f)
        draw.text((x0 + (w - tw) // 2, y0 + oy + 36), t1, font=f, fill=ACCENT)
        lines = [
            ("Docker manages", GREEN),
            ("Survives remove", GREEN),
            ("Portable default", SOFT),
        ]
        fy = y0 + oy + 120
        for lab, col in lines:
            ff = font(26, 700)
            ltw, _ = ts(draw, lab, ff)
            draw.text((x0 + (w - ltw) // 2, fy), lab, font=ff, fill=col)
            fy += 55
        # mini cylinder
        draw_volume_cylinder(draw, x0 + w // 2, y0 + oy + 320, progress=p, color=ACCENT, label="vol", sub="")

    if show_bind:
        p = ease_out(min(1.0, (local_t - 0.15) / 0.45)) if show_named else ease_out(min(1.0, local_t / 0.45))
        x0, y0 = W - 70 - 440, mid_y - 200
        w, h = 440, 400
        oy = int((1 - p) * 40)
        rr(draw, [x0, y0 + oy, x0 + w, y0 + h + oy], r=22, fill=CARD, outline=GOLD, width=3)
        f = font(32, 800)
        t1 = "BIND MOUNT"
        tw, _ = ts(draw, t1, f)
        draw.text((x0 + (w - tw) // 2, y0 + oy + 36), t1, font=f, fill=GOLD)
        lines = [
            ("You pick host path", GOLD),
            ("Host can edit files", SOFT),
            ("Great for local dev", MUTED),
        ]
        fy = y0 + oy + 120
        for lab, col in lines:
            ff = font(26, 700)
            ltw, _ = ts(draw, lab, ff)
            draw.text((x0 + (w - ltw) // 2, fy), lab, font=ff, fill=col)
            fy += 55
        # path chip
        ff = font(22, 700)
        path = "/host/data"
        ptw, pth = ts(draw, path, ff)
        px = x0 + (w - ptw) // 2 - 16
        py = y0 + oy + 300
        rr(draw, [px, py, px + ptw + 32, py + pth + 18], r=12, fill=(30, 24, 10), outline=GOLD, width=2)
        draw.text((px + 16, py + 6), path, font=ff, fill=GOLD)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 2.74:
        return "hook"
    if v < 9.14:
        return "ephemeral"
    if v < 12.50:
        return "volumes"
    if v < 17.74:
        return "types"
    if v < voice_end - 0.05:
        return "takeaway"
    return "logo"


def render_scene(draw, t, scene, local_t, voice_end):
    v = t - LEAD

    if scene == "hook":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "EPHEMERAL", y=SAFE_TOP + 130, color=RED)
        # container dying
        dying = local_t > 1.0
        draw_container_box(
            draw, W // 2, 980,
            progress=min(1.0, local_t / 0.4),
            dying=dying,
            pulse=max(0, local_t - 1.0),
        )
        if local_t > 1.6:
            f = font(28, 700)
            lab = "data died with it"
            tw, th = ts(draw, lab, f)
            yy = H - SAFE_BOTTOM - 120
            rr(draw, [(W - tw) // 2 - 24, yy - 10, (W + tw) // 2 + 24, yy + th + 14], r=16, fill=CARD, outline=RED, width=2)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=RED)

    elif scene == "ephemeral":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "EPHEMERAL", y=SAFE_TOP + 120, color=RED)
        # timeline: container alive → stop → remove → gone
        steps = [
            (0.0, "WRITE", ACCENT, False),
            (1.8, "STOP", GOLD, False),
            (3.5, "REMOVE", RED, True),
        ]
        # show container then fade data
        dying = local_t > 3.5
        draw_container_box(
            draw, W // 2, 860,
            progress=1.0,
            dying=dying,
            pulse=max(0, local_t - 3.5),
            label="WRITABLE LAYER",
        )
        # step chips
        yy = 1280
        for start, lab, col, bad in steps:
            if local_t < start:
                continue
            p = ease_out(min(1.0, (local_t - start) / 0.35))
            ff = font(30, 800)
            tw, th = ts(draw, lab, ff)
            ox = int((1 - p) * 40)
            x0 = (W - tw) // 2 - 28 + ox
            rr(draw, [x0, yy, x0 + tw + 56, yy + th + 24], r=14, fill=CARD, outline=col, width=3)
            draw.text((x0 + 28, yy + 8), lab, font=ff, fill=col)
            yy += 70
        if local_t > 5.0:
            f = font(26, 700)
            lab = "writable layer = gone"
            tw, th = ts(draw, lab, f)
            yy2 = H - SAFE_BOTTOM - 100
            rr(draw, [(W - tw) // 2 - 20, yy2 - 8, (W + tw) // 2 + 20, yy2 + th + 12], r=14, fill=CARD, outline=RED, width=2)
            draw.text(((W - tw) // 2, yy2), lab, font=f, fill=RED)

    elif scene == "volumes":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "VOLUME", y=SAFE_TOP + 120, color=GREEN)
        # Container + arrow + volume cylinder (data lives outside)
        p = min(1.0, local_t / 0.5)
        draw_container_box(draw, W // 2 - 220, 920, progress=p, dying=False, label="CONTAINER")
        if local_t > 0.4:
            arrow(draw, W // 2 - 40, 920, W // 2 + 40, 920, GREEN, 5)
            draw_volume_cylinder(
                draw, W // 2 + 240, 920,
                progress=min(1.0, (local_t - 0.4) / 0.45),
                color=GREEN,
                label="VOLUME",
                sub="outside lifecycle",
            )
        if local_t > 1.5:
            f = font(28, 700)
            lab = "data outlives the container"
            tw, th = ts(draw, lab, f)
            yy = H - SAFE_BOTTOM - 110
            pulse = 0.5 + 0.5 * math.sin(local_t * 4)
            outline = tuple(int(c * (0.7 + 0.3 * pulse)) for c in GREEN)
            rr(draw, [(W - tw) // 2 - 22, yy - 8, (W + tw) // 2 + 22, yy + th + 12], r=14, fill=CARD, outline=outline, width=2)
            draw.text(((W - tw) // 2, yy), lab, font=f, fill=GREEN)

    elif scene == "types":
        draw_badge(draw, "DOCKER")
        # named 12.50-15.04, bind 15.04-17.74
        if v < 15.04:
            sparse_term(draw, "NAMED VOLUME", y=SAFE_TOP + 120, color=ACCENT)
            # single big named card centered first, then both
            draw_named_vs_bind(draw, local_t, show_named=True, show_bind=False)
            # expand to center-left style when only named
        else:
            sparse_term(draw, "BIND MOUNT", y=SAFE_TOP + 120, color=GOLD)
            bind_local = v - 15.04
            # show both side by side
            draw_named_vs_bind(draw, bind_local + 0.5, show_named=True, show_bind=True)

    elif scene == "takeaway":
        draw_badge(draw, "DOCKER")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 120, color=ACCENT)
        cards = [
            ("Need data to survive?", "restarts · redeploys · removes", ACCENT),
            ("Use a volume", "named (Docker) or bind (host path)", GREEN),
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
        "DOCKER VOLUMES",
        "docker",
        OUT / "cover.png",
        subline="Persist your data",
    )
    make_cover(
        "DOCKER VOLUMES",
        "docker",
        OUT / "DOCKER-VOLUMES-cover.png",
        subline="Persist your data",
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
    named = OUT / "DOCKER-VOLUMES.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Your container restarted — where did the data go?\n"
        "\n"
        "Containers are ephemeral. Volumes keep your data alive across restarts and redeploys.\n"
        "\n"
        "Named volume = Docker manages it.\n"
        "Bind mount = you point at a host path.\n"
        "\n"
        "Need data to survive? Use a volume.\n"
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
        OUT / "DOCKER-VOLUMES.mp4",
        OUT / "DOCKER-VOLUMES-cover.png",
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
    print("SPARSE_TERMS=EPHEMERAL,VOLUME,NAMED VOLUME,BIND MOUNT,TAKEAWAY")
