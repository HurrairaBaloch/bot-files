#!/usr/bin/env python3
"""Agentic Part 3 — Building a simple agent with tool-calling. @bytecodemedia
Series continuity from Part 1 (LLM+tools+goal) and Part 2 (MCP plug).
ONE concept: the tool-call loop (model emits tool request → your code runs → result back).
Sparse text ONLY. No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+cyan.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-agentic-part3-tool-calling")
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
ACCENT = (0x22, 0xD3, 0xEE)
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
# 0.050-4.307 hook | 4.307-8.668 name | 8.668-14.225 learn
# 14.225-21.182 what | 21.182-35.489 how_loop | 35.489-42.187 example
# 42.187-47.676 takeaway | 47.676-50.978 cta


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


def draw_badge(draw, label="AGENTIC · PART 3"):
    f = font(26, 700)
    tw, th = ts(draw, label, f)
    x, y = SAFE_X, SAFE_TOP
    pad_x, pad_y = 22, 12
    rr(draw, [x, y, x + tw + pad_x * 2, y + th + pad_y * 2], r=16, fill=CARD, outline=ACCENT, width=2)
    draw.text((x + pad_x, y + pad_y - 2), label, font=f, fill=ACCENT)


def sparse_term(draw, term: str, y: int | None = None, color=ACCENT):
    size = 38 if len(term) > 22 else (42 if len(term) > 18 else (48 if len(term) > 14 else (52 if len(term) > 12 else 58)))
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


def node_box(draw, cx, cy, w, h, label, color, progress=1.0, pulse=0.0, font_size=None):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 24)
    glow = int(8 * pulse)
    outline = tuple(min(255, c + glow) for c in color)
    x0, y0 = cx - w // 2, cy - h // 2 + oy
    rr(draw, [x0, y0, x0 + w, y0 + h], r=18, fill=CARD, outline=outline, width=3)
    sz = font_size or (26 if len(label) > 16 else (28 if len(label) > 10 else 32))
    f = font(sz, 800)
    tw, th = ts(draw, label, f)
    draw.text((cx - tw // 2, cy - th // 2 + oy), label, font=f, fill=WHITE)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 4.307:
        return "hook"
    if v < 8.668:
        return "name"
    if v < 14.225:
        return "learn"
    if v < 21.182:
        return "what"
    if v < 35.489:
        return "how_loop"
    if v < 42.187:
        return "example"
    if v < 47.676:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "AGENTIC · PART 3")
        sparse_term(draw, "PART 2 RECAP", y=SAFE_TOP + 110, color=GOLD)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        # MCP plug reminder
        paste_icon(img, "lucide-plug-zap.svg", ((W - 120) // 2, 520 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(36, 700)
        line = "Tools plugged in with MCP"
        tw, _ = ts(draw, line, f1)
        draw.text(((W - tw) // 2, 680 + oy), line, font=f1, fill=WHITE)
        if local_t > 1.8:
            sp = ease_out(min(1, (local_t - 1.8) / 0.35))
            soy = int((1 - sp) * 20)
            rr(draw, [90, 780 + soy, W - 90, 980 + soy], r=24, fill=CARD, outline=RED, width=3)
            f2 = font(40, 800)
            a = "But how does the agent"
            b = "actually CALL them?"
            tw, _ = ts(draw, a, f2)
            draw.text(((W - tw) // 2, 820 + soy), a, font=f2, fill=WHITE)
            tw, _ = ts(draw, b, f2)
            draw.text(((W - tw) // 2, 890 + soy), b, font=f2, fill=RED)
        if local_t > 3.2:
            chip(draw, "tool-calling loop next", W // 2, H - SAFE_BOTTOM - 90, ACCENT, min(1, (local_t - 3.2) / 0.3))

    elif scene == "name":
        draw_badge(draw, "AGENTIC · PART 3")
        # Title split across two lines for length
        sparse_term(draw, "TOOL-CALLING", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-refresh-cw.svg", ((W - 160) // 2, 560 + oy), 160, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(36, 700)
        a = "Building a simple agent"
        b = "with tool-calling"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 780 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f1)
        draw.text(((W - tw) // 2, 850 + oy), b, font=f1, fill=ACCENT)
        if local_t > 2.2:
            chip(draw, "here's what it actually is", W // 2, 1000 + oy, GOLD, min(1, (local_t - 2.2) / 0.3))

    elif scene == "learn":
        draw_badge(draw, "AGENTIC · PART 3")
        sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        rr(draw, [90, 540 + oy, W - 90, 1200 + oy], r=28, fill=CARD, outline=ACCENT, width=3)
        steps = [
            (0.0, "1. Model requests a tool", ACCENT, "lucide-brain.svg"),
            (1.4, "2. Your code runs it", GREEN, "lucide-code-xml.svg"),
            (2.8, "3. Model continues", GOLD, "lucide-refresh-cw.svg"),
        ]
        yy = 600 + oy
        for start, lab, col, ic in steps:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 18)
            paste_icon(img, ic, (140, yy + soy), 64, alpha=sp)
            draw = ImageDraw.Draw(img)
            f = font(34, 800)
            draw.text((230, yy + soy + 12), lab, font=f, fill=col)
            yy += 140
        if local_t > 4.0:
            chip(draw, "the tool-call loop", W // 2, H - SAFE_BOTTOM - 90, ACCENT, min(1, (local_t - 4.0) / 0.3))

    elif scene == "what":
        draw_badge(draw, "AGENTIC · PART 3")
        sparse_term(draw, "WHAT IS TOOL-CALLING?", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)

        # NOT just text card
        rr(draw, [90, 520 + oy, W - 90, 720 + oy], r=22, fill=CARD, outline=DIM, width=2)
        f1 = font(28, 600)
        f2 = font(36, 800)
        a = "Not only plain text"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 555 + oy), a, font=f1, fill=MUTED)
        b = '"Here\'s the weather…"'
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 620 + oy), b, font=f2, fill=DIM)

        if local_t > 1.6:
            sp = ease_out(min(1, (local_t - 1.6) / 0.35))
            soy = int((1 - sp) * 20)
            rr(draw, [90, 780 + soy, W - 90, 1180 + soy], r=24, fill=CARD, outline=ACCENT, width=3)
            paste_icon(img, "lucide-code-xml.svg", ((W - 80) // 2, 820 + soy), 80, alpha=sp)
            draw = ImageDraw.Draw(img)
            c = "Structured request"
            tw, _ = ts(draw, c, f2)
            draw.text(((W - tw) // 2, 930 + soy), c, font=f2, fill=ACCENT)
            # name + args chips
            chip(draw, "name: get_weather", W // 2 - 10, 1040 + soy, GREEN, sp)
            chip(draw, "args: {city}", W // 2 - 10, 1120 + soy, GOLD, sp)

        if local_t > 5.5:
            chip(draw, "model asks · your code does", W // 2, H - SAFE_BOTTOM - 90, PURPLE, min(1, (local_t - 5.5) / 0.3))

    elif scene == "how_loop":
        draw_badge(draw, "AGENTIC · PART 3")
        sparse_term(draw, "THE TOOL-CALL LOOP", y=SAFE_TOP + 110, color=ACCENT)

        # Progressive reveal of 5 steps aligned to voice:
        # 0.0 goal | 2.2 decide | 3.9 emit | 5.3 run | 7.1 result | 9.6 loop
        steps = [
            (0.0, "USER GOAL", ORANGE, "lucide-target.svg"),
            (2.2, "LLM DECIDES", ACCENT, "lucide-brain.svg"),
            (3.9, "EMIT TOOL CALL", PURPLE, "lucide-code-xml.svg"),
            (5.3, "YOUR CODE RUNS", GREEN, "lucide-wrench.svg"),
            (7.1, "RESULT → MESSAGES", GOLD, "lucide-message-square.svg"),
        ]
        yy = 520
        for i, (start, lab, col, ic) in enumerate(steps):
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 18)
            active = local_t >= start and (i == len(steps) - 1 or local_t < steps[i + 1][0] + 0.5)
            pulse = (0.5 + 0.5 * math.sin(local_t * 6)) if active else 0.0
            glow = int(10 * pulse)
            outline = tuple(min(255, c + glow) for c in col)
            rr(draw, [100, yy + soy, W - 100, yy + soy + 105], r=18, fill=CARD, outline=outline, width=3)
            paste_icon(img, ic, (130, yy + soy + 18), 68, alpha=sp)
            draw = ImageDraw.Draw(img)
            f = font(34, 800)
            draw.text((220, yy + soy + 30), lab, font=f, fill=WHITE)
            if i < len(steps) - 1 and local_t > start + 0.7:
                draw_arrow(draw, W // 2, yy + 105 + soy, W // 2, yy + 125, color=ACCENT, width=4)
            yy += 120

        if local_t > 12.5:
            chip(draw, "that loop IS the agent", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 12.5) / 0.3))
        elif local_t > 9.6:
            chip(draw, "answer OR call again → LOOP", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 9.6) / 0.3))

    elif scene == "example":
        draw_badge(draw, "AGENTIC · PART 3")
        sparse_term(draw, "TINY EXAMPLE", y=SAFE_TOP + 110, color=GOLD)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 24)

        # Tool card
        rr(draw, [90, 520 + oy, W - 90, 780 + oy], r=24, fill=CARD, outline=ACCENT, width=3)
        paste_icon(img, "lucide-cloud-sun.svg", (140, 560 + oy), 80, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(40, 800)
        f2 = font(30, 600)
        draw.text((250, 560 + oy), "get_weather", font=f1, fill=ACCENT)
        draw.text((250, 630 + oy), 'args: { "city": "Karachi" }', font=f2, fill=SOFT)
        draw.text((250, 690 + oy), "model → structured call", font=f2, fill=MUTED)

        cards = [
            (1.5, "FUNCTION RUNS", GREEN, "lucide-wrench.svg"),
            (2.8, "RESULT RETURNS", GOLD, "lucide-message-square.svg"),
            (4.2, "FINAL ANSWER", ACCENT, "lucide-bot.svg"),
        ]
        yy = 830
        for start, lab, col, ic in cards:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.3)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 16)
            rr(draw, [120, yy + soy, W - 120, yy + soy + 100], r=18, fill=CARD, outline=col, width=3)
            paste_icon(img, ic, (150, yy + soy + 16), 64, alpha=sp)
            draw = ImageDraw.Draw(img)
            f = font(34, 800)
            draw.text((240, yy + soy + 28), lab, font=f, fill=WHITE)
            yy += 115

    elif scene == "takeaway":
        draw_badge(draw, "AGENTIC · PART 3")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)

        rr(draw, [90, 540 + oy, W - 90, 900 + oy], r=28, fill=CARD, outline=ACCENT, width=3)
        paste_icon(img, "lucide-refresh-cw.svg", ((W - 100) // 2, 580 + oy), 100, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(36, 800)
        f2 = font(44, 800)
        a = "The agent is the LOOP"
        tw, _ = ts(draw, a, f2)
        draw.text(((W - tw) // 2, 720 + oy), a, font=f2, fill=ACCENT)
        b = "around model + tools"
        tw, _ = ts(draw, b, f1)
        draw.text(((W - tw) // 2, 800 + oy), b, font=f1, fill=WHITE)

        if local_t > 2.2:
            ap = ease_out(min(1, (local_t - 2.2) / 0.35))
            aoy = int((1 - ap) * 20)
            rr(draw, [90, 980 + aoy, W - 90, 1160 + aoy], r=24, fill=CARD, outline=RED, width=3)
            c = "Not magic."
            tw, _ = ts(draw, c, f2)
            draw.text(((W - tw) // 2, 1040 + aoy), c, font=f2, fill=RED)

    elif scene == "cta":
        draw_badge(draw, "AGENTIC · PART 3")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-bot.svg", ((W - 120) // 2, 600 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(52, 800)
        a = "Follow for"
        b = "Agentic Part 4"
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
    """Navy #0B1220 + cyan title card for tool-calling agent."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 180
    paste_icon(img, "lucide-refresh-cw.svg", ((W - sz) // 2, SAFE_TOP + 180), sz)
    draw = ImageDraw.Draw(img)

    lines = ["Building a Simple", "Agent with", "Tool-Calling"]
    y = SAFE_TOP + 420
    for i, text in enumerate(lines):
        szf = 72 if i < 2 else 68
        f = font(szf, 800)
        while szf >= 48:
            f = font(szf, 800)
            tw, th = ts(draw, text, f)
            if tw <= W - SAFE_X * 2 - 80:
                break
            szf -= 4
        tw, th = ts(draw, text, f)
        col = ACCENT if i == 2 else WHITE
        draw.text(((W - tw) // 2, y), text, font=f, fill=col)
        y += th + 18

    part = "Agentic · Part 3"
    f_p = font(32, 600)
    tw, _ = ts(draw, part, f_p)
    draw.text(((W - tw) // 2, y + 40), part, font=f_p, fill=GOLD)

    sub = "the tool-call loop"
    f_sub = font(30, 600)
    tw, _ = ts(draw, sub, f_sub)
    draw.text(((W - tw) // 2, y + 100), sub, font=f_sub, fill=SOFT)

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
    named = OUT / "AGENTIC-PART3-TOOL-CALLING.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Building a simple agent with tool-calling — Agentic Part 3.\n"
        "\n"
        "Part 2 plugged tools in with MCP — but how does the agent actually CALL them?\n"
        "\n"
        "WHAT: Tool-calling means the model returns a structured request (tool name + arguments) instead of only plain text.\n"
        "\n"
        "HOW:\n"
        "• User goal → LLM decides → emits a tool call\n"
        "• Your code runs the tool → result goes back into the messages\n"
        "• LLM answers — or calls again. That loop is the agent.\n"
        "\n"
        "Takeaway: The agent is the loop around the model and tools — not magic.\n"
        "\n"
        "Follow @bytecodemedia for Agentic Part 4.\n"
        "\n"
        "#aiagents #toolcalling #llm #backend #softwareengineer\n"
    )
    path = OUT / "caption.txt"
    path.write_text(text, encoding="utf-8")
    (ROOT / "caption.txt").write_text(text, encoding="utf-8")
    print("caption", path)
    return path


def write_publish_docs(duration: float):
    pub = (
        f"# Agentic Part 3 — Building a simple agent with tool-calling — DRAFT (ready for dual IG+FB)\n"
        f"\n"
        f"- Topic: Building a simple agent with tool-calling (Day3 slot6 / Agentic series Part 3)\n"
        f"- Duration: ~{duration:.2f}s\n"
        f"- Voice: en-US-AndrewNeural (~-8%)\n"
        f"- Video: `/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/reel.mp4`\n"
        f"- Cover: `/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/cover.png` "
        f"(navy+cyan, title \"Building a Simple Agent with Tool-Calling\")\n"
        f"- Caption: `/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/caption.txt`\n"
        f"- Status: DRAFT — assets ready, NOT published yet\n"
        f"- Tags: #aiagents #toolcalling #llm #backend #softwareengineer\n"
        f"- Next: Day4 slot1 Horizontal vs vertical scaling at 08:00\n"
    )
    (OUT / "PUBLISH.md").write_text(pub, encoding="utf-8")

    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    prompt = (
        "# computerUse — Dual-publish Agentic Part 3 Tool-Calling Reel (23:00 PKT Sep 22, 2026)\n"
        "\n"
        "## Goal\n"
        "Publish ONE Reel to BOTH Instagram @bytecodemedia AND Facebook Page Bytecodemedia.\n"
        "Same video + same cover.png file + same caption on both. Return both public URLs.\n"
        "\n"
        "## Assets (absolute paths on the box)\n"
        "- Video: `/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/reel.mp4`\n"
        "- Cover (MUST use this exact file on BOTH platforms): "
        "`/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/cover.png`\n"
        "- Caption file: `/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/caption.txt`\n"
        "\n"
        "## Caption (paste exactly)\n"
        f"{caption}"
        "\n"
        "## Instagram steps (outcome)\n"
        "1. Open https://www.instagram.com/ as @bytecodemedia (already logged in if cookies present).\n"
        "2. Create a new Reel; upload `/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/reel.mp4`.\n"
        "3. Set custom cover/thumbnail to `/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/cover.png` "
        "(not a random frame).\n"
        "4. Paste the caption above exactly.\n"
        "5. Publish / Share.\n"
        "6. Capture the public Reel/post URL (profile → latest Reel or share sheet).\n"
        "7. Browser hygiene: close extra Instagram tabs — keep at most one IG tab.\n"
        "\n"
        "## Facebook steps (outcome)\n"
        "1. Open https://www.facebook.com/profile.php?id=61594163806336 as Page Bytecodemedia.\n"
        "2. Page → Reel → Create reel → Add video: same "
        "`/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/reel.mp4`.\n"
        "3. Set cover/thumbnail to the EXACT same "
        "`/workspace/instagram/reels/reel-agentic-part3-tool-calling/out/cover.png`.\n"
        "4. Paste the same caption.\n"
        "5. Publish as the Page.\n"
        "6. Capture the public Facebook Reel URL.\n"
        "\n"
        "## Constraints\n"
        "- Only one computerUse at a time (you are that one).\n"
        "- If login / 2FA / captcha blocks, STOP and report clearly what the user must do "
        "(request_box_help). Do not invent success URLs.\n"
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
    print("wrote PUBLISH.md + COMPUTERUSE_PUBLISH_PROMPT.md")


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
    for f in [
        OUT / "reel.mp4",
        OUT / "cover.png",
        OUT / "AGENTIC-PART3-TOOL-CALLING.mp4",
        OUT / "caption.txt",
        OUT / "PUBLISH.md",
        OUT / "COMPUTERUSE_PUBLISH_PROMPT.md",
    ]:
        print(f"OK {f} ({f.stat().st_size} bytes)")
    print(f"FINAL_DURATION_SEC={dur:.2f}")
    print("SPARSE_TERMS=PART2 RECAP,TOOL-CALLING,YOU'LL LEARN,WHAT IS TOOL-CALLING?,THE TOOL-CALL LOOP,TINY EXAMPLE,TAKEAWAY")
