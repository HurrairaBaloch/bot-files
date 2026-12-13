"""@bytecodemedia INFOGRAPHIC Reel renderer, 9:16 (1080x1920). COPIED + ADAPTED 2026-10-09 from the ByteCode YouTube
long video renderer /workspace/youtube/bytecodemedia_yt/longform/system-design-mistakes/pipeline/v5/info.py (16:9; the
original is never edited; an untouched copy sits next to this file as info_ref_16x9.py).
Dark navy canvas, gradient headlines, glass node cards with brand-original vector icons, animated dashed
edges with flowing packets, colored callout pills with leader lines, failure animations (melt / overload /
down), stamps, gantt bars, cheat-sheet cards and kinetic gradient-pill captions.
Shapes are drawn at 2x and downsampled (anti-aliasing); text is drawn at 1x on top."""
from __future__ import annotations

import gc
import math
import random
import re
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import render as R

W, H, SS = 1080, 1920, 2
FD = "/usr/share/fonts/truetype/sand-box/google/"
JK = FD + "Plus Jakarta Sans/PlusJakartaSans-VariableFont_wght.ttf"
INTER = FD + "Inter/Inter-VariableFont_opsz,wght.ttf"
MONO = FD + "JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"

C = {"cyan": (34, 211, 238), "blue": (96, 165, 250), "violet": (167, 139, 250), "pink": (244, 114, 182),
     "amber": (251, 191, 36), "teal": (45, 212, 191), "green": (74, 222, 128), "red": (248, 81, 73),
     "gray": (148, 163, 184), "white": (241, 245, 249), "orange": (251, 146, 60), "lime": (163, 230, 53)}
MUTED = (148, 163, 196)
GRADS = {"brand": [(34, 211, 238), (96, 165, 250), (167, 139, 250)],
         "fire": [(255, 214, 102), (251, 146, 60), (248, 81, 73)],
         "fresh": [(163, 230, 53), (74, 222, 128), (34, 211, 238)],
         "violet": [(244, 114, 182), (167, 139, 250), (96, 165, 250)]}


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def eb(x, s=1.6):
    x = clamp(x) - 1
    return x * x * ((s + 1) * x + s) + 1
def mix(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def col(n): return C.get(n, n) if isinstance(n, str) else tuple(n)
def A(c_, a): return tuple(c_[:3]) + (int(255 * clamp(a)),)


@lru_cache(maxsize=512)
def F(path, size, w=700):
    f = ImageFont.truetype(path, max(8, int(size)))
    try:
        vals = []
        for ax in f.get_variation_axes():
            nm = ax.get("name", b"")
            nm = nm.decode() if isinstance(nm, bytes) else str(nm)
            if "eight" in nm:
                vals.append(clamp(w, ax["minimum"], ax["maximum"]))
            elif "ptical" in nm:
                vals.append(clamp(size, ax["minimum"], ax["maximum"]))
            else:
                vals.append(ax["default"])
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f


# ------------------------------------------------------------------ background (topic palettes, user rule 2026-10-09 23:11)
# Each palette: gradient top/bot, two ambient glows, dot-grid colour, card fill. All stay dark (luma < 40) so white
# text, the red WRONG and green FIX colours keep contrast. script.json "palette" picks one; default = auto by topic.
PALETTES = {
    "navy":       {"top": (10, 15, 34),  "bot": (4, 7, 18),  "g1": (110, 80, 230), "g2": (20, 160, 220), "dot": (34, 46, 80),  "card": (17, 25, 50)},
    "security":   {"top": (34, 6, 14),   "bot": (8, 2, 5),   "g1": (190, 20, 60),  "g2": (110, 20, 80),  "dot": (70, 26, 38),  "card": (30, 14, 22)},
    "ai":         {"top": (24, 10, 52),  "bot": (8, 4, 22),  "g1": (150, 80, 255), "g2": (80, 60, 230),  "dot": (56, 38, 98),  "card": (30, 20, 62)},
    "database":   {"top": (3, 34, 38),   "bot": (1, 12, 15), "g1": (20, 190, 170), "g2": (30, 120, 200), "dot": (22, 70, 76),  "card": (10, 36, 44)},
    "networking": {"top": (6, 20, 60),   "bot": (2, 6, 24),  "g1": (40, 110, 255), "g2": (20, 180, 230), "dot": (30, 52, 110), "card": (14, 26, 66)},
    "devops":     {"top": (3, 32, 44),   "bot": (1, 10, 16), "g1": (0, 200, 230),  "g2": (40, 140, 200), "dot": (20, 66, 84),  "card": (10, 36, 50)},
    "frontend":   {"top": (42, 8, 44),   "bot": (12, 2, 16), "g1": (230, 60, 200), "g2": (140, 70, 230), "dot": (78, 30, 82),  "card": (44, 16, 50)},
    "languages":  {"top": (30, 22, 6),   "bot": (10, 7, 2),  "g1": (230, 160, 40), "g2": (200, 90, 40),  "dot": (70, 56, 26),  "card": (34, 26, 12)},
}
TOPIC_KEYS = [   # first match wins (checked against topic + title + search_phrase, lower case)
    ("security", r"secur|auth|login|password|hash|encrypt|jwt|token|oauth|xss|csrf|inject|attack|vuln|slopsquat|supply.chain|malware|cors|session|cookie"),
    ("ai", r"\bai\b|llm|gpt|model|prompt|agent|rag|embedding|token limit|temperature|hallucin|mcp|copilot"),
    ("database", r"database|\bdb\b|sql|index|join|postgres|mysql|mongo|redis|cache|transaction|query"),
    ("devops", r"docker|kubernetes|k8s|container|deploy|ci/cd|pipeline|helm|devops|terraform|pod"),
    ("networking", r"network|load balanc|dns|tcp|udp|http|latency|cdn|proxy|server|api|retry|rate limit|websocket|scal"),
    ("frontend", r"react|css|frontend|front-end|browser|dom|javascript|useeffect|html|ui\b"),
    ("languages", r"python|java\b|golang|\bgo\b|rust|c\+\+|typescript"),
]
PALETTE = "navy"
CARD, CARD2 = (17, 25, 50), (24, 34, 66)


def auto_palette(script):
    hay = " ".join(str(script.get(k, "")) for k in ("topic", "title", "search_phrase")).lower()
    for name, rx in TOPIC_KEYS:
        if re.search(rx, hay):
            return name
    return "navy"


def set_palette(name):
    global PALETTE, CARD, CARD2
    if name not in PALETTES:
        raise SystemExit(f"unknown palette {name!r}; use one of {sorted(PALETTES)}")
    PALETTE = name
    CARD = PALETTES[name]["card"]
    CARD2 = mix(CARD, (255, 255, 255), 0.06)
    background.cache_clear()


@lru_cache(maxsize=4)
def background(state="neutral"):
    P_ = PALETTES[PALETTE]
    w, h = W * SS, H * SS
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    xx = np.linspace(0, 1, w, dtype=np.float32)[None, :]
    top, bot = np.array(P_["top"], np.float32), np.array(P_["bot"], np.float32)
    img = top[None, None, :] * (1 - yy[..., None]) + bot[None, None, :] * yy[..., None]
    img = np.broadcast_to(img, (h, w, 3)).copy()
    def glow(cx, cy, r, c_, a):
        d2 = ((xx - cx) * 9 / 16) ** 2 + (yy - cy) ** 2
        return np.exp(-d2 / (2 * r * r))[..., None] * (np.array(c_, np.float32)[None, None, :] * a)
    img += glow(0.92, 0.12, 0.22, P_["g1"], 0.24)
    img += glow(0.06, 0.80, 0.24, P_["g2"], 0.18)
    if state == "bad":
        img += glow(0.5, 0.48, 0.40, (230, 40, 40), 0.11)
    elif state == "good":
        img += glow(0.5, 0.48, 0.40, (40, 200, 120), 0.10)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im)
    for x in range(0, w, 48 * SS):
        for y in range(0, h, 48 * SS):
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=P_["dot"])
    return im


@lru_cache(maxsize=96)
def glow_mask(rq):
    """Soft radial glow mask (2x space), radius quantised to 6 px (1x)."""
    R2 = int(rq * SS)
    y, x = np.mgrid[-R2:R2 + 1, -R2:R2 + 1]
    m = np.exp(-(x * x + y * y) / (2 * (R2 / 2.4) ** 2)) * 255
    return Image.fromarray(np.clip(m, 0, 255).astype(np.uint8), "L")


@lru_cache(maxsize=64)
def _lut(a100):
    return [int(v * a100 / 100) for v in range(256)]


class G2:
    """2x painter: all coordinates in 1x space."""
    def __init__(self, img):
        self.img = img
        self.d = ImageDraw.Draw(img, "RGBA")

    def _p(self, pts): return [(x * SS, y * SS) for x, y in pts]
    def rr(self, b, r, fill=None, outline=None, w=1):
        x0, y0, x1, y1 = b
        if x1 - x0 < 1 or y1 - y0 < 1:
            return
        self.d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], max(0, r * SS), fill=fill, outline=outline, width=int(w * SS))
    def ell(self, b, fill=None, outline=None, w=1):
        self.d.ellipse([v * SS for v in b], fill=fill, outline=outline, width=int(w * SS))
    def circ(self, x, y, r, fill=None, outline=None, w=1): self.ell((x - r, y - r, x + r, y + r), fill, outline, w)
    def line(self, pts, fill, w=2): self.d.line(self._p(pts), fill=fill, width=max(1, int(w * SS)), joint="curve")
    def poly(self, pts, fill=None, outline=None): self.d.polygon(self._p(pts), fill=fill, outline=outline)
    def arc(self, b, a0, a1, fill, w=2): self.d.arc([v * SS for v in b], a0, a1, fill=fill, width=int(w * SS))
    def pie(self, b, a0, a1, fill): self.d.pieslice([v * SS for v in b], a0, a1, fill=fill)
    def glow(self, x, y, r, c_, a=0.5):
        if a <= 0.01 or r < 2:
            return
        rq = max(6, int(round(r / 6)) * 6)
        mask = glow_mask(rq).point(_lut(int(clamp(a) * 100)))
        n = mask.size[0]
        self.img.paste(tuple(c_[:3]), (int(x * SS - n / 2), int(y * SS - n / 2), int(x * SS - n / 2) + n, int(y * SS - n / 2) + n), mask)


