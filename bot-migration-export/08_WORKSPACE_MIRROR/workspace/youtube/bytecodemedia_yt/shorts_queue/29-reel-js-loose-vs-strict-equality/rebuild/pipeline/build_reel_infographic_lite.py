#!/usr/bin/env python3
"""ByteCode Media INFOGRAPHIC Reel builder (rebuilt 2026-10-12 after the box wipe).
CLI: build_reel_infographic.py --script reels/<slug>/script.json --out reels/<slug> --platform instagram|facebook [--plan]
Look: dark topic-palette bg (palettes.py) · glowing procedural icons (no vendor logos) · dashed arrows with
flowing packets · WRONG design in red first, then FIX in green · kinetic 3-word captions in band 1380-1472 ·
recap card · numpy-synth SFX (whoosh / glitch / chime / pop) under Kokoro af_heart 0.82. CPU only.
Outputs in <out>/out/: reel.mp4, cover.png, caption_seo.txt, build_summary.json, qa frames."""
from __future__ import annotations
import argparse, json, math, re, subprocess, sys, time
from pathlib import Path
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
import palettes, seo_tags, viral_checks  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 24000
VOICE, SPEED = "af_heart", 0.82
KOK = PIPE / "v5/assets/kokoro"
FD = "/usr/share/fonts/truetype/sand-box/google/"
JK = FD + "Plus Jakarta Sans/PlusJakartaSans-VariableFont_wght.ttf"
MONO = FD + "JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"
RED, GREEN, WHITE = (248, 81, 73), (74, 222, 128), (245, 248, 255)
CAP_Y = 1426  # caption band 1380-1472
_fc = {}


def F(size, w=800, path=JK):
    k = (path, int(size), w)
    if k not in _fc:
        f = ImageFont.truetype(path, max(8, int(size)))
        try:
            f.set_variation_by_axes([min(w, 800) if path == JK else min(w, 800)])
        except Exception:
            pass
        _fc[k] = f
    return _fc[k]


def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eb(x):
    x = cl(x) - 1; s = 1.7
    return x * x * ((s + 1) * x + s) + 1
def mix(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * cl(k)) for i in range(3))
def rgba(c, a): return tuple(c[:3]) + (int(255 * cl(a)),)

# ---------------------------------------------------------------- icons (procedural, glow-able)

