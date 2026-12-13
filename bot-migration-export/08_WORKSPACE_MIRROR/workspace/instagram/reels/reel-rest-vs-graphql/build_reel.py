#!/usr/bin/env python3
"""REST vs GraphQL — Instagram Reel for @bytecodemedia.
ONE concept: real tradeoffs — overfetch/underfetch vs caching/tooling.
Sparse text ONLY: KILLED REST? / REAL TRADEOFFS / REST URLS / ONE QUERY /
OVERFETCH / UNDERFETCH / CACHING / FLEXIBLE vs CACHED
No karaoke captions. AndrewNeural ~-8%. Logo ~2s.
"""
from __future__ import annotations

import math
import subprocess
import sys
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/reels/reel-rest-vs-graphql")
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
ACCENT_DIM = (16, 80, 100)
WHITE = (245, 248, 255)
MUTED = (140, 160, 180)
DIM = (90, 110, 130)
CARD = (14, 22, 38)
GOLD = (255, 196, 90)
SOFT = (160, 220, 235)
GREEN = (80, 220, 160)
RED = (255, 110, 110)
PURPLE = (180, 140, 255)
ORANGE = (255, 160, 90)
GQL_PINK = (0xE1, 0x00, 0x98)
REST_GREEN = (0x6B, 0xA5, 0x39)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 2.05

# Voice timing from Andrew VTT (voice-relative seconds)
# 0.050-2.241 hook | 2.241-7.432 learn | 7.432-14.375 rest_what
# 14.375-20.163 gql_what | 20.163-26.861 overfetch | 26.861-33.451 caching
# 33.451-38.138 takeaway | 38.138-41.970 cta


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


def draw_badge(draw, label="API"):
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


def load_svg_icon(name: str, size: int) -> Image.Image:
    path = ASSETS / name
    if not path.exists():
        path = ICON_DIR / name
    png = cairosvg.svg2png(url=str(path), output_width=size, output_height=size)
    return Image.open(BytesIO(png)).convert("RGBA")


_ICON_CACHE: dict[tuple[str, int], Image.Image] = {}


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


def endpoint_card(draw, x, y, w, h, method, path, color, progress=1.0, dim=False):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 28)
    outline = tuple(int(c * (0.45 if dim else 1.0)) for c in color)
    rr(draw, [x, y + oy, x + w, y + oy + h], r=16, fill=CARD, outline=outline, width=3)
    fm = font(26, 800)
    fp = font(28, 700)
    draw.text((x + 24, y + oy + 22), method, font=fm, fill=color if not dim else MUTED)
    draw.text((x + 24, y + oy + 62), path, font=fp, fill=WHITE if not dim else MUTED)