# ------------------------------------------------------------------ icons (brand-original vector shapes)
def icon(g, kind, cx, cy, s, c_, a=1.0):
    """Draw icon centred at cx,cy, size s (1x px)."""
    u = s / 2
    P = lambda x, y: (cx + x * u, cy + y * u)
    fc = A(c_, a)
    dk = A(mix(c_, (10, 15, 34), 0.55), a)
    wl = max(1.5, s / 22)
    if kind == "users":
        for ox, sc_ in ((-0.42, 0.78), (0.42, 0.78), (0, 1.0)):
            hx, hy = P(ox, -0.38 * sc_ - 0.05)
            r = 0.25 * u * sc_
            col_ = fc if ox == 0 else dk
            g.circ(hx, hy, r, fill=col_)
            bx0, by0 = P(ox - 0.42 * sc_, 0.05)
            bx1, by1 = P(ox + 0.42 * sc_, 0.05 + 0.95 * sc_)
            g.pie((bx0, by0, bx1, by1 + (by1 - by0)), 180, 360, col_)
    elif kind == "server":
        for i in range(3):
            y0 = -0.82 + i * 0.58
            g.rr((*P(-0.8, y0), *P(0.8, y0 + 0.46)), u * 0.12, fill=dk, outline=fc, w=wl)
            g.circ(*P(-0.52, y0 + 0.23), u * 0.07, fill=A((74, 222, 128), a))
            g.line([P(-0.25, y0 + 0.23), P(0.55, y0 + 0.23)], fc, wl)
    elif kind == "db":
        x0, x1 = P(-0.75, 0)[0], P(0.75, 0)[0]
        top, bot = P(0, -0.62)[1], P(0, 0.62)[1]
        eh = u * 0.32
        g.rr((x0, top, x1, bot), 0, fill=dk)
        g.ell((x0, bot - eh, x1, bot + eh), fill=dk, outline=fc, w=wl)
        g.d.rectangle([x0 * SS, top * SS, x1 * SS, bot * SS], fill=dk)
        for yb in (top + (bot - top) / 3, top + 2 * (bot - top) / 3):
            g.arc((x0, yb - eh, x1, yb + eh), 0, 180, fc, wl)
        g.arc((x0, bot - eh, x1, bot + eh), 0, 180, fc, wl)
        g.line([(x0, top), (x0, bot)], fc, wl)
        g.line([(x1, top), (x1, bot)], fc, wl)
        g.ell((x0, top - eh, x1, top + eh), fill=fc)
    elif kind == "cache":
        g.rr((*P(-0.8, -0.8), *P(0.8, 0.8)), u * 0.3, fill=dk, outline=fc, w=wl)
        g.poly([P(0.12, -0.62), P(-0.38, 0.08), P(-0.02, 0.08), P(-0.14, 0.62), P(0.4, -0.12), P(0.04, -0.12)], fill=fc)
    elif kind == "lb":
        g.circ(*P(-0.55, 0), u * 0.22, fill=fc)
        for ty in (-0.6, 0, 0.6):
            g.line([P(-0.4, 0), P(0.1, ty), P(0.55, ty)], fc, wl * 1.2)
            g.poly([P(0.8, ty), P(0.5, ty - 0.18), P(0.5, ty + 0.18)], fill=fc)
    elif kind == "phone":
        g.rr((*P(-0.48, -0.85), *P(0.48, 0.85)), u * 0.16, fill=dk, outline=fc, w=wl)
        g.rr((*P(-0.36, -0.66), *P(0.36, 0.52)), u * 0.06, fill=A(mix(c_, (10, 15, 34), 0.3), a * 0.6))
        g.circ(*P(0, 0.7), u * 0.06, fill=fc)
    elif kind == "card":
        g.rr((*P(-0.85, -0.55), *P(0.85, 0.6)), u * 0.14, fill=dk, outline=fc, w=wl)
        g.d.rectangle([P(-0.85, -0.3)[0] * SS, P(0, -0.3)[1] * SS, P(0.85, 0)[0] * SS, P(0, -0.1)[1] * SS], fill=fc)
        g.rr((*P(-0.62, 0.18), *P(-0.2, 0.38)), u * 0.05, fill=fc)
    elif kind == "mail":
        g.rr((*P(-0.85, -0.55), *P(0.85, 0.6)), u * 0.1, fill=dk, outline=fc, w=wl)
        g.line([P(-0.8, -0.48), P(0, 0.12), P(0.8, -0.48)], fc, wl)
    elif kind == "doc":
        g.poly([P(-0.6, -0.85), P(0.25, -0.85), P(0.65, -0.45), P(0.65, 0.85), P(-0.6, 0.85)], fill=dk, outline=fc)
        g.line([P(-0.6, -0.85), P(0.25, -0.85), P(0.65, -0.45), P(0.65, 0.85), P(-0.6, 0.85), P(-0.6, -0.85)], fc, wl)
        g.poly([P(0.25, -0.85), P(0.25, -0.45), P(0.65, -0.45)], fill=fc)
        for i, ly in enumerate((-0.1, 0.2, 0.5)):
            g.line([P(-0.35, ly), P(0.4 - 0.2 * (i == 2), ly)], fc, wl)
    elif kind == "chart":
        g.line([P(-0.8, -0.8), P(-0.8, 0.75), P(0.85, 0.75)], fc, wl)
        for i, hh in enumerate((0.5, 0.95, 0.7, 1.3)):
            x = -0.55 + i * 0.37
            g.rr((*P(x, 0.62 - hh), *P(x + 0.24, 0.62)), u * 0.04, fill=fc if i == 3 else dk, outline=fc, w=wl * 0.7)
    elif kind == "queue":
        g.rr((*P(-0.9, -0.45), *P(0.9, 0.45)), u * 0.45, fill=None, outline=fc, w=wl)
        for i in range(3):
            x = -0.62 + i * 0.47
            g.rr((*P(x, -0.25), *P(x + 0.34, 0.25)), u * 0.06, fill=fc if i == 2 else dk, outline=fc, w=wl * 0.6)
    elif kind == "inbox":
        g.rr((*P(-0.8, -0.7), *P(0.8, 0.7)), u * 0.12, fill=dk, outline=fc, w=wl)
        g.line([P(-0.8, 0.15), P(-0.3, 0.15), P(-0.2, 0.4), P(0.2, 0.4), P(0.3, 0.15), P(0.8, 0.15)], fc, wl)
        g.line([P(-0.25, -0.45), P(0.25, -0.05)], fc, wl * 1.3)
        g.line([P(0.25, -0.45), P(-0.25, -0.05)], fc, wl * 1.3)
    elif kind == "shield":
        g.poly([P(0, -0.9), P(0.75, -0.6), P(0.65, 0.25), P(0, 0.9), P(-0.65, 0.25), P(-0.75, -0.6)], fill=dk)
        g.line([P(0, -0.9), P(0.75, -0.6), P(0.65, 0.25), P(0, 0.9), P(-0.65, 0.25), P(-0.75, -0.6), P(0, -0.9)], fc, wl)
        for i in range(3):
            g.rr((*P(-0.36 + i * 0.27, -0.1), *P(-0.18 + i * 0.27, 0.32)), u * 0.04, fill=fc)
        g.line([P(-0.36, -0.3), P(0.36, -0.3)], fc, wl)
    elif kind == "key":
        g.circ(*P(-0.42, 0), u * 0.38, fill=None, outline=fc, w=wl * 1.3)
        g.circ(*P(-0.42, 0), u * 0.12, fill=fc)
        g.line([P(-0.05, 0), P(0.85, 0)], fc, wl * 1.5)
        g.line([P(0.55, 0), P(0.55, 0.32)], fc, wl * 1.5)
        g.line([P(0.78, 0), P(0.78, 0.26)], fc, wl * 1.5)
    elif kind == "bell":
        g.pie((*P(-0.62, -0.75), *P(0.62, 0.5)), 180, 360, fc)
        g.d.rectangle([P(-0.62, 0)[0] * SS, P(0, -0.13)[1] * SS, P(0.62, 0)[0] * SS, P(0, 0.42)[1] * SS], fill=fc)
        g.rr((*P(-0.82, 0.38), *P(0.82, 0.55)), u * 0.08, fill=fc)
        g.circ(*P(0, 0.72), u * 0.14, fill=fc)
    elif kind == "monitor":
        g.rr((*P(-0.88, -0.7), *P(0.88, 0.5)), u * 0.1, fill=dk, outline=fc, w=wl)
        g.line([P(-0.7, -0.05), P(-0.3, -0.05), P(-0.15, -0.45), P(0.05, 0.3), P(0.2, -0.15), P(0.7, -0.15)], fc, wl * 1.2)
        g.line([P(0, 0.5), P(0, 0.75)], fc, wl)
        g.line([P(-0.4, 0.8), P(0.4, 0.8)], fc, wl * 1.2)
    elif kind == "clock":
        g.circ(cx, cy, u * 0.85, fill=dk, outline=fc, w=wl * 1.2)
        g.line([P(0, 0), P(0, -0.55)], fc, wl * 1.3)
        g.line([P(0, 0), P(0.42, 0.18)], fc, wl * 1.3)
        g.circ(cx, cy, u * 0.09, fill=fc)
    elif kind == "edit":
        g.rr((*P(-0.75, -0.7), *P(0.55, 0.75)), u * 0.1, fill=dk, outline=fc, w=wl)
        g.poly([P(0.75, -0.75), P(0.95, -0.55), P(0.05, 0.35), P(-0.2, 0.42), P(-0.12, 0.17)], fill=fc)
    elif kind == "lock":
        g.arc((*P(-0.45, -0.85), *P(0.45, 0.15)), 180, 360, fc, wl * 1.6)
        g.line([P(-0.45, -0.35), P(-0.45, -0.05)], fc, wl * 1.6)
        g.line([P(0.45, -0.35), P(0.45, -0.05)], fc, wl * 1.6)
        g.rr((*P(-0.7, -0.1), *P(0.7, 0.85)), u * 0.12, fill=fc)
    elif kind == "laptop":
        g.rr((*P(-0.72, -0.62), *P(0.72, 0.38)), u * 0.08, fill=dk, outline=fc, w=wl)
        g.rr((*P(-0.58, -0.48), *P(0.58, 0.24)), u * 0.04, fill=A(mix(c_, (10, 15, 34), 0.3), a * 0.6))
        g.poly([P(-0.95, 0.5), P(0.95, 0.5), P(0.8, 0.7), P(-0.8, 0.7)], fill=fc)
    elif kind == "browser":
        g.rr((*P(-0.88, -0.72), *P(0.88, 0.72)), u * 0.12, fill=dk, outline=fc, w=wl)
        g.d.rectangle([P(-0.88, -0.72)[0] * SS, P(0, -0.72)[1] * SS, P(0.88, 0)[0] * SS, P(0, -0.4)[1] * SS], fill=fc)
        for i in range(3):
            g.circ(*P(-0.68 + i * 0.2, -0.56), u * 0.06, fill=A((10, 15, 34), a))
        g.line([P(-0.6, -0.05), P(0.6, -0.05)], fc, wl)
        g.line([P(-0.6, 0.25), P(0.3, 0.25)], fc, wl)
    elif kind == "package":
        g.poly([P(0, -0.85), P(0.8, -0.45), P(0.8, 0.5), P(0, 0.9), P(-0.8, 0.5), P(-0.8, -0.45)], fill=dk)
        g.line([P(0, -0.85), P(0.8, -0.45), P(0.8, 0.5), P(0, 0.9), P(-0.8, 0.5), P(-0.8, -0.45), P(0, -0.85)], fc, wl)
        g.line([P(-0.8, -0.45), P(0, -0.05), P(0.8, -0.45)], fc, wl)
        g.line([P(0, -0.05), P(0, 0.9)], fc, wl)
        g.line([P(-0.4, -0.65), P(0.4, -0.25)], fc, wl * 1.4)
    elif kind == "bot":
        g.line([P(0, -0.62), P(0, -0.85)], fc, wl)
        g.circ(*P(0, -0.88), u * 0.08, fill=fc)
        g.rr((*P(-0.72, -0.6), *P(0.72, 0.5)), u * 0.28, fill=dk, outline=fc, w=wl)
        g.circ(*P(-0.3, -0.12), u * 0.13, fill=fc)
        g.circ(*P(0.3, -0.12), u * 0.13, fill=fc)
        g.line([P(-0.28, 0.24), P(0.28, 0.24)], fc, wl)
        g.rr((*P(-0.92, -0.25), *P(-0.72, 0.15)), u * 0.05, fill=fc)
        g.rr((*P(0.72, -0.25), *P(0.92, 0.15)), u * 0.05, fill=fc)
    elif kind == "skull":
        g.circ(*P(0, -0.15), u * 0.68, fill=dk, outline=fc, w=wl)
        g.rr((*P(-0.38, 0.3), *P(0.38, 0.78)), u * 0.1, fill=dk, outline=fc, w=wl)
        g.circ(*P(-0.27, -0.15), u * 0.17, fill=fc)
        g.circ(*P(0.27, -0.15), u * 0.17, fill=fc)
        for xx_ in (-0.15, 0.0, 0.15):
            g.line([P(xx_, 0.45), P(xx_, 0.72)], fc, wl * 0.8)
    elif kind == "cookie":
        g.circ(cx, cy, u * 0.82, fill=dk, outline=fc, w=wl * 1.2)
        for (ox, oy) in ((-0.3, -0.3), (0.25, -0.1), (-0.1, 0.35), (0.35, 0.4), (-0.42, 0.18)):
            g.circ(*P(ox, oy), u * 0.1, fill=fc)
    elif kind == "gear":
        for k_ in range(8):
            ang = k_ * math.pi / 4
            g.line([P(0.55 * math.cos(ang), 0.55 * math.sin(ang)), P(0.88 * math.cos(ang), 0.88 * math.sin(ang))], fc, wl * 2.6)
        g.circ(cx, cy, u * 0.6, fill=dk, outline=fc, w=wl * 1.3)
        g.circ(cx, cy, u * 0.22, fill=fc)
    elif kind == "globe":
        g.circ(cx, cy, u * 0.85, fill=dk, outline=fc, w=wl)
        g.ell((*P(-0.38, -0.85), *P(0.38, 0.85)), outline=fc, w=wl)
        g.line([P(-0.85, 0), P(0.85, 0)], fc, wl)
        g.arc((*P(-0.8, -0.9), *P(0.8, -0.1)), 20, 160, fc, wl)
        g.arc((*P(-0.8, 0.1), *P(0.8, 0.9)), 200, 340, fc, wl)
    elif kind == "worker":
        g.rr((*P(-0.8, -0.8), *P(0.8, 0.8)), u * 0.2, fill=dk, outline=fc, w=wl)
        for k_ in range(6):
            ang = k_ * math.pi / 3
            g.line([P(0.25 * math.cos(ang), 0.25 * math.sin(ang)), P(0.5 * math.cos(ang), 0.5 * math.sin(ang))], fc, wl * 2.2)
        g.circ(cx, cy, u * 0.3, fill=dk, outline=fc, w=wl * 1.2)
    elif kind == "user":
        g.circ(*P(0, -0.4), u * 0.32, fill=fc)
        g.pie((*P(-0.7, 0.05), *P(0.7, 1.45)), 180, 360, fc)
    elif kind == "cloud":
        for (ox, oy, r) in ((-0.42, 0.1, 0.38), (0.05, -0.18, 0.5), (0.45, 0.1, 0.36)):
            g.circ(*P(ox, oy), u * r, fill=dk, outline=fc, w=wl)
        g.rr((*P(-0.8, 0.05), *P(0.8, 0.48)), u * 0.2, fill=dk)
        g.line([P(-0.72, 0.48), P(0.72, 0.48)], fc, wl)
    elif kind == "container":
        g.rr((*P(-0.88, -0.5), *P(0.88, 0.55)), u * 0.06, fill=dk, outline=fc, w=wl)
        for i in range(7):
            x = -0.66 + i * 0.22
            g.line([P(x, -0.36), P(x, 0.4)], fc, wl * 0.9)
    elif kind == "terminal":
        g.rr((*P(-0.88, -0.72), *P(0.88, 0.72)), u * 0.12, fill=dk, outline=fc, w=wl)
        g.line([P(-0.6, -0.3), P(-0.25, 0), P(-0.6, 0.3)], fc, wl * 1.4)
        g.line([P(-0.1, 0.35), P(0.5, 0.35)], fc, wl * 1.4)
    elif kind == "code":
        g.line([P(-0.35, -0.55), P(-0.85, 0), P(-0.35, 0.55)], fc, wl * 1.6)
        g.line([P(0.35, -0.55), P(0.85, 0), P(0.35, 0.55)], fc, wl * 1.6)
        g.line([P(0.15, -0.7), P(-0.15, 0.7)], fc, wl * 1.6)
    elif kind == "cpu":
        g.rr((*P(-0.55, -0.55), *P(0.55, 0.55)), u * 0.1, fill=dk, outline=fc, w=wl)
        g.rr((*P(-0.25, -0.25), *P(0.25, 0.25)), u * 0.05, fill=fc)
        for v in (-0.3, 0, 0.3):
            for a_, b_ in (((v, -0.55), (v, -0.85)), ((v, 0.55), (v, 0.85)), ((-0.55, v), (-0.85, v)), ((0.55, v), (0.85, v))):
                g.line([P(*a_), P(*b_)], fc, wl)
    elif kind == "brain":
        g.circ(*P(-0.3, -0.2), u * 0.42, fill=dk, outline=fc, w=wl)
        g.circ(*P(0.3, -0.2), u * 0.42, fill=dk, outline=fc, w=wl)
        g.circ(*P(-0.3, 0.28), u * 0.38, fill=dk, outline=fc, w=wl)
        g.circ(*P(0.3, 0.28), u * 0.38, fill=dk, outline=fc, w=wl)
        g.line([P(0, -0.6), P(0, 0.65)], fc, wl)
        for (x0, y0, x1, y1) in ((-0.55, -0.2, -0.2, 0.0), (0.2, -0.3, 0.55, -0.05), (-0.45, 0.4, -0.15, 0.3), (0.15, 0.35, 0.5, 0.45)):
            g.line([P(x0, y0), P(x1, y1)], fc, wl * 0.8)
    elif kind == "bug":
        g.ell((*P(-0.45, -0.45), *P(0.45, 0.8)), fill=dk, outline=fc, w=wl)
        g.circ(*P(0, -0.55), u * 0.25, fill=fc)
        g.line([P(0, -0.3), P(0, 0.8)], fc, wl)
        for yv in (-0.1, 0.2, 0.5):
            g.line([P(-0.45, yv), P(-0.85, yv - 0.15)], fc, wl)
            g.line([P(0.45, yv), P(0.85, yv - 0.15)], fc, wl)
    elif kind == "warning":
        g.poly([P(0, -0.85), P(0.9, 0.75), P(-0.9, 0.75)], fill=dk)
        g.line([P(0, -0.85), P(0.9, 0.75), P(-0.9, 0.75), P(0, -0.85)], fc, wl * 1.3)
        g.line([P(0, -0.3), P(0, 0.25)], fc, wl * 1.8)
        g.circ(*P(0, 0.5), u * 0.08, fill=fc)
    elif kind == "fire":
        g.poly([P(0, -0.9), P(0.55, -0.1), P(0.6, 0.4), P(0.3, 0.85), P(-0.3, 0.85), P(-0.6, 0.4), P(-0.45, -0.2), P(-0.2, 0.05)], fill=fc)
        g.poly([P(0.05, -0.1), P(0.3, 0.35), P(0.2, 0.75), P(-0.2, 0.75), P(-0.3, 0.4)], fill=dk)
    elif kind == "router":
        g.rr((*P(-0.88, 0.05), *P(0.88, 0.6)), u * 0.12, fill=dk, outline=fc, w=wl)
        for i in range(3):
            g.circ(*P(-0.55 + i * 0.3, 0.33), u * 0.07, fill=fc)
        g.line([P(-0.5, 0.05), P(-0.7, -0.75)], fc, wl)
        g.line([P(0.5, 0.05), P(0.7, -0.75)], fc, wl)
        g.arc((*P(-0.3, -0.75), *P(0.3, -0.15)), 200, 340, fc, wl)
    elif kind == "api":
        g.rr((*P(-0.9, -0.45), *P(0.9, 0.45)), u * 0.45, fill=dk, outline=fc, w=wl)
        g.d.text((cx * SS, cy * SS), "API", font=F(JK, int(u * 0.62 * SS), 800), fill=fc, anchor="mm")
    elif kind == "token":
        g.rr((*P(-0.9, -0.55), *P(0.9, 0.55)), u * 0.14, fill=dk, outline=fc, w=wl)
        for i, xv in enumerate((-0.6, -0.05, 0.5)):
            g.rr((*P(xv, -0.15), *P(xv + 0.4, 0.15)), u * 0.05, fill=fc if i != 1 else A(mix(c_, (255, 255, 255), 0.4), a))
        g.line([P(-0.6, 0.35), P(0.2, 0.35)], fc, wl * 0.8)
    elif kind == "unlock":
        g.arc((*P(-0.45, -0.95), *P(0.45, 0.05)), 180, 330, fc, wl * 1.6)
        g.line([P(-0.45, -0.45), P(-0.45, -0.1)], fc, wl * 1.6)
        g.rr((*P(-0.7, -0.1), *P(0.7, 0.85)), u * 0.12, fill=fc)
    elif kind == "eye":
        g.ell((*P(-0.9, -0.5), *P(0.9, 0.5)), fill=dk, outline=fc, w=wl * 1.2)
        g.circ(cx, cy, u * 0.3, fill=fc)
        g.circ(cx, cy, u * 0.12, fill=dk)
    elif kind == "search":
        g.circ(*P(-0.15, -0.15), u * 0.5, fill=dk, outline=fc, w=wl * 1.5)
        g.line([P(0.22, 0.22), P(0.8, 0.8)], fc, wl * 2.2)
    elif kind == "hourglass":
        g.line([P(-0.6, -0.85), P(0.6, -0.85)], fc, wl * 1.5)
        g.line([P(-0.6, 0.85), P(0.6, 0.85)], fc, wl * 1.5)
        g.poly([P(-0.5, -0.8), P(0.5, -0.8), P(0, 0), P(0.5, 0.8), P(-0.5, 0.8), P(0, 0)], fill=dk, outline=None)
        g.line([P(-0.5, -0.8), P(0.5, 0.8)], fc, wl); g.line([P(0.5, -0.8), P(-0.5, 0.8)], fc, wl)
        g.poly([P(-0.3, 0.8), P(0.3, 0.8), P(0, 0.35)], fill=fc)
    elif kind == "firewall":
        g.rr((*P(-0.85, -0.7), *P(0.85, 0.7)), u * 0.06, fill=dk, outline=fc, w=wl)
        for r_ in range(3):
            yv = -0.7 + (r_ + 1) * 0.47
            if r_ < 2:
                g.line([P(-0.85, yv), P(0.85, yv)], fc, wl)
            for xv in ((-0.3, 0.3) if r_ % 2 == 0 else (-0.6, 0, 0.6)):
                g.line([P(xv, yv - 0.47), P(xv, yv)], fc, wl)
    elif kind in ("envelope", "message"):
        icon(g, "mail", cx, cy, s, c_, a)
    elif kind == "idcard":
        g.rr((*P(-0.88, -0.6), *P(0.88, 0.6)), u * 0.12, fill=dk, outline=fc, w=wl)
        g.circ(*P(-0.45, -0.1), u * 0.2, fill=fc)
        g.pie((*P(-0.75, 0.1), *P(-0.15, 0.7)), 180, 360, fc)
        for yv in (-0.2, 0.05, 0.3):
            g.line([P(0.05, yv), P(0.65, yv)], fc, wl)
    elif kind == "hacker":
        g.pie((*P(-0.75, -0.9), *P(0.75, 1.1)), 180, 360, dk)
        g.arc((*P(-0.75, -0.9), *P(0.75, 1.1)), 180, 360, fc, wl)
        g.circ(*P(0, -0.15), u * 0.36, fill=A((5, 5, 8), a))
        g.circ(*P(-0.13, -0.18), u * 0.06, fill=fc); g.circ(*P(0.13, -0.18), u * 0.06, fill=fc)
        g.rr((*P(-0.9, 0.3), *P(0.9, 0.9)), u * 0.15, fill=dk, outline=fc, w=wl)
    elif kind == "storage":
        for i in range(3):
            y0 = -0.75 + i * 0.52
            g.ell((*P(-0.75, y0), *P(0.75, y0 + 0.42)), fill=dk, outline=fc, w=wl)
    else:
        g.circ(cx, cy, u * 0.7, fill=fc)