def icon(d, kind, cx, cy, s, c, a=1.0):
    col = rgba(c, a); w = max(3, int(s * 0.08)); r = s / 2
    L = lambda pts: d.line(pts, fill=col, width=w, joint="curve")
    if kind == "brain":
        for dx in (-0.22, 0.22):
            d.ellipse([cx + dx * s - r * .55, cy - r * .7, cx + dx * s + r * .55, cy + r * .7], outline=col, width=w)
        L([(cx, cy - r * .7), (cx, cy + r * .7)])
        for k in (-1, 1):
            L([(cx + k * r * .2, cy - r * .2), (cx + k * r * .55, cy - r * .05)])
            L([(cx + k * r * .2, cy + r * .25), (cx + k * r * .5, cy + r * .35)])
    elif kind == "chip":
        d.rounded_rectangle([cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55], r * .12, outline=col, width=w)
        d.text((cx, cy), "AI", font=F(s * .32), fill=col, anchor="mm")
        for i in (-1, 0, 1):
            o = i * r * .3
            for p in [((cx + o, cy - r * .55), (cx + o, cy - r * .85)), ((cx + o, cy + r * .55), (cx + o, cy + r * .85)),
                      ((cx - r * .55, cy + o), (cx - r * .85, cy + o)), ((cx + r * .55, cy + o), (cx + r * .85, cy + o))]:
                L(list(p))
    elif kind == "user":
        d.ellipse([cx - r * .3, cy - r * .8, cx + r * .3, cy - r * .2], outline=col, width=w)
        d.arc([cx - r * .7, cy - r * .05, cx + r * .7, cy + r * 1.3], 180, 360, fill=col, width=w)
    elif kind == "chat":
        d.rounded_rectangle([cx - r * .8, cy - r * .6, cx + r * .8, cy + r * .4], r * .25, outline=col, width=w)
        L([(cx - r * .4, cy + r * .4), (cx - r * .55, cy + r * .8), (cx - r * .05, cy + r * .4)])
        for i in (-1, 0, 1): d.ellipse([cx + i * r * .38 - w, cy - r * .1 - w, cx + i * r * .38 + w, cy - r * .1 + w], fill=col)
    elif kind == "coin":
        d.ellipse([cx - r * .75, cy - r * .75, cx + r * .75, cy + r * .75], outline=col, width=w)
        d.text((cx, cy + 2), "$", font=F(s * .7), fill=col, anchor="mm")
    elif kind == "clock":
        d.ellipse([cx - r * .75, cy - r * .75, cx + r * .75, cy + r * .75], outline=col, width=w)
        L([(cx, cy - r * .5), (cx, cy), (cx + r * .35, cy + r * .2)])
    elif kind == "doc":
        d.polygon([(cx - r * .55, cy - r * .8), (cx + r * .25, cy - r * .8), (cx + r * .55, cy - r * .5),
                   (cx + r * .55, cy + r * .8), (cx - r * .55, cy + r * .8)], outline=col, width=w)
        for i in range(3): L([(cx - r * .3, cy - r * .2 + i * r * .3), (cx + r * .3, cy - r * .2 + i * r * .3)])
    elif kind == "search":
        d.ellipse([cx - r * .65, cy - r * .65, cx + r * .25, cy + r * .25], outline=col, width=w)
        L([(cx + r * .15, cy + r * .15), (cx + r * .7, cy + r * .7)])
    elif kind == "db":
        for yy in (-.55, 0, .55): d.ellipse([cx - r * .7, cy + yy * r - r * .2, cx + r * .7, cy + yy * r + r * .2], outline=col, width=w)
        L([(cx - r * .7, cy - r * .55), (cx - r * .7, cy + r * .55)]); L([(cx + r * .7, cy - r * .55), (cx + r * .7, cy + r * .55)])
    elif kind == "gear":
        for i in range(8):
            an = i * math.pi / 4
            L([(cx + math.cos(an) * r * .45, cy + math.sin(an) * r * .45), (cx + math.cos(an) * r * .8, cy + math.sin(an) * r * .8)])
        d.ellipse([cx - r * .5, cy - r * .5, cx + r * .5, cy + r * .5], outline=col, width=w)
        d.ellipse([cx - r * .18, cy - r * .18, cx + r * .18, cy + r * .18], outline=col, width=w)
    elif kind == "router":  # fork / decision diamond
        d.polygon([(cx, cy - r * .8), (cx + r * .8, cy), (cx, cy + r * .8), (cx - r * .8, cy)], outline=col, width=w)
        d.text((cx, cy), "?", font=F(s * .5), fill=col, anchor="mm")
    elif kind == "flame":
        d.polygon([(cx, cy - r * .85), (cx + r * .55, cy + r * .1), (cx + r * .35, cy + r * .75), (cx - r * .35, cy + r * .75),
                   (cx - r * .55, cy + r * .1)], outline=col, width=w)
    elif kind == "pen":
        L([(cx - r * .6, cy + r * .6), (cx + r * .45, cy - r * .45)]); L([(cx + r * .3, cy - r * .6), (cx + r * .6, cy - r * .3)])
        L([(cx - r * .6, cy + r * .6), (cx - r * .4, cy + r * .2)])
    else:
        d.ellipse([cx - r * .6, cy - r * .6, cx + r * .6, cy + r * .6], outline=col, width=w)


def check(d, x, y, s, c, a=1):
    d.line([(x - s * .45, y), (x - s * .1, y + s * .35), (x + s * .5, y - s * .4)], fill=rgba(c, a), width=max(4, int(s * .14)), joint="curve")


def xmark(d, x, y, s, c, a=1):
    w = max(4, int(s * .14))
    d.line([(x - s * .4, y - s * .4), (x + s * .4, y + s * .4)], fill=rgba(c, a), width=w)
    d.line([(x - s * .4, y + s * .4), (x + s * .4, y - s * .4)], fill=rgba(c, a), width=w)

# ---------------------------------------------------------------- background

_bgc = {}


def background(theme, state):
    k = state
    if k in _bgc: return _bgc[k]
    bg = np.array(theme["bg"], float); acc = np.array(theme["accent"], float)
    tint = {"wrong": np.array(RED, float), "fix": np.array(GREEN, float)}.get(state, acc)
    yy, xx = np.mgrid[0:H, 0:W]
    rad = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * .38) / H) ** 2)
    glow = np.clip(1 - rad * 1.9, 0, 1)[..., None] ** 2
    img = bg[None, None] * (1 - .25 * np.clip(rad, 0, 1)[..., None]) + tint[None, None] * glow * .16
    grid = ((xx % 60 == 0) | (yy % 60 == 0))[..., None]
    img = img + grid * acc[None, None] * .05
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    _bgc[k] = im
    return im

