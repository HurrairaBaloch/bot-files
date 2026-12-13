#!/usr/bin/env python3
"""Agentic Part 1 — What is an AI agent, really. @bytecodemedia
FOUNDATION: LLM + tools + goal loop. Perceive → Plan → Act.
Sparse text ONLY: AGENT / WHAT / HOW / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-agentic-part1")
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
# 0.050-4.470 hook | 4.470-9.402 learn | 9.402-14.891 what
# 14.891-21.059 how_ppa | 21.059-26.426 loop | 26.426-32.785 takeaway
# 32.785-36.046 cta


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


def draw_badge(draw, label="AGENT"):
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


def flow_box(draw, x, y, w, h, label, sub, color, progress=1.0, pulse=0.0):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 28)
    glow = int(6 * pulse)
    outline = tuple(min(255, c + glow) for c in color)
    rr(draw, [x, y + oy, x + w, y + oy + h], r=20, fill=CARD, outline=outline, width=3)
    f1 = font(30 if len(label) > 10 else 34, 800)
    f2 = font(22, 600)
    tw1, th1 = ts(draw, label, f1)
    draw.text((x + (w - tw1) // 2, y + oy + 26), label, font=f1, fill=WHITE)
    if sub:
        tw2, _ = ts(draw, sub, f2)
        draw.text((x + (w - tw2) // 2, y + oy + 26 + th1 + 10), sub, font=f2, fill=color)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 4.470:
        return "hook"
    if v < 9.402:
        return "learn"
    if v < 14.891:
        return "what"
    if v < 21.059:
        return "how_ppa"
    if v < 26.426:
        return "loop"
    if v < 32.785:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "AGENT")
        sparse_term(draw, "AI AGENT", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.15:
            paste_icon(
                img,
                "lucide-bot.svg",
                ((W - 150) // 2, 540 + oy // 2),
                150,
                alpha=min(1, (local_t - 0.15) / 0.35),
            )
        lines = [
            ("An AI agent is NOT", WHITE, 48),
            ("just ChatGPT", RED, 56),
            ("with a fancy name", MUTED, 40),
        ]
        y = 760 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 14

    elif scene == "learn":
        draw_badge(draw, "AGENT")
        sparse_term(draw, "AI AGENT", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        rr(draw, [90, 700 + oy, W - 90, 1280 + oy], r=28, fill=CARD, outline=ACCENT, width=3)
        f1 = font(36, 700)
        f2 = font(50, 800)
        a = "You'll learn"
        b = "WHAT an agent is"
        c = "& HOW it works"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 760 + oy), a, font=f1, fill=MUTED)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 860 + oy), b, font=f2, fill=WHITE)
        tw, _ = ts(draw, c, f2)
        draw.text(((W - tw) // 2, 960 + oy), c, font=f2, fill=ACCENT)
        if local_t > 2.0:
            chip(draw, "foundation · no hype", W // 2, 1180 + oy, GOLD, min(1, (local_t - 2.0) / 0.35))

    elif scene == "what":
        draw_badge(draw, "AGENT")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 24)

        parts = [
            ("LLM", "the brain", ACCENT, "lucide-brain.svg"),
            ("TOOLS", "can act", GREEN, "lucide-wrench.svg"),
            ("GOAL", "works toward", GOLD, "lucide-target.svg"),
        ]
        yy = 540 + oy
        for i, (lab, sub, col, ic) in enumerate(parts):
            wp = ease_out(max(0, min(1, (local_t - i * 0.4) / 0.35)))
            if wp <= 0:
                continue
            woy = int((1 - wp) * 20)
            rr(draw, [90, yy + woy, W - 90, yy + woy + 130], r=20, fill=CARD, outline=col, width=3)
            paste_icon(img, ic, (120, yy + woy + 30), 70, alpha=wp)
            draw = ImageDraw.Draw(img)
            f1 = font(44, 800)
            f2 = font(28, 600)
            draw.text((220, yy + woy + 28), lab, font=f1, fill=WHITE)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + woy + 48), sub, font=f2, fill=col)
            yy += 150

        if local_t > 3.2:
            chip(draw, "works in a LOOP", W // 2, H - SAFE_BOTTOM - 90, ACCENT, min(1, (local_t - 3.2) / 0.3))

    elif scene == "how_ppa":
        draw_badge(draw, "AGENT")
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)

        # Perceive → Plan → Act vertical flow
        stages = [
            (0.0, "PERCEIVE", "read the goal", ORANGE),
            (1.8, "PLAN", "next step", ACCENT),
            (3.6, "ACT", "call a tool", GREEN),
        ]
        yy = 560
        for i, (start, lab, sub, col) in enumerate(stages):
            sp = ease_out(max(0, min(1, (local_t - start) / 0.4)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 24)
            active = local_t >= start and (i == len(stages) - 1 or local_t < stages[i + 1][0] + 0.5)
            pulse = (0.5 + 0.5 * math.sin(local_t * 5)) if active else 0.0
            flow_box(draw, 140, yy + soy, W - 280, 130, lab, sub, col, sp, pulse=pulse)
            if i < len(stages) - 1 and local_t > start + 1.2:
                draw_arrow(draw, W // 2, yy + 130 + soy, W // 2, yy + 160, color=ACCENT, width=5)
            yy += 180

        if local_t > 5.0:
            chip(draw, "goal → decide → tool", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 5.0) / 0.3))

    elif scene == "loop":
        draw_badge(draw, "AGENT")
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)

        # Circular loop: MODEL → TOOL → RESULT → MODEL
        cx, cy = W // 2, 900
        radius = 220
        nodes = [
            (-math.pi / 2, "MODEL", ACCENT),
            (0, "TOOL", GREEN),
            (math.pi / 2, "RESULT", ORANGE),
            (math.pi, "DECIDE", PURPLE),
        ]
        # Draw circle track
        for a in range(0, 360, 4):
            rad = math.radians(a)
            x = int(cx + radius * math.cos(rad))
            y = int(cy + radius * math.sin(rad))
            draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(30, 50, 70))

        # Animated token traveling the loop
        progress = (local_t * 0.35) % 1.0
        ang = -math.pi / 2 + progress * 2 * math.pi
        tx = int(cx + radius * math.cos(ang))
        ty = int(cy + radius * math.sin(ang))
        draw.ellipse([tx - 14, ty - 14, tx + 14, ty + 14], fill=ACCENT)

        for i, (base_ang, lab, col) in enumerate(nodes):
            np = ease_out(max(0, min(1, (local_t - i * 0.35) / 0.35)))
            if np <= 0:
                continue
            nx = int(cx + radius * math.cos(base_ang))
            ny = int(cy + radius * math.sin(base_ang))
            bw, bh = 200, 70
            rr(draw, [nx - bw // 2, ny - bh // 2, nx + bw // 2, ny + bh // 2], r=16, fill=CARD, outline=col, width=3)
            f = font(28, 800)
            tw, th = ts(draw, lab, f)
            draw.text((nx - tw // 2, ny - th // 2), lab, font=f, fill=col)

        # Center label
        f_c = font(36, 800)
        lab = "LOOP"
        tw, th = ts(draw, lab, f_c)
        draw.text((cx - tw // 2, cy - th // 2), lab, font=f_c, fill=WHITE)

        if local_t > 2.5:
            chip(draw, "until the goal is done", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 2.5) / 0.3))
        elif local_t > 0.8:
            chip(draw, "result back → next step", W // 2, H - SAFE_BOTTOM - 90, ACCENT, min(1, (local_t - 0.8) / 0.3))

    elif scene == "takeaway":
        draw_badge(draw, "AGENT")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)

        # Two contrast cards
        # Chatbot
        cp = ease_out(min(1, local_t / 0.35))
        coy = int((1 - cp) * 24)
        rr(draw, [90, 560 + coy, W - 90, 820 + coy], r=24, fill=CARD, outline=MUTED, width=3)
        f1 = font(36, 800)
        f2 = font(40, 700)
        a = "CHATBOT"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 600 + coy), a, font=f1, fill=MUTED)
        b = "answers once"
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 690 + coy), b, font=f2, fill=WHITE)

        # Agent
        if local_t > 1.5:
            ap = ease_out(min(1, (local_t - 1.5) / 0.35))
            aoy = int((1 - ap) * 24)
            rr(draw, [90, 880 + aoy, W - 90, 1260 + aoy], r=24, fill=CARD, outline=ACCENT, width=3)
            a = "AGENT"
            tw, _ = ts(draw, a, f1)
            draw.text(((W - tw) // 2, 920 + aoy), a, font=f1, fill=ACCENT)
            b = "keeps using tools"
            tw, _ = ts(draw, b, f2)
            draw.text(((W - tw) // 2, 1010 + aoy), b, font=f2, fill=WHITE)
            c = "until the job is done"
            tw, _ = ts(draw, c, f2)
            draw.text(((W - tw) // 2, 1100 + aoy), c, font=f2, fill=GOLD)

    elif scene == "cta":
        draw_badge(draw, "AGENT")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-bot.svg", ((W - 120) // 2, 620 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(56, 800)
        a = "Follow for"
        b = "Agentic Part 2"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 800 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 900 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 1040 + oy), hndl, font=f3, fill=SOFT)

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
    """Navy #0B1220 + cyan, huge title AI Agents, Lucide bot. Never frame grab."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 220
    paste_icon(img, "lucide-bot.svg", ((W - sz) // 2, SAFE_TOP + 180), sz)
    draw = ImageDraw.Draw(img)

    lines = [("AI Agents", ACCENT, 110)]
    y = SAFE_TOP + 460
    for text, col, szf in lines:
        f = font(szf, 800)
        while szf >= 56:
            f = font(szf, 800)
            tw, th = ts(draw, text, f)
            if tw <= W - SAFE_X * 2 - 60:
                break
            szf -= 4
        tw, th = ts(draw, text, f)
        draw.text(((W - tw) // 2, y), text, font=f, fill=col)
        y += th + 10

    sub = "What an agent really is"
    f_sub = font(36, 600)
    tw, th = ts(draw, sub, f_sub)
    draw.text(((W - tw) // 2, y + 36), sub, font=f_sub, fill=WHITE)

    part = "Agentic · Part 1"
    f_p = font(32, 600)
    tw, _ = ts(draw, part, f_p)
    draw.text(((W - tw) // 2, y + 100), part, font=f_p, fill=GOLD)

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
    named = OUT / "AGENTIC-PART1.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "What is an AI agent, really — not the hype.\n"
        "\n"
        "WHAT: An agent is an LLM + tools + a goal it works toward in a loop.\n"
        "\n"
        "HOW: Perceive the goal → Plan the next step → Act by calling a tool. "
        "The result comes back, the model decides again — loop until the goal is done.\n"
        "\n"
        "Takeaway: a chatbot answers once. An agent keeps using tools until the job is finished.\n"
        "\n"
        "Follow @bytecodemedia for Agentic Part 2.\n"
        "\n"
        "#aiagents #llm #backend #techtips #softwareengineer\n"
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
        OUT / "AGENTIC-PART1.mp4",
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
    print("SPARSE_TERMS=AGENT,WHAT,HOW,TAKEAWAY")