def check_mark(g, x, y, s, c_, a=1.0, w=None):
    g.line([(x - s * 0.5, y), (x - s * 0.12, y + s * 0.38), (x + s * 0.55, y - s * 0.42)], A(c_, a), w or max(2, s / 5))


def x_mark(g, x, y, s, c_, a=1.0, w=None):
    w = w or max(2, s / 5)
    g.line([(x - s / 2, y - s / 2), (x + s / 2, y + s / 2)], A(c_, a), w)
    g.line([(x + s / 2, y - s / 2), (x - s / 2, y + s / 2)], A(c_, a), w)


# ------------------------------------------------------------------ text helpers (1x, deferred)
def tw(text, f): return f.getlength(text)


def T(c, xy, s, f, fill, anchor="la", rec=True, stroke=0, sfill=None):
    def fn(d):
        d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)
    c.txt.append(fn)
    if rec:
        bb = f.getbbox(s, anchor=anchor)
        c.rec.append(((xy[0] + bb[0], xy[1] + bb[1], xy[0] + bb[2], xy[1] + bb[3]), s[:40], "text", 0))


@lru_cache(maxsize=128)
def grad_text(text, size, grad="brand", font=JK, w=800):
    f = F(font, size, w)
    bb = f.getbbox(text)
    pad = 6
    tw_, th = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
    mask = Image.new("L", (tw_, th), 0)
    ImageDraw.Draw(mask).text((pad - bb[0], pad - bb[1]), text, font=f, fill=255)
    stops = GRADS[grad]
    xs = np.linspace(0, 1, tw_)
    cols = np.zeros((tw_, 3))
    for i in range(tw_):
        x = xs[i] * (len(stops) - 1)
        j = min(len(stops) - 2, int(x))
        k = x - j
        cols[i] = np.array(stops[j]) * (1 - k) + np.array(stops[j + 1]) * k
    arr = np.broadcast_to(cols[None, :, :], (th, tw_, 3)).astype(np.uint8)
    im = Image.fromarray(np.ascontiguousarray(arr), "RGB").convert("RGBA")
    im.putalpha(mask)
    return im, bb[1] - pad