# ---------------------------------------------------------------- text helpers


def wrap(text, f, maxw):
    out, cur = [], ""
    for wd in text.split():
        t = (cur + " " + wd).strip()
        if f.getlength(t) <= maxw: cur = t
        else: out.append(cur); cur = wd
    if cur: out.append(cur)
    return out


def fit_font(text, maxw, size, minsize=34, lines=2, w=800):
    while size > minsize:
        f = F(size, w)
        if len(wrap(text, f, maxw)) <= lines: return f
        size -= 4
    return F(minsize, w)

# ---------------------------------------------------------------- scene drawing
# every draw_* gets (d = RGBA draw on glow layer, t local secs, sc scene dict, th theme) and returns nothing


def header(d, sc, t, th):
    tag = sc.get("tag"); state = sc.get("state", "neutral")
    c = {"wrong": RED, "fix": GREEN}.get(state, th["accent"])
    k = eo(t / .4)
    if tag:
        f = F(34); tw = f.getlength(tag) + 56
        x0 = 540 - tw / 2
        d.rounded_rectangle([x0, 240 - 30 * (1 - k), x0 + tw, 300 - 30 * (1 - k)], 30, fill=rgba(c, .9 * k))
        d.text((540, 270 - 30 * (1 - k)), tag, font=f, fill=rgba((12, 12, 16), k), anchor="mm")
    title = sc.get("title", "")
    if title:
        f = fit_font(title, 900, 66)
        for i, ln in enumerate(wrap(title, f, 900)):
            d.text((540, 360 + i * (f.size + 12)), ln, font=f, fill=rgba(WHITE, k), anchor="mm")


def node_box(i, n):
    top, bot = 520, 1300
    hgt = min(170, (bot - top - (n - 1) * 70) / n)
    gap = (bot - top - n * hgt) / max(1, n - 1) if n > 1 else 0
    y0 = top + i * (hgt + gap) if n > 1 else (top + bot - hgt) / 2
    return 150, y0, 930, y0 + hgt


def draw_flow(d, sc, t, th, sfxlog):
    nodes = sc["nodes"]; n = len(nodes); state = sc.get("state", "neutral")
    dur = sc["_dur"]; base = {"wrong": RED, "fix": GREEN}.get(state, th["accent"])
    step = min(1.2, (dur * .55) / max(1, n))
    bad = sc.get("bad", -1)
    for i, nd in enumerate(nodes):
        t0 = .35 + i * step; k = eb((t - t0) / .45)
        if t < t0: continue
        x0, y0, x1, y1 = node_box(i, n)
        isbad = state == "wrong" and i == bad and t > t0 + .5
        c = RED if isbad else (base if state != "neutral" else th["accent"])
        sh = (math.sin(t * 60) * 7 if isbad and (t - t0) < 1.6 else 0)
        sc_ = .6 + .4 * k; cx, cy = (x0 + x1) / 2 + sh, (y0 + y1) / 2
        hw, hh = (x1 - x0) / 2 * sc_, (y1 - y0) / 2 * sc_
        d.rounded_rectangle([cx - hw, cy - hh, cx + hw, cy + hh], 26, fill=rgba(th["card"], .92 * cl(k)), outline=rgba(c, cl(k)), width=4)
        ic = (y1 - y0) * .55
        icon(d, nd.get("icon", "dot"), cx - hw + 30 + ic / 2 + 10, cy, ic * sc_, c, cl(k))
        lab = nd["label"]; f = fit_font(lab, hw * 2 - ic - 120, 46, 30, 1)
        d.text((cx - hw + ic + 70, cy - (14 if nd.get("sub") else 0)), lab, font=f, fill=rgba(WHITE, cl(k)), anchor="lm")
        if nd.get("sub"):
            d.text((cx - hw + ic + 70, cy + 30), nd["sub"], font=F(28, 600), fill=rgba(c, cl(k) * .95), anchor="lm")
        if isbad: xmark(d, cx + hw - 50, cy, 50, RED, cl((t - t0 - .5) / .3))
        if state == "fix" and t > t0 + .4: check(d, cx + hw - 50, cy, 50, GREEN, cl((t - t0 - .4) / .3))
        if i < n - 1 and t > t0 + .3:
            _, ny0, _, _ = node_box(i + 1, n)
            ax, ay0, ay1 = 540, y1 + 6, ny0 - 6
            ka = eo((t - t0 - .3) / .4); ye = ay0 + (ay1 - ay0) * ka
            yy = ay0
            while yy < ye - 8:
                d.line([(ax, yy), (ax, min(yy + 12, ye))], fill=rgba(c, .9), width=6); yy += 22
            if ka >= 1:
                d.polygon([(ax - 16, ay1 - 18), (ax + 16, ay1 - 18), (ax, ay1)], fill=rgba(c, 1))
                broken = state == "wrong" and i + 1 == bad
                for p in range(2):
                    ph = ((t * .9 + p * .5) % 1)
                    if broken and ph > .6: continue
                    py = ay0 + (ay1 - ay0) * ph
                    d.ellipse([ax - 11, py - 11, ax + 11, py + 11], fill=rgba(WHITE, .95))
    badge = sc.get("badge")
    if badge and t > dur * .6:
        k = eb((t - dur * .6) / .4); f = F(44); tw = f.getlength(badge) + 70
        d.rounded_rectangle([540 - tw / 2 * k, 1318 - 6, 540 + tw / 2 * k, 1372], 30, fill=rgba(base, .95 * cl(k)))
        if k > .6: d.text((540, 1340), badge, font=f, fill=rgba((10, 10, 14), 1), anchor="mm")


