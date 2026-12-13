#!/usr/bin/env python3
"""Token costs compared across providers. @bytecodemedia
Sparse text ONLY: TOKEN COSTS / INPUT VS OUTPUT / GPT / CLAUDE / GEMINI / GROK / TAKEAWAY
No karaoke. AndrewNeural ~-8%. Logo ~2s. Navy+cyan.
List prices (Sep 2026): GPT-5.6 Terra $2/$12, Claude Sonnet 5 $2/$10,
Gemini 3.8 Flash $0.75/$3.75, Grok 4.7 $2/$6 (per 1M tokens).
"""
from __future__ import annotations

import math
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-token-costs-providers")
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
ORANGE = (255, 160, 90)
RED = (255, 120, 120)
# Soft provider accents (on-brand, not rainbow chaos)
GPT_C = (0x22, 0xD3, 0xEE)      # cyan
CLAUDE_C = (0xFF, 0xA0, 0x5A)   # warm orange
GEMINI_C = (0x50, 0xDC, 0xA0)   # green
GROK_C = (0xA0, 0xDC, 0xEB)     # soft cyan

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.050-6.304 hook | 6.304-11.154 title | 11.154-17.649 learn
# 17.649-26.236 what | 26.236-47.092 how | 47.092-52.119 takeaway
# 52.119-55.815 cta

# $/1M list prices used for bar scale (output max = 12)
PROVIDERS = [
    ("GPT", "5.6 Terra", 2.0, 12.0, GPT_C),
    ("CLAUDE", "Sonnet 5", 2.0, 10.0, CLAUDE_C),
    ("GEMINI", "3.8 Flash", 0.75, 3.75, GEMINI_C),
    ("GROK", "4.7", 2.0, 6.0, GROK_C),
]
BAR_MAX = 12.0  # scale bars to max output $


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


def draw_badge(draw, label="TOKEN COSTS"):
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


