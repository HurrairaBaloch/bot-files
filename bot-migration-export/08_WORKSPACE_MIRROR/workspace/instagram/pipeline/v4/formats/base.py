"""v4 format base: scene context, drawing toolkit and DEFAULT renderers for every element type.

A format subclasses Format and overrides its signature renderers + background + cover. Everything text-like goes
through ctx.draw (TrackDraw) or ctx.mark(), so the safe-zone check sees it on every frame.
"""
from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

import build_reel_v2 as V2
from fonts import load_font, load_mono
from v4 import elements as E

W, H = V2.W, V2.H
SAFE_TOP, SAFE_BOTTOM_Y, SAFE_SIDE = V2.SAFE_TOP, V2.H - V2.SAFE_BOTTOM, V2.SAFE_SIDE
X0, X1, X1_LOW = 90, 990, 920          # text lanes: upper half 90..990, lower half 90..920 (button column)
TOP, BOTTOM = 430, 1510                # text band (safe zone + pad)
# 2026-10-06 style mode (Kokoro voice + 3-word captions): content must end above the caption band. build_reel_v4
# sets CONTENT_BOTTOM / BOTTOM / CAPTIONS on this module before rendering (forked workers inherit them).
CONTENT_BOTTOM = 1450                  # legacy default (no captions)
CAPTIONS = False
CAP_TOP, CAP_BOTTOM = 1380, 1472       # caption band (style mode); @bytecodemedia handle sits below it at 1482..1512


def cb(legacy):
    """Lowest y for content: the legacy coordinate, or the caption-band limit when captions are on."""
    return min(legacy, CONTENT_BOTTOM) if CAPTIONS else legacy
clamp01, ease_out, ease_in_out, ease_back, lerp, mix = (V2.clamp01, V2.ease_out, V2.ease_in_out, V2.ease_back,
                                                         V2.lerp, V2.mix)


def slam(d, peak=1.28, dur=0.12):
    """Scale d seconds after a reveal: hidden before, peak -> 1.0 slam, tiny bounce, steady."""
    if d is None or d < 0:
        return 0.0
    if d < dur:
        return peak - (peak - 1.0) * (d / dur) ** 2
    if d < dur + 0.18:
        return 1.0 - 0.05 * math.sin(math.pi * (d - dur) / 0.18)
    return 1.0


def balance(text, max_chars=11):
    """CTA / payoff text -> 1-2 balanced lines so it can be drawn BIG ("1 QUERY, NOT 10,000" -> 2 lines).
    Explicit newlines win."""
    if "\n" in text:
        return text.split("\n")
    words = text.split()
    if len(text) <= max_chars or len(words) < 2:
        return [text]
    best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
    return [" ".join(words[:best]), " ".join(words[best:])]


def lane(y0, y1):
    """(x_left, x_right, cx) of the text lane for a box spanning y0..y1."""
    right = X1 if y1 <= H / 2 else X1_LOW
    return X0, right, (X0 + right) / 2


