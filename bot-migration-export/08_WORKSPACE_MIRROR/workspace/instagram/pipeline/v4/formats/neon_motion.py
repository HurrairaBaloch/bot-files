"""neon_motion PROTOTYPE (2026-10-21) — CloudXBerry-inspired style, our own icons/palette/wording.
Standalone builder; NOT wired as default. Usage: python3 v4/formats/neon_motion.py <reel_dir>"""
import json, math, random, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PIPE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PIPE)); sys.path.insert(0, str(PIPE / "v5"))
import audio as A  # noqa
W, H, FPS = 1080, 1920, 30
FD = Path("/usr/share/fonts/truetype/sand-box/google")
BG = (0, 0, 0)
CY, GR, YE, RD, PU = (34, 211, 238), (34, 197, 94), (250, 204, 21), (239, 68, 68), (168, 85, 247)
WH = (245, 245, 245)

def font(kind, size, wt=900):
    p = {"head": FD / "Montserrat/Montserrat-VariableFont_wght.ttf", "label": FD / "Inter/Inter-VariableFont_opsz,wght.ttf",
         "mono": FD / "JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"}[kind]
    f = ImageFont.truetype(str(p), size)
    try:
        axes = f.get_variation_axes(); vals = []
        for a in axes:
            n = a.get("name", b"")
            n = n.decode() if isinstance(n, bytes) else str(n)
            vals.append(wt if "eight" in n else (min(max(32, a["minimum"]), a["maximum"]) if "ptical" in n else a["default"]))
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f

NOLIG = ["-liga", "-calt", "-dlig"]

def text_sprite(runs, size, kind="head", wt=900, glow=None, pad=40):
    """runs: list of (text,color). Single line."""
    f = font(kind, size, wt)
    tw = sum(f.getlength(t, features=NOLIG) for t, _ in runs)
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (int(tw) + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); x = pad
    for t, c in runs:
        d.text((x, pad), t, font=f, fill=c + (255,), features=NOLIG); x += f.getlength(t, features=NOLIG)
    if glow:
        g = im.copy().filter(ImageFilter.GaussianBlur(14))
        g.putalpha(g.getchannel("A").point(lambda v: int(v * 0.55)))
        base = Image.new("RGBA", im.size, (0, 0, 0, 0)); base.alpha_composite(g); base.alpha_composite(im); im = base
    return im

def fit_text(runs, maxw, size, **k):
    while True:
        s = text_sprite(runs, size, **k)
        if s.width - 80 <= maxw or size < 30: return s
        size -= 4