def GT(c, x, y, text, size, grad="brand", k=1.0, anchor="l", rec=True, role="text"):
    """Gradient headline; y = baseline-ish top (font top). Wipe reveal with k."""
    spr, oy = grad_text(text, size, grad)
    w_ = spr.size[0]
    x0 = x - (w_ / 2 if anchor == "m" else 0)
    if rec:
        c.rec.append(((x0, y + oy, x0 + w_, y + oy + spr.size[1]), text[:40], role, 0))
    if k <= 0:
        return w_
    kk = eo(k)
    def fn(d, spr=spr):
        cw = max(1, int(w_ * kk))
        part = spr.crop((0, 0, cw, spr.size[1]))
        if kk < 1:
            a = part.getchannel("A").point(lambda v: int(v * kk))
            part.putalpha(a)
        c.img1.alpha_composite(part, (int(x0), int(y + oy + 14 * (1 - kk))))
    c.txt.append(fn)
    return w_


def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ timing
def tc(c, v, dflt=0.5):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return c.at(v)
    return c.cue(v, dflt)


def Pk(c, t0, dur=0.45):
    if t0 is None:
        return 1.0
    return clamp((c.lt - t0) / max(0.05, dur))


# ------------------------------------------------------------------ 9:16 geometry (IG/FB Reels safe zone)
BOX = 156                       # node card size (1x px)
CONTENT_TOP, CONTENT_BOTTOM = 470, 1330    # diagram area (header above, caption band 1340-1560 below)
RIGHT_LOWER_X, RIGHT_LOWER_Y = 965, 960    # IG/FB action buttons: nothing right of x 965 below y 960
COLS = (200, 540, 880)          # "pos": [col, row] grid (col may be fractional, e.g. 0.5 -> x 370)
ROW0, ROW_STEP = 580, 200       # rows 0..3 -> y 580 / 780 / 980 / 1180
CAP_Y = 1446                    # kinetic caption centre (band 1340-1560)


def place(n):
    if "pos" in n and ("x" not in n or "y" not in n):
        cx_, ry = n["pos"]
        n["x"] = COLS[0] + (COLS[2] - COLS[0]) / 2 * cx_
        n["y"] = ROW0 + ROW_STEP * ry
    return n


def clamp_box_x(x, w_, y, h_=50):
    """Keep a centred box of width w_ inside the side margins and out of the right-lower button column."""
    lo, hi = 60 + w_ / 2, W - 60 - w_ / 2
    if y + h_ / 2 > RIGHT_LOWER_Y:
        hi = min(hi, RIGHT_LOWER_X - 4 - w_ / 2)
    return clamp(x, lo, max(lo, hi))


# ------------------------------------------------------------------ components
def pill(c, g, x, y, text, c_, k=1.0, size=28, anchor="m", mono=False, fill_a=0.9, solid=False, rec=True):
    """Rounded pill centred at x,y (anchor m) or left at x (anchor l). Returns bbox."""
    if k <= 0:
        return None
    f = F(MONO if mono else INTER, size, 650)
    w_ = tw(text, f) + size * 1.25
    h_ = size * 1.75
    s = eb(k)
    x0 = x - w_ / 2 if anchor == "m" else x
    cx, cy = x0 + w_ / 2, y
    ww, hh = w_ * s, h_ * s
    b = (cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2)
    a = clamp(k * 2)
    g.glow(cx, cy, max(ww, hh) * 0.45, c_, 0.18 * a)
    if solid:
        g.rr(b, hh / 2, fill=A(c_, 0.95 * a))
    else:
        g.rr(b, hh / 2, fill=A(mix(c_, (12, 18, 40), 0.82), fill_a * a), outline=A(c_, a), w=2)
    if k > 0.35:
        T(c, (cx, cy + 1), text, f, A((10, 14, 30) if solid else (241, 245, 249), clamp((k - 0.35) * 3)), anchor="mm", rec=False)
    bb = (cx - w_ / 2, cy - h_ / 2, cx + w_ / 2, cy + h_ / 2)
    if rec and k >= 0.999:
        c.rec.append((bb, text[:40], "text", 0))
    return bb


def box_edge(n, tx, ty, pad=8):
    x, y = n["x"], n["y"]
    dx, dy = tx - x, ty - y
    if abs(dx) < 1e-6 and abs(dy) < 1e-6:
        return x, y
    h = BOX / 2 + pad
    t = min(h / abs(dx) if dx else 1e9, h / abs(dy) if dy else 1e9)
    return x + dx * t, y + dy * t


class Diagram:
    def __init__(self, c, spec):
        self.c, self.s = c, spec
        self.nodes = {n["id"]: place(dict(n)) for n in spec.get("nodes", [])}
        inst = c.idx == 0
        for i, n in enumerate(spec.get("nodes", [])):
            nd = self.nodes[n["id"]]
            t = tc(c, n.get("cue"))
            nd["t"] = t if t is not None else (-1 if inst else 0.05 + 0.07 * i)
        self.fails = {}
        for ev in spec.get("events", []):
            if ev["type"] == "fail":
                self.fails[ev["node"]] = (tc(c, ev["cue"]), ev["style"])
            elif ev["type"] == "heal":
                self.fails.pop(ev["node"], None)

    def failed(self, nid):
        f = self.fails.get(nid)
        if f and self.c.lt >= f[0]:
            return f[1], self.c.lt - f[0]
        return None, 0


def draw_node(c, g, n, D):
    k = Pk(c, n["t"], 0.5)
    if k <= 0:
        return
    s = eb(k)
    x, y = n["x"], n["y"]
    c_ = col(n["col"])
    st, ft = D.failed(n["id"])
    if st in ("melt", "overload"):
        amp = 5 if st == "melt" else 4
        x += amp * math.sin(c.lt * 47) * (0.6 + 0.4 * math.sin(c.lt * 3))
        y += amp * 0.5 * math.cos(c.lt * 39)
    h = BOX / 2 * s
    border = c_
    fill = CARD
    if st:
        pulse = 0.5 + 0.5 * math.sin(c.lt * 9)
        border = mix(c_, C["red"], clamp(ft * 3))
        if st == "down":
            border = mix(C["gray"], C["red"], 0.5 + 0.5 * pulse)
            fill = (22, 24, 34)
        g.glow(x, y, BOX * (1.05 + 0.15 * pulse), C["red"], (0.55 + 0.25 * pulse) * clamp(ft * 3))
    else:
        g.glow(x, y, BOX * 0.95, c_, 0.22 * k)
    if D.s.get("state") == "good" and not st:
        g.glow(x, y, BOX * 0.8, C["green"], 0.10 * k)
    g.rr((x - h, y - h, x + h, y + h), 30 * s, fill=A(fill, 0.96 * clamp(k * 2)), outline=A(border, clamp(k * 2)), w=3)
    g.rr((x - h + 6, y - h + 6, x + h - 6, y - h + 34 * s), 20 * s, fill=A((255, 255, 255), 0.035 * k))
    ic = c_ if st != "down" else (110, 116, 135)
    icon(g, n["icon"], x, y, 90 * s, ic, clamp(k * 2))
    if k >= 0.999:
        c.rec.append(((n["x"] - BOX / 2, n["y"] - BOX / 2, n["x"] + BOX / 2, n["y"] + BOX / 2), "node:" + n["id"], "shape", 0))
    if st == "down":
        x_mark(g, x, y, 100, C["red"], clamp(ft * 4), 11)
    if st == "melt":
        flames(g, x, y - h, c.lt, clamp(ft * 2))
        drips(g, x, y + h, c.lt, ft)
    elif st == "overload":
        flames(g, x, y - h, c.lt, clamp(ft * 2), small=True)
    if st:
        bx, by = x + h - 4, y - h + 4
        g.circ(bx, by, 19, fill=A(C["red"], clamp(ft * 3)))
        def fn(d, bx=bx, by=by, a=clamp(ft * 3)):
            d.text((bx, by), "!", font=F(JK, 26, 800), fill=A((255, 255, 255), a), anchor="mm")
        c.txt.append(fn)
    if k > 0.3:
        a = clamp((k - 0.3) * 2)
        lab = n.get("lab", "below")
        f1, f2 = F(INTER, 35, 700), F(INTER, 27, 500)
        if lab == "right":
            lx = n["x"] + BOX / 2 + 22
            if n.get("sub"):
                T(c, (lx, n["y"] - 18), n["label"], f1, A(C["white"], a), anchor="lm")
                T(c, (lx, n["y"] + 20), n["sub"], f2, A(MUTED, a), anchor="lm")
            else:
                T(c, (lx, n["y"]), n["label"], f1, A(C["white"], a), anchor="lm")
        elif lab == "left":
            lx = n["x"] - BOX / 2 - 22
            if n.get("sub"):
                T(c, (lx, n["y"] - 18), n["label"], f1, A(C["white"], a), anchor="rm")
                T(c, (lx, n["y"] + 20), n["sub"], f2, A(MUTED, a), anchor="rm")
            else:
                T(c, (lx, n["y"]), n["label"], f1, A(C["white"], a), anchor="rm")
        elif lab == "above":
            ly = n["y"] - BOX / 2 - 30
            T(c, (n["x"], ly), n["label"], f1, A(C["white"], a), anchor="mm")
        else:
            ly = n["y"] + BOX / 2 + 32
            T(c, (n["x"], ly), n["label"], f1, A(C["white"], a), anchor="mm")
            if n.get("sub"):
                T(c, (n["x"], ly + 36), n["sub"], f2, A(MUTED, a), anchor="mm")