def gql_query_card(draw, x, y, w, h, fields, progress=1.0, highlight=None):
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 24)
    rr(draw, [x, y + oy, x + w, y + oy + h], r=18, fill=CARD, outline=GQL_PINK, width=3)
    f_title = font(24, 800)
    draw.text((x + 28, y + oy + 18), "query {", font=f_title, fill=GQL_PINK)
    f_line = font(28, 700)
    yy = y + oy + 70
    for i, (name, used) in enumerate(fields):
        show = ease_out(max(0, min(1, (progress - 0.15 - i * 0.12) / 0.25)))
        if show <= 0:
            continue
        col = GREEN if used else (RED if highlight == "over" and not used else MUTED)
        if highlight == "exact" and used:
            col = GREEN
        prefix = "  "
        line = f"{prefix}{name}"
        tw, th = ts(draw, line, f_line)
        draw.text((x + 36, yy), line, font=f_line, fill=col)
        if highlight == "over" and not used:
            # strike
            draw.line([(x + 36, yy + th // 2), (x + 36 + tw, yy + th // 2)], fill=RED, width=3)
        yy += 48
    draw.text((x + 28, y + oy + h - 52), "}", font=f_title, fill=GQL_PINK)


def rest_response_blob(draw, x, y, w, h, fields, progress=1.0, mode="over"):
    """Show JSON-ish response with unused fields marked."""
    p = ease_out(progress)
    if p <= 0:
        return
    oy = int((1 - p) * 20)
    rr(draw, [x, y + oy, x + w, y + oy + h], r=16, fill=CARD, outline=ORANGE if mode == "over" else ACCENT, width=3)
    f = font(26, 700)
    draw.text((x + 24, y + oy + 16), "{", font=f, fill=MUTED)
    yy = y + oy + 56
    for name, used in fields:
        col = GREEN if used else RED
        line = f'  "{name}": ...'
        draw.text((x + 28, yy), line, font=f, fill=col)
        if not used and mode == "over":
            tw, th = ts(draw, line, f)
            draw.line([(x + 28, yy + th // 2), (x + 28 + tw, yy + th // 2)], fill=RED, width=3)
            ff = font(20, 700)
            draw.text((x + 28 + tw + 16, yy + 4), "unused", font=ff, fill=RED)
        yy += 42
    draw.text((x + 24, y + oy + h - 44), "}", font=f, fill=MUTED)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if t < LEAD or v < 2.241:
        return "hook"
    if v < 7.432:
        return "learn"
    if v < 14.375:
        return "rest_what"
    if v < 20.163:
        return "gql_what"
    if v < 26.861:
        return "overfetch"
    if v < 33.451:
        return "caching"
    if v < 38.138:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


def render_scene(draw, img, t, scene, local_t, voice_end):
    if scene == "hook":
        draw_badge(draw, "API")
        sparse_term(draw, "KILLED REST?", y=SAFE_TOP + 120, color=GOLD)
        # myth card with X
        p = min(1.0, local_t / 0.4)
        oy = int((1 - ease_out(p)) * 40)
        rr(draw, [90, 720 + oy, W - 90, 1180 + oy], r=28, fill=CARD, outline=RED, width=3)
        f1 = font(44, 800)
        f2 = font(64, 800)
        a = "THE MYTH"
        b = "GraphQL replaced"
        c = "REST"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 760 + oy), a, font=f1, fill=MUTED)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 860 + oy), b, font=f2, fill=WHITE)
        tw, _ = ts(draw, c, f2)
        draw.text(((W - tw) // 2, 960 + oy), c, font=f2, fill=RED)
        # big X overlay after beat
        if local_t > 1.0:
            xp = ease_out(min(1, (local_t - 1.0) / 0.35))
            cx, cy = W // 2, 950 + oy
            col = tuple(int(lerp(BG[i], RED[i], xp)) for i in range(3))
            # draw X
            s = int(90 * xp)
            draw.line([(cx - s, cy - s), (cx + s, cy + s)], fill=RED, width=10)
            draw.line([(cx + s, cy - s), (cx - s, cy + s)], fill=RED, width=10)

    elif scene == "learn":
        draw_badge(draw, "API")
        sparse_term(draw, "REAL TRADEOFFS", y=SAFE_TOP + 110, color=ACCENT)
        # two big columns REST | GraphQL with icons
        p = ease_out(min(1, local_t / 0.45))
        # REST card
        x1, y1 = 90, 700
        rr(draw, [x1, y1 + int((1 - p) * 30), 480, 1280], r=24, fill=CARD, outline=REST_GREEN, width=3)
        paste_icon(img, "openapiinitiative.svg", (x1 + 140, y1 + 60), 160, alpha=p)
        draw = ImageDraw.Draw(img)
        f = font(48, 800)
        tw, _ = ts(draw, "REST", f)
        draw.text((x1 + (390 - tw) // 2 + 45, y1 + 260), "REST", font=f, fill=REST_GREEN)
        f2 = font(28, 600)
        lab = "resource URLs"
        tw, _ = ts(draw, lab, f2)
        draw.text((x1 + (390 - tw) // 2 + 45, y1 + 340), lab, font=f2, fill=MUTED)

        # GraphQL card
        x2 = 560
        rr(draw, [x2, y1 + int((1 - p) * 30), W - 90, 1280], r=24, fill=CARD, outline=GQL_PINK, width=3)
        paste_icon(img, "graphql.svg", (x2 + 115, y1 + 60), 160, alpha=p)
        draw = ImageDraw.Draw(img)
        tw, _ = ts(draw, "GraphQL", f)
        draw.text((x2 + (430 - tw) // 2, y1 + 260), "GraphQL", font=f, fill=GQL_PINK)
        lab = "exact queries"
        tw, _ = ts(draw, lab, f2)
        draw.text((x2 + (430 - tw) // 2, y1 + 340), lab, font=f2, fill=MUTED)

        if local_t > 2.5:
            chip(draw, "pick the right one", W // 2, 1380, ACCENT, progress=min(1, (local_t - 2.5) / 0.35))

    elif scene == "rest_what":
        draw_badge(draw, "REST")
        sparse_term(draw, "REST URLS", y=SAFE_TOP + 110, color=REST_GREEN)
        # client -> multiple endpoints
        paste_icon(img, "openapiinitiative.svg", (SAFE_X + 20, 560), 96)
        draw = ImageDraw.Draw(img)
        f = font(30, 800)
        draw.text((SAFE_X + 140, 590), "resources = URLs", font=f, fill=WHITE)

        endpoints = [
            (0.3, "GET", "/users/1", REST_GREEN),
            (1.6, "GET", "/users/1/posts", ACCENT),
            (3.2, "GET", "/posts/42/comments", PURPLE),
        ]
        yy = 720
        for start, method, path, col in endpoints:
            endpoint_card(
                draw,
                90,
                yy,
                W - 180,
                110,
                method,
                path,
                col,
                progress=max(0, min(1, (local_t - start) / 0.4)),
            )
            yy += 140

        if local_t > 5.0:
            chip(draw, "fixed endpoints", W // 2, H - SAFE_BOTTOM - 90, REST_GREEN, min(1, (local_t - 5.0) / 0.3))

    elif scene == "gql_what":
        draw_badge(draw, "GraphQL")
        sparse_term(draw, "ONE QUERY", y=SAFE_TOP + 110, color=GQL_PINK)
        paste_icon(img, "graphql.svg", (SAFE_X + 20, 560), 96)
        draw = ImageDraw.Draw(img)
        f = font(30, 800)
        draw.text((SAFE_X + 140, 590), "one endpoint  ·  ask for fields", font=f, fill=WHITE)

        # left: POST /graphql
        endpoint_card(
            draw, 90, 700, W - 180, 100, "POST", "/graphql", GQL_PINK, progress=min(1, local_t / 0.35)
        )
        # query card
        fields = [("id", True), ("name", True), ("email", True), ("posts { title }", True)]
        gql_query_card(
            draw,
            90,
            840,
            W - 180,
            420,
            fields,
            progress=max(0, min(1, (local_t - 0.8) / 0.5)),
            highlight="exact",
        )
        if local_t > 3.5:
            chip(draw, "exact fields only", W // 2, H - SAFE_BOTTOM - 90, GREEN, min(1, (local_t - 3.5) / 0.3))

    elif scene == "overfetch":
        draw_badge(draw, "TRADEOFF")
        # split: overfetch then underfetch
        if local_t < 3.4:
            sparse_term(draw, "OVERFETCH", y=SAFE_TOP + 110, color=RED)
            # REST returns too much
            endpoint_card(draw, 90, 580, W - 180, 100, "GET", "/users/1", ORANGE, progress=min(1, local_t / 0.3))
            fields = [
                ("id", True),
                ("name", True),
                ("email", False),
                ("address", False),
                ("createdAt", False),
            ]
            rest_response_blob(
                draw,
                90,
                720,
                W - 180,
                360,
                fields,
                progress=max(0, min(1, (local_t - 0.6) / 0.4)),
                mode="over",
            )
            if local_t > 2.0:
                chip(draw, "fields you never use", W // 2, H - SAFE_BOTTOM - 90, RED, min(1, (local_t - 2.0) / 0.3))
        else:
            sparse_term(draw, "UNDERFETCH", y=SAFE_TOP + 110, color=ORANGE)
            # need another round trip
            lt = local_t - 3.4
            endpoint_card(draw, 90, 600, W - 180, 100, "GET", "/users/1", ACCENT, progress=min(1, lt / 0.3))
            endpoint_card(
                draw, 90, 740, W - 180, 100, "GET", "/users/1/posts", PURPLE, progress=max(0, min(1, (lt - 0.8) / 0.35))
            )
            # arrow between
            if lt > 0.5:
                draw_arrow(draw, W // 2, 710, W // 2, 730, color=ORANGE, width=5)
            if lt > 1.5:
                chip(draw, "extra round trips", W // 2, 980, ORANGE, min(1, (lt - 1.5) / 0.3))
            # missing field hint
            if lt > 2.0:
                rr(draw, [90, 1100, W - 90, 1280], r=20, fill=CARD, outline=ORANGE, width=3)
                f1 = font(32, 800)
                lab = "need posts?  →  another call"
                tw, _ = ts(draw, lab, f1)
                draw.text(((W - tw) // 2, 1160), lab, font=f1, fill=ORANGE)

    elif scene == "caching":
        draw_badge(draw, "TRADEOFF")
        # GraphQL wins shape, REST wins cache/tooling
        if local_t < 2.8:
            sparse_term(draw, "SHAPE WINS", y=SAFE_TOP + 110, color=GQL_PINK)
            fields = [("id", True), ("name", True), ("posts { title }", True)]
            gql_query_card(
                draw, 90, 620, W - 180, 380, fields, progress=min(1, local_t / 0.4), highlight="exact"
            )
            chip(draw, "GraphQL nails the shape", W // 2, H - SAFE_BOTTOM - 90, GQL_PINK, min(1, max(0, local_t - 1.2) / 0.3))
        else:
            sparse_term(draw, "CACHING", y=SAFE_TOP + 110, color=ACCENT)
            lt = local_t - 2.8
            # three benefit cards for REST
            cards = [
                ("HTTP caching", "CDN · ETag · Cache-Control", ACCENT),
                ("Mature tooling", "OpenAPI · gateways · monitors", REST_GREEN),
                ("Predictable URLs", "easy to cache & debug", GOLD),
            ]
            yy = 620
            for i, (a, b, col) in enumerate(cards):
                cp = ease_out(max(0, min(1, (lt - i * 0.45) / 0.35)))
                if cp <= 0:
                    continue
                oy = int((1 - cp) * 30)
                rr(draw, [90, yy + oy, W - 90, yy + oy + 150], r=22, fill=CARD, outline=col, width=3)
                f1 = font(40, 800)
                f2 = font(26, 600)
                tw1, _ = ts(draw, a, f1)
                tw2, _ = ts(draw, b, f2)
                draw.text(((W - tw1) // 2, yy + oy + 32), a, font=f1, fill=WHITE)
                draw.text(((W - tw2) // 2, yy + oy + 90), b, font=f2, fill=col)
                yy += 170

    elif scene == "takeaway":
        draw_badge(draw, "TAKEAWAY")
        sparse_term(draw, "FLEXIBLE vs CACHED", y=SAFE_TOP + 110, color=ACCENT)
        cards = [
            ("Flexible queries", "GraphQL when shapes vary", GQL_PINK),
            ("Predictable caching", "REST when URLs are stable", REST_GREEN),
            ("Choose for clients", "constraints > hype", GOLD),
        ]
        yy = 680
        for i, (a, b, col) in enumerate(cards):
            cp = ease_out(max(0, min(1, (local_t - i * 0.35) / 0.35)))
            if cp <= 0:
                continue
            oy = int((1 - cp) * 36)
            rr(draw, [90, yy + oy, W - 90, yy + oy + 170], r=24, fill=CARD, outline=col, width=3)
            f1 = font(40, 800)
            f2 = font(28, 600)
            tw1, _ = ts(draw, a, f1)
            tw2, _ = ts(draw, b, f2)
            draw.text(((W - tw1) // 2, yy + oy + 40), a, font=f1, fill=WHITE)
            draw.text(((W - tw2) // 2, yy + oy + 100), b, font=f2, fill=col)
            yy += 190

    elif scene == "cta":
        draw_badge(draw, "API")
        p = ease_out(min(1, local_t / 0.4))
        oy = int((1 - p) * 40)
        rr(draw, [90, 780 + oy, W - 90, 1180 + oy], r=28, fill=CARD, outline=ACCENT, width=3)
        f1 = font(44, 800)
        f2 = font(52, 800)
        a = "Follow for more"
        b = "API deep-dives"
        tw, _ = ts(draw, a, f1)
        draw.text(((W - tw) // 2, 860 + oy), a, font=f1, fill=WHITE)
        tw, _ = ts(draw, b, f2)
        draw.text(((W - tw) // 2, 960 + oy), b, font=f2, fill=ACCENT)
        f3 = font(36, 600)
        hndl = "@bytecodemedia"
        tw, _ = ts(draw, hndl, f3)
        draw.text(((W - tw) // 2, 1080 + oy), hndl, font=f3, fill=SOFT)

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
    """Navy #0B1220 + cyan accent, huge REST vs GraphQL, real SVGs. Never frame grab."""
    OUT.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, BG[0] + a // 6), min(255, BG[1] + a // 4), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=CARD, outline=ACCENT, width=3)

    # Dual icons: OpenAPI (REST) + GraphQL
    sz = 220
    gap = 80
    total = sz * 2 + gap
    x0 = (W - total) // 2
    iy = SAFE_TOP + 140
    paste_icon(img, "openapiinitiative.svg", (x0, iy), sz)
    paste_icon(img, "graphql.svg", (x0 + sz + gap, iy), sz)
    draw = ImageDraw.Draw(img)
    # VS chip between icons
    fvs = font(28, 800)
    vs = "VS"
    tw, th = ts(draw, vs, fvs)
    vcx = x0 + sz + gap // 2
    vcy = iy + sz // 2
    rr(draw, [vcx - tw // 2 - 16, vcy - th // 2 - 10, vcx + tw // 2 + 16, vcy + th // 2 + 10], r=12, fill=BG, outline=ACCENT, width=2)
    draw.text((vcx - tw // 2, vcy - th // 2), vs, font=fvs, fill=ACCENT)

    # Huge title
    lines = [("REST vs", WHITE, 88), ("GraphQL", ACCENT, 110)]
    y = SAFE_TOP + 420
    for text, col, szf in lines:
        f = font(szf, 800)
        # shrink to fit
        while szf >= 56:
            f = font(szf, 800)
            tw, th = ts(draw, text, f)
            if tw <= W - SAFE_X * 2 - 60:
                break
            szf -= 4
        tw, th = ts(draw, text, f)
        draw.text(((W - tw) // 2, y), text, font=f, fill=col)
        y += th + 10

    sub = "Real API tradeoffs"
    f_sub = font(40, 600)
    tw, th = ts(draw, sub, f_sub)
    draw.text(((W - tw) // 2, y + 40), sub, font=f_sub, fill=ACCENT)

    fh = font(28, 600)
    handle = "@bytecodemedia"
    tw, _ = ts(draw, handle, fh)
    draw.text(((W - tw) // 2, H - SAFE_BOTTOM + 50), handle, font=fh, fill=DIM)

    path = OUT / "cover.png"
    img.save(path, "PNG", optimize=True)
    img.save(OUT / "REST-VS-GRAPHQL-cover.png", "PNG", optimize=True)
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
    named = OUT / "REST-VS-GRAPHQL.mp4"
    subprocess.check_call(["cp", "-f", str(out_mp4), str(named)])
    print("wrote", out_mp4, "and", named)
    return out_mp4


def write_caption():
    text = (
        "REST vs GraphQL — the real tradeoffs (not the myth).\n"
        "\n"
        "REST maps resources to URLs — fixed endpoints like GET /users/1.\n"
        "GraphQL uses one endpoint — the client asks for exact fields in a query.\n"
        "\n"
        "REST often overfetches or underfetches (extra round trips, or unused fields).\n"
        "GraphQL nails the response shape — but HTTP caching and tooling stay simpler with REST.\n"
        "\n"
        "Flexible queries vs predictable caching. Choose for your clients.\n"
        "\n"
        "Follow @bytecodemedia for more API deep-dives.\n"
        "\n"
        "#api #graphql #restapi #backend #softwareengineer\n"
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
        OUT / "REST-VS-GRAPHQL.mp4",
        OUT / "REST-VS-GRAPHQL-cover.png",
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
    print("SPARSE_TERMS=KILLED REST?,REAL TRADEOFFS,REST URLS,ONE QUERY,OVERFETCH,UNDERFETCH,SHAPE WINS,CACHING,FLEXIBLE vs CACHED")