def draw_code(d, sc, t, th, sfxlog):
    lines = sc["code"]; out = sc.get("output", [])
    x0, y0, x1 = 90, 500, 990
    lh = 52; y1 = y0 + 90 + lh * (len(lines) + len(out)) + 40
    k = eo(t / .4)
    d.rounded_rectangle([x0, y0, x1, y1], 28, fill=rgba((8, 10, 14), .95 * k), outline=rgba(th["accent"], k), width=3)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([x0 + 30 + i * 36, y0 + 28, x0 + 52 + i * 36, y0 + 50], fill=rgba(c, k))
    f = F(32, 500, MONO); dur = sc["_dur"]
    per = (dur * .45) / max(1, len(lines))
    for i, ln in enumerate(lines):
        kk = cl((t - .4 - i * per) / per)
        if kk <= 0: break
        txt = ln[: int(len(ln) * kk) + 1]
        d.text((x0 + 36, y0 + 90 + i * lh), txt, font=f, fill=rgba(WHITE, 1), anchor="la")
    tout = .4 + len(lines) * per + .3
    for j, o in enumerate(out):
        if t > tout + j * .4:
            c = GREEN if o.startswith(("✓", "True", "OK")) or sc.get("out_color") == "green" else (RED if sc.get("out_color") == "red" else th["accent"])
            d.text((x0 + 36, y0 + 90 + (len(lines) + j) * lh + 20), o, font=f, fill=rgba(c, 1), anchor="la")


def draw_hook(d, sc, t, th, sfxlog):
    k = eb(t / .35)
    big = sc["onscreen"]; f = fit_font(big, 900, 104, 60, 3)
    ls = wrap(big, f, 900)
    for i, ln in enumerate(ls):
        d.text((540, 560 + i * (f.size + 18)), ln, font=f, fill=rgba(RED if i == len(ls) - 1 else WHITE, cl(k)), anchor="mm")
    ics = sc.get("icons", ["chip"])
    for i, ic in enumerate(ics):
        kk = eb((t - .25 - i * .2) / .4)
        x = 540 + (i - (len(ics) - 1) / 2) * 250
        icon(d, ic, x, 1040, 170 * (.5 + .5 * cl(kk)), RED if i == len(ics) - 1 else th["accent"], cl(kk))
    if t > .9:
        kk = eo((t - .9) / .3)
        xmark(d, 540 + ((len(ics) - 1) / 2) * 250 + 90, 960, 60, RED, kk)