def flames(g, x, y, t, a, small=False):
    if a <= 0:
        return
    sc = 0.65 if small else 1.0
    for i, (ox, hh, ph) in enumerate(((-32, 48, 0.0), (0, 74, 1.3), (32, 52, 2.1))):
        fl = 1 + 0.18 * math.sin(t * 13 + ph) + 0.08 * math.sin(t * 29 + ph * 2)
        hgt = hh * fl * sc
        bx = x + ox * sc
        for cc, kk in (((248, 81, 73), 1.0), ((251, 146, 60), 0.68), ((255, 214, 102), 0.38)):
            hw = 21 * sc * kk + 4
            hk = hgt * kk
            g.poly([(bx - hw, y + 6), (bx - hw * 0.6, y - hk * 0.45), (bx + 3 * math.sin(t * 17 + ph), y - hk),
                    (bx + hw * 0.6, y - hk * 0.45), (bx + hw, y + 6)], fill=A(cc, a * 0.95))
    g.glow(x, y - 30 * sc, 72 * sc, (251, 146, 60), 0.35 * a)


def drips(g, x, y, t, ft):
    for i, ox in enumerate((-38, -9, 23, 46)):
        ph = (t * (0.7 + 0.13 * i) + i * 0.37) % 1.0
        ln = 6 + 18 * eo(clamp(ft * 1.2 - i * 0.15)) * (0.6 + 0.4 * ph)
        if ln <= 8:
            continue
        cc = (248, 81, 73)
        g.line([(x + ox, y - 10), (x + ox, y + ln - 6)], A(cc, 0.9), 8)
        g.circ(x + ox, y + ln - 6, 6, fill=A(cc, 0.9))


def edge_geom(D, e, idx):
    a, b = D.nodes[e["a"]], D.nodes[e["b"]]
    p0 = box_edge(a, b["x"], b["y"])
    p1 = box_edge(b, a["x"], a["y"], pad=14)
    off = e.get("offset", 0)
    if not off:
        for f in D.s["edges"]:
            if f["a"] == e["b"] and f["b"] == e["a"]:
                off = 26
                break
    if off:
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L * off, dx / L * off
        p0, p1 = (p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny)
    return p0, p1


FLOW_TYPES = ("request", "response", "retry", "conveyor", "fanout")
PACKETS = ("dot", "mail", "key", "cookie", "package", "token", "doc", "lock", "skull", "bug", "card", "idcard", "user")


def edge_path(D, e, idx):
    """Return (pt(u) -> (x, y), tangent(u) -> (ux, uy), length). 'bend' (px) or flow 'retry' curves the edge."""
    p0, p1 = edge_geom(D, e, idx)
    ft = e.get("flow_type", "request")
    bend = e.get("bend", 120 if ft == "retry" else 0)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    cxp, cyp = (p0[0] + p1[0]) / 2 + nx * bend, (p0[1] + p1[1]) / 2 + ny * bend

    def pt(u):
        if not bend:
            return p0[0] + dx * u, p0[1] + dy * u
        m = 1 - u
        return (m * m * p0[0] + 2 * m * u * cxp + u * u * p1[0], m * m * p0[1] + 2 * m * u * cyp + u * u * p1[1])

    def tan(u):
        if not bend:
            return dx / L, dy / L
        tx = 2 * (1 - u) * (cxp - p0[0]) + 2 * u * (p1[0] - cxp)
        ty = 2 * (1 - u) * (cyp - p0[1]) + 2 * u * (p1[1] - cyp)
        l_ = math.hypot(tx, ty) or 1
        return tx / l_, ty / l_
    length = L if not bend else sum(math.hypot(pt((i + 1) / 24)[0] - pt(i / 24)[0], pt((i + 1) / 24)[1] - pt(i / 24)[1]) for i in range(24))
    return pt, tan, length


def packet(g, x, y, r, cc, a, shape, ux=1.0, uy=0.0):
    if shape in (None, "dot"):
        g.glow(x, y, r * 3.2, cc, 0.55 * a)
        g.circ(x, y, r * 0.62, fill=A(mix(cc, (255, 255, 255), 0.55), a))
        return
    g.glow(x, y, r * 3.6, cc, 0.5 * a)
    g.circ(x, y, r * 2.3, fill=A(CARD, 0.92 * a), outline=A(cc, a), w=2)
    icon(g, shape, x, y, r * 2.8, mix(cc, (255, 255, 255), 0.25), a)


def draw_edge(c, g, D, e, idx, layer):
    """layer 0 = dashed glowing line (straight or curved) + arrow head (+ conveyor rails), 1 = flowing packets.
    flow_type: request (default) | response (thin, returns, auto-offset) | retry (curved loop, packets keep
    re-firing) | conveyor (queue belt: rails + boxes moving at a steady pace) | fanout (expanded by the builder)."""
    pt, tan, L = edge_path(D, e, idx)
    p0, p1 = pt(0), pt(1)
    ft_ = e.get("flow_type", "request")
    shape = e.get("packet", "mail" if ft_ == "conveyor" else "dot")
    na, nb = D.nodes[e["a"]], D.nodes[e["b"]]
    t_app = tc(c, e.get("cue"))
    if t_app is None:
        t_app = max(na["t"], nb["t"]) + 0.25 if c.idx else -1
    tb = tc(c, e.get("burst")) if e.get("burst") else None
    if e.get("burst") and e.get("flow", 0) == 0 and e.get("cue") is None and not e.get("seq"):
        t_app = min(t_app, tb) if tb is not None else t_app
    k = Pk(c, t_app, 0.5)
    if k <= 0:
        return
    c_ = col(e.get("col", "green" if ft_ == "response" else "cyan"))
    stopped = e.get("stop") and c.lt >= tc(c, e["stop"])
    st, fti = D.failed(e["b"])
    bursting = tb is not None and c.lt >= tb
    if (st and D.s.get("state") == "bad") or bursting:
        c_ = mix(c_, C["red"], clamp(max(fti, (c.lt - tb) if bursting else 0) * 3))
    kk = eo(k)
    if layer == 0:
        if e.get("burst") and not bursting and e.get("flow", 0) == 0 and not e.get("seq"):
            return
        alpha = 0.35 if stopped else 0.88
        dash, gap = (10, 12) if ft_ == "response" else (18, 12)
        wdt = 5 if bursting else (3 if ft_ == "response" else 4)
        if ft_ == "conveyor":
            ux, uy = tan(0.5)
            for sgn in (-1, 1):
                q0 = (p0[0] - uy * 22 * sgn, p0[1] + ux * 22 * sgn)
                q1 = (p0[0] + (p1[0] - p0[0]) * kk - uy * 22 * sgn, p0[1] + (p1[1] - p0[1]) * kk + ux * 22 * sgn)
                g.line([q0, q1], A(c_, 0.55), 3)
            nr = int(L / 34)
            for j in range(nr):
                u = ((j + (0 if stopped else c.lt * 1.2)) / max(1, nr)) % 1.0
                if u > kk:
                    continue
                x, y = pt(u)
                g.line([(x - uy * 18, y + ux * 18), (x + uy * 18, y - ux * 18)], A(c_, 0.35), 2)
        mx, my = pt(0.5)
        g.glow(mx, my, min(L, 240) * 0.5, c_, 0.06 * kk)
        off = (c.lt * 50) % (dash + gap)
        s_ = -off
        while s_ < L * kk:
            a0, a1 = max(0, s_), min(L * kk, s_ + dash)
            if a1 > a0:
                pts_ = [pt(a0 / L + (a1 - a0) / L * q / 3) for q in range(4)]
                g.line(pts_, A(c_, alpha), wdt)
            s_ += dash + gap
        if kk > 0.95:
            hx, hy = p1
            ux, uy = tan(1.0)
            g.poly([(hx + ux * 6, hy + uy * 6), (hx - ux * 18 - uy * 11, hy - uy * 18 + ux * 11),
                    (hx - ux * 18 + uy * 11, hy - uy * 18 - ux * 11)], fill=A(c_, alpha))
        if ft_ == "retry" and kk > 0.95:
            rx, ry = pt(0.5)
            ux, uy = tan(0.5)
            ang0 = (c.lt * 240) % 360
            g.arc((rx - 20, ry - 20, rx + 20, ry + 20), ang0, ang0 + 280, A(c_, 0.95), 4)
        return
    if kk < 0.98:
        return
    pts = []
    flow = e.get("flow", 0)
    if ft_ == "retry" and not flow and not e.get("seq"):
        flow = 3
    if ft_ == "conveyor" and not flow:
        flow = 3
    if e.get("ramp"):
        r0, r1 = tc(c, e["ramp"][0]), tc(c, e["ramp"][1])
        flow = flow + (e.get("to", flow) - flow) * eio((c.lt - r0) / max(0.1, r1 - r0))
    if st == "down" and D.s.get("state") == "bad":
        flow = min(flow, 2)
    if not stopped and flow > 0:
        n = int(round(flow))
        speed = (0.30 if ft_ == "conveyor" else 0.55) + 0.04 * flow
        if ft_ == "retry":
            speed *= 1.6
        for j in range(n):
            u = (c.lt * speed + j / n + idx * 0.13) % 1.0
            pts.append((u, c_, 8))
    if bursting:
        for j in range(18):
            rng = random.Random(j * 7 + idx)
            u = (c.lt * (1.1 + 0.6 * rng.random()) + rng.random()) % 1.0
            if c.lt - tb < u * 0.8:
                continue
            pts.append((u, C["red"], 8))
    cut_t = tc(c, e.get("cut")) if e.get("cut") else None
    for cue, dur, cc in e.get("seq", []):
        t0 = tc(c, cue)
        u = (c.lt - t0) / dur
        if cut_t is not None and c.lt >= cut_t:
            uc = clamp((cut_t - t0) / dur, 0.15, 0.85)
            if u > uc:
                fade = clamp(1 - (c.lt - cut_t) / 0.6)
                if fade > 0:
                    pts.append((uc, col(cc), 11, fade))
                mx, my = pt(uc)
                x_mark(g, mx + 30, my, 30, C["red"], clamp((c.lt - cut_t) * 4), 6)
                continue
        if 0 <= u <= 1:
            pts.append((u, col(cc), 11))
    if e.get("once"):
        t0 = t_app + 0.3
        u = (c.lt - t0) / 1.0
        if 0 <= u <= 1:
            pts.append((u, c_, 11))
    for p in pts:
        u, cc, r = p[0], p[1], p[2]
        a = p[3] if len(p) > 3 else 1.0
        x, y = pt(u)
        packet(g, x, y, r, cc, a, shape if r >= 8 else "dot")


