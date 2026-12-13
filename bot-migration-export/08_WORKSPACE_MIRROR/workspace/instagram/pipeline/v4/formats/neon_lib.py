"""neon_lib — neon_motion component library (2026-10-21, tech expert v3 brief).
All drawing happens at 2x (SS) on a 2160x3840 canvas, then LANCZOS-downscaled to 1080x1920 => crisp vectors/text.
Components (spec-driven, see neon_build.py): filled colour tiles (icon + label), flow nodes, self-drawing arrows
(grow one segment at a time), mock windows (terminal / chat / browser), typed lines, chat bubbles, numbered step chips,
result pills, bars (chart), recap stack (labels >= 70px), headings with one coloured word. Multi-colour palettes.
Motion: overshoot pop, slide, scale, draw-on, type-on, shake; every element eases in, crossfades out (no hard cuts)."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SS = 2
W, H = 1080, 1920
FD = Path("/usr/share/fonts/truetype/sand-box/google")
NOLIG = ["-liga", "-calt", "-dlig"]
WH = (245, 245, 245); DK = (10, 10, 14); GREY = (150, 150, 165)
PALETTES = {  # our own neon sets; every Reel uses all five roles + good/bad
    "neon_a": dict(a=(34, 211, 238), b=(236, 72, 153), c=(163, 230, 53), d=(249, 115, 22), e=(250, 204, 21)),
    "neon_b": dict(a=(250, 204, 21), b=(56, 189, 248), c=(244, 114, 182), d=(74, 222, 128), e=(192, 132, 252)),
    "neon_c": dict(a=(45, 212, 191), b=(251, 146, 60), c=(167, 139, 250), d=(250, 204, 21), e=(244, 63, 94)),
    "neon_d": dict(a=(132, 204, 22), b=(14, 165, 233), c=(253, 186, 116), d=(217, 70, 239), e=(34, 211, 238)),
}
GOOD, BAD = (34, 197, 94), (239, 68, 68)
_P = dict(PALETTES["neon_a"])

def set_palette(name):
    global _P
    _P = dict(PALETTES[name])

def col(c):
    if isinstance(c, (list, tuple)): return tuple(c)
    return {"good": GOOD, "bad": BAD, "white": WH, "grey": GREY, "dark": DK}.get(c) or _P[c]

_FC = {}
def font(kind, size, wt=900):
    key = (kind, size, wt)
    if key in _FC: return _FC[key]
    p = {"head": FD / "Montserrat/Montserrat-VariableFont_wght.ttf", "label": FD / "Inter/Inter-VariableFont_opsz,wght.ttf",
         "mono": FD / "JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"}[kind]
    f = ImageFont.truetype(str(p), int(size * SS))
    try:
        vals = []
        for a in f.get_variation_axes():
            n = a.get("name", b""); n = n.decode() if isinstance(n, bytes) else str(n)
            vals.append(wt if "eight" in n else (min(max(32, a["minimum"]), a["maximum"]) if "ptical" in n else a["default"]))
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    _FC[key] = f; return f

def tw(f, t): return f.getlength(t, features=NOLIG)

def _glow(im, color, rect, radius, blur=26, alpha=120):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle(rect, radius, fill=color + (alpha,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur * SS)))

def canvas(w, h, pad=40):
    return Image.new("RGBA", (int((w + 2 * pad) * SS), int((h + 2 * pad) * SS)), (0, 0, 0, 0)), pad * SS

# ---------------- icons (our own, simple vector glyphs, drawn in `c` inside box) ----------------
def draw_icon(d, name, x, y, s, c):
    """x,y = top-left in px (already SS), s = size px."""
    lw = max(3, int(s * 0.09)); cx, cy = x + s / 2, y + s / 2
    if name in ("js", "py", "sql", "http"):
        f = font("head", s / SS * (0.5 if len(name) <= 2 else 0.36), 900); t = name.upper()
        a, b = f.getmetrics(); d.text((cx - tw(f, t) / 2, cy - (a + b) / 2), t, font=f, fill=c)
        d.rectangle([x + s * 0.12, y + s * 0.84, x + s * 0.88, y + s * 0.84 + lw], fill=c)
    elif name == "check":
        d.line([(x + s * .18, cy), (x + s * .42, y + s * .76), (x + s * .84, y + s * .26)], fill=c, width=lw + 2, joint="curve")
    elif name == "x":
        d.line([(x + s * .22, y + s * .22), (x + s * .78, y + s * .78)], fill=c, width=lw + 2)
        d.line([(x + s * .78, y + s * .22), (x + s * .22, y + s * .78)], fill=c, width=lw + 2)
    elif name == "warn":
        d.polygon([(cx, y + s * .1), (x + s * .92, y + s * .86), (x + s * .08, y + s * .86)], outline=c, width=lw)
        d.line([(cx, y + s * .38), (cx, y + s * .62)], fill=c, width=lw); d.ellipse([cx - lw, y + s * .7, cx + lw, y + s * .7 + 2 * lw], fill=c)
    elif name == "bits":
        f = font("mono", s / SS * 0.3, 800)
        for i, row in enumerate(("01", "10")):
            d.text((cx - tw(f, row) / 2, y + s * (0.12 + 0.4 * i)), row, font=f, fill=c, features=NOLIG)
    elif name == "divide":
        d.line([(x + s * .2, cy), (x + s * .8, cy)], fill=c, width=lw)
        r = s * .08; d.ellipse([cx - r, y + s * .2 - r, cx + r, y + s * .2 + r], fill=c); d.ellipse([cx - r, y + s * .8 - r, cx + r, y + s * .8 + r], fill=c)
    elif name == "coin":
        d.ellipse([x + s * .14, y + s * .14, x + s * .86, y + s * .86], outline=c, width=lw)
        f = font("head", s / SS * .4, 900); a, b = f.getmetrics(); d.text((cx - tw(f, "c") / 2, cy - (a + b) / 2), "c", font=f, fill=c)
    elif name == "term":
        d.rounded_rectangle([x + s * .08, y + s * .16, x + s * .92, y + s * .84], s * .1, outline=c, width=lw)
        d.line([(x + s * .24, y + s * .38), (x + s * .4, cy), (x + s * .24, y + s * .62)], fill=c, width=lw)
        d.line([(x + s * .48, y + s * .64), (x + s * .72, y + s * .64)], fill=c, width=lw)
    elif name == "ruler":
        d.line([(x + s * .12, y + s * .7), (x + s * .88, y + s * .7)], fill=c, width=lw)
        for i in range(5):
            xx = x + s * (.12 + .19 * i); d.line([(xx, y + s * .7), (xx, y + s * (.42 if i % 2 == 0 else .54))], fill=c, width=lw)
    elif name == "sum":
        f = font("head", s / SS * .62, 900); a, b = f.getmetrics(); d.text((cx - tw(f, "+") / 2, cy - (a + b) / 2), "+", font=f, fill=c)
    elif name == "loop":
        d.arc([x + s * .16, y + s * .16, x + s * .84, y + s * .84], 30, 330, fill=c, width=lw)
        d.polygon([(x + s * .8, y + s * .2), (x + s * .92, y + s * .42), (x + s * .68, y + s * .4)], fill=c)
    else:  # text icon
        f = font("head", s / SS * (0.42 if len(name) <= 3 else 0.28), 900); a, b = f.getmetrics()
        d.text((cx - tw(f, name) / 2, cy - (a + b) / 2), name, font=f, fill=c, features=NOLIG)

# ---------------- components -> RGBA sprites at SS ----------------
def ftile(color, w, h, icon=None, label="", label_size=34, text_col=DK, glow=True, radius=None):
    """Solid FILLED colour tile, dark icon on top + dark label below (CloudXBerry-like node, our own art)."""
    color = col(color); im, p = canvas(w, h); W2, H2 = w * SS, h * SS; r = (radius or min(w, h) * 0.16) * SS
    if glow: _glow(im, color, [p, p, p + W2, p + H2], r, 22, 110)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([p, p, p + W2, p + H2], r, fill=color + (255,))
    if icon and label:
        isz = min(W2, H2) * 0.42; draw_icon(d, icon, p + W2 / 2 - isz / 2, p + H2 * 0.12, isz, text_col + (255,))
        f = fit_font("head", label, w * 0.9, label_size)
        a, b = f.getmetrics(); d.text((p + W2 / 2 - tw(f, label) / 2, p + H2 * 0.62), label, font=f, fill=text_col + (255,), features=NOLIG)
    elif icon:
        isz = min(W2, H2) * 0.6; draw_icon(d, icon, p + W2 / 2 - isz / 2, p + H2 / 2 - isz / 2, isz, text_col + (255,))
    elif label:
        f = fit_font("head", label, w * 0.9, label_size); a, b = f.getmetrics()
        d.text((p + W2 / 2 - tw(f, label) / 2, p + H2 / 2 - (a + b) / 2), label, font=f, fill=text_col + (255,), features=NOLIG)
    return im

def fit_font(kind, text, maxw, size, wt=900):
    while size > 14 and tw(font(kind, size, wt), text) > maxw * SS: size -= 2
    return font(kind, size, wt)

def rowtile(color, w, h, icon, label, size=72):
    """Wide filled tile: icon left, big label right (recap stack, labels >= 70px)."""
    color = col(color); im, p = canvas(w, h); W2, H2 = w * SS, h * SS; r = 34 * SS
    _glow(im, color, [p, p, p + W2, p + H2], r, 22, 110); d = ImageDraw.Draw(im)
    d.rounded_rectangle([p, p, p + W2, p + H2], r, fill=color + (255,))
    isz = H2 * 0.56; d.rounded_rectangle([p + H2 * .18, p + H2 * .18, p + H2 * .82, p + H2 * .82], 22 * SS, fill=DK + (235,))
    draw_icon(d, icon, p + H2 * .5 - isz * .36, p + H2 * .5 - isz * .36, isz * .72, color + (255,))
    f = fit_font("head", label, w - h - 40, size); a, b = f.getmetrics()
    d.text((p + H2 + 10 * SS, p + H2 / 2 - (a + b) / 2), label, font=f, fill=DK + (255,), features=NOLIG)
    return im

def window(kind, w, h, color, title=""):
    """Mock UI window: terminal / chat / browser. Dark body, coloured outline, title bar with dots."""
    color = col(color); im, p = canvas(w, h); W2, H2 = w * SS, h * SS; r = 30 * SS
    _glow(im, color, [p, p, p + W2, p + H2], r, 26, 70); d = ImageDraw.Draw(im)
    d.rounded_rectangle([p, p, p + W2, p + H2], r, fill=(16, 16, 22, 255), outline=color + (255,), width=3 * SS)
    bh = 64 * SS; d.rounded_rectangle([p, p, p + W2, p + bh], r, fill=(28, 28, 36, 255)); d.rectangle([p, p + bh - r, p + W2, p + bh], fill=(28, 28, 36, 255))
    for i, cc in enumerate((BAD, (250, 204, 21), GOOD)):
        d.ellipse([p + (28 + 34 * i) * SS, p + 22 * SS, p + (48 + 34 * i) * SS, p + 42 * SS], fill=cc + (255,))
    f = font("label", 28, 700)
    if kind == "browser":
        d.rounded_rectangle([p + 150 * SS, p + 14 * SS, p + W2 - 30 * SS, p + 50 * SS], 18 * SS, fill=(10, 10, 14, 255))
        d.text((p + 172 * SS, p + 17 * SS), title or "https://", font=f, fill=GREY + (255,))
    else:
        if kind == "chat":
            d.ellipse([p + 150 * SS, p + 14 * SS, p + 186 * SS, p + 50 * SS], fill=color + (255,))
        d.text((p + (200 if kind == "chat" else 150) * SS, p + 17 * SS), title, font=f, fill=WH + (230,))
    if kind == "chat":
        d.rounded_rectangle([p + 24 * SS, p + H2 - 84 * SS, p + W2 - 24 * SS, p + H2 - 24 * SS], 30 * SS, fill=(28, 28, 36, 255))
        d.ellipse([p + W2 - 80 * SS, p + H2 - 78 * SS, p + W2 - 32 * SS, p + H2 - 30 * SS], fill=color + (255,))
    return im

def tline(runs, size=50, kind="mono", wt=700):
    """One line of text (list of (text, colour)). Used for typed terminal lines & headings."""
    f = font(kind, size, wt); a, b = f.getmetrics()
    im, p = canvas(sum(tw(f, t) for t, _ in runs) / SS + 4, (a + b) / SS, pad=10)
    d = ImageDraw.Draw(im); x = p
    for t, c in runs:
        d.text((x, p), t, font=f, fill=col(c) + (255,), features=NOLIG); x += tw(f, t)
    return im

def heading(runs, size=86, maxw=960):
    while size > 40:
        im = tline(runs, size, "head", 850)
        if im.width / SS - 20 <= maxw: return im
        size -= 4
    return im

def bubble(text, w, color, side="left", size=40):
    color = col(color); f = font("label", size, 700); a, b = f.getmetrics()
    words, lines, cur = text.split(), [], ""
    for wd in words:
        if tw(f, (cur + " " + wd).strip()) > (w - 60) * SS and cur: lines.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    lines.append(cur); lh = (a + b) / SS + 6; h = 36 + lh * len(lines)
    bw = min(w, max(tw(f, l) for l in lines) / SS + 60)
    im, p = canvas(bw, h, pad=20); d = ImageDraw.Draw(im)
    fill = color if side == "right" else (40, 40, 52); tc = DK if side == "right" else WH
    d.rounded_rectangle([p, p, p + bw * SS, p + h * SS], 26 * SS, fill=fill + (255,))
    for i, l in enumerate(lines): d.text((p + 30 * SS, p + (18 + lh * i) * SS), l, font=f, fill=tc + (255,))
    return im

def chip(n, text, color, size=50):
    """Numbered step chip: filled circle with number + label pill."""
    color = col(color); f = font("head", size, 850); a, b = f.getmetrics(); h = (a + b) / SS + 36
    w = h + 24 + tw(f, text) / SS + 40
    im, p = canvas(w, h, pad=30); d = ImageDraw.Draw(im)
    _glow(im, color, [p, p, p + w * SS, p + h * SS], h * SS / 2, 18, 80)
    d.rounded_rectangle([p, p, p + w * SS, p + h * SS], h * SS / 2, fill=(20, 20, 28, 255), outline=color + (255,), width=3 * SS)
    d.ellipse([p + 6 * SS, p + 6 * SS, p + (h - 6) * SS, p + (h - 6) * SS], fill=color + (255,))
    fn = font("head", size * 0.8, 900); s = str(n); an, bn = fn.getmetrics()
    d.text((p + h * SS / 2 - tw(fn, s) / 2, p + h * SS / 2 - (an + bn) / 2), s, font=fn, fill=DK + (255,))
    d.text((p + (h + 24) * SS, p + 18 * SS), text, font=f, fill=WH + (255,), features=NOLIG)
    return im

def rpill(runs, color, size=60, kind="mono", filled=True):
    """Result pill: filled colour with dark text (or dark with coloured outline)."""
    color = col(color); f = font(kind, size, 800); a, b = f.getmetrics()
    w = sum(tw(f, t) for t, _ in runs) / SS + 80; h = (a + b) / SS + 40
    im, p = canvas(w, h, pad=30); _glow(im, color, [p, p, p + w * SS, p + h * SS], h * SS / 2, 20, 120)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([p, p, p + w * SS, p + h * SS], h * SS / 2, fill=(color if filled else (16, 16, 22)) + (255,), outline=color + (255,), width=3 * SS)
    x = p + 40 * SS
    for t, c in runs:
        cc = DK if (filled and c in (None, "auto")) else (WH if c in (None, "auto") else col(c))
        d.text((x, p + 20 * SS), t, font=f, fill=cc + (255,), features=NOLIG); x += tw(f, t)
    return im

def bar(w, h, color, label=""):
    color = col(color); im, p = canvas(w, h, pad=20); d = ImageDraw.Draw(im)
    d.rounded_rectangle([p, p, p + w * SS, p + h * SS], 14 * SS, fill=color + (255,))
    return im

def seg(length, color, horizontal=True, th=8, head=True):
    """Arrow segment sprite (line + arrowhead at the end). Drawn on by El.draw_on ('h' / 'v')."""
    color = col(color); hw = 20
    if horizontal:
        im, p = canvas(length, hw * 2, pad=4); d = ImageDraw.Draw(im); y = p + hw * SS
        d.line([(p, y), (p + (length - (hw if head else 0)) * SS, y)], fill=color + (255,), width=th * SS)
        if head: d.polygon([(p + length * SS, y), (p + (length - hw * 1.3) * SS, y - hw * SS * .8), (p + (length - hw * 1.3) * SS, y + hw * SS * .8)], fill=color + (255,))
    else:
        im, p = canvas(hw * 2, length, pad=4); d = ImageDraw.Draw(im); x = p + hw * SS
        d.line([(x, p), (x, p + (length - (hw if head else 0)) * SS)], fill=color + (255,), width=th * SS)
        if head: d.polygon([(x, p + length * SS), (x - hw * SS * .8, p + (length - hw * 1.3) * SS), (x + hw * SS * .8, p + (length - hw * 1.3) * SS)], fill=color + (255,))
    return im

def flip_h(im): return im.transpose(Image.FLIP_LEFT_RIGHT)
def flip_v(im): return im.transpose(Image.FLIP_TOP_BOTTOM)

def recolor(im, color):
    """Same sprite, new solid colour (for fail states: tile turns red)."""
    color = col(color); a = im.getchannel("A"); out = Image.new("RGBA", im.size, color + (0,)); out.putalpha(a)
    base = im.copy(); base.alpha_composite(out.point(lambda v: v) if False else Image.blend(im, out, 0.75)); return base

# ---------------- motion ----------------
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

class El:
    """x,y = centre in 1080x1920 units. anim: pop | pop0 (visible at t0) | slide | slidex | slidexr | rise0 | scale | static.
    draw: None | 'h' | 'hr' (right-to-left) | 'v' | 'vu' (bottom-up) | int n (type-on n chars)."""
    def __init__(s, spr, x, y, t0, t1=1e9, anim="pop", dur=0.4, draw=None, alt=None, alt_t=None, shake=None, pulse=None):
        s.spr, s.x, s.y, s.t0, s.t1, s.anim, s.dur, s.draw = spr, x, y, t0, t1, anim, dur, draw
        s.alt, s.alt_t, s.shake, s.pulse = alt, alt_t, shake, pulse

    def render(s, fr, t):
        if t < s.t0 or t > s.t1 + 0.35: return
        u = (t - s.t0) / max(s.dur, 1e-3); sc, a, dx, dy = 1., 1., 0., 0.
        an = s.anim
        if s.draw is not None: an = "static" if an in ("pop",) else an
        if an == "pop": sc = 0.55 + 0.45 * back(u); a = ease_out(u * 2.5)
        elif an == "pop0": sc = 0.82 + 0.18 * back(u)
        elif an == "rise0": dy = 60 * (1 - ease_out(u)); sc = 0.94 + 0.06 * ease_out(u)
        elif an == "slide": dy = 70 * (1 - ease_out(u)); a = ease_out(u * 1.5); sc = 0.96 + 0.04 * back(u)
        elif an == "slidex": dx = -140 * (1 - ease_out(u)); a = ease_out(u * 1.5)
        elif an == "slidexr": dx = 140 * (1 - ease_out(u)); a = ease_out(u * 1.5)
        elif an == "scale": sc = 0.8 + 0.2 * ease_out(u); a = ease_out(u * 2)
        if t > s.t1:
            v = ease_out((t - s.t1) / 0.35); a *= 1 - v; sc *= 1 - 0.12 * v; dy -= 30 * v
        if s.shake and s.shake[0] <= t <= s.shake[0] + s.shake[1]:
            k = (t - s.shake[0]) / s.shake[1]; dx += 20 * math.sin(k * 42) * (1 - k)
        if s.pulse and t >= s.pulse:
            sc *= 1 + 0.035 * math.sin((t - s.pulse) * 5)
        spr = s.alt if (s.alt is not None and s.alt_t is not None and t >= s.alt_t) else s.spr
        if s.alt_t is not None and s.alt_t <= t < s.alt_t + 0.2: sc *= 1 + 0.08 * (1 - (t - s.alt_t) / 0.2)
        fw, fh = spr.size; ox = oy = 0
        if s.draw is not None:
            fr_ = clamp((t - s.t0) / max(s.dur, 1e-3))
            if isinstance(s.draw, int) and not isinstance(s.draw, bool):
                k = math.ceil(fr_ * s.draw); cw = fw if k >= s.draw else int(fw * k / s.draw)
                if cw < 4: return
                spr = spr.crop((0, 0, cw, fh))
            elif s.draw == "h":
                cw = int(fw * ease_out(fr_)); 
                if cw < 4: return
                spr = spr.crop((0, 0, cw, fh))
            elif s.draw == "hr":
                cw = int(fw * ease_out(fr_))
                if cw < 4: return
                spr = spr.crop((fw - cw, 0, fw, fh)); ox = fw - cw
            elif s.draw == "v":
                ch = int(fh * ease_out(fr_))
                if ch < 4: return
                spr = spr.crop((0, 0, fw, ch))
            elif s.draw == "vu":
                ch = int(fh * ease_out(fr_))
                if ch < 4: return
                spr = spr.crop((0, fh - ch, fw, fh)); oy = fh - ch
        if abs(sc - 1) > 0.004:
            spr = spr.resize((max(1, int(spr.width * sc)), max(1, int(spr.height * sc))), Image.BICUBIC)
        if a < 0.995:
            spr = spr.copy(); spr.putalpha(spr.getchannel("A").point(lambda v: int(v * clamp(a))))
        x = int((s.x + dx) * SS - fw * sc / 2 + ox * sc); y = int((s.y + dy) * SS - fh * sc / 2 + oy * sc)
        fr.alpha_composite(spr, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))

def particles(fr, t0, t, color, cx, cy, n=28, seed=1):
    if not (t0 <= t <= t0 + 0.7): return
    rnd = random.Random(seed); d = ImageDraw.Draw(fr); k = (t - t0) / 0.7; color = col(color)
    for _ in range(n):
        ang = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(150, 380); r = (7 * (1 - k) + 2) * SS
        x = (cx + math.cos(ang) * sp * ease_out(k)) * SS; y = (cy + math.sin(ang) * sp * ease_out(k)) * SS
        d.ellipse([x - r, y - r, x + r, y + r], fill=color + (int(255 * (1 - k)),))

_VIG = None
def vignette():
    global _VIG
    if _VIG is None:
        import numpy as np
        y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
        v = (np.clip(r - 0.6, 0, 1) * 120).astype("uint8")
        _VIG = Image.new("RGBA", (W, H), (0, 0, 0, 0)); _VIG.putalpha(Image.fromarray(v))
    return _VIG

def compose(els, t, fx=()):
    fr = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 255))
    for e in els: e.render(fr, t)
    for f in fx: f(fr, t)
    out = fr.resize((W, H), Image.LANCZOS); out.alpha_composite(vignette()); return out
