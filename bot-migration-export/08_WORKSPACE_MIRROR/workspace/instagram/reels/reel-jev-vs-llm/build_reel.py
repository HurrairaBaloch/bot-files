#!/usr/bin/env python3
"""Jev vs LLM — EXTRA reel (outside calendar) — @bytecodemedia, 2026-09-25.
Sparse purposeful titles only (no karaoke). AndrewNeural -4%. Theme plum_lilac (pick_next_theme committed).
Facts sourced: typesafe.ai launch post (Sep 15 2026), BusinessWire, The Decoder, The Register.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
from io import BytesIO
from multiprocessing import Pool
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, "/workspace/instagram/pipeline")
from palettes import get_theme, theme_constants  # noqa: E402
from thumbnail import make_cover  # noqa: E402

ROOT = Path("/workspace/instagram/reels/reel-jev-vs-llm")
FRAMES = ROOT / "frames"
OUT = ROOT / "out"
AUDIO_RAW = ROOT / "audio/voice.mp3"
AUDIO_PAD = ROOT / "audio/voice_pad.mp3"
ASSETS = ROOT / "assets"

W, H = 1080, 1920
FPS = 30
SAFE_TOP = 320
SAFE_BOTTOM = 420
SAFE_X = 80

THEME = get_theme("plum_lilac")
_TC = theme_constants(THEME)
THEME_ID = _TC["THEME_ID"]
BG = _TC["BG"]
CARD = _TC["CARD"]
ACCENT = _TC["ACCENT"]
MUTED = _TC["MUTED"]
WHITE = _TC["WHITE"]
ACCENT_HEX = _TC["ACCENT_HEX"]

GOLD = (255, 196, 90)
SOFT = tuple(min(255, c + 30) for c in ACCENT)
GREEN = (80, 220, 160)
RED = (255, 120, 120)
CYAN = (90, 205, 235)
LLM_C = CYAN      # LLM colour
JEV_C = ACCENT    # Jev colour (theme lilac)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
MONTE = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-ExtraBold.ttf")
MONTE_B = str(FONT_DIR / "Montserrat Alternates/MontserratAlternates-Bold.ttf")
BARLOW = str(FONT_DIR / "Barlow/Barlow-Bold.ttf")
BARLOW_SB = str(FONT_DIR / "Barlow/Barlow-SemiBold.ttf")

LEAD = 0.40
LOGO_DUR = 1.20

# Voice-relative scene boundaries (edge-tts VTT + faster-whisper word times)
T_NAME = 4.036
T_LEARN = 6.158
T_LLM = 9.479
T_JEV = 19.153
T_HOW = 30.598
T_WHEN = 42.382
T_TAKE = 52.122
T_CTA = 58.450


def rgb_hex(c):
    return "#%02X%02X%02X" % c


def font(size: int, weight: int = 700):
    path = MONTE if weight >= 800 else (MONTE_B if weight >= 700 else (BARLOW if weight >= 600 else BARLOW_SB))
    return ImageFont.truetype(path, size=size)


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def prog(local_t, start, dur=0.35):
    return ease_out((local_t - start) / dur)


def ts(draw, text, f):
    bb = draw.textbbox((0, 0), text, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def rr(draw, xy, r, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def ctext(draw, text, y, f, fill):
    tw, th = ts(draw, text, f)
    draw.text(((W - tw) // 2, y), text, font=f, fill=fill)
    return th


def draw_bg(img: Image.Image, t: float = 0.0):
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, H], fill=BG)
    for i in range(200):
        a = int(18 * (1 - i / 200))
        c = (min(255, BG[0] + a // 4), min(255, BG[1] + a // 6), min(255, BG[2] + a))
        draw.line([(0, i), (W, i)], fill=c)
    drift = int((t * 18) % 90)
    dot = tuple(min(255, c + 14) for c in BG)
    for gx in range(80 - drift, W, 90):
        for gy in range(SAFE_TOP + 40, H - SAFE_BOTTOM, 90):
            draw.point((gx, gy), fill=dot)


def draw_badge(draw, label="NEW AI MODEL · JEV vs LLM"):
    f = font(26, 700)
    tw, th = ts(draw, label, f)
    x, y = SAFE_X, SAFE_TOP
    rr(draw, [x, y, x + tw + 44, y + th + 24], r=16, fill=CARD, outline=ACCENT, width=2)
    draw.text((x + 22, y + 10), label, font=f, fill=ACCENT)


def sparse_term(draw, term: str, y: int | None = None, color=None):
    color = color or ACCENT
    size = 42 if len(term) > 18 else (48 if len(term) > 14 else (52 if len(term) > 12 else 58))
    f = font(size, 800)
    tw, th = ts(draw, term, f)
    yy = y if y is not None else (H - SAFE_BOTTOM - 110)
    x0 = (W - tw) // 2 - 30
    rr(draw, [x0, yy - 14, x0 + tw + 60, yy + th + 28], r=22, fill=CARD, outline=color, width=2)
    draw.text(((W - tw) // 2, yy), term, font=f, fill=color)


_ICON_CACHE: dict = {}


def icon(name: str, size: int, color) -> Image.Image:
    key = (name, size, color)
    if key not in _ICON_CACHE:
        raw = (ASSETS / f"{name}.svg").read_text(encoding="utf-8")
        raw = raw.replace("currentColor", rgb_hex(color))
        png = cairosvg.svg2png(bytestring=raw.encode(), output_width=size, output_height=size)
        _ICON_CACHE[key] = Image.open(BytesIO(png)).convert("RGBA")
    return _ICON_CACHE[key]


def paste_icon(img, name, xy, size, color, alpha=1.0):
    im = icon(name, size, color)
    if alpha < 0.99:
        im = im.copy()
        im.putalpha(im.split()[-1].point(lambda p: int(p * max(0.0, alpha))))
    img.paste(im, xy, im)


def chip(draw, text, cx, cy, color, progress=1.0, size=26):
    p = ease_out(progress)
    if p <= 0:
        return
    f = font(size, 700)
    tw, th = ts(draw, text, f)
    oy = int((1 - p) * 20)
    rr(draw, [cx - tw // 2 - 22, cy - 12 + oy, cx + tw // 2 + 22, cy + th + 12 + oy], r=14, fill=CARD, outline=color, width=2)
    draw.text((cx - tw // 2, cy + oy), text, font=f, fill=color)


def arrow(draw, x1, y1, x2, y2, color, width=5):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
    if x2 > x1 and y1 == y2:
        draw.polygon([(x2, y2 - 16), (x2 + 26, y2), (x2, y2 + 16)], fill=color)
    elif y2 > y1 and x1 == x2:
        draw.polygon([(x2 - 16, y2), (x2, y2 + 26), (x2 + 16, y2)], fill=color)


def scene_at(t: float, voice_end: float) -> str:
    v = t - LEAD
    if v < T_NAME:
        return "hook"
    if v < T_LEARN:
        return "name"
    if v < T_LLM:
        return "learn"
    if v < T_JEV:
        return "llm"
    if v < T_HOW:
        return "jev"
    if v < T_WHEN:
        return "how"
    if v < T_TAKE:
        return "when"
    if v < T_CTA:
        return "takeaway"
    if v < voice_end - 0.05:
        return "cta"
    return "logo"


# ---------------- scenes ----------------

def s_hook(img, draw, lt, v):
    draw_badge(draw)
    sparse_term(draw, "NO TEXT OUTPUT?", y=SAFE_TOP + 110, color=RED)
    p = prog(lt, 0.0, 0.3)
    oy = int((1 - p) * 30)
    paste_icon(img, "message-square-text", ((W - 150) // 2, 540 + oy), 150, LLM_C, alpha=p)
    draw = ImageDraw.Draw(img)
    if v > 1.4:  # "can't"
        q = prog(v, 1.4, 0.25)
        x1, y1, x2, y2 = W // 2 - 95, 530, W // 2 + 95, 710
        xe = int(x1 + (x2 - x1) * q)
        ye = int(y1 + (y2 - y1) * q)
        draw.line([(x1, y1), (xe, ye)], fill=RED, width=12)
    y = 760 + oy
    for text, col, sz in (("A new AI model", WHITE, 50), ("that can't write", WHITE, 50), ("a sentence", RED, 60)):
        y += ctext(draw, text, y, font(sz, 800), col) + 18
    if v > 3.0:  # "On purpose"
        chip(draw, "ON PURPOSE", W // 2, 1120, GOLD, (v - 3.0) / 0.25, size=34)


def s_name(img, draw, lt, v):
    draw_badge(draw)
    sparse_term(draw, "JEV vs LLM", y=SAFE_TOP + 110, color=ACCENT)
    cards = [(70, "LLM", "writes text", LLM_C, "message-square-text", 0.0),
             (W // 2 + 20, "JEV", "makes decisions", JEV_C, "split", 0.35)]
    for x0, lab, sub, col, ic, st in cards:
        p = prog(lt, st)
        if p <= 0:
            continue
        oy = int((1 - p) * 26)
        rr(draw, [x0, 560 + oy, x0 + 430, 980 + oy], r=26, fill=CARD, outline=col, width=3)
        paste_icon(img, ic, (x0 + 155, 600 + oy), 120, col, alpha=p)
        draw = ImageDraw.Draw(img)
        f1, f2 = font(60, 800), font(32, 600)
        tw, _ = ts(draw, lab, f1)
        draw.text((x0 + (430 - tw) // 2, 750 + oy), lab, font=f1, fill=col)
        tw, _ = ts(draw, sub, f2)
        draw.text((x0 + (430 - tw) // 2, 850 + oy), sub, font=f2, fill=WHITE)
    f = font(44, 800)
    tw, _ = ts(draw, "vs", f)
    draw.text(((W - tw) // 2, 740), "vs", font=f, fill=GOLD)
    chip(draw, "TypeSafe AI · launched Sep 15, 2026", W // 2, 1070, MUTED, (lt - 0.8) / 0.3)


def s_learn(img, draw, lt, v):
    draw_badge(draw)
    sparse_term(draw, "YOU'LL LEARN", y=SAFE_TOP + 110, color=ACCENT)
    items = [(0.0, "LLM", "what it does", LLM_C), (0.45, "JEV", "what's different", JEV_C), (1.9, "WHEN", "use which", GOLD)]
    yy = 560
    for st, lab, sub, col in items:
        p = prog(lt, st)
        if p <= 0:
            continue
        oy = int((1 - p) * 22)
        rr(draw, [90, yy + oy, W - 90, yy + oy + 160], r=22, fill=CARD, outline=col, width=3)
        draw.text((130, yy + oy + 45), lab, font=font(50, 800), fill=col)
        f2 = font(34, 600)
        tw, _ = ts(draw, sub, f2)
        draw.text((W - 130 - tw, yy + oy + 60), sub, font=f2, fill=WHITE)
        yy += 190


def s_llm(img, draw, lt, v):
    draw_badge(draw)
    sparse_term(draw, "WHAT AN LLM DOES", y=SAFE_TOP + 110, color=LLM_C)
    p = prog(lt, 0.0)
    oy = int((1 - p) * 24)
    paste_icon(img, "message-square-text", (110, 540 + oy), 90, LLM_C, alpha=p)
    draw = ImageDraw.Draw(img)
    draw.text((230, 548 + oy), "LLM", font=font(46, 800), fill=LLM_C)
    draw.text((230, 604 + oy), "e.g. ChatGPT", font=font(28, 600), fill=MUTED)
    # tokens appear one at a time (starts at "writes" v=12.28)
    tokens = ["The", "ticket", "is", "about", "a", "refund", "..."]
    t0 = 12.28
    x, y = 110, 720
    f = font(34, 700)
    for i, tok in enumerate(tokens):
        st = t0 + i * 0.28
        if v < st:
            break
        q = ease_out((v - st) / 0.2)
        tw, th = ts(draw, tok, f)
        if x + tw + 44 > W - 90:
            x, y = 110, y + 90
        rr(draw, [x, y + int((1 - q) * 14), x + tw + 36, y + 66 + int((1 - q) * 14)], r=14, fill=CARD, outline=LLM_C, width=2)
        draw.text((x + 18, y + 14 + int((1 - q) * 14)), tok, font=f, fill=WHITE)
        x += tw + 56
    if v > 12.9:
        chip(draw, "ONE TOKEN AT A TIME", W // 2, 920, LLM_C, (v - 12.9) / 0.3)
    if v > 14.78:  # "Great for chat and code"
        chip(draw, "GREAT FOR CHAT", W // 2 - 190, 1030, GREEN, (v - 14.78) / 0.3, size=28)
        chip(draw, "+ CODE", W // 2 + 200, 1030, GREEN, (v - 15.3) / 0.3, size=28)
    if v > 16.54:  # "But the answer is a string..."
        q = prog(v, 16.54)
        oy2 = int((1 - q) * 20)
        rr(draw, [110, 1110 + oy2, W - 110, 1270 + oy2], r=22, fill=CARD, outline=GOLD, width=3)
        paste_icon(img, "circle-help", (150, 1145 + oy2), 90, GOLD, alpha=q)
        draw = ImageDraw.Draw(img)
        draw.text((270, 1135 + oy2), "output = a string", font=font(38, 800), fill=WHITE)
        draw.text((270, 1195 + oy2), "could be anything", font=font(32, 600), fill=GOLD)


def s_jev(img, draw, lt, v):
    draw_badge(draw)
    sparse_term(draw, "WHAT JEV DOES", y=SAFE_TOP + 110, color=JEV_C)
    if v < 23.9:
        p = prog(lt, 0.0)
        oy = int((1 - p) * 26)
        paste_icon(img, "split", ((W - 150) // 2, 540 + oy), 150, JEV_C, alpha=p)
        draw = ImageDraw.Draw(img)
        y = 730 + oy
        y += ctext(draw, "JEV", y, font(80, 800), JEV_C) + 24
        y += ctext(draw, "by TypeSafe AI", y, font(38, 700), WHITE) + 18
        ctext(draw, "launched Sep 15, 2026", y, font(32, 600), MUTED)
        if v > 22.5:
            chip(draw, "A DECISION MODEL", W // 2, 1110, GOLD, (v - 22.5) / 0.3, size=34)
        return
    # typed questions flow
    lt2 = v - 23.9
    p = prog(lt2, 0.0)
    oy = int((1 - p) * 20)
    rr(draw, [90, 540 + oy, 510, 700 + oy], r=22, fill=CARD, outline=MUTED, width=3)
    draw.text((125, 565 + oy), "STATE", font=font(36, 800), fill=WHITE)
    draw.text((125, 620 + oy), "your app's data", font=font(28, 600), fill=MUTED)
    q2 = prog(v, 24.9)
    if q2 > 0:
        rr(draw, [570, 540 + oy, W - 90, 700 + oy], r=22, fill=CARD, outline=JEV_C, width=3)
        draw.text((605, 565 + oy), "QUESTIONS", font=font(36, 800), fill=JEV_C)
        draw.text((605, 620 + oy), "typed, defined by you", font=font(28, 600), fill=MUTED)
    rows = [
        (27.16, "CHOICE", "pick one option", "list-checks"),
        (28.04, "SCORE", "rate on levels", "gauge"),
        (29.04, "YES / NO", "probability of yes", "check"),
    ]
    yy = 760
    for st, lab, sub, ic in rows:
        q = prog(v, st, 0.3)
        if q <= 0:
            continue
        o = int((1 - q) * 18)
        rr(draw, [90, yy + o, W - 90, yy + o + 130], r=20, fill=CARD, outline=JEV_C, width=2)
        paste_icon(img, ic, (125, yy + o + 30), 70, JEV_C, alpha=q)
        draw = ImageDraw.Draw(img)
        draw.text((225, yy + o + 38), lab, font=font(40, 800), fill=WHITE)
        f2 = font(30, 600)
        tw, _ = ts(draw, sub, f2)
        draw.text((W - 130 - tw, yy + o + 48), sub, font=f2, fill=SOFT)
        yy += 150


def bar(draw, x, y, w, h, frac, col):
    rr(draw, [x, y, x + w, y + h], r=h // 2, fill=tuple(min(255, c + 18) for c in CARD))
    if frac > 0.01:
        rr(draw, [x, y, x + max(h, int(w * frac)), y + h], r=h // 2, fill=col)


def s_how(img, draw, lt, v):
    draw_badge(draw)
    sparse_term(draw, "HOW JEV ANSWERS", y=SAFE_TOP + 110, color=JEV_C)
    if v < 37.95:
        p = prog(lt, 0.0)
        oy = int((1 - p) * 20)
        # input -> JEV
        rr(draw, [90, 540 + oy, 440, 660 + oy], r=20, fill=CARD, outline=MUTED, width=3)
        ctx_f = font(32, 800)
        draw.text((125, 578 + oy), "STATE + Qs", font=ctx_f, fill=WHITE)
        arrow(draw, 460, 600 + oy, 590, 600 + oy, JEV_C)
        rr(draw, [640, 540 + oy, W - 90, 660 + oy], r=20, fill=CARD, outline=JEV_C, width=3)
        paste_icon(img, "split", (670, 565 + oy), 70, JEV_C, alpha=p)
        draw = ImageDraw.Draw(img)
        draw.text((760, 575 + oy), "JEV", font=font(44, 800), fill=JEV_C)
        # parallel outputs, all appear together at "parallel pass" (v 32.62)
        q = prog(v, 32.5, 0.5)
        outs = [("team", "billing", 0.91), ("urgency", "4 / 5", 0.78), ("refund?", "yes", 0.12)]
        yy = 720
        if q > 0:
            chip(draw, "ALL ANSWERS · ONE PARALLEL PASS", W // 2, yy, JEV_C, q, size=28)
        yy += 90
        for name, val, pr in outs:
            if q <= 0:
                break
            o = int((1 - q) * 18)
            rr(draw, [90, yy + o, W - 90, yy + o + 120], r=18, fill=CARD, outline=JEV_C, width=2)
            draw.text((125, yy + o + 18), name, font=font(30, 700), fill=MUTED)
            draw.text((125, yy + o + 58), val, font=font(36, 800), fill=WHITE)
            pb = prog(v, 34.4, 0.6)  # "with a probability"
            if pb > 0:
                bar(draw, 480, yy + o + 50, 360, 26, pr * pb, GOLD)
                draw.text((860, yy + o + 42), f"{pr:.2f}", font=font(34, 800), fill=GOLD)
            yy += 140
        if q > 0:
            f = font(24, 600)
            ctext(draw, "illustrative example · support ticket", yy + 4, f, MUTED)
        if v > 35.7:  # "only from the options you defined"
            chip(draw, "ONLY YOUR OPTIONS · NO MALFORMED OUTPUT", W // 2, 1310, GREEN, (v - 35.7) / 0.3, size=26)
    else:
        lt2 = v - 37.95
        p = prog(lt2, 0.0)
        oy = int((1 - p) * 24)
        paste_icon(img, "timer", ((W - 140) // 2, 540 + oy), 140, GOLD, alpha=p)
        draw = ImageDraw.Draw(img)
        y = 720 + oy
        y += ctext(draw, "70-500 ms", y, font(96, 800), GOLD) + 56
        y += ctext(draw, "per call", y, font(40, 700), WHITE) + 20
        ctext(draw, "TypeSafe's own figure", y, font(32, 600), MUTED)
        # contrast strip
        if v > 39.6:
            q = prog(v, 39.6, 0.4)
            o = int((1 - q) * 18)
            rr(draw, [90, 1060 + o, W - 90, 1250 + o], r=20, fill=CARD, outline=JEV_C, width=2)
            draw.text((125, 1080 + o), "LLM", font=font(30, 800), fill=LLM_C)
            for i in range(6):
                draw.rounded_rectangle([260 + i * 70, 1086 + o, 310 + i * 70, 1112 + o], radius=8, outline=LLM_C, width=2)
            draw.text((700, 1080 + o), "token by token", font=font(26, 600), fill=MUTED)
            draw.text((125, 1170 + o), "JEV", font=font(30, 800), fill=JEV_C)
            draw.rounded_rectangle([260, 1176 + o, 680, 1202 + o], radius=8, fill=JEV_C)
            draw.text((700, 1170 + o), "all at once", font=font(26, 600), fill=MUTED)


def s_when(img, draw, lt, v):
    draw_badge(draw)
    sparse_term(draw, "WHEN TO USE WHICH", y=SAFE_TOP + 110, color=GOLD)
    cards = [
        (42.4, 540, "LLM", LLM_C, "pen-line", ["words", "code", "open-ended reasoning"], [43.64, 44.48, 45.26]),
        (46.64, 900, "JEV", JEV_C, "split", ["fast, repeated decisions", "routing tickets", "scoring risk"], [47.42, 49.76, 50.98]),
    ]
    for st, y0, lab, col, ic, items, its in cards:
        q = prog(v, st)
        if q <= 0:
            continue
        o = int((1 - q) * 22)
        rr(draw, [90, y0 + o, W - 90, y0 + o + 320], r=24, fill=CARD, outline=col, width=3)
        paste_icon(img, ic, (130, y0 + o + 35), 80, col, alpha=q)
        draw = ImageDraw.Draw(img)
        draw.text((240, y0 + o + 45), f"USE {lab}", font=font(46, 800), fill=col)
        yy = y0 + o + 150
        for it, t_it in zip(items, its):
            if v < t_it - 0.1:
                continue
            draw.text((140, yy), "•  " + it, font=font(34, 700), fill=WHITE)
            yy += 52


def s_take(img, draw, lt, v):
    draw_badge(draw)
    sparse_term(draw, "TAKEAWAY", y=SAFE_TOP + 110, color=GOLD)
    q1 = prog(v, 52.5)
    if q1 > 0:
        o = int((1 - q1) * 22)
        paste_icon(img, "pen-line", (170, 590 + o), 100, LLM_C, alpha=q1)
        draw = ImageDraw.Draw(img)
        draw.text((310, 600 + o), "LLMs WRITE", font=font(66, 800), fill=LLM_C)
    q2 = prog(v, 54.4)
    if q2 > 0:
        o = int((1 - q2) * 22)
        paste_icon(img, "split", (170, 780 + o), 100, JEV_C, alpha=q2)
        draw = ImageDraw.Draw(img)
        draw.text((310, 790 + o), "JEV DECIDES", font=font(66, 800), fill=JEV_C)
    if v > 55.76:
        chip(draw, "EARLY ACCESS", W // 2, 1000, GOLD, (v - 55.76) / 0.3, size=32)
    if v > 56.9:
        chip(draw, "TEST IT ON YOUR OWN DATA", W // 2, 1100, GREEN, (v - 56.9) / 0.3, size=32)


def s_cta(img, draw, lt, v):
    draw_badge(draw)
    p = prog(lt, 0.0, 0.4)
    oy = int((1 - p) * 30)
    paste_icon(img, "sparkles", ((W - 120) // 2, 560 + oy), 120, ACCENT, alpha=p)
    draw = ImageDraw.Draw(img)
    ctext(draw, "Follow Bytecodemedia", 740 + oy, font(46, 800), WHITE)
    ctext(draw, "more AI breakdowns", 820 + oy, font(40, 800), ACCENT)
    ctext(draw, "@bytecodemedia", 960 + oy, font(36, 600), SOFT)
    chip(draw, "SAVE THIS FOR LATER", W // 2, 1100 + oy, GOLD, (lt - 0.8) / 0.3)


def s_logo(img, draw, lt, v):
    card_w, card_h = 740, 360
    cx, cy = W // 2, H // 2 - 40
    s = 0.92 + 0.08 * ease_out(lt / 0.45)
    cw, ch = int(card_w * s), int(card_h * s)
    x0, y0 = cx - cw // 2, cy - ch // 2
    rr(draw, [x0, y0, x0 + cw, y0 + ch], r=28, fill=CARD, outline=ACCENT, width=3)
    draw.text((x0 + 70, y0 + 55), "bytecode", font=font(64, 800), fill=WHITE)
    draw.text((x0 + 70, y0 + 125), "media", font=font(64, 800), fill=ACCENT)
    draw.text((x0 + 70, y0 + 215), "@bytecodemedia", font=font(36, 600), fill=SOFT)
    draw.text((x0 + 70, y0 + 275), "backend · AI · engineering", font=font(28, 500), fill=MUTED)


SCENES = {"hook": s_hook, "name": s_name, "learn": s_learn, "llm": s_llm, "jev": s_jev,
          "how": s_how, "when": s_when, "takeaway": s_take, "cta": s_cta, "logo": s_logo}
SCENE_START = {"hook": -LEAD, "name": T_NAME, "learn": T_LEARN, "llm": T_LLM, "jev": T_JEV,
               "how": T_HOW, "when": T_WHEN, "takeaway": T_TAKE, "cta": T_CTA}

VOICE_DUR = None


def render_frame(i: int):
    t = i / FPS
    v = t - LEAD
    scene = scene_at(t, VOICE_DUR)
    start = SCENE_START.get(scene, VOICE_DUR)
    lt = v - start
    img = Image.new("RGB", (W, H), BG)
    draw_bg(img, t)
    draw = ImageDraw.Draw(img)
    SCENES[scene](img, draw, lt, v)
    img.save(FRAMES / f"f_{i:05d}.png", "PNG", compress_level=1)
    return i


def pad_audio() -> float:
    a = ROOT / "audio"
    run = lambda c: subprocess.check_call(c, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(LEAD), "-q:a", "9", "-acodec", "libmp3lame", str(a / "silence_lead.mp3")])
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(LOGO_DUR), "-q:a", "9", "-acodec", "libmp3lame", str(a / "silence_tail.mp3")])
    run(["ffmpeg", "-y", "-i", str(AUDIO_RAW), "-ar", "24000", "-ac", "1", "-q:a", "4", str(a / "voice_norm.mp3")])
    (a / "concat.txt").write_text(f"file '{a/'silence_lead.mp3'}'\nfile '{a/'voice_norm.mp3'}'\nfile '{a/'silence_tail.mp3'}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(a / "concat.txt"), "-c", "copy", str(AUDIO_PAD)])
    return probe(AUDIO_PAD)


def probe(p) -> float:
    return float(subprocess.check_output(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "default=nk=1:nw=1", str(p)], text=True).strip())


def build_cover():
    path = make_cover(title="Jev vs LLM", topic_key="jev", out_path=OUT / "cover.png",
                      subline="Decide vs Write", theme=THEME)
    (OUT / "theme.json").write_text(json.dumps({"id": THEME_ID, "label": THEME.get("label"), "accent_hex": ACCENT_HEX}, indent=2) + "\n")
    return path


def assemble():
    out_mp4 = OUT / "reel.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(FRAMES / "f_%05d.png"),
                           "-i", str(AUDIO_PAD), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high",
                           "-crf", "18", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-shortest",
                           "-movflags", "+faststart", str(out_mp4)])
    shutil.copy(out_mp4, OUT / "JEV-VS-LLM.mp4")
    return out_mp4


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    FRAMES.mkdir(parents=True, exist_ok=True)
    VOICE_DUR = probe(AUDIO_RAW)
    total = pad_audio()
    print("voice", VOICE_DUR, "total", total, flush=True)
    for p in FRAMES.glob("f_*.png"):
        p.unlink()
    n = int(math.ceil(total * FPS))
    only = sys.argv[1:]  # optional frame indices for quick QA
    idxs = [int(x) for x in only] if only else list(range(n))
    with Pool(8) as pool:
        for k, _ in enumerate(pool.imap_unordered(render_frame, idxs, chunksize=16)):
            if k % 300 == 0:
                print(f"frames {k}/{len(idxs)}", flush=True)
    if only:
        sys.exit(0)
    build_cover()
    assemble()
    dur = probe(OUT / "reel.mp4")
    qa = OUT / "qa"
    qa.mkdir(parents=True, exist_ok=True)
    samples = {"hook": 0.6, "hook_strike": 2.6, "hook_purpose": 3.9, "name": 5.8, "learn": 9.2,
               "llm_tokens": 14.3, "llm_string": 18.9, "jev_intro": 23.4, "jev_questions": 30.4,
               "how_parallel": 37.6, "how_speed": 42.0, "when": 51.9, "takeaway": 58.2, "cta": 60.5}
    for name, sec in samples.items():
        src = FRAMES / f"f_{int((sec + LEAD) * FPS):05d}.png"
        if src.exists():
            shutil.copy(src, qa / f"{name}.png")
    shutil.copy(FRAMES / f"f_{n - 5:05d}.png", qa / "logo.png")
    shutil.copy(OUT / "cover.png", qa / "cover.png")
    print(f"FINAL_DURATION_SEC={dur:.2f} THEME_ID={THEME_ID} frames={n}")