def leader(g, x0, y0, x1, y1, c_, k):
    if k <= 0:
        return
    xe, ye = x0 + (x1 - x0) * eo(k), y0 + (y1 - y0) * eo(k)
    g.line([(x0, y0), (xe, ye)], A(c_, 0.9), 3)
    if k >= 1:
        g.circ(x1, y1, 6, fill=A(c_, 1))


def code_card(c, g, ev, k):
    """Small terminal card: shown code lines (+ optional output lines in green). The builder RUNS the code."""
    if k <= 0:
        return
    f = F(MONO, ev.get("size", 28), 600)
    lines = ev["lines"]
    outl = ev.get("output", []) if ev.get("show_output", True) else []
    lh = ev.get("size", 28) * 1.45
    wmax = max([tw(l_, f) for l_ in lines + outl] + [200]) + 60
    x0 = clamp_box_x(ev.get("x", W / 2), wmax, ev["y"] + 60 + lh * (len(lines) + len(outl)), 0) - wmax / 2
    y0 = ev["y"] + 24 * (1 - eo(k))
    hh = 58 + lh * len(lines) + (lh * len(outl) + 24 if outl else 0) + 14
    a = clamp(k * 2)
    g.glow(x0 + wmax / 2, y0 + hh / 2, max(wmax, hh) * 0.5, C["blue"], 0.10 * a)
    g.rr((x0, y0, x0 + wmax, y0 + hh), 18, fill=A((9, 13, 30), 0.97 * a), outline=A((70, 90, 140), a), w=2)
    for i, cc in enumerate(("red", "amber", "green")):
        g.circ(x0 + 26 + i * 24, y0 + 24, 7, fill=A(C[cc], a))
    if ev.get("title"):
        T(c, (x0 + 110, y0 + 25), ev["title"], F(INTER, 22, 600), A(MUTED, a), anchor="lm")
    for i, l_ in enumerate(lines):
        kk = Pk(c, tc(c, ev["cues"][i]) if ev.get("cues") else None, 0.35) if k >= 1 else k
        T(c, (x0 + 28, y0 + 58 + lh * (i + 0.5)), l_, f, A(C["white"], kk * a), anchor="lm")
    if outl:
        ko = Pk(c, tc(c, ev.get("out_cue")) if ev.get("out_cue") else None, 0.35)
        yb = y0 + 58 + lh * len(lines) + 10
        g.line([(x0 + 20, yb), (x0 + wmax - 20, yb)], A((70, 90, 140), a), 1.5)
        for i, l_ in enumerate(outl):
            T(c, (x0 + 28, yb + 12 + lh * (i + 0.5)), l_, f, A(C["green"], ko * a), anchor="lm")


def draw_event(c, g, D, ev):
    ty = ev["type"]
    t0 = tc(c, ev.get("cue"))
    k = Pk(c, t0, 0.45) if ev.get("cue") is not None else 1.0
    lt = c.lt
    if ty == "callout":
        if k <= 0:
            return
        n = D.nodes[ev["node"]]
        c_ = col(ev["col"])
        x, y = n["x"] + ev.get("dx", 0), n["y"] + ev.get("dy", 0)
        f = F(INTER, 28, 650)
        w_ = tw(ev["text"], f) + 35
        bx = clamp_box_x(x, w_, y)
        ex, ey = box_edge(n, bx, y, pad=4)
        sx = bx if abs(bx - n["x"]) < w_ / 2 else (bx - w_ / 2 if bx > n["x"] else bx + w_ / 2)
        sy = y + (25 if y < n["y"] else -25) if abs(bx - n["x"]) < w_ / 2 else y
        leader(g, sx, sy, ex, ey, c_, clamp(k * 1.6))
        pill(c, g, bx, y, ev["text"], c_, k)
    elif ty == "chip":
        f = F(MONO if ev.get("mono") else INTER, ev.get("size", 28), 650)
        w_ = tw(ev["text"], f) + ev.get("size", 28) * 1.25
        pill(c, g, clamp_box_x(ev["x"], w_, ev["y"]), ev["y"], ev["text"], col(ev["col"]), k, size=ev.get("size", 28),
             mono=ev.get("mono", False), solid=ev.get("solid", False))
    elif ty == "tip":
        if k <= 0:
            return
        f = F(INTER, 28, 650)
        w_ = min(W - 120, tw(ev["text"], f) + 96)
        y_ = ev.get("y", 1262)
        x0 = clamp_box_x(W / 2, w_, y_) - w_ / 2
        y0 = y_ + 20 * (1 - eo(k))
        g.rr((x0, y0, x0 + w_, y0 + 56), 28, fill=A((20, 28, 58), 0.95 * k), outline=A(C["violet"], k), w=2)
        g.glow(x0 + 34, y0 + 28, 30, C["amber"], 0.4 * k)
        g.circ(x0 + 34, y0 + 23, 11, fill=A(C["amber"], k))
        g.rr((x0 + 29, y0 + 33, x0 + 39, y0 + 42), 2, fill=A(C["amber"], k))
        T(c, (x0 + 62, y0 + 28), ev["text"], f, A(C["white"], k), anchor="lm")
    elif ty == "clock":
        if k <= 0:
            return
        x, y = ev["x"], ev["y"]
        if ev.get("until") is not None:
            ta, tb = tc(c, ev.get("from", 0.0)), tc(c, ev["until"])
            secs = int(ev["max"] * eio((lt - ta) / max(0.1, tb - ta)) ** 0.8) if lt > ta else 0
            label = f"T + {secs // 60:02d}:{secs % 60:02d}"
            cc = C["red"] if lt >= tb else C["cyan"]
        else:
            label, cc = ev["label"], C["violet"]
        f = F(MONO, 32, 700)
        w_ = tw(label, f) + 96
        x = clamp_box_x(x, w_, y, 64)
        g.rr((x - w_ / 2, y - 32, x + w_ / 2, y + 32), 32, fill=A((16, 24, 50), 0.95 * k), outline=A(cc, k), w=2)
        icon(g, "clock", x - w_ / 2 + 36, y, 36, cc, k)
        T(c, (x - w_ / 2 + 66, y + 1), label, f, A(C["white"], k), anchor="lm")
    elif ty == "meter":
        n = D.nodes[ev["node"]]
        ta = tc(c, ev["t0"]) if ev.get("t0") is not None else 0.0
        tb = tc(c, ev["until"])
        if lt < ta:
            return
        v = eio((lt - ta) / max(0.1, tb - ta)) if lt < tb else 1.0
        mw = 180
        x0 = clamp_box_x(n["x"] + ev.get("dx", 0), mw, n["y"]) - mw / 2
        y0 = n["y"] + ev.get("dy", -BOX / 2 - 56)
        if D.failed(n["id"])[0] in ("melt", "overload") and ev.get("dy") is None:
            y0 -= 50
        a = clamp((lt - ta) * 3)
        g.rr((x0, y0, x0 + mw, y0 + 18), 9, fill=A((40, 50, 80), a))
        cc = mix(C["green"], C["amber"], clamp(v * 2)) if v < 0.5 else mix(C["amber"], C["red"], clamp(v * 2 - 1))
        g.rr((x0, y0, x0 + mw * v, y0 + 18), 9, fill=A(cc, a))
        f = F(MONO, 22, 700)
        T(c, (x0, y0 - 18), ev["label"], f, A(MUTED, a), anchor="lm")
        T(c, (x0 + mw, y0 - 18), f"{int(v * ev.get('max', 100))}{ev.get('unit', '%')}", f, A(cc, a), anchor="rm")
    elif ty in ("check", "xmark"):
        if k <= 0:
            return
        n = D.nodes[ev["node"]]
        bx, by = n["x"] + BOX / 2 - 4, n["y"] - BOX / 2 + 4
        cc = C["green"] if ty == "check" else C["red"]
        g.circ(bx, by, 21 * eb(k), fill=A(cc, k))
        if ty == "check":
            check_mark(g, bx, by, 20, (10, 30, 20), k, 4)
        else:
            x_mark(g, bx, by, 17, (255, 255, 255), k, 4)
    elif ty == "waiting":
        if k <= 0:
            return
        for nid in ev["nodes"]:
            n = D.nodes[nid]
            bx, by = n["x"] + BOX / 2 + 2, n["y"] - BOX / 2 + 2
            g.circ(bx, by, 19, fill=A((16, 24, 50), k), outline=A(C["amber"], k), w=2)
            a0 = (lt * 360) % 360
            g.arc((bx - 11, by - 11, bx + 11, by + 11), a0, a0 + 250, A(C["amber"], k), 3)
        if k > 0.5 and ev.get("text"):
            n = D.nodes[ev["nodes"][-1]]
            pill(c, g, n["x"] + ev.get("dx", 0), n["y"] + ev.get("dy", BOX / 2 + 96), ev["text"], C["amber"], clamp((k - 0.5) * 2), size=24)
    elif ty == "ttl":
        n = D.nodes[ev["node"]]
        ta, tb = tc(c, ev["t0"]), tc(c, ev["cue"])
        if lt < ta:
            return
        v = clamp((lt - ta) / max(0.1, tb - ta))
        a = clamp((lt - ta) * 3)
        bx, by = n["x"] - BOX / 2 - 6, n["y"] - BOX / 2 + 6
        expired = lt >= tb
        cc = C["red"] if expired else mix(C["green"], C["amber"], v)
        g.circ(bx, by, 32, fill=A((16, 24, 50), a))
        g.arc((bx - 28, by - 28, bx + 28, by + 28), -90, -90 + 360 * (1 - v), A(cc, a), 5)
        secs = 0 if expired else int(round(ev["secs"] * (1 - v)))
        T(c, (bx, by + 1), f"{secs}s", F(MONO, 20, 800), A(C["white"], a), anchor="mm")
    elif ty == "math":
        if k <= 0:
            return
        f = F(MONO, ev.get("size", 30), 700)
        txt = ev["text"]
        nshow = int(len(txt) * clamp(k * 1.4))
        w_ = tw(txt, f) + 64
        x, y = clamp_box_x(ev.get("x", W / 2), w_, ev["y"], 68), ev["y"]
        g.rr((x - w_ / 2, y - 34, x + w_ / 2, y + 34), 16, fill=A((14, 20, 44), 0.95 * clamp(k * 3)), outline=A(C["amber"], clamp(k * 3)), w=2)
        g.rr((x - w_ / 2, y - 34, x - w_ / 2 + 8, y + 34), 4, fill=A(C["amber"], clamp(k * 3)))
        T(c, (x - w_ / 2 + 32, y + 1), txt[:nshow], f, A(C["amber"], 1), anchor="lm", rec=False)
        c.rec.append(((x - w_ / 2, y - 34, x + w_ / 2, y + 34), "math", "text", 0))
    elif ty == "stamp":
        if k <= 0:
            return
        s = 1 + 0.6 * (1 - eo(k))
        a = clamp(k * 2.5)
        spr = stamp_sprite(ev["text"])
        sw, sh = int(spr.size[0] * s), int(spr.size[1] * s)
        x = clamp_box_x(ev["x"], spr.size[0], ev["y"], spr.size[1])
        def fn(d, spr=spr, sw=sw, sh=sh, a=a, x=x):
            im = spr.resize((sw, sh), Image.BILINEAR) if s != 1 else spr.copy()
            if a < 1:
                im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
            c.img1.alpha_composite(im, (int(x - sw / 2), int(ev["y"] - sh / 2)))
        c.txt.append(fn)
        c.rec.append(((x - spr.size[0] / 2 + 20, ev["y"] - spr.size[1] / 2 + 20, x + spr.size[0] / 2 - 20,
                       ev["y"] + spr.size[1] / 2 - 20), "stamp", "text", 0))
    elif ty == "lockbadge":
        if k <= 0:
            return
        e = D.s["edges"][ev["edge"]]
        p0, p1 = edge_geom(D, e, ev["edge"])
        mx, my = (p0[0] + p1[0]) / 2 + ev.get("dx", 0), (p0[1] + p1[1]) / 2 + ev.get("dy", 46)
        b = pill(c, g, mx + 20, my, ev["text"], C["green"], k, size=26)
        if b:
            icon(g, "lock", b[0] + 4, my, 32, C["green"], k)
    elif ty == "counter":
        n = D.nodes[ev["node"]]
        val, kk = 0, 0.0
        for cue, v in ev["steps"]:
            t_ = tc(c, cue)
            if lt >= t_:
                val, kk = v, Pk(c, t_, 0.35)
        if val == 0:
            return
        bad_at = ev.get("bad_at", 2)
        cc = C["red"] if val >= bad_at else C["green"]
        pill(c, g, n["x"] + ev.get("dx", 0), n["y"] + ev.get("dy", -190), f"{ev['prefix']}{val}", cc,
             1.0 if kk >= 1 else max(kk, 0.6), size=30, mono=True)
    elif ty == "spof":
        for i, nid in enumerate(ev["nodes"]):
            kk = Pk(c, t0 + i * 0.18, 0.4)
            if kk <= 0:
                continue
            n = D.nodes[nid]
            pill(c, g, n["x"], n["y"] + BOX / 2 + ev.get("dy", 112), ev.get("text", "SPOF"), C["red"], kk, size=24, solid=True)
    elif ty == "zones":
        if k <= 0:
            return
        for (x0, y0, x1, y1, lab) in ev["boxes"]:
            dash_rect(g, x0, y0, x1, y1, A(C["gray"], 0.55 * k), lt)
            T(c, (x0 + 18, y0 + 22), lab, F(INTER, 24, 650), A(MUTED, k), anchor="lm")
    elif ty == "steps":
        if k <= 0:
            return
        f = F(INTER, 28, 600)
        x0, y0 = ev["x"], ev["y"]
        wmax = max(tw(l_, f) for l_ in ev["lines"] + [ev.get("title", "")]) + 56
        x0 = clamp_box_x(x0 + wmax / 2, wmax, y0 + 60 + 46 * len(ev["lines"]), 0) - wmax / 2
        hh = 58 + 46 * len(ev["lines"])
        g.rr((x0, y0, x0 + wmax, y0 + hh), 18, fill=A((16, 24, 50), 0.95 * k), outline=A(col(ev["col"]), k), w=2)
        if ev.get("title"):
            T(c, (x0 + 26, y0 + 28), ev["title"], F(MONO, 24, 700), A(col(ev["col"]), k), anchor="lm")
        for i, l_ in enumerate(ev["lines"]):
            kk = Pk(c, tc(c, ev["cues"][i]), 0.4)
            if kk > 0:
                T(c, (x0 + 26 + 12 * (1 - eo(kk)), y0 + 78 + i * 46), l_, f, A(C["white"], kk), anchor="lm")
    elif ty == "code":
        code_card(c, g, ev, k)