def tile(color, size=300, icon=None, fill_alpha=40, glow=True):
    pad = 70; S = size + 2 * pad
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = int(size * 0.24)
    if glow:
        g = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(g).rounded_rectangle([pad, pad, pad + size, pad + size], r, fill=color + (150,))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
    d.rounded_rectangle([pad, pad, pad + size, pad + size], r, fill=(12, 12, 14, 255), outline=color + (255,), width=max(6, size // 40))
    d.rounded_rectangle([pad + 8, pad + 8, pad + size - 8, pad + size - 8], r - 6, fill=color + (fill_alpha,))
    if icon: icon(d, pad, size, color)
    return im

def icon_js(d, p, s, c):  # our own mark: brackets + "JS"
    f = font("head", int(s * 0.36), 900)
    t = "JS"; w = f.getlength(t)
    d.text((p + s / 2 - w / 2, p + s * 0.30), t, font=f, fill=c + (255,))
    f2 = font("mono", int(s * 0.2), 700)
    d.text((p + s * 0.12, p + s * 0.06), "{", font=f2, fill=WH + (200,)); d.text((p + s * 0.78, p + s * 0.70), "}", font=f2, fill=WH + (200,))

def icon_text(t, sz=0.3, kind="head"):
    def f_(d, p, s, c):
        f = font(kind, int(s * sz), 900); w = f.getlength(t, features=NOLIG); a, b = f.getmetrics()
        d.text((p + s / 2 - w / 2, p + s / 2 - (a + b) / 2), t, font=f, fill=c + (255,), features=NOLIG)
    return f_

def pill(runs, color, size=58, kind="label", wt=800, fill=30):
    t = text_sprite(runs, size, kind, wt, pad=0)
    pw, ph = t.width + 80, t.height + 44; pad = 40
    im = Image.new("RGBA", (pw + 2 * pad, ph + 2 * pad), (0, 0, 0, 0))
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle([pad, pad, pad + pw, pad + ph], ph // 2, fill=color + (110,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([pad, pad, pad + pw, pad + ph], ph // 2, fill=(10, 10, 12, 255), outline=color + (255,), width=5)
    d.rounded_rectangle([pad + 5, pad + 5, pad + pw - 5, pad + ph - 5], ph // 2, fill=color + (fill,))
    im.alpha_composite(t, (pad + 40, pad + 22))
    return im

def card(lines, color, w=900, size=50):
    f = font("mono", size, 700); a, b = f.getmetrics(); lh = a + b + 14
    h = 90 + lh * len(lines); pad = 40
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle([pad, pad, pad + w, pad + h], 36, fill=color + (90,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], 36, fill=(14, 14, 18, 255), outline=color + (255,), width=4)
    for i, cc in enumerate((RD, YE, GR)):
        d.ellipse([pad + 30 + i * 40, pad + 24, pad + 52 + i * 40, pad + 46], fill=cc + (255,))
    for i, runs in enumerate(lines):
        x = pad + 40
        for t, c in runs:
            d.text((x, pad + 70 + i * lh), t, font=f, fill=c + (255,), features=NOLIG); x += f.getlength(t, features=NOLIG)
    return im

# ---------- easing ----------
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

class El:
    def __init__(s, spr, x, y, t0, t1=1e9, anim="pop", dur=0.4, alt=None, alt_t=None, shake=None, draw_on=False, push=True):
        s.spr, s.x, s.y, s.t0, s.t1, s.anim, s.dur = spr, x, y, t0, t1, anim, dur
        s.alt, s.alt_t, s.shake, s.draw_on = alt, alt_t, shake, draw_on
    def state(s, t):
        if t < s.t0 or t > s.t1 + 0.35: return None
        u = (t - s.t0) / s.dur
        sc, a, dx, dy = 1, 1, 0, 0
        if s.anim == "pop": sc = 0.6 + 0.4 * back(u); a = ease_out(u * 2)
        elif s.anim == "static": pass
        elif s.anim == "pop0": sc = 0.8 + 0.2 * back(u)
        elif s.anim == "rise0": dy = 70 * (1 - ease_out(u)); sc = 0.92 + 0.08 * ease_out(u)
        elif s.anim == "slide": dy = 60 * (1 - ease_out(u)); a = ease_out(u)
        elif s.anim == "slidex": dx = -120 * (1 - ease_out(u)); a = ease_out(u)
        if t > s.t1:  # exit: shrink + fade (no hard cut)
            v = (t - s.t1) / 0.35; a *= 1 - ease_out(v); sc *= 1 - 0.15 * ease_out(v); dy -= 40 * ease_out(v)
        if s.shake and s.shake[0] <= t <= s.shake[0] + s.shake[1]:
            k = (t - s.shake[0]) / s.shake[1]; dx += 22 * math.sin(k * 40) * (1 - k)
        spr = s.alt if (s.alt is not None and s.alt_t is not None and t >= s.alt_t) else s.spr
        if s.alt is not None and s.alt_t is not None and s.alt_t - 0.0 <= t < s.alt_t + 0.15:
            sc *= 1.06
        return spr, sc, a, dx, dy, u

def put(fr, e, t):
    st = e.state(t)
    if not st: return
    spr, sc, a, dx, dy, u = st
    if e.draw_on:
        cw = int(spr.width * clamp(ease_out(u / 2.5 * 1.0) if e.anim != "static" else 1))
        if cw <= 1: return
        spr = spr.crop((0, 0, cw, spr.height)); xoff = -(e.spr.width - cw) / 2
    else: xoff = 0
    if abs(sc - 1) > 0.005:
        spr = spr.resize((max(1, int(spr.width * sc)), max(1, int(spr.height * sc))), Image.BILINEAR)
    if a < 0.995:
        al = spr.getchannel("A").point(lambda v: int(v * clamp(a))); spr = spr.copy(); spr.putalpha(al)
    x = int(e.x + dx + xoff - spr.width / 2); y = int(e.y + dy - spr.height / 2)
    fr.alpha_composite(spr, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))

def line_spr(x0, y0, x1, y1, color, w=8):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(im).line([x0, y0, x1, y1], fill=color + (255,), width=w)
    return im

def vignette():
    y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    v = (np.clip(r - 0.6, 0, 1) * 120).astype(np.uint8)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); im.putalpha(Image.fromarray(v)); return im

# ---------------- put with draw-on modes: True/"h" wipe, "v" vertical wipe, int n = type n chars ----------------
def put(fr, e, t):
    st = e.state(t)
    if not st: return
    spr, sc, a, dx, dy, u = st
    full_w, full_h = spr.width, spr.height
    if e.draw_on:
        frac = clamp((t - e.t0) / max(e.dur, 0.01))
        if isinstance(e.draw_on, int) and not isinstance(e.draw_on, bool):
            n = e.draw_on; k = math.ceil(frac * n)
            cw = int(40 + (full_w - 80) * k / n) if k < n else full_w
            spr = spr.crop((0, 0, max(2, cw), full_h))
        elif e.draw_on == "up":
            ch = int(full_h * ease_out(frac))
            if ch <= 2: return
            spr = spr.crop((0, full_h - ch, full_w, full_h)); dy += (full_h - ch) * sc
        elif e.draw_on == "v":
            ch = int(full_h * ease_out(frac))
            if ch <= 2: return
            spr = spr.crop((0, 0, full_w, ch))
        else:
            cw = int(full_w * ease_out(frac))
            if cw <= 2: return
            spr = spr.crop((0, 0, cw, full_h))
    if abs(sc - 1) > 0.005:
        spr = spr.resize((max(1, int(spr.width * sc)), max(1, int(spr.height * sc))), Image.BILINEAR)
    if a < 0.995:
        spr = spr.copy(); spr.putalpha(spr.getchannel("A").point(lambda v: int(v * clamp(a))))
    x = int(e.x + dx - (full_w * sc) / 2); y = int(e.y + dy - (full_h * sc) / 2)
    fr.alpha_composite(spr, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))

def hline(w, color, th=10): return Image.new("RGBA", (w, th), color + (255,))
def vline(h, color, th=10): return Image.new("RGBA", (th, h), color + (255,))

SCENES = [
 dict(id="bug_hook", cap=[("This sum is ", WH), ("false", RD)],
      text="In JavaScript, zero point one plus zero point two is not equal to zero point three."),
 dict(id="wrong", cap=[("The real ", WH), ("output", YE)],
      text="Run it, and you get zero point three, then fifteen zeros, then a four. So the check returns false."),
 dict(id="analogy", cap=[("Like one ", WH), ("third", PU)],
      text="Think of one third in decimal. You write zero point three three three, but you never land on it exactly."),
 dict(id="step1", cap=[("Why it ", WH), ("breaks", CY)],
      text="Computers store numbers in binary. Zero point one has no exact binary form, so it gets rounded. Add two rounded numbers, and the tiny errors add up."),
 dict(id="fix", cap=[("The ", WH), ("fix", GR)],
      text="So don't compare decimals with triple equals. Check that the difference is smaller than Number dot EPSILON, or count money in whole cents."),
 dict(id="recap", cap=[("Quick ", WH), ("recap", YE)],
      text="Recap. Binary can't store zero point one exactly. Small errors add up. Compare with a tolerance."),
]
LEAD, GAP = 0.15, 0.35

def fit_pill(runs, col, size):
    while True:
        p_ = pill(runs, col, size, "head", 900, fill=45)
        if p_.width - 80 <= 960 or size < 30: return p_
        size -= 2

def build_elements(starts, durs, total):
    E = []; cx = W // 2
    s, d = starts, durs
    # crossfade: a scene's elements leave only as the next scene's first element arrives (no empty frames)
    end = [starts[i + 1] + 0.05 if i + 1 < len(starts) else total + 5 for i in range(len(starts))]
    for i, sc in enumerate(SCENES):
        E.append(El(fit_text(sc["cap"], 940, 96, kind="head", wt=800), cx, 260, 0 if i == 0 else s[i], end[i],
                    "static" if i == 0 else "slide", 0.35))
    # HOOK (approved 0-6s, unchanged)
    jsn = tile(YE, 300, icon_js); jsr = tile(RD, 300, icon_js)
    E.append(El(jsn, cx, 600, 0, end[0], "pop0", 0.5, alt=jsr, alt_t=2.3, shake=(2.3, 0.35)))
    E.append(El(text_sprite([("0.1 + 0.2", WH)], 170, glow=True), cx, 920, 0, end[0], "rise0", 0.7))
    E.append(El(hline(620, YE), cx, 1030, 0, end[0], "static", draw_on=True, dur=0.6))
    E.append(El(text_sprite([("JAVASCRIPT: NOT ", WH), ("0.3", YE)], 70, wt=800), cx, 1110, 0, end[0], "rise0", 0.9))
    E.append(El(pill([("0.1 + 0.2 === 0.3", WH)], CY, 56, "mono", 700), cx, 1290, 1.5, end[0], "slide", 0.4))
    E.append(El(pill([("false", WH)], RD, 70, "mono", 800, fill=70), cx, 1440, 2.3, end[0], "pop", 0.35))
    E.append(El(text_sprite([("Python and Java ", (170, 170, 180)), ("too", YE)], 52, "label", 700), cx, 1555, 3.9, end[0], "slide"))
    # WRONG: big terminal, output types on, trailing 4 red
    t = s[1]; q = d[1]
    E.append(El(card([[("> ", GR), ("0.1 + 0.2", WH)]], CY, 960, 78), cx, 640, t, end[1], "pop"))
    E.append(El(text_sprite([("0.3000000000000000", WH), ("4", RD)], 92, "mono", 800, glow=True), cx, 900, t + 0.35, end[1], "static", draw_on=19, dur=1.4))
    E.append(El(text_sprite([("15 zeros, then a ", WH), ("4", RD)], 84, "label", 800), cx, 1060, t + 2.3, end[1], "slide"))
    tf = t + min(4.0, q * 0.6)
    E.append(El(pill([("=== 0.3  ->  false", WH)], RD, 84, "mono", 800, fill=60), cx, 1300, tf, end[1], "pop", shake=(tf + 0.3, 0.3)))
    E.append(El(text_sprite([("the check ", (170, 170, 180)), ("FAILS", RD)], 70, "head", 900), cx, 1480, tf + 1.6, end[1], "slide"))
    # ANALOGY: 1/3 tile -> line draws -> digits type on -> "never ends" -> NEVER EXACT
    t = s[2]; q = d[2]
    E.append(El(tile(PU, 400, icon_text("1/3", 0.34)), cx, 640, t, end[2], "pop"))
    E.append(El(vline(130, PU), cx, 950, t + 0.9, end[2], "static", draw_on="v", dur=0.5))
    E.append(El(text_sprite([("0.33333333333", PU)], 120, "mono", 800, glow=True), cx, 1110, t + 1.5, end[2], "static", draw_on=13, dur=2.2))
    E.append(El(text_sprite([("...forever", WH)], 72, "label", 800), cx, 1250, t + 3.6, end[2], "slidex"))
    E.append(El(pill([("NEVER EXACT", WH)], RD, 90, "head", 900, fill=60), cx, 1430, t + max(4.6, q * 0.72), end[2], "pop", shake=(t + max(4.6, q * 0.72) + 0.3, 0.3)))
    # STEP: 0.1 -> line -> BINARY tile -> bits type on -> ROUNDED -> ~0.1 + ~0.2 lines converge -> 0.30000000000000004
    t = s[3]; q = d[3]
    E.append(El(tile(CY, 280, icon_text("0.1", 0.36)), 270, 560, t, end[3], "pop"))
    E.append(El(text_sprite([("DECIMAL", WH), ("  ->  ", (150, 150, 160)), ("BINARY", CY)], 76, "head", 900), cx, 1500, t + 0.1, t + q * 0.53, "slide"))
    E.append(El(hline(200, CY), cx, 560, t + 0.35, end[3], "static", draw_on=True, dur=0.5))
    E.append(El(tile(CY, 280, icon_text("0101", 0.27, "mono")), 810, 560, t + 0.7, end[3], "pop"))
    E.append(El(text_sprite([("0.0001100110011...", WH)], 82, "mono", 700, glow=True), cx, 820, t + 2.0, end[3], "static", draw_on=18, dur=1.8))
    E.append(El(pill([("ROUNDED", WH)], YE, 84, "head", 900, fill=60), cx, 980, t + max(4.0, q * 0.36), end[3], "pop"))
    t2 = t + q * 0.55
    E.append(El(tile(YE, 230, icon_text("~0.1", 0.3)), 260, 1180, t2, end[3], "slidex"))
    E.append(El(text_sprite([("+", WH)], 130), cx, 1180, t2 + 0.4, end[3], "pop"))
    E.append(El(tile(YE, 230, icon_text("~0.2", 0.3)), 820, 1180, t2 + 0.8, end[3], "pop"))
    E.append(El(vline(110, YE), 260, 1360, t2 + 1.5, end[3], "static", draw_on="v", dur=0.5))
    E.append(El(vline(110, YE), 820, 1360, t2 + 1.5, end[3], "static", draw_on="v", dur=0.5))
    E.append(El(hline(570, YE), cx, 1415, t2 + 1.9, end[3], "static", draw_on=True, dur=0.5))
    E.append(El(pill([("0.30000000000000004", WH)], RD, 70, "mono", 800, fill=60), cx, 1530, t2 + 2.4, end[3], "pop", shake=(t2 + 2.7, 0.3)))
    # FIX: a === b crossed out -> green Math.abs line (big) -> true -> cents
    t = s[4]; q = d[4]
    E.append(El(card([[("a === b", WH)]], RD, 640, 90), cx, 580, t, end[4], "pop"))
    E.append(El(text_sprite([("DON'T ", RD), ("compare decimals", WH)], 78, "head", 900), cx, 1500, t + 0.1, t + q * 0.64, "slide"))
    E.append(El(hline(520, RD, 14), cx, 625, t + 0.9, end[4], "static", draw_on=True, dur=0.4))
    E.append(El(card([[("Math.abs(a - b)", GR)], [("  < Number.EPSILON", GR)]], GR, 960, 68), cx, 920, t + q * 0.2, end[4], "slide"))
    E.append(El(pill([("true", WH)], GR, 84, "mono", 800, fill=60), cx, 1150, t + q * 0.5, end[4], "pop"))
    E.append(El(tile(GR, 230, icon_text("10+20", 0.24, "mono")), 280, 1400, t + q * 0.68, end[4], "pop"))
    E.append(El(text_sprite([("= 30 ", WH), ("CENTS", GR)], 100, "head", 900), 700, 1400, t + q * 0.74, end[4], "slidex"))
    # RECAP: 3-tile stack, first tile arrives with the scene
    t = s[5]; q = d[5]
    for k, (txt, col) in enumerate([("BINARY CAN'T STORE 0.1", CY), ("SMALL ERRORS ADD UP", YE), ("COMPARE WITH TOLERANCE", GR)]):
        E.append(El(fit_pill([(f"{k+1}  ", col), (txt, WH)], col, 64),
                    cx, 650 + k * 280, t + (0.05 if k == 0 else q * 0.3 * k + 0.4), total + 5, "slide", 0.45))
    E.append(El(pill([("@bytecodemedia", WH)], PU, 56, "label", 800), cx, 1520, total - 3.0, total + 5, "pop"))
    return E

def particles(fr, t0, t, color, cx, cy, n=26, seed=1):
    if not (t0 <= t <= t0 + 0.7): return
    rnd = random.Random(seed); d = ImageDraw.Draw(fr); k = (t - t0) / 0.7
    for _ in range(n):
        ang = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(150, 380); r = 7 * (1 - k) + 2
        x = cx + math.cos(ang) * sp * ease_out(k); y = cy + math.sin(ang) * sp * ease_out(k)
        d.ellipse([x - r, y - r, x + r, y + r], fill=color + (int(255 * (1 - k)),))

def render_frame(E, vig, t, starts):
    fr = Image.new("RGBA", (W, H), BG + (255,))
    for e in E: put(fr, e, t)
    particles(fr, 2.3, t, RD, W // 2, 600, seed=3)
    if t > starts[-1]:  # slow push-in on the recap (no cut)
        k = 1 + 0.05 * clamp((t - starts[-1]) / 8)
        big = fr.resize((int(W * k), int(H * k)), Image.BILINEAR); ox, oy = (big.width - W) // 2, (big.height - H) // 2
        fr = big.crop((ox, oy, ox + W, oy + H))
    fr.alpha_composite(vig)
    return fr

def cover(path):
    im = Image.new("RGBA", (W, H), BG + (255,))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([140, 560, 940, 1360], fill=YE + (40,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(120)))
    top = fit_text([("0.1 + 0.2", YE)], 960, 230, glow=True); im.alpha_composite(top, ((W - top.width) // 2, 230))
    js = text_sprite([("IN JAVASCRIPT", WH)], 64, "head", 800); im.alpha_composite(js, ((W - js.width) // 2, 520))
    t = tile(YE, 420, icon_js); im.alpha_composite(t, ((W - t.width) // 2, 700))
    b = fit_text([("THE ", WH), ("BUG", RD)], 900, 230, glow=True); im.alpha_composite(b, ((W - b.width) // 2, 1250))
    s = pill([("!= 0.3", WH)], RD, 70, "mono", 800, fill=60); im.alpha_composite(s, ((W - s.width) // 2, 1500))
    im.alpha_composite(vignette()); im.convert("RGB").save(path)

def main(R):
    R = Path(R); adir = R / "audio"; out = R / "out"; out.mkdir(parents=True, exist_ok=True)
    v = json.loads((adir / "voice.json").read_text())
    durs = [s["dur"] for s in v["scenes"]]; starts = []; t = LEAD
    for dd in durs: starts.append(t); t += dd + GAP
    total = round(t + 0.6, 2)
    # ---- audio: voice + bed (-28dB-ish) + sfx -> loudnorm -14
    sr = 24000; mix = np.zeros(int(total * sr) + sr, np.float32)
    for st, s in zip(starts, v["scenes"]):
        x = A.read_wav(Path(s["file"])); i = int(st * sr); mix[i:i + len(x)] += x
    sfx = []
    E = build_elements(starts, durs, total)
    for e in E:
        if e.t0 > 0.05: sfx.append((e.t0, "pop" if e.anim == "pop" else "whoosh"))
        if e.shake: sfx.append((e.shake[0], "bad"))
    sfx.append((0.0, "pop"))
    def load(p):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
        return np.frombuffer(r, np.float32)
    lib = {"pop": load(PIPE / "assets/sfx_v4/digital/pop.wav") * 0.18, "whoosh": load(PIPE / "assets/sfx/whoosh.wav") * 0.12,
           "bad": load(PIPE / "assets/sfx_v4/digital/bad.wav") * 0.22}
    last = -9
    for ts, k in sorted(sfx):
        if ts - last < 0.25: continue
        last = ts; x = lib[k]; i = int(ts * sr); n = min(len(x), len(mix) - i); mix[i:i + n] += x[:n]
    bed = load(PIPE / "assets/music/lofi_chill_86bpm.wav")
    bed = np.tile(bed, int(len(mix) / len(bed)) + 1)[:len(mix)]
    bed = bed / (np.sqrt((bed ** 2).mean()) + 1e-9) * 0.012
    fade = np.minimum(1, np.minimum(np.arange(len(mix)) / sr / 0.5, (len(mix) - np.arange(len(mix))) / sr / 1.0))
    mix += bed * fade
    A.write_wav(adir / "mix_raw.wav", mix[:int(total * sr)] / max(1, np.abs(mix).max() / 0.95), sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(adir / "mix_raw.wav"), "-af", "acompressor=threshold=-24dB:ratio=4:attack=3:release=60:makeup=3,loudnorm=I=-14:TP=-1:LRA=6", "-ar", "48000",
                    str(adir / "mix.wav")], check=True)
    # ---- video
    vig = vignette(); n = int(total * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", str(adir / "mix.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out / "reel.mp4")], stdin=subprocess.PIPE)
    for f in range(n):
        p.stdin.write(render_frame(E, vig, f / FPS, starts).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    # ---- metadata for gates
    segs = [{"id": s["id"], "start": round(st, 2), "end": round(st + dd, 2)} for s, st, dd in zip(SCENES, starts, durs)]
    (out / "build_summary.json").write_text(json.dumps({"format": "neon_motion", "prototype": True, "voice": "af_heart", "speed": v["speed"],
        "first_frame": {"kind": "title", "text": "0.1 + 0.2 NOT 0.3 in JavaScript", "kicker": "JAVASCRIPT", "sub": "0.1 + 0.2 === 0.3 -> false",
                        "sub_at": 1.5, "text_at": None}, "segments": segs, "duration": total}, indent=1))
    (R / "script.txt").write_text("\n".join(s["text"] for s in SCENES) + "\n")
    (out / "hook.txt").write_text("0.1 + 0.2 is not 0.3 in JavaScript\n")
    tl = {"segments": [{"id": s["id"], "start": round(st, 2), "end": round(st + vs["dur"], 2), "words": [[round(st + w["s"], 2), round(st + w["e"], 2), w["w"]] for w in vs["words"]]}
                       for s, st, vs in zip(SCENES, starts, v["scenes"])]}
    (adir / "timeline.json").write_text(json.dumps(tl, indent=1))
    cover(out / "cover.png")
    print("built", out / "reel.mp4", total)

if __name__ == "__main__":
    main(sys.argv[1])