def draw_recap(d, sc, t, th, sfxlog):
    k = eo(t / .4)
    d.rounded_rectangle([90, 470, 990, 1310], 36, fill=rgba(th["card"], .94 * k), outline=rgba(GREEN, k), width=4)
    d.text((540, 550), sc.get("heading", "RECAP"), font=F(54), fill=rgba(GREEN, k), anchor="mm")
    items = sc["items"]; per = (sc["_dur"] * .6) / len(items)
    for i, it in enumerate(items):
        kk = eb((t - .5 - i * per) / .4)
        if kk <= 0: continue
        y = 680 + i * 190
        d.rounded_rectangle([150, y - 60, 930, y + 60], 24, fill=rgba(GREEN, .14 * cl(kk)), outline=rgba(GREEN, cl(kk) * .8), width=2)
        icon(d, it.get("icon", "dot"), 230, y, 80 * cl(kk), th["accent"], cl(kk))
        f = fit_font(it["text"], 600, 42, 28, 1)
        d.text((300, y), it["text"], font=f, fill=rgba(WHITE, cl(kk)), anchor="lm")
        check(d, 880, y, 46, GREEN, cl(kk))
    d.text((540, 1270), "@bytecodemedia", font=F(32, 600), fill=rgba(th["muted"], k), anchor="mm")


DRAW = {"hook": draw_hook, "flow": draw_flow, "code": draw_code, "recap": draw_recap}


def caption(d, words, t, th):
    """kinetic 3-word chunks; active word in accent, pop scale"""
    if not words: return
    idx = max([i for i, w in enumerate(words) if w[1] <= t] or [0])
    c0 = (idx // 3) * 3; chunk = words[c0:c0 + 3]
    f = F(64, 800); parts = [w[0] for w in chunk]
    total = sum(f.getlength(p + " ") for p in parts)
    while total > 900 and f.size > 40: f = F(f.size - 4); total = sum(f.getlength(p + " ") for p in parts)
    x = 540 - total / 2
    for j, (wd, ws) in enumerate(chunk):
        act = c0 + j == idx; k = eb((t - ws) / .18) if act else 1
        ff = F(int(f.size * (1 + .12 * (1 - abs(1 - k)) if act else f.size)), 800) if act else f
        col = th["accent"] if act else WHITE
        d.text((x, CAP_Y), wd, font=f, fill=(0, 0, 0, 200), anchor="lm", stroke_width=10, stroke_fill=(0, 0, 0, 220))
        d.text((x, CAP_Y), wd, font=f, fill=rgba(col, 1), anchor="lm")
        x += f.getlength(wd + " ")


def frame(tl, t, th):
    sc = next((s for s in tl if s["_t0"] <= t < s["_t1"]), tl[-1]); lt = t - sc["_t0"]
    state = sc.get("state", "wrong" if sc["type"] == "hook" else ("fix" if sc["type"] == "recap" else "neutral"))
    img = background(th, state).copy().convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    DRAW[sc["type"]](d, sc, lt, th, None)
    if sc["type"] != "hook": header(d, sc, lt, th)
    small = lay.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    img.alpha_composite(small); img.alpha_composite(small); img.alpha_composite(lay)
    cap = Image.new("RGBA", (W, H), (0, 0, 0, 0)); caption(ImageDraw.Draw(cap), sc["_words"], lt, th)
    img.alpha_composite(cap)
    if state == "wrong" and sc["type"] in ("hook", "flow") and (lt % 3) < .12:  # glitch flicker
        a = np.array(img); off = 14; a[:, off:, 0] = a[:, :-off, 0]; img = Image.fromarray(a)
    fade = cl(lt / .2) if sc is not tl[0] else 1
    if fade < 1: img = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), img, fade)
    return img.convert("RGB")

# ---------------------------------------------------------------- audio


def tts(text, path):
    from kokoro_onnx import Kokoro
    global _kok
    if "_kok" not in globals(): _kok = Kokoro(str(KOK / "kokoro-v1.0.onnx"), str(KOK / "voices-v1.0.bin"))
    a, sr = _kok.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    a = np.asarray(a, np.float32)
    nz = np.where(np.abs(a) > .01)[0]
    if len(nz): a = a[max(0, nz[0] - 600): nz[-1] + 1200]
    if sr != SR: a = np.interp(np.linspace(0, len(a), int(len(a) * SR / sr), endpoint=False), np.arange(len(a)), a).astype(np.float32)
    sf.write(path, a, SR); return a