def draw_io_bars(draw, local_t: float):
    """Animated INPUT vs OUTPUT cost bars (relative, show-don't-tell)."""
    # Two big bars: input shorter, output taller
    mid = W // 2
    base_y = 1180
    max_h = 280
    # Input bar grows first, then output taller
    pin = ease_out(max(0, min(1, (local_t - 0.4) / 0.55)))
    pout = ease_out(max(0, min(1, (local_t - 1.1) / 0.65)))
    hin = int(max_h * 0.35 * pin)
    hout = int(max_h * 0.95 * pout)

    # cards behind
    for i, (lab, col, h, cx) in enumerate([
        ("INPUT", GREEN, hin, mid - 180),
        ("OUTPUT", ORANGE, hout, mid + 180),
    ]):
        bx0, bx1 = cx - 110, cx + 110
        # track
        rr(draw, [bx0, base_y - max_h - 20, bx1, base_y + 10], r=18, fill=CARD, outline=DIM, width=2)
        if h > 4:
            rr(draw, [bx0 + 14, base_y - h, bx1 - 14, base_y], r=12, fill=col, outline=col, width=1)
        f = font(28, 800)
        tw, th = ts(draw, lab, f)
        draw.text((cx - tw // 2, base_y + 28), lab, font=f, fill=col)

    if local_t > 2.2:
        chip(draw, "output usually costs more", W // 2, H - SAFE_BOTTOM - 100, ORANGE, min(1, (local_t - 2.2) / 0.3))


def draw_provider_cards(draw, local_t: float, highlight: int | None = None):
    """Four provider cards with animated input/output bars."""
    card_h = 150
    gap = 16
    y0 = 520
    bar_max_w = 420

    for i, (name, model, pin, pout, col) in enumerate(PROVIDERS):
        # stagger appear: ~0.5s each, matching VTT windows roughly
        start = i * 4.8 if i < 4 else 0
        # Better: appear at 0, 5.7, 8.9, 15.0 relative to how scene
        starts = [0.0, 5.7, 8.9, 14.9]
        start = starts[i]
        sp = ease_out(max(0, min(1, (local_t - start) / 0.4)))
        if sp <= 0:
            continue
        soy = int((1 - sp) * 24)
        y = y0 + i * (card_h + gap) + soy
        x0, x1 = 70, W - 70
        outline = col if (highlight is None or highlight == i) else DIM
        fill = CARD
        rr(draw, [x0, y, x1, y + card_h], r=20, fill=fill, outline=outline, width=3)

        f_name = font(36, 800)
        f_model = font(24, 600)
        draw.text((x0 + 28, y + 22), name, font=f_name, fill=col)
        draw.text((x0 + 28, y + 66), model, font=f_model, fill=MUTED)

        # dual mini-bars: input (green-ish), output (orange-ish) growing
        bp = ease_out(max(0, min(1, (local_t - start - 0.25) / 0.55)))
        bar_y = y + 105
        # input
        win = int(bar_max_w * (pin / BAR_MAX) * bp)
        wout = int(bar_max_w * (pout / BAR_MAX) * bp)
        bx = x0 + 28
        # input thin bar
        if win > 2:
            rr(draw, [bx, bar_y, bx + win, bar_y + 12], r=6, fill=GREEN)
        if wout > 2:
            rr(draw, [bx, bar_y + 18, bx + wout, bar_y + 30], r=6, fill=ORANGE)

        # price labels on right
        f_p = font(22, 700)
        lab_in = f"${pin:g} in"
        lab_out = f"${pout:g} out"
        # format nicely
        def fmt(v):
            if v == int(v):
                return f"${int(v)}"
            return f"${v:.2f}".rstrip("0").rstrip(".")

        lab_in = f"{fmt(pin)} in"
        lab_out = f"{fmt(pout)} out"
        tw1, _ = ts(draw, lab_in, f_p)
        tw2, _ = ts(draw, lab_out, f_p)
        draw.text((x1 - 28 - tw1, y + 28), lab_in, font=f_p, fill=GREEN)
        draw.text((x1 - 28 - tw2, y + 58), lab_out, font=f_p, fill=ORANGE)

    if local_t > 18.5:
        chip(draw, "$ / 1M tokens · list prices", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 18.5) / 0.3))


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 6.304:
        return "hook"
    if v < 11.154:
        return "title"
    if v < 17.649:
        return "learn"
    if v < 26.236:
        return "what"
    if v < 47.092:
        return "how"
    if v < 52.119:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "TOKEN COSTS")
        sparse_term(draw, "TOKEN COSTS", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1.0, local_t / 0.35))
        oy = int((1 - p) * 40)
        if local_t > 0.1:
            paste_icon(
                img,
                "lucide-gauge.tinted.svg",
                ((W - 140) // 2, 560 + oy // 2),
                140,
                alpha=min(1, (local_t - 0.1) / 0.35),
            )
        draw = ImageDraw.Draw(img)
        lines = [
            ("All AI APIs cost", WHITE, 42),
            ("about the same?", MUTED, 40),
            ("Wrong.", RED, 52),
        ]
        y = 760 + oy
        for text, col, sz in lines:
            f = font(sz, 800)
            tw, th = ts(draw, text, f)
            draw.text(((W - tw) // 2, y), text, font=f, fill=col)
            y += th + 14
        if local_t > 3.2:
            chip(draw, "token costs tell the story", W // 2, H - SAFE_BOTTOM - 90, GOLD, min(1, (local_t - 3.2) / 0.3))

    elif scene == "title":
        draw_badge(draw, "TOKEN COSTS")
        sparse_term(draw, "TOKEN COSTS", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        f1 = font(48, 800)
        a = "Token costs compared"
        tw, th = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 600 + oy), a, font=f1, fill=WHITE)
        f2 = font(40, 700)
        b = "across providers"
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 690 + oy), b, font=f2, fill=ACCENT)
        paste_icon(img, "lucide-gauge.tinted.svg", ((W - 100) // 2, 820 + oy), 100, alpha=p)
        draw = ImageDraw.Draw(img)
        f3 = font(28, 600)
        sub = "GPT · Claude · Gemini · Grok"
        tw, _ = ts(draw, sub, f3)
        draw.text(((W - tw) // 2, 960 + oy), sub, font=f3, fill=SOFT)

    elif scene == "learn":
        draw_badge(draw, "TOKEN COSTS")
        sparse_term(draw, "INPUT VS OUTPUT", y=SAFE_TOP + 110, color=ACCENT)
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        items = [
            (0.0, "INPUT", "your prompt — usually cheaper", GREEN),
            (0.9, "OUTPUT", "the reply — usually costs more", ORANGE),
            (1.8, "COMPARE", "GPT · Claude · Gemini · Grok", ACCENT),
        ]
        yy = 560 + oy
        for start, lab, sub, col in items:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 140], r=22, fill=CARD, outline=col, width=3)
            f = font(40, 800)
            f2 = font(28, 600)
            draw.text((130, yy + soy + 28), lab, font=f, fill=col)
            draw.text((130, yy + soy + 82), sub, font=f2, fill=WHITE)
            yy += 160

    elif scene == "what":
        draw_badge(draw, "TOKEN COSTS")
        sparse_term(draw, "INPUT VS OUTPUT", y=SAFE_TOP + 110, color=ORANGE)
        p = ease_out(min(1, local_t / 0.35))
        oy = int((1 - p) * 20)
        # explain tokens
        f1 = font(40, 800)
        line = "Tokens = chunks of text"
        tw, th = ts(draw, line, f1)
        draw.text(((W - tw) // 2, 520 + oy), line, font=f1, fill=WHITE)
        f2 = font(30, 600)
        for i, (lab, col) in enumerate([("prompt → INPUT", GREEN), ("reply → OUTPUT", ORANGE)]):
            sp = ease_out(max(0, min(1, (local_t - 0.6 - i * 0.5) / 0.3)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 16)
            tw2, th2 = ts(draw, lab, f2)
            y = 600 + i * 70 + soy
            rr(draw, [(W - tw2) // 2 - 28, y - 8, (W + tw2) // 2 + 28, y + th2 + 16], r=14, fill=CARD, outline=col, width=2)
            draw.text(((W - tw2) // 2, y), lab, font=f2, fill=col)
        draw_io_bars(draw, local_t)

    elif scene == "how":
        draw_badge(draw, "TOKEN COSTS")
        # rotate sparse term with active provider
        term = "GPT"
        col = GPT_C
        if local_t >= 14.9:
            term, col = "GROK", GROK_C
        elif local_t >= 8.9:
            term, col = "GEMINI", GEMINI_C
        elif local_t >= 5.7:
            term, col = "CLAUDE", CLAUDE_C
        sparse_term(draw, term, y=SAFE_TOP + 110, color=col)
        draw_provider_cards(draw, local_t)

    elif scene == "takeaway":
        draw_badge(draw, "TOKEN COSTS")
        sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
        rows = [
            (0.0, "OUTPUT > INPUT", "long replies cost more", ORANGE),
            (1.1, "PICK THE MODEL", "don't overpay a flagship", GREEN),
        ]
        yy = 600
        for start, lab, sub, col in rows:
            sp = ease_out(max(0, min(1, (local_t - start) / 0.35)))
            if sp <= 0:
                continue
            soy = int((1 - sp) * 22)
            rr(draw, [90, yy + soy, W - 90, yy + soy + 180], r=22, fill=CARD, outline=col, width=3)
            f1 = font(42, 800)
            f2 = font(32, 600)
            draw.text((130, yy + soy + 40), lab, font=f1, fill=col)
            draw.text((130, yy + soy + 110), sub, font=f2, fill=WHITE)
            yy += 210

    elif scene == "cta":
        draw_badge(draw, "TOKEN COSTS")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 30)
        paste_icon(img, "lucide-gauge.tinted.svg", ((W - 120) // 2, 620 + oy), 120, alpha=p)
        draw = ImageDraw.Draw(img)
        f1 = font(44, 800)
        f2 = font(48, 800)
        a = "Follow for more"
        b = "AI foundations"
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
    """Navy #0B1220 + cyan, title Token Costs, Lucide gauge SVG."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    sz = 200
    paste_icon(img, "lucide-gauge.tinted.svg", ((W - sz) // 2, SAFE_TOP + 180), sz)
    draw = ImageDraw.Draw(img)

    text = "Token Costs"
    szf = 92
    f = font(szf, 800)
    while szf >= 52:
        f = font(szf, 800)
        tw, th = ts(draw, text, f)
        if tw <= W - SAFE_X * 2 - 80:
            break
        szf -= 4
    tw, th = ts(draw, text, f)
    y = SAFE_TOP + 460
    draw.text(((W - tw) // 2, y), text, font=f, fill=ACCENT)

    sub = "GPT · Claude · Gemini · Grok"
    f_sub = font(40, 700)
    tw2, th2 = ts(draw, sub, f_sub)
    draw.text(((W - tw2) // 2, y + th + 36), sub, font=f_sub, fill=WHITE)

    sub2 = "input vs output · $ / 1M"
    f_sub2 = font(30, 600)
    tw3, _ = ts(draw, sub2, f_sub2)
    draw.text(((W - tw3) // 2, y + th + 36 + th2 + 28), sub2, font=f_sub2, fill=MUTED)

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
    named = OUT / "TOKEN-COSTS-PROVIDERS.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "Token costs compared across providers.\n"
        "\n"
        "All AI APIs cost about the same, right? Wrong — token costs tell the real story.\n"
        "\n"
        "WHAT: APIs bill by tokens (chunks of text). Input (your prompt) and output (the reply) "
        "are priced separately — output usually costs more.\n"
        "\n"
        "HOW (list prices per 1M tokens, Sep 2026 — numbers move):\n"
        "• GPT-5.6 Terra — $2 in / $12 out\n"
        "• Claude Sonnet 5 — $2 in / $10 out\n"
        "• Gemini 3.8 Flash — $0.75 in / $3.75 out\n"
        "• Grok 4.7 — $2 in / $6 out\n"
        "\n"
        "Takeaway: A long reply costs more than a long prompt. Pick the model to the job — "
        "don't send a flagship where a small model would do.\n"
        "\n"
        "Follow @bytecodemedia for more AI foundations.\n"
        "\n"
        "#llm #ai #backend #techtips #softwareengineer\n"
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
        OUT / "TOKEN-COSTS-PROVIDERS.mp4",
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
    print("SPARSE_TERMS=TOKEN COSTS,INPUT VS OUTPUT,GPT,CLAUDE,GEMINI,GROK,TAKEAWAY")