def dash_rect(g, x0, y0, x1, y1, fill, t):
    per = 26
    for (a, b) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        s = -((t * 20) % per)
        while s < L:
            s0, s1 = max(0, s), min(L, s + 15)
            if s1 > s0:
                g.line([(a[0] + ux * s0, a[1] + uy * s0), (a[0] + ux * s1, a[1] + uy * s1)], fill, 2)
            s += per


@lru_cache(maxsize=16)
def stamp_sprite(text):
    f = F(JK, 58, 800)
    w_ = int(tw(text, f) + 64)
    h_ = 100
    im = Image.new("RGBA", (w_ + 40, h_ + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, 20 + w_, 20 + h_], 14, fill=(248, 81, 73, 235), outline=(255, 255, 255, 255), width=4)
    d.text((20 + w_ / 2, 20 + h_ / 2 + 2), text, font=f, fill=(255, 255, 255, 255), anchor="mm")
    return im.rotate(-6, resample=Image.BICUBIC, expand=True)


def wrap2(text, f, maxw):
    """Wrap to at most 2 lines; when 2 lines are needed, balance them (no orphan word on line 2)."""
    lines = wrap(text, f, maxw)
    if len(lines) != 2:
        return lines
    ws = text.split()
    best = None
    for i in range(1, len(ws)):
        a_, b_ = " ".join(ws[:i]), " ".join(ws[i:])
        wa, wb = tw(a_, f), tw(b_, f)
        if max(wa, wb) <= maxw and (best is None or max(wa, wb) < best[0]):
            best = (max(wa, wb), [a_, b_])
    return best[1] if best else lines


# ------------------------------------------------------------------ headers (tag pill + gradient headline, top band)
HEAD_X, HEAD_Y, HEAD_SIZE, HEAD_LH = 64, 300, 72, 86


def header(c, g, s):
    tag = s.get("tag")
    state = s.get("state")
    tcol = C["red"] if state == "bad" else C["green"] if state == "good" else col(s.get("tagcol", "cyan"))
    k = Pk(c, 0.0 if c.idx else -1, 0.35)
    if tag:
        f = F(INTER, 25, 750)
        w_ = tw(tag, f) + 70
        x0, y0 = HEAD_X, 228
        g.rr((x0, y0, x0 + w_ * eo(k), y0 + 46), 23, fill=A(mix(tcol, (10, 15, 34), 0.75), k), outline=A(tcol, k), w=2)
        if state == "bad":
            x_mark(g, x0 + 24, y0 + 23, 14, tcol, k, 4)
        elif state == "good":
            check_mark(g, x0 + 24, y0 + 23, 18, tcol, k, 4)
        else:
            g.circ(x0 + 24, y0 + 23, 7, fill=A(tcol, k))
        if k > 0.4:
            T(c, (x0 + 46, y0 + 24), tag, f, A(C["white"], k), anchor="lm")
    grad = s.get("grad") or ("fire" if state == "bad" else "fresh" if state == "good" else "brand")
    size = s.get("head_size", HEAD_SIZE)
    lines = wrap2(s["head"], F(JK, size, 800), W - 2 * HEAD_X)
    for j, ln in enumerate(lines[:2]):
        GT(c, HEAD_X, HEAD_Y + j * HEAD_LH * size / HEAD_SIZE, ln, size, grad,
           Pk(c, (0.08 + 0.1 * j) if c.idx else -1, 0.55), role="heading")


# ------------------------------------------------------------------ scene kinds
def scene_diagram(c, g, s):
    D = Diagram(c, s)
    header(c, g, s)
    evs = s.get("events", [])
    for ev in evs:
        if ev["type"] == "zones":
            draw_event(c, g, D, ev)
    for i, e in enumerate(s.get("edges", [])):
        draw_edge(c, g, D, e, i, 0)
    for n in D.nodes.values():
        draw_node(c, g, n, D)
    for i, e in enumerate(s.get("edges", [])):
        draw_edge(c, g, D, e, i, 1)
    for ev in evs:
        if ev["type"] not in ("zones", "fail", "heal"):
            draw_event(c, g, D, ev)


def scene_card(c, g, s):
    """Numbered point card: big number tile + kicker pill + gradient headline + sub line + progress dots."""
    c_ = col(s["col"])
    inst = c.idx == 0
    k = Pk(c, -1 if inst else 0.0, 0.55)
    s_ = eb(k)
    cx, cy = W / 2, 660 - 60 * (1 - eo(k))
    hw = 185 * s_
    g.glow(cx, cy, 340, c_, 0.35 * k)
    g.rr((cx - hw, cy - hw, cx + hw, cy + hw), 60 * s_, fill=A(mix(c_, (10, 15, 34), 0.25), k), outline=A(mix(c_, (255, 255, 255), 0.4), k), w=3)
    g.rr((cx - hw + 10, cy - hw + 10, cx + hw - 10, cy - hw * 0.15), 50 * s_, fill=A((255, 255, 255), 0.10 * k))
    icon(g, s["icon"], cx + hw * 0.55, cy + hw * 0.55, 74 * s_, (255, 255, 255), 0.55 * k)
    if k > 0.3:
        T(c, (cx, cy - 8), f"{s['n']:02d}", F(JK, 200, 800), A((255, 255, 255), clamp((k - 0.3) * 2)), anchor="mm")
    if s.get("kicker"):
        pill(c, g, W / 2, 925, s["kicker"], c_, Pk(c, -1 if inst else 0.15, 0.4), size=28)
    f = F(JK, 76, 800)
    lines = wrap2(s["head"], f, int(2 * (RIGHT_LOWER_X - 10 - W / 2)) - 12)  # symmetric: stay left of the IG/FB button column
    for j, ln in enumerate(lines[:2]):
        GT(c, W / 2, 985 + j * 92, ln, 76, s.get("grad") or ("violet" if s["n"] % 2 == 0 else "brand"),
           Pk(c, -1 if inst else 0.25 + 0.12 * j, 0.5), anchor="m", role="heading")
    ks = Pk(c, -1 if inst else 0.55, 0.5)
    yb = 985 + 92 * len(lines[:2]) + 40
    if ks > 0 and s.get("sub"):
        T(c, (W / 2, yb), s["sub"], F(INTER, 34, 500), A(MUTED, ks), anchor="mm")
    tot = s.get("of", 0)
    for i in range(tot):
        x = W / 2 - (tot * 64 - 16) / 2 + i * 64
        on = i + 1 == s["n"]
        g.rr((x, yb + 60, x + 48, yb + 70), 5, fill=A(c_ if on else (60, 72, 110), 1 if on else 0.8))