def env(n, att, rel):
    e = np.ones(n); a = int(att * SR); r = int(rel * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def sfx(kind):
    rng = np.random.default_rng(7)
    if kind == "whoosh":
        n = int(.45 * SR); x = rng.standard_normal(n); out = np.zeros(n); y = 0
        sweep = np.linspace(.02, .35, n) * np.hanning(n * 2)[n:] [::-1] + .02
        for i in range(n): y += sweep[i] * (x[i] - y); out[i] = y
        return out * np.hanning(n) * .55
    if kind == "glitch":
        n = int(.5 * SR); t = np.arange(n) / SR
        sq = np.sign(np.sin(2 * np.pi * 110 * t * (1 + 3 * (t % .08 > .04)))) * .35
        cr = rng.standard_normal(n) * (rng.random(n) > .7) * .4
        return (sq + cr) * env(n, .005, .2) * .6
    if kind == "chime":
        n = int(1.1 * SR); t = np.arange(n) / SR
        s = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * dcy) * g for f, dcy, g in [(880, 4, .5), (1318.5, 5, .35), (1760, 6, .2)])
        return s * env(n, .004, .3) * .5
    if kind == "pop":
        n = int(.09 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * (600 + 900 * np.exp(-t * 60)) * t) * np.exp(-t * 45) * .35
    if kind == "type":
        n = int(.04 * SR); return rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 150) * .2
    return np.zeros(10)


def add(buf, clip, at):
    i = int(at * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(clip)); buf[i:j] += clip[: j - i]


def word_times(text, dur, t0=.05):
    ws = text.split(); weights = [len(re.sub(r"\W", "", w)) + 2 for w in ws]
    tot = sum(weights); out, acc = [], t0
    span = max(.5, dur - t0 - .1)
    for w, g in zip(ws, weights):
        out.append((w.strip(".,?!:;").upper() if len(w) < 4 else w.strip(".,?!:;"), acc)); acc += span * g / tot
    return out

# ---------------------------------------------------------------- cover + caption


def cover(path, s, th):
    img = background(th, "neutral").copy().convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # mini diagram: two nodes, failing node red, green fix badge
    ics = s.get("cover_icons", ["chip", "coin"])
    for i, (ic, c) in enumerate(zip(ics, [th["accent"], RED])):
        y = 1000 + i * 260
        d.rounded_rectangle([250, y - 95, 830, y + 95], 30, fill=rgba(th["card"], .95), outline=rgba(c, 1), width=6)
        icon(d, ic, 360, y, 130, c)
        d.text((460, y), s["cover_nodes"][i] if s.get("cover_nodes") else "", font=F(48), fill=rgba(WHITE, 1), anchor="lm")
    for yy in range(1100, 1160, 22): d.line([(540, yy), (540, yy + 12)], fill=rgba(RED, 1), width=7)
    xmark(d, 760, 1260, 60, RED)
    d.ellipse([790, 820, 950, 980], fill=rgba(GREEN, 1)); check(d, 870, 905, 80, (10, 20, 12))
    txt = s["cover_text"].upper(); f = fit_font(txt, 940, 150, 80, 3, 800)
    ls = wrap(txt, f, 940)
    y0 = 460 - (len(ls) - 1) * (f.size + 10) / 2
    for i, ln in enumerate(ls):
        d.text((540, y0 + i * (f.size + 10)), ln, font=f, fill=rgba(th["accent"] if i == len(ls) - 1 else WHITE, 1), anchor="mm")
    d.text((540, 1560), "@bytecodemedia", font=F(40, 600), fill=rgba(th["muted"], 1), anchor="mm")
    small = lay.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H))
    img.alpha_composite(small); img.alpha_composite(lay); img.convert("RGB").save(path)


def caption_text(s):
    tags = seo_tags.validate_hashtags(s["hashtags"]) if s.get("hashtags") else seo_tags.pick_hashtags(s["topic"])
    return f"{s['caption_line1']}\n{s['cta']}\n\n{' '.join(tags)} @bytecodemedia\n", tags

