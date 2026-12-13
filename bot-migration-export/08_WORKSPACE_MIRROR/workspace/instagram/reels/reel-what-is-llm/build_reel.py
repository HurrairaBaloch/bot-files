#!/usr/bin/env python3
"""What is an LLM — Instagram Reel for @bytecodemedia.
FOUNDATION: what an LLM is + how next-piece prediction works.
Sparse text ONLY: LLM / WHAT / HOW / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s.
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-what-is-llm")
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

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.050-1.888 hook | 1.888-6.576 learn | 6.576-14.741 what
# 14.741-22.581 how_flow | 22.581-28.124 patterns | 28.124-34.864 takeaway
# 34.864-38.559 cta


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


def draw_badge(draw, label="LLM"):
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
    f1 = font(32 if len(label) > 12 else 36, 800)
    f2 = font(24, 600)
    tw1, th1 = ts(draw, label, f1)
    draw.text((x + (w - tw1) // 2, y + oy + 28), label, font=f1, fill=WHITE)
    if sub:
        tw2, _ = ts(draw, sub, f2)
        draw.text((x + (w - tw2) // 2, y + oy + 28 + th1 + 12), sub, font=f2, fill=color)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 1.888:
        return "hook"
    if v < 6.576:
        return "learn"
    if v < 14.741:
        return "what"
    if v < 22.581:
        return "how_flow"
    if v < 28.124:
        return "patterns"
    if v < 34.864:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "LLM")
        sparse_term(draw, "LLM", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        # Huge question
        lines = [
            ("What actually", WHITE, 64),
            ("is an LLM?", ACCENT, 78),
        ]
        y = 780 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 16
        # subtle brain icon above
        if local_t > 0.2:
            paste_icon(img, "lucide-brain.svg", ((W - 160) // 2, 560 + oy // 2), 160, alpha=min(1, (local_t - 0.2) / 0.4))

    elif scene == "learn":
        draw_badge(draw, "LLM")
        sparse_term(draw, "LLM", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        rr(draw, [90, 700 + oy, W - 90, 1280 + oy], r=28, fill=CARD, outline=ACCENT, width=3)
        f1 = font(36, 700)
        f2 = font(52, 800)
        a = "You'll learn"
        b = "WHAT it is"
        c = "& HOW it works"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 760 + oy), a, font=f1, fill=MUTED)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 860 + oy), b, font=f2, fill=WHITE)
        tw, _ = ts(draw, c, f2)
        draw.text(((W - tw) // 2, 960 + oy), c, font=f2, fill=ACCENT)
        if local_t > 2.0:
            chip(draw, "foundation · zero jargon", W // 2, 1180 + oy, GOLD, min(1, (local_t - 2.0) / 0.35))

    elif scene == "what":
        draw_badge(draw, "LLM")
        sparse_term(draw, "WHAT", y=SAFE_TOP + 110, color=ACCENT)
        # Title expand: Large Language Model
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 24)

        # Three words expand
        words = [
            ("Large", "huge scale", ACCENT),
            ("Language", "text & code", GREEN),
            ("Model", "the AI", PURPLE),
        ]
        yy = 560 + oy
        for i, (wrd, sub, col) in enumerate(words):
            wp = ease_out(max(0, min(1, (local_t - i * 0.35) / 0.35)))
            if wp <= 0:
                continue
            woy = int((1 - wp) * 20)
            rr(draw, [90, yy + woy, W - 90, yy + woy + 110], r=18, fill=CARD, outline=col, width=3)
            f1 = font(44, 800)
            f2 = font(26, 600)
            draw.text((120, yy + woy + 22), wrd, font=f1, fill=WHITE)
            tw2, _ = ts(draw, sub, f2)
            draw.text((W - 90 - 40 - tw2, yy + woy + 40), sub, font=f2, fill=col)
            yy += 130

        # Equation card
        if local_t > 2.2:
            ep = ease_out(min(1, (local_t - 2.2) / 0.4))
            eoy = int((1 - ep) * 24)
            rr(draw, [90, 1000 + eoy, W - 90, 1380 + eoy], r=22, fill=CARD, outline=GOLD, width=3)
            f_eq = font(28, 700)
            lines = [
                "LLM = AI trained on",
                "lots of text",
                "to predict what comes next",
            ]
            colors = [MUTED, WHITE, ACCENT]
            ey = 1040 + eoy
            for line, col in zip(lines, colors):
                tw, th = ts(draw, line, f_eq)
                draw.text(((W - tw) // 2, ey), line, font=f_eq, fill=col)
                ey += th + 18

    elif scene == "how_flow":
        draw_badge(draw, "LLM")
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)

        # Animation: TEXT IN → MODEL → PREDICT → TEXT OUT
        # Timeline within scene:
        # 0.0-1.3: prompt in
        # 1.3-4.7: model predicts pieces
        # 4.7-end: full answer out

        # Stage labels
        stages = [
            (90, "PROMPT", ORANGE),
            (390, "MODEL", ACCENT),
            (690, "ANSWER", GREEN),
        ]
        for sx, lab, col in stages:
            f = font(24, 800)
            tw, _ = ts(draw, lab, f)
            draw.text((sx + (210 - tw) // 2, 548), lab, font=f, fill=col)

        # Boxes row
        pulse = 0.5 + 0.5 * math.sin(local_t * 4)

        # PROMPT box
        pin = ease_out(min(1, local_t / 0.4))
        flow_box(draw, 90, 620, 210, 160, "text in", '"Explain…"', ORANGE, pin)

        # arrow 1
        if local_t > 0.5:
            draw_arrow(draw, 310, 700, 375, 700, color=ACCENT, width=5)

        # MODEL box (pulse while predicting)
        mp = ease_out(max(0, min(1, (local_t - 0.6) / 0.35)))
        predicting = 1.3 < local_t < 5.5
        flow_box(draw, 390, 620, 210, 160, "LLM", "predicts", ACCENT, mp, pulse=pulse if predicting else 0)

        # arrow 2
        if local_t > 1.2:
            draw_arrow(draw, 610, 700, 675, 700, color=GREEN, width=5)

        # ANSWER box
        ap = ease_out(max(0, min(1, (local_t - 4.5) / 0.4)))
        flow_box(draw, 690, 620, 210, 160, "text out", "full reply", GREEN, max(ap, 0.15 if local_t > 1.2 else 0))

        # Next-piece ticker animation
        pieces = ["The", " model", " predicts", " next", " pieces", "…"]
        yy = 860
        rr(draw, [90, yy, W - 90, yy + 200], r=20, fill=CARD, outline=ACCENT, width=3)
        f_p = font(40, 800)
        # Reveal pieces over time matching voice: 16.073-22.581 relative to voice
        # local starts at 14.741 voice → so piece timing from local 1.3
        shown = ""
        for i, piece in enumerate(pieces):
            if local_t >= 1.3 + i * 0.55:
                shown += piece
        if not shown and local_t >= 1.0:
            shown = "…"
        if shown:
            # wrap-ish: show as growing string
            tw, th = ts(draw, shown.strip(), f_p)
            # shrink if too wide
            sz = 40
            while tw > W - 220 and sz > 26:
                sz -= 2
                f_p = font(sz, 800)
                tw, th = ts(draw, shown.strip(), f_p)
            draw.text(((W - tw) // 2, yy + (200 - th) // 2), shown.strip(), font=f_p, fill=WHITE)
            # cursor blink
            if predicting and int(local_t * 4) % 2 == 0:
                draw.rectangle([((W - tw) // 2) + tw + 8, yy + (200 - th) // 2, ((W - tw) // 2) + tw + 16, yy + (200 - th) // 2 + th], fill=ACCENT)

        if local_t > 5.5:
            chip(draw, "small pieces of text → answer", W // 2, H - SAFE_BOTTOM - 90, ACCENT, min(1, (local_t - 5.5) / 0.3))
        elif local_t > 2.5:
            chip(draw, "next piece · then next", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 2.5) / 0.3))

    elif scene == "patterns":
        draw_badge(draw, "LLM")
        sparse_term(draw, "HOW", y=SAFE_TOP + 110, color=ACCENT)
        # Training sources → patterns → capabilities
        sources = [
            ("Books", ORANGE),
            ("Code", GREEN),
            ("Web", PURPLE),
        ]
        yy = 580
        for i, (name, col) in enumerate(sources):
            sp = ease_out(max(0, min(1, (local_t - i * 0.25) / 0.3)))
            if sp <= 0:
                continue
            x = 90 + i * 310
            soy = int((1 - sp) * 20)
            rr(draw, [x, yy + soy, x + 280, yy + soy + 120], r=18, fill=CARD, outline=col, width=3)
            f = font(40, 800)
            tw, th = ts(draw, name, f)
            draw.text((x + (280 - tw) // 2, yy + soy + (120 - th) // 2), name, font=f, fill=col)

        # arrows down to PATTERNS
        if local_t > 1.0:
            pp = ease_out(min(1, (local_t - 1.0) / 0.35))
            for i in range(3):
                x = 90 + i * 310 + 140
                draw_arrow(draw, x, 720, x, 780, color=ACCENT, width=4)
            rr(draw, [90, 800, W - 90, 960], r=22, fill=CARD, outline=ACCENT, width=3)
            f1 = font(48, 800)
            lab = "PATTERNS"
            tw, th = ts(draw, lab, f1)
            draw.text(((W - tw) // 2, 820 + int((1 - pp) * 16)), lab, font=f1, fill=ACCENT)
            f2 = font(28, 600)
            sub = "learned from training text"
            tw2, _ = ts(draw, sub, f2)
            draw.text(((W - tw2) // 2, 890), sub, font=f2, fill=MUTED)

        # capabilities
        if local_t > 2.2:
            caps = [
                ("answer questions", ACCENT),
                ("write code", GREEN),
                ("finish sentences", GOLD),
            ]
            cy = 1040
            for i, (lab, col) in enumerate(caps):
                cp = ease_out(max(0, min(1, (local_t - 2.2 - i * 0.35) / 0.3)))
                if cp <= 0:
                    continue
                chip(draw, lab, W // 2, cy + i * 90, col, cp)

    elif scene == "takeaway":
        draw_badge(draw, "LLM")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        rr(draw, [90, 680 + oy, W - 90, 1360 + oy], r=28, fill=CARD, outline=GOLD, width=3)
        f1 = font(36, 700)
        lines = [
            ("Doesn't look things up", MUTED, 36),
            ("Predicts the next", WHITE, 48),
            ("piece of text", ACCENT, 52),
            ("from patterns", GOLD, 44),
        ]
        y = 760 + oy
        for text, col, sz in lines:
            f = font(sz, 800 if sz >= 44 else 700)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 22

    elif scene == "cta":
        draw_badge(draw, "LLM")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        f1 = font(48, 800)
        f2 = font(56, 800)
        a = "Follow for more"
        b = "AI foundations"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 860 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 960 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 1080 + oy), hndl, font=f3, fill=SOFT)
        paste_icon(img, "openai.svg", ((W - 120) // 2, 680 + oy), 120, alpha=p)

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
    """Navy #0B1220 + cyan, huge title What is an LLM?, real SVG. Never frame grab."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    # Real SVG: OpenAI + lucide brain
    sz = 200
    gap = 60
    total = sz * 2 + gap
    x0 = (W - total) // 2
    iy = SAFE_TOP + 160
    paste_icon(img, "openai.svg", (x0, iy), sz)
    paste_icon(img, "lucide-brain.svg", (x0 + sz + gap, iy), sz)
    draw = ImageDraw.Draw(img)

    # Huge title
    lines = [("What is", WHITE, 92), ("an LLM?", ACCENT, 110)]
    y = SAFE_TOP + 440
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

    sub = "Foundation · how it works"
    f_sub = font(36, 600)
    tw, th = ts(draw, sub, f_sub)
    draw.text(((W - tw) // 2, y + 36), sub, font=f_sub, fill=ACCENT)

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
    named = OUT / "WHAT-IS-LLM.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "What is an LLM — and how it actually works.\n"
        "\n"
        "WHAT: A Large Language Model is AI trained on huge amounts of text "
        "(books, code, the web) to predict what comes next.\n"
        "\n"
        "HOW: You type a prompt in. The model predicts the next small piece of text, "
        "then the next — until a full answer comes out. Patterns from training drive it.\n"
        "\n"
        "Takeaway: an LLM doesn't look things up — it predicts the next piece of text from patterns.\n"
        "\n"
        "Follow @bytecodemedia for more AI foundations.\n"
        "\n"
        "#llm #ai #machinelearning #techtips #softwareengineer\n"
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
        OUT / "WHAT-IS-LLM.mp4",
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
    print("SPARSE_TERMS=LLM,WHAT,HOW,TAKEAWAY")