def scene_panels(c, g, s):
    """Wrong vs fix, stacked: red panel (top) then green panel (bottom)."""
    header(c, g, {"tag": s.get("tag"), "tagcol": s.get("tagcol", "amber"), "head": s["head"], "grad": s.get("grad", "violet")})
    for side, (y0_, y1_) in (("top", (480, 880)), ("bottom", (920, 1320))):
        p = s[side]
        c_ = col(p["col"])
        t0 = tc(c, p.get("cue"), 0.3) if side == "bottom" else c.at(0.02)
        k = Pk(c, t0, 0.5)
        if k <= 0:
            continue
        x0, x1 = 64, W - 64
        y0, y1 = y0_ + 30 * (1 - eo(k)), y1_ + 30 * (1 - eo(k))
        g.glow(W / 2, (y0 + y1) / 2, 360, c_, 0.10 * k)
        g.rr((x0, y0, x1, y1), 26, fill=A(CARD, 0.96 * k), outline=A(c_, k), w=2)
        g.rr((x0, y0, x1, y0 + 84), 26, fill=A(c_, 0.9 * k))
        g.d.rectangle([x0 * SS, (y0 + 50) * SS, x1 * SS, (y0 + 84) * SS], fill=A(c_, 0.9 * k))
        icon(g, p["icon"], x0 + 52, y0 + 42, 46, (255, 255, 255), k)
        T(c, (x0 + 94, y0 + 43), p["title"], F(JK, 40, 800), A((255, 255, 255), k), anchor="lm")
        cues = p.get("cues") or [None] * len(p["lines"])
        for i, ln in enumerate(p["lines"][:3]):
            ti = tc(c, cues[i]) if cues[i] else t0 + 0.5 + i * 0.55
            kk = Pk(c, ti, 0.4)
            if kk <= 0:
                continue
            yy = y0 + 150 + i * 90
            g.circ(x0 + 54, yy, 20, fill=A(mix(c_, (10, 15, 34), 0.6), kk), outline=A(c_, kk), w=2)
            if p.get("mark", "x" if side == "top" else "check") == "check":
                check_mark(g, x0 + 54, yy, 19, c_, kk, 3.5)
            else:
                x_mark(g, x0 + 54, yy, 14, c_, kk, 3.5)
            T(c, (x0 + 94 + 10 * (1 - eo(kk)), yy), ln, F(INTER, 36, 600), A(C["white"], kk), anchor="lm")


def scene_recap(c, g, s):
    """Cheat-sheet recap card: up to 4 rows (number + icon, wrong way struck through, the fix with a green check)."""
    GT(c, W / 2, 236, s["head"], 70, s.get("grad", "brand"), Pk(c, 0.0, 0.55), anchor="m", role="heading")
    if s.get("sub"):
        T(c, (W / 2, 352), s["sub"], F(INTER, 30, 600), A(MUTED, Pk(c, 0.1, 0.4)), anchor="mm")
    items = s["items"][:4]
    n = len(items)
    rh, gap = (205, 22) if n <= 3 else (190, 18)
    y_top = 410 if n == 4 else 430
    ts = c.seq(items, 0.06, 0.8)
    for i, it in enumerate(items):
        x0, x1 = 64, W - 64
        y0 = y_top + i * (rh + gap)
        y1 = y0 + rh
        c_ = col(it["col"])
        kk = Pk(c, ts[i], 0.5)
        if kk <= 0:
            g.rr((x0, y0, x1, y1), 24, fill=A(CARD, 0.35), outline=A((50, 62, 100), 0.6), w=2)
            continue
        dy = 24 * (1 - eo(kk))
        y0 += dy; y1 += dy
        g.glow((x0 + x1) / 2, (y0 + y1) / 2, 300, c_, 0.10 * kk)
        g.rr((x0, y0, x1, y1), 24, fill=A(CARD, 0.97 * kk), outline=A(c_, kk), w=2)
        g.rr((x0 + 22, y0 + 22, x0 + 112, y0 + 112), 22, fill=A(mix(c_, (10, 15, 34), 0.7), kk), outline=A(c_, kk), w=2)
        icon(g, it["icon"], x0 + 67, y0 + 67, 54, c_, kk)
        T(c, (x0 + 67, y0 + 150), f"{it.get('n', i + 1):02d}", F(JK, 38, 800), A(c_, kk), anchor="mm")
        f = F(INTER, 28, 500)
        if it.get("bad"):
            T(c, (x0 + 140, y0 + 46), it["bad"], f, A((248, 140, 130), kk), anchor="lm")
            wb_ = tw(it["bad"], f)
            g.line([(x0 + 140, y0 + 48), (x0 + 140 + wb_ * eo(clamp(kk * 1.5 - 0.3)), y0 + 48)], A(C["red"], kk), 3)
        g.circ(x0 + 162, y0 + 120, 21, fill=A(C["green"], kk))
        check_mark(g, x0 + 162, y0 + 120, 20, (10, 30, 20), kk, 4)
        f2 = F(JK, 36, 800)
        lines = wrap(it["fix"], f2, x1 - x0 - 230)
        for j, ln in enumerate(lines[:2]):
            T(c, (x0 + 200, y0 + 120 + (j - (len(lines[:2]) - 1) / 2) * 44), ln, f2, A(C["white"], kk), anchor="lm")
    yb = y_top + n * (rh + gap) + 40
    cta = s.get("cta")            # optional pill on the spoken CTA (e.g. "Save this"), drawn above the foot
    if cta:
        pill(c, g, W / 2, min(yb, 1190), cta["text"], col(cta.get("col", "violet")), Pk(c, tc(c, cta.get("cue"), 0.6), 0.45),
             size=28, solid=False)
        yb += 90
    ft = s.get("foot")            # optional loop-line pill (solid)
    if ft:
        pill(c, g, W / 2, min(yb, 1280), ft["text"], col(ft.get("col", "cyan")), Pk(c, tc(c, ft.get("cue"), 0.85), 0.45),
             size=30, solid=ft.get("solid", True))


SCENES = {"diagram": scene_diagram, "card": scene_card, "panels": scene_panels, "recap": scene_recap}


# ------------------------------------------------------------------ overlays (1x)
def captions(c, d, chunks):
    """Kinetic captions: 3 words, the active word in a gradient pill (band y 1340-1560)."""
    t = c.lt - c.v0
    cur, kin = None, 0
    for k, ch in enumerate(chunks):
        st = ch[0]["s"] - 0.06
        en = chunks[k + 1][0]["s"] - 0.06 if k + 1 < len(chunks) else ch[-1]["e"] + 0.45
        if st <= t < en:
            cur, kin = ch, clamp((t - st) / 0.14)
            break
    if cur is None:
        return
    words = [w["w"].strip(",;:.!?\"") for w in cur]
    hi = 0
    for i, w in enumerate(cur):
        if w["s"] <= t + 0.02:
            hi = i
    size = 74
    f = F(JK, size, 800)
    gap = 24
    tot = sum(tw(w_.upper(), f) for w_ in words) + gap * (len(words) - 1)
    while tot > W - 2 * 90 and size > 44:
        size -= 4
        f = F(JK, size, 800)
        tot = sum(tw(w_.upper(), f) for w_ in words) + gap * (len(words) - 1)
    x = W / 2 - tot / 2
    y = CAP_Y + 10 * (1 - eo(kin))
    for i, w_ in enumerate(words):
        ww = tw(w_.upper(), f)
        if i == hi:
            kk = clamp((t - cur[i]["s"]) / 0.12)
            pad = 14 + 4 * (1 - kk)
            spr = pill_grad(int(ww + 2 * pad), int(size * 1.32))
            c.img1.alpha_composite(spr, (int(x - pad), int(y - size * 0.66)))
            d.text((x, y), w_.upper(), font=f, fill=(255, 255, 255, 255), anchor="lm", stroke_width=2, stroke_fill=(6, 10, 24, 120))
        else:
            d.text((x, y), w_.upper(), font=f, fill=(255, 255, 255, int(255 * 0.92 * eo(kin))), anchor="lm",
                   stroke_width=4, stroke_fill=(6, 10, 24, 220))
        c.rec.append(((x, y - size * 0.6, x + ww, y + size * 0.6), w_, "caption", 0))
        x += ww + gap


@lru_cache(maxsize=256)
def pill_grad(w_, h_):
    w_ = max(8, w_ - w_ % 4)
    stops = GRADS["brand"]
    xs = np.linspace(0, 1, w_)[:, None]
    a, b, cc = (np.array(s_, float) for s_ in stops)
    rgb = np.where(xs < 0.5, a + (b - a) * (xs / 0.5), b + (cc - b) * ((xs - 0.5) / 0.5))
    arr = np.broadcast_to(rgb[None, :, :], (h_, w_, 3)).astype(np.uint8)
    im = Image.fromarray(np.ascontiguousarray(arr), "RGB").convert("RGBA")
    m = Image.new("L", (w_, h_), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w_ - 1, h_ - 1], h_ // 2, fill=235)
    im.putalpha(m)
    return im


def overlays(c, d):
    k = clamp(c.t / c.total)
    spr = pill_grad(max(8, int(W * k)), 8) if k > 0.005 else None
    if spr:
        c.img1.alpha_composite(spr, (0, 0))
    d.text((W - 60, 196), "@bytecodemedia", font=F(INTER, 26, 650), fill=(148, 163, 196, 220), anchor="rm")
    if c.idx > 0 and c.lt < 0.4:
        kx = eio(c.lt / 0.4)
        x = -300 + (W + 600) * kx
        band = sweep_sprite()
        c.img1.alpha_composite(band, (int(x - band.size[0] / 2), 0))


@lru_cache(maxsize=1)
def sweep_sprite():
    w_ = 300
    xs = np.linspace(-1, 1, w_)
    a = np.exp(-xs ** 2 / 0.18) * 70
    arr = np.zeros((H, w_, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = 120, 200, 255
    arr[..., 3] = np.broadcast_to(a[None, :], (H, w_)).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def render(B, t):
    """Render one 1080x1920 frame at global time t. B = the builder module (G, scene_at)."""
    G = B.G
    tl, script, L, pal, Fn = G["tl"], G["script"], G["L"], G["pal"], G["fonts"]
    i = B.scene_at(t, tl)
    sc = tl["scenes"][i]
    lt = t - sc["start"]
    s = dict(script["scenes"][i])
    spec = s["ig"]
    big = background(spec.get("state", "neutral")).copy()
    c = R.Ctx(big, L, pal, Fn, s, i, lt, sc, G["words"][i], tl["total"], t)
    c.txt = []
    g = G2(big)
    SCENES[spec["kind"]](c, g, spec)
    img = big.reduce(SS).convert("RGBA")
    c.img1 = img
    d = ImageDraw.Draw(img, "RGBA")
    for fn in c.txt:
        fn(d)
    overlays(c, d)
    captions(c, d, G["chunks"][i])
    out = img.convert("RGB")
    c.txt = None
    c.img1 = None
    c.d = None
    c.img = out
    G["_n"] = G.get("_n", 0) + 1
    if G["_n"] % 20 == 0:
        gc.collect()
    return out, c


def warm():
    for st in ("neutral", "bad", "good"):   # build once in the parent; forked workers share it
        background(st)
