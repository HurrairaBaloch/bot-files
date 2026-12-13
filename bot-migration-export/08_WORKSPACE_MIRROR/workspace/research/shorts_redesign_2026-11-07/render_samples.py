#!/usr/bin/env python3
"""Render 5 distinct ByteCode Short format samples (1080x1920) plus a contact sheet."""
from __future__ import annotations

import math
import os
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ROOT = Path("/workspace/research/shorts_redesign_2026-11-07")
SAMPLES = ROOT / "samples"
OURS = ROOT / "ours"
CXB = ROOT / "cxb"
FS = ROOT / "fireship"
BBG = ROOT / "bytebytego"
W, H = 1080, 1920
SAFE = (40, 285, 940, 1635)  # x0,y0,x1,y1

INTER = "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"
JB = "/usr/share/fonts/truetype/sand-box/google/JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"
MARKER = "/usr/share/fonts/truetype/sand-box/google/Permanent Marker/PermanentMarker-Regular.ttf"
HAND = "/usr/share/fonts/truetype/sand-box/google/Architects Daughter/ArchitectsDaughter-Regular.ttf"
KALAM = "/usr/share/fonts/truetype/sand-box/google/Kalam/Kalam-Bold.ttf"
KALAM_R = "/usr/share/fonts/truetype/sand-box/google/Kalam/Kalam-Regular.ttf"


def inter(size: int, weight: int = 400) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(INTER, size)
    opsz = 14 if size < 40 else (20 if size < 72 else 32)
    f.set_variation_by_axes([opsz, weight])
    return f


def jb(size: int, weight: int = 400) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(JB, size)
    f.set_variation_by_axes([weight])
    return f