class Ctx:
    def __init__(self, img, t, lt, seg_idx, tl, spec, fmt, el=None, dur=None):
        self.img, self.t, self.lt, self.seg_idx, self.tl, self.spec, self.fmt, self.el = img, t, lt, seg_idx, tl, spec, fmt, el
        self.rec = []
        self.role = "text"
        self.zoom = 1.0                # image-level zoom about the frame centre (applied after drawing)
        self.draw = V2.TrackDraw(img, self)
        self.dur = dur or 9.0          # scene duration (s)
        self.P = fmt.P

    # --- timing ---
    def w(self, ref):
        if ref is None or self.seg_idx is None:
            return 0.0
        if isinstance(ref, (int, float)):
            return float(ref)
        if isinstance(ref, str):
            return V2.word_local(self.tl, self.seg_idx, ref)
        return V2.word_local(self.tl, self.seg_idx, *ref)

    def since(self, ref):
        return self.lt - self.w(ref)

    def shown(self, ref):
        return self.since(ref) >= -1e-6

    def p(self, ref, dur=0.3, ease=ease_out, delay=0.0):
        return ease((self.since(ref) - delay) / dur) if dur > 0 else float(self.since(ref) >= 0)

    # --- safe-zone bookkeeping ---
    def mark(self, bb, label, kind="box", role=None):
        self.rec.append((tuple(float(v) for v in bb), label, kind, role or self.role))

    def redraw(self):
        self.draw = V2.TrackDraw(self.img, self)
        return self.draw

    # --- fonts ---
    def F(self, size, weight=800):
        return load_font(self.fmt.pair, max(8, int(size)), weight)

    def M(self, size, weight=700):
        return load_mono(max(8, int(size)), weight)

    def tw(self, text, f):
        bb = self.draw.textbbox((0, 0), text, font=f)
        return bb[2] - bb[0], bb[3] - bb[1], bb

    def fit(self, text, max_w, max_size, min_size=28, weight=800, mono=False, max_h=None):
        s = int(max_size)
        while True:
            f = self.M(s, weight) if mono else self.F(s, weight)
            w_, h_, _ = self.tw(text, f)
            if (w_ <= max_w and (max_h is None or h_ <= max_h)) or s <= min_size:
                return f
            s = int(s * 0.95) if s > 60 else s - 2

    def text_c(self, text, cx, top, f, fill, stroke=0, stroke_fill=None, kind_label=None):
        """Draw text horizontally centred on cx with its INK top at `top`. Returns ink bbox."""
        w_, h_, bb = self.tw(text, f)
        x, y = cx - w_ / 2 - bb[0], top - bb[1]
        self.draw.text((x, y), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
        return (cx - w_ / 2, top, cx + w_ / 2, top + h_)

    def text_l(self, text, x, top, f, fill, stroke=0, stroke_fill=None):
        w_, h_, bb = self.tw(text, f)
        self.draw.text((x - bb[0], top - bb[1]), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
        return (x, top, x + w_, top + h_)

    def layer_text(self, text, f, fill, stroke=0, stroke_fill=None, pad=10):
        tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
        bb = tmp.textbbox((0, 0), text, font=f, stroke_width=stroke)
        im = Image.new("RGBA", (bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((pad - bb[0], pad - bb[1]), text, font=f, fill=fill, stroke_width=stroke,
                                stroke_fill=stroke_fill)
        return im

    def paste(self, im, cx, cy, label, scale=1.0, angle=0.0, text=True):
        """Paste an RGBA layer centred at (cx, cy) with scale/rotation; registers its box for the safe zone."""
        if scale <= 0.01:
            return None
        if angle:
            im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
        if abs(scale - 1) > 1e-3:
            im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BICUBIC)
        x0, y0 = int(cx - im.width / 2), int(cy - im.height / 2)
        self.img.paste(im, (x0, y0), im)
        self.redraw()
        bb = (x0 + im.width * 0.03, y0 + im.height * 0.03, x0 + im.width * 0.97, y0 + im.height * 0.97)
        self.mark(bb, label, kind="text" if text else "box")
        return bb

    def sticker(self, text, cx, cy, d, fill, ink, size=86, angle=-6, outline=(255, 255, 255), radius=0.22,
                shadow=True, border=None):
        """Tilted badge slammed on its word (d = seconds since the word). Clamped into the safe lane."""
        s = slam(d, 1.3)
        if s <= 0:
            return None
        f = self.F(size, 900)
        tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
        bb = tmp.textbbox((0, 0), text, font=f)
        tw_, th_ = bb[2] - bb[0], bb[3] - bb[1]
        px, py = int(size * 0.45), int(size * 0.28)
        ol = border if border is not None else max(5, size // 12)
        sh = max(6, size // 9) if shadow else 0
        bw, bh = tw_ + 2 * px, th_ + 2 * py
        im = Image.new("RGBA", (bw + 2 * ol + sh + 4, bh + 2 * ol + sh + 4), (0, 0, 0, 0))
        d_ = ImageDraw.Draw(im)
        r = int(size * radius)
        if sh:
            d_.rounded_rectangle([ol + sh, ol + sh, ol + sh + bw, ol + sh + bh], radius=r, fill=(0, 0, 0, 110))
        if ol:
            d_.rounded_rectangle([0, 0, bw + 2 * ol, bh + 2 * ol], radius=r + ol, fill=tuple(outline) + (255,))
        d_.rounded_rectangle([ol, ol, ol + bw, ol + bh], radius=r, fill=tuple(fill) + (255,))
        d_.text((ol + px - bb[0], ol + py - bb[1]), text, font=f, fill=tuple(ink) + (255,))
        rot = im.rotate(angle, resample=Image.BICUBIC, expand=True)
        maxw = (X1_LOW - X0) - 10
        if rot.width * 1.3 > maxw:                       # shrink until the slam frame fits the lane
            k = maxw / (rot.width * 1.3)
            rot = rot.resize((int(rot.width * k), int(rot.height * k)), Image.BICUBIC)
        cy0 = cy
        hw, hh = rot.width * 1.3 / 2, rot.height * 1.3 / 2
        cy = min(max(cy, TOP + hh), BOTTOM - hh)
        right = X1_LOW if cy + hh > H / 2 else X1
        cx = min(max(cx, X0 + hw), right - hw)
        # QA overlap gate (2026-10-21): a stamp may never cover text already on the frame (headline/sub/contrast).
        fw, fh = rot.width * min(s, 1.0), rot.height * min(s, 1.0)  # settled size (slam-in overshoot ignored)
        sb = (cx - fw * 0.47, cy - fh * 0.47, cx + fw * 0.47, cy + fh * 0.47)
        for (bx0, by0, bx1, by1), lab, kind, _r in list(self.rec):
            if kind != "text" or str(lab).startswith("sticker:"):
                continue
            ix = min(sb[2], bx1) - max(sb[0], bx0); iy = min(sb[3], by1) - max(sb[1], by0)
            if ix > 4 and iy > 4:
                raise RuntimeError(f"STAMP_OVERLAP: sticker {text!r} {tuple(int(v) for v in sb)} covers text {lab!r} at {(bx0, by0, bx1, by1)} [cy_in={cy0} rot={rot.size} s={s:.2f}]")
        return self.paste(rot, cx, cy, f"sticker:{text}", scale=s)

    def rrect(self, xy, r, fill=None, outline=None, width=2):
        self.draw.rounded_rectangle([int(v) for v in xy], radius=int(r), fill=fill, outline=outline, width=int(width))

    def arrow(self, x1, y1, x2, y2, color, width=8, k=1.0, head=26):
        k = clamp01(k)
        if k <= 0:
            return
        xe, ye = x1 + (x2 - x1) * k, y1 + (y2 - y1) * k
        self.draw.line([(x1, y1), (xe, ye)], fill=color, width=int(width))
        a = math.atan2(ye - y1, xe - x1)
        p1 = (xe - head * math.cos(a - 0.5), ye - head * math.sin(a - 0.5))
        p2 = (xe - head * math.cos(a + 0.5), ye - head * math.sin(a + 0.5))
        self.draw.polygon([(xe, ye), p1, p2], fill=color)

    def icon(self, name, cx, cy, size, color, alpha=1.0):
        im = V2.lucide_icon(self.spec.folder, name, int(size), color)
        if alpha < 0.99:
            im = im.copy()
            im.putalpha(im.split()[-1].point(lambda v: int(v * clamp01(alpha))))
        self.img.paste(im, (int(cx - size / 2), int(cy - size / 2)), im)
        self.redraw()


class Format:
    id = "base"
    label = "base"
    fits = ["any"]
    beds = []
    sfx_sets = []
    cover_variants = ["a"]
    palettes = {"a": {}}
    description = ""

    def __init__(self, variant, pair):
        self.variant = variant if variant in self.palettes else list(self.palettes)[0]
        self.P = dict(self.palettes[self.variant])
        self.pair = pair

    # ---- frame pipeline ----
    def background(self, c):
        c.draw.rectangle([0, 0, W, H], fill=c.P["bg"])

    def scene_in(self, c):
        """Transition overlay at the start of a scene (not the first). Default: none."""

    def overlay(self, c):
        """Drawn on top of every scene (brand handle etc.). Keep it tiny and inside the safe zone."""

    def render(self, c, el):
        fn = {E.Big: self.big, E.Code: self.code, E.Flow: self.flow, E.Versus: self.versus, E.Steps: self.steps,
              E.Cta: self.cta}[type(el)]
        fn(c, el)

    # ---- DEFAULT renderers (formats override their signature ones) ----
    def big(self, c, el):
        P = c.P
        y = 560
        if el.kicker:
            f = c.fit(el.kicker, 860, 64, weight=700)
            c.text_c(el.kicker, 540, y, f, P["ink2"])
            y += 110
        s = slam(c.since(el.text_at), 1.2) if el.text_at else 1.0
        if s > 0:
            f = c.fit(el.text, 880, 230)
            fs = c.F(f.size * s)
            c.text_c(el.text, 540, y + (1 - s) * 40, fs, P["accent"] if el.tone != "good" else P["good"])
        y += int(f.size * 1.05) + 40 if s > 0 else 260
        if el.sub and c.shown(el.sub_at):
            k = slam(c.since(el.sub_at)) if el.sub_at else 1.0
            f2 = c.fit(el.sub, 820, 110)
            c.text_c(el.sub, 505, y, c.F(f2.size * k), P["ink"])
        if el.stamp and c.shown(el.stamp_at):
            c.sticker(el.stamp, 620, 1330, c.since(el.stamp_at), P["bad"], (255, 255, 255))

    def code(self, c, el):
        P = c.P
        n = len(el.lines)
        f = c.fit(max(el.lines, key=len), 780, 46, mono=True, weight=600)
        lh = int(f.size * 1.55)
        top = 560
        c.rrect([70, top - 40, 1010, top + n * lh + 40], 26, fill=P.get("card", (30, 30, 36)))
        for i, ln in enumerate(el.lines, 1):
            yy = top + (i - 1) * lh
            for line_no, kind, w in el.marks:
                if line_no == i and c.shown(w):
                    col = P["bad"] if kind == "bad" else P["good"]
                    c.draw.rectangle([74, yy - 10, 1006, yy + lh - 16], fill=mix(P.get("card", (30, 30, 36)), col, 0.35))
            c.text_l(ln, 110, yy, f, P.get("card_ink", (240, 240, 240)))
        if el.label and c.shown(el.label_at):
            c.sticker(el.label, 505, top + n * lh + 180, c.since(el.label_at),
                      P["bad"] if el.label_tone == "bad" else P["good"], (255, 255, 255), size=80)

    def flow(self, c, el):
        P = c.P
        n = len(el.nodes)
        ys = [600 + i * (800 / max(1, n - 1)) for i in range(n)] if n > 1 else [900]
        for i, lab in enumerate(el.nodes):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = slam(c.since(ref)) if ref else 1.0
            f = c.fit(lab, 600, 72)
            bw, bh = 640 * k, 150 * k
            cx = 505
            bad = el.bad_node == i and c.shown(el.bad_at) and el.bad_at is not None
            col = P["bad"] if bad else (P["good"] if el.good else P["accent"])
            c.rrect([cx - bw / 2, ys[i] - bh / 2, cx + bw / 2, ys[i] + bh / 2], 28, fill=P.get("card", (255, 255, 255)),
                    outline=col, width=8)
            c.mark([cx - bw / 2, ys[i] - bh / 2, cx + bw / 2, ys[i] + bh / 2], f"node:{lab}")
            c.text_c(lab, cx, ys[i] - f.size * 0.45, c.F(f.size * k), P.get("card_ink", P["ink"]))
            if i > 0 and c.shown(ref):
                c.arrow(cx, ys[i - 1] + 80, cx, ys[i] - 82, P["ink2"], 8, c.p(ref, 0.25))

    def versus(self, c, el):
        P = c.P
        for side, (txt, sub, lab, ref) in enumerate(((el.a, el.a_sub, el.a_label, el.a_at),
                                                     (el.b, el.b_sub, el.b_label, el.b_at))):
            if not c.shown(ref):
                continue
            y0 = 520 + side * 500
            win = el.winner and c.shown(el.winner_at) and el.winner_at is not None
            is_w = win and el.winner == "ab"[side]
            col = P["good"] if is_w else (P["bad"] if win else P["accent"])
            c.rrect([80, y0, 930, y0 + 440], 30, fill=P.get("card", (255, 255, 255)), outline=col, width=8)
            c.mark([80, y0, 930, y0 + 440], f"vs:{lab}")
            c.text_c(lab, 505, y0 + 40, c.fit(lab, 760, 56, weight=700), col)
            c.text_c(txt, 505, y0 + 140, c.fit(txt, 760, 100), P.get("card_ink", P["ink"]))
            if sub:
                c.text_c(sub, 505, y0 + 300, c.fit(sub, 760, 56, weight=600), P["ink2"])

    def steps(self, c, el):
        P = c.P
        y = 560
        if el.title:
            c.text_c(el.title, 540, y, c.fit(el.title, 880, 96), P["accent"])
            y += 170
        for i, it in enumerate(el.items):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = slam(c.since(ref)) if ref else 1.0
            f = c.fit(it, 760, 80)
            c.text_c(it, 505, y + i * 190, c.F(f.size * k), P["ink"])

    def cta(self, c, el):
        P = c.P
        if c.shown(el.at):
            k = slam(c.since(el.at)) if el.at else 1.0
            f = c.fit(el.text, 880, 150)
            c.text_c(el.text, 540, 700, c.F(f.size * k), P["accent"])
        if el.sub and c.shown(el.sub_at):
            f2 = c.fit(el.sub, 820, 70, weight=700)
            c.text_c(el.sub, 505, 1150, f2, P["ink"])

    # ---- cover ----
    def cover(self, spec, out_path, variant=None):
        raise NotImplementedError


# ---------------- shared cover utilities ----------------
COVER_SAFE = {"x0": 70, "x1": 1010, "y0": 285 + 60, "y1": 1635 - 60}   # 4:5 feed crop with 60 px margin


class CoverCheck:
    def __init__(self):
        self.boxes = []

    def add(self, bb, label):
        self.boxes.append((tuple(float(v) for v in bb), label))

    def result(self, title_lines_w):
        viol = []
        for (x0, y0, x1, y1), lab in self.boxes:
            if x0 < COVER_SAFE["x0"] or x1 > COVER_SAFE["x1"] or y0 < COVER_SAFE["y0"] or y1 > COVER_SAFE["y1"]:
                viol.append({"label": lab, "bbox": [round(v) for v in (x0, y0, x1, y1)]})
        fill = max(title_lines_w or [0]) / W
        ys = [b[0][1] for b in self.boxes] + [b[0][3] for b in self.boxes]
        return {"result": "PASS" if not viol and fill >= 0.5 else "FAIL", "violations": viol,
                "title_width_frac": round(fill, 3), "rule": "text inside 4:5 crop (y 345..1575, x 70..1010), "
                "title >= 50% of the width", "text_top": round(min(ys)) if ys else None,
                "text_bottom": round(max(ys)) if ys else None, "crop_4x5": [285, 1635], "crop_3x4": [240, 1680],
                "margin": 60}


def draw_text_checked(draw, chk, xy, text, font, fill, label, stroke=0, stroke_fill=None, anchor=None):
    draw.text(xy, text, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill, anchor=anchor)
    bb = draw.textbbox(xy, text, font=font, stroke_width=stroke, anchor=anchor)
    chk.add(bb, label)
    return bb


def fit_lines(draw, lines, fontfn, max_w, max_size, min_size=60):
    """Largest size (<= max_size) at which every line fits max_w. Returns (font, widths)."""
    s = max_size
    while s > min_size:
        f = fontfn(s)
        ws = [draw.textbbox((0, 0), ln, font=f)[2] - draw.textbbox((0, 0), ln, font=f)[0] for ln in lines]
        if max(ws) <= max_w:
            return f, ws
        s -= 4
    f = fontfn(min_size)
    return f, [draw.textbbox((0, 0), ln, font=f)[2] - draw.textbbox((0, 0), ln, font=f)[0] for ln in lines]


def split_title(title, max_lines=3):
    """2-4 word cover title -> balanced lines (one or two words per line)."""
    words = title.split()
    if len(words) <= 1:
        return words
    if len(words) == 2:
        return words
    if len(words) == 3:
        return [words[0], " ".join(words[1:])] if len(words[0]) > len(words[2]) else [" ".join(words[:2]), words[2]] \
            if max_lines == 2 else words
    return [" ".join(words[:2]), " ".join(words[2:])]


# ---- CD 2026-10-20: no ligatures in any code font (=> != >= etc. must render as separate glyphs) ----
NO_LIGA = ["-liga", "-calt", "-dlig"]
def _is_mono(font):
    try:
        return "mono" in (getattr(font, "path", "") or "").lower()
    except Exception:
        return False
import inspect as _insp
def _wrap_noliga(fn):
    sig = _insp.signature(fn)
    def w(self, *a, **kw):
        try:
            ba = sig.bind(self, *a, **kw)
        except TypeError:
            return fn(self, *a, **kw)
        f = ba.arguments.get("font")
        if f is not None and _is_mono(f) and ba.arguments.get("features") is None:
            ba.arguments["features"] = NO_LIGA
        return fn(*ba.args, **ba.kwargs)
    w._noliga = True
    return w
for _n in ("text", "textbbox", "textlength"):
    _f = getattr(ImageDraw.ImageDraw, _n)
    if not getattr(_f, "_noliga", False):
        setattr(ImageDraw.ImageDraw, _n, _wrap_noliga(_f))