# ---------------------------------------------------------------- main


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--platform", choices=["instagram", "facebook"], required=True)
    ap.add_argument("--plan", action="store_true")
    a = ap.parse_args()
    s = json.load(open(a.script)); outd = Path(a.out) / "out"; outd.mkdir(parents=True, exist_ok=True)
    th = palettes.get_theme(s["palette"])
    cap, tags = caption_text(s)
    vc = viral_checks.run(s["hook_spoken"], s["cover_text"], cap, s["scenes"][0].get("onscreen", ""), s.get("search_phrase", ""))
    print("viral:", vc)
    if not vc["viral_ok"]: sys.exit("VIRAL CHECK FAIL")
    if not s["scenes"][0]["say"].startswith(s["hook_spoken"]): sys.exit("first scene must open with hook_spoken")
    if a.plan: print("PLAN PASS"); return
    adir = outd / "audio"; adir.mkdir(exist_ok=True)
    t = 0.0; voice = []
    for i, sc in enumerate(s["scenes"]):
        v = tts(sc["say"], adir / f"s{i:02d}.wav"); d = len(v) / SR
        sc["_t0"] = t; sc["_dur"] = d + .35; sc["_t1"] = t + sc["_dur"]; sc["_words"] = word_times(sc["say"], d)
        voice.append((t + .05, v)); t = sc["_t1"]
    total = t + .6; s["scenes"][-1]["_t1"] = total
    if not 30 <= total <= 60: sys.exit(f"duration {total:.1f}s outside 30-60")
    n = int(total * SR); vb = np.zeros(n); fb = np.zeros(n)
    for at, v in voice: add(vb, v, at)
    for sc in s["scenes"]:
        t0 = sc["_t0"]
        if t0 > 0: add(fb, sfx("whoosh"), max(0, t0 - .15))
        st = sc.get("state")
        if sc["type"] == "hook" or st == "wrong": add(fb, sfx("glitch"), t0 + (.9 if sc["type"] == "hook" else .5 + 1.2 * sc.get("bad", 0)))
        if st == "fix" or sc["type"] == "recap": add(fb, sfx("chime"), t0 + .4)
        if sc["type"] == "flow":
            step = min(1.2, (sc["_dur"] * .55) / max(1, len(sc["nodes"])))
            for k in range(len(sc["nodes"])): add(fb, sfx("pop"), t0 + .35 + k * step)
        if sc["type"] == "code":
            for k in range(int(sc["_dur"] * .45 / .09)): add(fb, sfx("type") * .5, t0 + .4 + k * .09)
    tt = np.arange(n) / SR
    pad = (np.sin(2 * np.pi * 55 * tt) + .5 * np.sin(2 * np.pi * 82.4 * tt)) * .012 * env(n, 1.5, 1.5)
    mixd = vb + fb * .55 + pad
    mixd = mixd / max(1e-6, np.abs(mixd).max()) * .9
    sf.write(adir / "mix_raw.wav", mixd.astype(np.float32), SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(adir / "mix_raw.wav"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", str(adir / "mix.wav")], check=True)
    vid = outd / "reel.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", str(adir / "mix.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(vid)], stdin=subprocess.PIPE)
    tl = s["scenes"]; nf = int(total * FPS); t0 = time.time()
    for k in range(nf):
        p.stdin.write(frame(tl, k / FPS, th).tobytes())
        if k % 300 == 0: print(f"frame {k}/{nf} {time.time() - t0:.0f}s", flush=True)
    p.stdin.close(); p.wait()
    cover(outd / "cover.png", s, th)
    (outd / "caption_seo.txt").write_text(cap)
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,codec_type", "-of", "json", str(vid)], capture_output=True, text=True).stdout)
    dur = float(pr["format"]["duration"]); vs = [x for x in pr["streams"] if x["codec_type"] == "video"][0]
    checks = {"duration_s": round(dur, 2), "duration_ok": 30 <= dur <= 60, "size_ok": (vs["width"], vs["height"]) == (W, H),
              "audio_ok": any(x["codec_type"] == "audio" for x in pr["streams"]), "voice": f"kokoro {VOICE} {SPEED}", "voice_ok": True,
              "cover_ok": (outd / "cover.png").exists(), "viral_ok": vc["viral_ok"], "viral_errors": vc["errors"],
              "code_checks": s.get("code_checks", "none shown")}
    qa = all(checks[k] for k in ("duration_ok", "size_ok", "audio_ok", "cover_ok", "viral_ok"))
    summ = {"slug": s["slug"], "topic": s["topic"], "platform": a.platform, "style": "infographic", "palette": th["id"],
            "built_at": time.strftime("%Y-%m-%d %H:%M PKT"), "video": str(vid), "cover": str(outd / "cover.png"),
            "caption": str(outd / "caption_seo.txt"), "hashtags": tags, "qa_pass": qa, "viral_ok": vc["viral_ok"], "checks": checks}
    (outd / "build_summary.json").write_text(json.dumps(summ, indent=2))
    for i, ft in enumerate([1.0, total * .45, total - 2.5]):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ft:.2f}", "-i", str(vid), "-frames:v", "1", str(outd / f"qa_{i}.png")])
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