def font_path(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def rr(draw: ImageDraw.ImageDraw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def text_w(draw, text, font) -> float:
    return draw.textlength(text, font=font)


def draw_centered(draw, y, text, font, fill, x0=SAFE[0], x1=SAFE[2]):
    w = text_w(draw, text, font)
    x = x0 + (x1 - x0 - w) / 2
    draw.text((x, y), text, font=font, fill=fill)
    return x, y, w


def paper_texture(base_rgb, grain=14) -> Image.Image:
    img = Image.new("RGB", (W, H), base_rgb)
    arr = np.asarray(img).astype(np.int16)
    rng = np.random.default_rng(7)
    noise = rng.integers(-grain, grain + 1, size=arr.shape, dtype=np.int16)
    # slightly stronger grain on a vignette-ish radial? keep even
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB")


def subtle_vignette(img: Image.Image, strength=0.28) -> Image.Image:
    arr = np.asarray(img).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    cx, cy = W / 2, H / 2
    r = np.sqrt(((xx - cx) / (W * 0.72)) ** 2 + ((cy - yy) / (H * 0.72)) ** 2)
    factor = 1.0 - strength * np.clip(r - 0.45, 0, 1) ** 1.4
    arr *= factor[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def sketchy_line(draw, p1, p2, color, width, rng, wobble=4, strokes=3):
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy) or 1
    px, py = -dy / length, dx / length
    n = max(8, int(length / 18))
    for s in range(strokes):
        pts = []
        for i in range(n + 1):
            t = i / n
            x = x1 + dx * t + rng.uniform(-wobble, wobble) * 0.4
            y = y1 + dy * t + rng.uniform(-wobble, wobble) * 0.4
            off = rng.uniform(-wobble, wobble)
            pts.append((x + px * off, y + py * off))
        draw.line(pts, fill=color, width=width + (0 if s == 0 else -1), joint="curve")


def sketchy_ellipse(draw, box, color, width, rng, wobble=3):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    pts = []
    steps = 56
    for i in range(steps + 1):
        a = 2 * math.pi * i / steps
        jx = rng.uniform(-wobble, wobble)
        jy = rng.uniform(-wobble, wobble)
        pts.append((cx + rx * math.cos(a) + jx, cy + ry * math.sin(a) + jy))
    draw.line(pts, fill=color, width=width, joint="curve")


def strike_text(draw, xy, text, font, fill, strike):
    draw.text(xy, text, font=font, fill=fill)
    x, y = xy
    w = text_w(draw, text, font)
    bbox = font.getbbox(text)
    h = bbox[3] - bbox[1]
    mid = y + h * 0.55
    draw.line((x - 4, mid, x + w + 4, mid - 4), fill=strike, width=6)


# ---------------------------------------------------------------------------
# F1  Full-bleed code editor — CLAUDE.md
# ---------------------------------------------------------------------------
def render_editor() -> Image.Image:
    bg = (13, 17, 23)
    img = Image.new("RGB", (W, H), bg)
    img = subtle_vignette(img, 0.18)
    d = ImageDraw.Draw(img)

    # top caption
    cap = inter(56, 800)
    draw_centered(d, 300, "Every session starts", cap, (230, 237, 243))
    cap2 = inter(56, 800)
    # "blank" accent
    line = "with a blank context"
    # draw with colored word
    words = [("with a ", (230, 237, 243), cap2), ("blank", (255, 166, 87), cap2), (" context", (230, 237, 243), cap2)]
    total = sum(text_w(d, t, f) for t, _, f in words)
    x = 40 + (900 - total) / 2
    y = 368
    for t, c, f in words:
        d.text((x, y), t, font=f, fill=c)
        x += text_w(d, t, f)

    # editor chrome
    ex0, ey0, ex1, ey1 = 50, 460, 930, 1605
    # window shadow
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    rr(sd, (ex0 + 10, ey0 + 16, ex1 + 10, ey1 + 16), 18, fill=(0, 0, 0, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    img = Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB")
    d = ImageDraw.Draw(img)

    rr(d, (ex0, ey0, ex1, ey1), 18, fill=(22, 27, 34), outline=(48, 54, 61), width=2)

    # titlebar
    d.rectangle((ex0, ey0, ex1, ey0 + 78), fill=(22, 27, 34))
    # clip titlebar bottom rounded? just draw a separator
    # traffic lights
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((ex0 + 22 + i * 28, ey0 + 30, ex0 + 42 + i * 28, ey0 + 50), fill=col)

    # tabs
    tab_font = jb(26, 600)
    # CLAUDE.md active tab
    tx0 = ex0 + 130
    rr(d, (tx0, ey0 + 18, tx0 + 210, ey0 + 70), 10, fill=(13, 17, 23))
    d.text((tx0 + 22, ey0 + 32), "CLAUDE.md", font=tab_font, fill=(255, 166, 87))
    d.rectangle((tx0 + 16, ey0 + 66, tx0 + 194, ey0 + 70), fill=(255, 166, 87))
    d.text((tx0 + 230, ey0 + 32), "AGENTS.md", font=tab_font, fill=(139, 148, 158))
    d.text((ex1 - 148, ey0 + 32), "repo root", font=inter(22, 500), fill=(110, 118, 129))

    d.line((ex0, ey0 + 78, ex1, ey0 + 78), fill=(48, 54, 61), width=1)

    # code body
    lines = [
        (None, "", None),
        ("1", "# Project memory", "comment"),
        ("2", "", None),
        ("3", "- Package manager: pnpm", "text"),
        ("4", "- Run tests with: pnpm test", "text"),
        ("5", "- Never commit .env files", "text"),
        ("6", "", None),
        ("7", "## On every new session", "heading"),
        ("8", "The agent reads this file first.", "highlight"),
        ("9", "You do not re-explain the repo.", "text"),
    ]
    code_y = ey0 + 110
    ln_font = jb(28, 500)
    code_font = jb(32, 500)
    hi_font = jb(34, 650)
    head_font = jb(32, 700)
    comm_font = jb(32, 500)
    for num, text, kind in lines:
        y = code_y
        if kind == "highlight":
            d.rectangle((ex0 + 8, y - 10, ex1 - 8, y + 58), fill=(61, 38, 18))
            d.rectangle((ex0 + 8, y - 10, ex0 + 14, y + 58), fill=(255, 166, 87))
        if num:
            d.text((ex0 + 28, y + 8), num, font=ln_font, fill=(72, 79, 88))
        if text:
            if kind == "comment":
                d.text((ex0 + 88, y + 4), text, font=comm_font, fill=(110, 118, 129))
            elif kind == "heading":
                d.text((ex0 + 88, y + 4), text, font=head_font, fill=(121, 192, 255))
            elif kind == "highlight":
                d.text((ex0 + 88, y + 4), text, font=hi_font, fill=(255, 191, 128))
            else:
                # tint list dashes
                if text.startswith("- "):
                    d.text((ex0 + 88, y + 4), "-", font=code_font, fill=(126, 231, 135))
                    d.text((ex0 + 118, y + 4), text[2:], font=code_font, fill=(230, 237, 243))
                else:
                    d.text((ex0 + 88, y + 4), text, font=code_font, fill=(230, 237, 243))
        code_y += 72 if kind == "highlight" else 66

    # status bar
    d.rectangle((ex0, ey1 - 48, ex1, ey1), fill=(13, 17, 23))
    d.text((ex0 + 24, ey1 - 36), "Markdown   ·   UTF-8   ·   Claude Code reads this first", font=jb(20, 500), fill=(110, 118, 129))
    return img


# ---------------------------------------------------------------------------
# F2  Whiteboard / hand-drawn — Unix vs Linux lineage
# ---------------------------------------------------------------------------
def render_whiteboard() -> Image.Image:
    img = paper_texture((237, 226, 204), grain=10)
    # faint ruled lines
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(120, H, 52):
        d.line((0, y, W, y), fill=(190, 170, 140, 55), width=1)
    # tape at top corners
    d.polygon([(70, 70), (210, 55), (220, 115), (80, 128)], fill=(232, 214, 150, 230), outline=(196, 168, 90, 255))
    d.polygon([(860, 62), (1010, 78), (996, 136), (848, 118)], fill=(232, 214, 150, 230), outline=(196, 168, 90, 255))

    rng = random.Random(11)
    ink = (32, 42, 54)
    red = (184, 48, 42)
    teal = (16, 110, 108)
    navy = (28, 58, 120)

    title = font_path(MARKER, 62)
    # slightly rotated title via overlay
    title_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(title_layer)
    td.text((90, 300), "Linux is not free Unix", font=title, fill=ink + (255,))
    title_layer = title_layer.rotate(1.2, resample=Image.Resampling.BICUBIC, center=(540, 340))
    img = Image.alpha_composite(img.convert("RGBA"), title_layer)
    d = ImageDraw.Draw(img)

    # underline scribble
    sketchy_line(d, (100, 390), (820, 402), red, 5, rng, wobble=3, strokes=2)

    # nodes
    # top UNIX 1969
    unix_box = (340, 470, 740, 640)
    sketchy_ellipse(d, unix_box, navy, 6, rng, wobble=3)
    d.text((400, 492), "1969", font=font_path(MARKER, 36), fill=navy)
    d.text((390, 538), "UNIX  Bell Labs", font=font_path(KALAM, 40), fill=ink)

    # branches
    sketchy_line(d, (420, 640), (250, 760), navy, 5, rng, wobble=4)
    sketchy_line(d, (660, 640), (830, 760), teal, 5, rng, wobble=4)

    # left UNIX trademark
    left = (80, 760, 430, 980)
    sketchy_ellipse(d, left, navy, 5, rng, wobble=3)
    d.text((130, 790), "UNIX™", font=font_path(KALAM, 48), fill=navy)
    d.text((118, 850), "trademarked OS", font=font_path(HAND, 30), fill=ink)
    d.text((125, 895), "needs a license", font=font_path(HAND, 30), fill=ink)

    # right unix-like
    right = (620, 760, 930, 980)
    sketchy_ellipse(d, right, teal, 5, rng, wobble=3)
    d.text((668, 790), "Unix ideas", font=font_path(KALAM, 42), fill=teal)
    d.text((668, 850), "the design, not", font=font_path(HAND, 28), fill=ink)
    d.text((682, 895), "the trademark", font=font_path(HAND, 28), fill=ink)

    sketchy_line(d, (250, 980), (250, 1120), navy, 5, rng, wobble=3)
    sketchy_line(d, (830, 980), (830, 1120), teal, 5, rng, wobble=3)

    # macOS
    macos = (90, 1120, 430, 1300)
    sketchy_ellipse(d, macos, navy, 5, rng, wobble=3)
    d.text((155, 1155), "macOS", font=font_path(KALAM, 48), fill=navy)
    d.text((120, 1220), "certified UNIX", font=font_path(HAND, 30), fill=ink)

    # Linux
    linux = (620, 1120, 930, 1340)
    sketchy_ellipse(d, linux, teal, 6, rng, wobble=3)
    d.text((700, 1148), "Linux", font=font_path(KALAM, 50), fill=teal)
    d.text((678, 1210), "kernel · 1991", font=font_path(HAND, 30), fill=ink)
    d.text((668, 1260), "Linus Torvalds", font=font_path(HAND, 28), fill=ink)

    # red annotation
    d.text((560, 1370), "Unix-like,", font=font_path(MARKER, 42), fill=red)
    d.text((560, 1430), "not UNIX™", font=font_path(MARKER, 42), fill=red)
    sketchy_line(d, (740, 1340), (700, 1375), red, 4, rng, wobble=2, strokes=1)

    # footer note
    d.text((90, 1540), "Same commands. Different lineage.", font=font_path(KALAM_R, 34), fill=ink)
    return img.convert("RGB")


# ---------------------------------------------------------------------------
# F3  Terminal-first — SSH public-key login
# ---------------------------------------------------------------------------
def render_terminal() -> Image.Image:
    bg = (8, 12, 16)
    img = Image.new("RGB", (W, H), bg)
    img = subtle_vignette(img, 0.22)
    d = ImageDraw.Draw(img)

    draw_centered(d, 300, "How SSH logs you in", inter(52, 800), (236, 239, 244))
    sub = inter(36, 650)
    draw_centered(d, 368, "Your password never leaves the laptop", sub, (140, 150, 160))

    # terminal window
    ex0, ey0, ex1, ey1 = 50, 440, 930, 1120
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    rr(sd, (ex0 + 8, ey0 + 14, ex1 + 8, ey1 + 14), 16, fill=(0, 0, 0, 110))
    img = Image.alpha_composite(img.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(12))).convert("RGB")
    d = ImageDraw.Draw(img)
    rr(d, (ex0, ey0, ex1, ey1), 16, fill=(12, 18, 24), outline=(42, 54, 64), width=2)
    d.rectangle((ex0, ey0, ex1, ey0 + 56), fill=(20, 28, 36))
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((ex0 + 20 + i * 26, ey0 + 18, ex0 + 38 + i * 26, ey0 + 36), fill=col)
    d.text((ex0 + 320, ey0 + 16), "ada@laptop  —  ssh", font=jb(22, 500), fill=(130, 142, 154))

    term = [
        (("ada@laptop:~$ ", (88, 214, 141)), ("ssh ada@prod", (236, 239, 244))),
        (("debug1: Offering public key  ", (90, 102, 114)), ("id_ed25519", (232, 196, 104))),
        (("debug1: Server accepts key", (90, 102, 114)), ("", (0, 0, 0))),
        (("Authenticated via public key  ", (88, 214, 141)), ("ed25519", (232, 196, 104))),
        (("Welcome to prod", (168, 178, 188)), ("", (0, 0, 0))),
        (("ada@prod:~$ ", (88, 214, 141)), ("█", (88, 214, 141))),
    ]
    y = ey0 + 80
    for left, right in term:
        d.text((ex0 + 32, y), left[0], font=jb(28, 500), fill=left[1])
        lw = text_w(d, left[0], jb(28, 500))
        if right[0]:
            d.text((ex0 + 32 + lw, y), right[0], font=jb(28, 550), fill=right[1])
        y += 62

    d.text((ex0 + 32, ey0 + 500), "# private key never uploaded", font=jb(22, 500), fill=(90, 102, 114))
    d.text((ex0 + 32, ey0 + 538), "# server checks authorized_keys", font=jb(22, 500), fill=(90, 102, 114))

    # packet diagram
    d.text((60, 1165), "What actually crosses the network", font=inter(28, 650), fill=(140, 150, 160))

    # laptop box
    rr(d, (60, 1230, 300, 1470), 16, fill=(18, 28, 36), outline=(70, 190, 140), width=2)
    d.text((92, 1265), "LAPTOP", font=inter(24, 800), fill=(88, 214, 141))
    d.text((88, 1310), "private key", font=jb(22, 500), fill=(232, 196, 104))
    d.text((98, 1350), "stays here", font=jb(22, 500), fill=(168, 178, 188))
    d.text((110, 1405), "ada", font=inter(28, 700), fill=(236, 239, 244))

    # arrow + label
    d.polygon([(330, 1338), (470, 1338), (470, 1318), (530, 1350), (470, 1382), (470, 1362), (330, 1362)], fill=(232, 196, 104))
    d.text((318, 1268), "ed25519 signature", font=jb(20, 600), fill=(232, 196, 104))

    # struck password
    pf = jb(22, 500)
    strike_text(d, (348, 1400), "password", pf, (90, 102, 114), (232, 77, 77))

    # server box
    rr(d, (560, 1230, 920, 1470), 16, fill=(18, 28, 36), outline=(88, 166, 220), width=2)
    d.text((640, 1265), "PROD", font=inter(24, 800), fill=(121, 192, 255))
    d.text((600, 1310), "authorized_keys", font=jb(22, 500), fill=(121, 192, 255))
    d.text((628, 1350), "verifies it", font=jb(22, 500), fill=(168, 178, 188))
    d.text((655, 1405), "shell", font=inter(28, 700), fill=(236, 239, 244))

    draw_centered(d, 1525, "0 passwords sent", inter(48, 800), (88, 214, 141))
    return img


# ---------------------------------------------------------------------------
# F4  Split comparison — Unix | Linux
# ---------------------------------------------------------------------------
def render_split() -> Image.Image:
    img = Image.new("RGB", (W, H), (10, 12, 16))
    d = ImageDraw.Draw(img)
    mid = 540
    # left column UNIX
    d.rectangle((0, 0, mid, H), fill=(18, 28, 56))
    # right column Linux
    d.rectangle((mid, 0, W, H), fill=(14, 40, 32))
    # divider
    d.rectangle((mid - 3, 0, mid + 3, H), fill=(236, 230, 210))

    # spanning caption inside safe top
    # draw a dark translucent bar? keep column colors and put caption per side headers
    cap = inter(34, 700)
    draw_centered(d, 300, "Same commands.", cap, (236, 230, 210), 40, 520)
    draw_centered(d, 300, "Different lineage.", cap, (236, 230, 210), 560, 940)

    # huge years
    year_f = inter(128, 850)
    draw_centered(d, 370, "1969", year_f, (232, 196, 104), 40, 520)
    draw_centered(d, 370, "1991", year_f, (110, 231, 183), 560, 940)

    left_title = inter(56, 850)
    draw_centered(d, 530, "UNIX™", left_title, (246, 224, 160), 40, 520)
    draw_centered(d, 530, "Linux", left_title, (167, 243, 208), 560, 940)

    item_f = inter(30, 550)
    small = inter(24, 500)
    left_items = [
        ("Bell Labs", "Thompson & Ritchie"),
        ("UNIX is a trademark", "The Open Group"),
        ("A full OS family", "not just a kernel"),
        ("macOS", "certified UNIX"),
    ]
    right_items = [
        ("Linus Torvalds", "first kernel release"),
        ("A kernel", "not the whole OS"),
        ("GNU + Linux", "makes a distro"),
        ("Unix-like", "not called UNIX™"),
    ]

    def column_items(items, x0, x1, accent, card):
        y = 640
        for title, sub in items:
            rr(d, (x0 + 18, y, x1 - 18, y + 150), 16, fill=card)
            d.text((x0 + 40, y + 28), title, font=item_f, fill=accent)
            d.text((x0 + 40, y + 80), sub, font=small, fill=(200, 208, 216))
            y += 170

    column_items(left_items, 40, 520, (246, 224, 160), (28, 40, 74))
    column_items(right_items, 560, 940, (167, 243, 208), (20, 52, 42))

    # bottom takeaway
    d.rectangle((0, 1555, W, 1635), fill=(10, 12, 16))
    draw_centered(d, 1572, "Linux is not “free Unix”", inter(36, 750), (236, 230, 210))
    return img


# ---------------------------------------------------------------------------
# F5  Guess-the-output quiz — SSH
# ---------------------------------------------------------------------------
def render_quiz() -> Image.Image:
    bg = (11, 11, 16)
    img = Image.new("RGB", (W, H), bg)
    img = subtle_vignette(img, 0.2)
    d = ImageDraw.Draw(img)

    kicker = inter(26, 650)
    draw_centered(d, 300, "GUESS  ·  BEFORE IT ANSWERS", kicker, (232, 196, 104))

    draw_centered(d, 360, "You typed this", inter(40, 650), (168, 178, 188))

    # command block — full width, not a cute icon card
    rr(d, (60, 430, 920, 580), 18, fill=(20, 24, 32), outline=(232, 196, 104), width=3)
    d.text((100, 478), "$  ssh ada@prod", font=jb(44, 600), fill=(236, 239, 244))

    draw_centered(d, 630, "Public-key login.", inter(44, 750), (236, 239, 244))
    # two-line question
    q = inter(44, 800)
    draw_centered(d, 690, "What crosses", q, (236, 239, 244))
    words = [("the ", (236, 239, 244)), ("network", (255, 166, 87)), ("?", (236, 239, 244))]
    total = sum(text_w(d, t, q) for t, _ in words)
    x = 40 + (900 - total) / 2
    for t, c in words:
        d.text((x, 750), t, font=q, fill=c)
        x += text_w(d, t, q)

    # two answer bars — equal visual weight, no reveal (curiosity hook)
    rr(d, (60, 900, 920, 1120), 22, fill=(36, 48, 92), outline=(130, 160, 230), width=3)
    d.ellipse((100, 970, 190, 1060), fill=(130, 160, 230))
    d.text((128, 988), "A", font=inter(44, 850), fill=(12, 14, 24))
    d.text((230, 948), "Your password", font=inter(44, 750), fill=(236, 239, 244))
    d.text((230, 1018), "sent to the server", font=inter(28, 500), fill=(176, 188, 214))

    rr(d, (60, 1160, 920, 1380), 22, fill=(28, 64, 48), outline=(110, 210, 160), width=3)
    d.ellipse((100, 1230, 190, 1320), fill=(110, 210, 160))
    d.text((130, 1248), "B", font=inter(44, 850), fill=(12, 14, 24))
    d.text((230, 1208), "A signature", font=inter(44, 750), fill=(236, 239, 244))
    d.text((230, 1278), "proving you hold the key", font=inter(28, 500), fill=(176, 210, 192))

    draw_centered(d, 1460, "Pick one before it answers.", inter(32, 600), (140, 150, 160))
    draw_centered(d, 1525, "Only one is on the wire.", inter(32, 600), (232, 196, 104))
    return img


def save(img: Image.Image, name: str) -> Path:
    SAMPLES.mkdir(parents=True, exist_ok=True)
    path = SAMPLES / name
    img.save(path, "PNG", optimize=True)
    # also write a 180px-wide feed preview
    preview = img.resize((180, 320), Image.Resampling.LANCZOS)
    preview.save(SAMPLES / f"feed_{name}", "PNG")
    print(f"wrote {path} {img.size}")
    return path


def labeled_thumb(img: Image.Image, label: str, w=300, h=533) -> Image.Image:
    thumb = img.resize((w, h), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (w, h + 70), (16, 16, 20))
    canvas.paste(thumb, (0, 0))
    d = ImageDraw.Draw(canvas)
    # wrap label
    f = inter(16, 650)
    d.text((8, h + 12), label, font=f, fill=(230, 230, 230))
    return canvas


def load_rgb(path: Path) -> Image.Image:
    return Image.open(path).convert("RGB")


def build_contact_sheet(sample_paths):
    # row 1: 5 samples, row 2: 5 CXB refs, row 3: Fireship + ByteByteGo
    cell_w, cell_h = 300, 533
    pad = 16
    label_h = 72
    cols = 5
    rows = 3
    header_h = 140
    width = pad + cols * (cell_w + pad)
    height = header_h + rows * (cell_h + label_h + pad) + pad
    sheet = Image.new("RGB", (width, height), (16, 16, 20))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 28), "ByteCode Shorts redesign  ·  7 Nov 2026", font=inter(36, 800), fill=(236, 239, 244))
    d.text((pad, 80), "Top: 5 new format samples     Middle: Cloud X Berry refs     Bottom: Fireship + ByteByteGo", font=inter(20, 500), fill=(160, 168, 176))

    samples = [
        (sample_paths[0], "F1  Editor  ·  CLAUDE.md"),
        (sample_paths[1], "F2  Whiteboard  ·  Unix vs Linux"),
        (sample_paths[2], "F3  Terminal  ·  SSH key login"),
        (sample_paths[3], "F4  Split  ·  Unix | Linux"),
        (sample_paths[4], "F5  Quiz  ·  What’s on the wire?"),
    ]
    cxb = [
        (CXB / "z2_aK2T5eng_t4.jpg", "CXB  How GIT works  ·  43k"),
        (CXB / "RHZZKfprsdk_t4.jpg", "CXB  Agentic harness  ·  list"),
        (CXB / "l9c2z745LL0_t12.jpg", "CXB  API auth  ·  timeline"),
        (CXB / "NTTiQPWZyGo_t8.jpg", "CXB  Jev  ·  live dashboard"),
        (CXB / "iElvUqfqjAw_t8.jpg", "CXB  The AI Race  ·  chart"),
    ]
    others = [
        (FS / "ZRjmGq1gAEQ_t10.jpg", "Fireship  guess A vs B code"),
        (FS / "U_QNznf2FZA_t5.jpg", "Fireship  stacked format names"),
        (FS / "U_QNznf2FZA_t10.jpg", "Fireship  raster = the concept"),
        (BBG / "S4tLX3kq4Ik_t0.jpg", "ByteByteGo  Netflix stack"),
        (BBG / "551lh10g_go_t0.jpg", "ByteByteGo  ship-to-prod map"),
    ]

    def paste_row(items, row):
        y = header_h + row * (cell_h + label_h + pad)
        for i, (path, label) in enumerate(items):
            x = pad + i * (cell_w + pad)
            im = load_rgb(path)
            th = im.resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            sheet.paste(th, (x, y))
            # label
            d.text((x + 4, y + cell_h + 10), label, font=inter(16, 650), fill=(220, 224, 230))

    paste_row(samples, 0)
    paste_row(cxb, 1)
    paste_row(others, 2)

    out = ROOT / "CONTACT_SHEET.png"
    sheet.save(out, "PNG", optimize=True)
    print(f"wrote {out} {sheet.size}")

    # also a feed-size strip of our 5 samples so we can judge thumbnails
    strip_w = 180 * 5 + 16 * 6
    strip = Image.new("RGB", (strip_w, 320 + 80), (16, 16, 20))
    sd = ImageDraw.Draw(strip)
    sd.text((16, 12), "Feed size (~180px wide) — would you tap these?", font=inter(22, 700), fill=(236, 239, 244))
    for i, p in enumerate(sample_paths):
        im = load_rgb(p).resize((180, 320), Image.Resampling.LANCZOS)
        strip.paste(im, (16 + i * (180 + 16), 56))
    strip_path = ROOT / "FEED_PREVIEWS.png"
    strip.save(strip_path, "PNG")
    print(f"wrote {strip_path} {strip.size}")
    return out


def main():
    SAMPLES.mkdir(parents=True, exist_ok=True)
    OURS.mkdir(parents=True, exist_ok=True)
    paths = [
        save(render_editor(), "01_editor_claude_md.png"),
        save(render_whiteboard(), "02_whiteboard_unix_linux.png"),
        save(render_terminal(), "03_terminal_ssh.png"),
        save(render_split(), "04_split_unix_linux.png"),
        save(render_quiz(), "05_quiz_ssh_wire.png"),
    ]
    build_contact_sheet(paths)


if __name__ == "__main__":
    main()
