"""WHITEBOARD / DIAGRAM format: light paper, marker strokes that DRAW the concept on the spoken word (boxes, arrows,
circles, crosses), marker handwriting, a pen that follows the stroke tip. Mean luma ~235."""
from __future__ import annotations

import math
import random
from functools import lru_cache

from PIL import Image, ImageDraw

from .base import (balance, Format, W, H, X0, X1, X1_LOW, TOP, BOTTOM, slam, mix, ease_out, ease_in_out, clamp01, lerp,
                   CoverCheck, draw_text_checked, fit_lines, split_title)
from fonts import load_font, load_mono
from . import base as B

BLUE, RED, GREEN, BLACK = (28, 78, 200), (222, 48, 38), (22, 150, 72), (32, 32, 38)
HILITE = (255, 226, 70)


@lru_cache(maxsize=6)
def _paper(bg, grid, style):
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    if style == "grid":
        for x in range(0, W, 54):
            d.line([(x, 0), (x, H)], fill=grid, width=1)
        for y in range(0, H, 54):
            d.line([(0, y), (W, y)], fill=grid, width=1)
    elif style == "dots":
        for x in range(27, W, 54):
            for y in range(27, H, 54):
                d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=grid)
    else:  # glossy board: soft diagonal sheen
        for i in range(0, W + H, 6):
            a = max(0, 1 - abs(i - 900) / 500) * 6
            if a > 0.5:
                d.line([(i, 0), (i - H, H)], fill=mix(bg, (255, 255, 255), a / 6), width=6)
    rng = random.Random(3)
    for _ in range(2):                      # faint ghost marks of erased marker
        x, y = rng.randint(100, 980), rng.randint(450, 1450)
        d.line([(x, y), (x + rng.randint(80, 240), y + rng.randint(-30, 30))], fill=mix(bg, (150, 160, 190), 0.12),
               width=10)
    return im


def wobble_path(p0, p1, seed, amp=5.0, n=None):
    rng = random.Random(seed)
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    n = n or max(6, int(L / 28))
    nx, ny = (-(p1[1] - p0[1]) / (L or 1), (p1[0] - p0[0]) / (L or 1))
    ph, ph2 = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    pts = []
    for i in range(n + 1):
        t = i / n
        off = amp * (math.sin(t * 3.1 + ph) * 0.7 + math.sin(t * 7.3 + ph2) * 0.3) * math.sin(math.pi * t) ** 0.3
        pts.append((p0[0] + (p1[0] - p0[0]) * t + nx * off, p0[1] + (p1[1] - p0[1]) * t + ny * off))
    return pts


def partial(pts, k):
    """Prefix of a polyline covering fraction k of its length (+ the tip point)."""
    if k >= 1:
        return pts, pts[-1]
    if k <= 0:
        return [], pts[0]
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(seg) * k
    out = [pts[0]]
    for i, sl in enumerate(seg):
        if tot <= sl:
            f = tot / (sl or 1)
            tip = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
            out.append(tip)
            return out, tip
        tot -= sl
        out.append(pts[i + 1])
    return out, pts[-1]


class Whiteboard(Format):
    id = "whiteboard"
    label = "WHITEBOARD (light paper, hand-drawn strokes animate the concept)"
    fits = ["backend", "general", "ai_news", "vs", "mistakes", "code"]
    beds = ["marimba_bounce_100bpm", "lofi_chill_86bpm", "quiz_pizzicato_96bpm"]
    sfx_sets = ["paper", "classic"]
    cover_variants = ["grid", "dots", "board"]
    palettes = {
        "grid": {"bg": (250, 249, 244), "grid": (222, 228, 240), "style": "grid", "ink": BLACK, "ink2": (90, 90, 100),
                 "accent": BLUE, "bad": RED, "good": GREEN, "card": (255, 255, 255), "card_ink": BLACK},
        "dots": {"bg": (247, 242, 228), "grid": (214, 204, 180), "style": "dots", "ink": BLACK, "ink2": (100, 90, 70),
                 "accent": BLUE, "bad": RED, "good": GREEN, "card": (255, 252, 240), "card_ink": BLACK},
        "board": {"bg": (243, 246, 248), "grid": (0, 0, 0), "style": "board", "ink": BLACK, "ink2": (90, 96, 110),
                  "accent": (20, 110, 190), "bad": RED, "good": GREEN, "card": (255, 255, 255), "card_ink": BLACK},
    }

    def background(self, c):
        P = c.P
        c.img.paste(_paper(P["bg"], P["grid"], P["style"]))
        c.redraw()

    def scene_in(self, c):
        """Page swipe: a fresh sheet edge sweeps up over the first 0.22 s."""
        if c.lt < 0.22:
            k = ease_out(c.lt / 0.22)
            y = H * (1 - k)
            c.draw.rectangle([0, 0, W, y], fill=mix(c.P["bg"], (255, 255, 255), 0.4))
            c.draw.rectangle([0, y, W, y + 18], fill=mix(c.P["bg"], (0, 0, 0), 0.10))

    def overlay(self, c):
        self._draw_pen(c)
        c.text_l("@bytecodemedia", X0, 1480, c.F(30, 600), c.P["ink2"])

    # ---------- stroke primitives ----------
    def stroke(self, c, pts, k, color, width=10, pen=True):
        part, tip = partial(pts, clamp01(k))
        if len(part) >= 2:
            c.draw.line(part, fill=color, width=int(width), joint="curve")
            r = width / 2
            for q in (part[0], part[-1]):
                c.draw.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=color)
        if pen and 0 < k < 1:
            self.pen(c, tip, color)
        return tip

    def pen(self, c, tip, color):
        c.pen_tip = (tip, color)            # drawn once per frame (latest stroke) in overlay()

    def _draw_pen(self, c):
        tip = getattr(c, "pen_tip", None)
        if not tip:
            return
        (x, y), color = tip
        a = math.radians(-50)
        ux, uy = math.cos(a), math.sin(a)            # along the pen (up-right)
        vx, vy = -uy, ux
        def P_(t, s):
            return (x + ux * t + vx * s, y + uy * t + vy * s)
        c.draw.polygon([P_(0, 0), P_(26, -9), P_(26, 9)], fill=color)                       # nib
        c.draw.polygon([P_(26, -15), P_(150, -15), P_(150, 15), P_(26, 15)], fill=(250, 250, 250),
                       outline=(60, 60, 70))                                                  # barrel
        c.draw.polygon([P_(150, -17), P_(200, -17), P_(200, 17), P_(150, 17)], fill=color)   # cap
        c.draw.line([P_(60, -15), P_(60, 15)], fill=color, width=6)

    def rbox(self, c, x0, y0, x1, y1, k, color, seed, width=10):
        """Hand-drawn rectangle: 4 wobbly sides with slight corner overshoot, drawn in order."""
        sides = [((x0 - 8, y0), (x1 + 6, y0 + 3)), ((x1, y0 - 6), (x1 - 2, y1 + 8)),
                 ((x1 + 5, y1), (x0 - 6, y1 - 2)), ((x0, y1 + 6), (x0 + 3, y0 - 8))]
        tip = None
        for i, (a, b) in enumerate(sides):
            kk = clamp01(k * 4 - i)
            if kk > 0:
                tip = self.stroke(c, wobble_path(a, b, seed * 10 + i, 4), kk, color, width, pen=False)
        if 0 < k < 1 and tip:
            self.pen(c, tip, color)

    def rcircle(self, c, cx, cy, rx, ry, k, color, seed, width=10):
        rng = random.Random(seed)
        pts = []
        n = 60
        a0 = rng.uniform(0, 6.28)
        for i in range(n + 6):
            a = a0 + i / n * 2 * math.pi * 1.08
            wob = 1 + 0.04 * math.sin(a * 3 + seed)
            pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
        return self.stroke(c, pts, k, color, width)

    def rarrow(self, c, p0, p1, k, color, seed, width=10):
        pts = wobble_path(p0, p1, seed, 6)
        tip = self.stroke(c, pts, clamp01(k / 0.8), color, width, pen=False)
        if k > 0.8:
            kk = clamp01((k - 0.8) / 0.2)
            a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            for s in (-1, 1):
                q = (p1[0] - 44 * math.cos(a + s * 0.45), p1[1] - 44 * math.sin(a + s * 0.45))
                self.stroke(c, wobble_path(p1, q, seed + s, 2, 4), kk, color, width, pen=False)
        elif 0 < k:
            self.pen(c, tip, color)

    def write(self, c, text, x, y, f, color, k=1.0, center=False, label=None, stroke=0):
        """Handwritten text revealed left->right (wipe) as the pen writes it. Registers the full box."""
        w_, h_, bb = c.tw(text, f)
        if center:
            x = x - w_ / 2
        if k <= 0:
            return (x, y, x + w_, y + h_)
        if k >= 1:
            c.draw.text((x - bb[0], y - bb[1]), text, font=f, fill=color, stroke_width=stroke, stroke_fill=color)
            return (x, y, x + w_, y + h_)
        lay = c.layer_text(text, f, color + (255,), stroke=stroke, stroke_fill=color + (255,), pad=0)
        cut = lay.crop((0, 0, max(1, int(lay.width * k)), lay.height))
        c.img.paste(cut, (int(x), int(y)), cut)
        c.redraw()
        c.mark((x, y, x + w_, y + h_), f"write:{text}", kind="text")
        self.pen(c, (x + w_ * k, y + h_ * 0.8), color)
        return (x, y, x + w_, y + h_)

    def hand(self, c, size, weight=700):
        return c.F(size, weight)

    # ---------- BIG: hand-lettered giant number, circled ----------
    def big(self, c, el):
        P = c.P
        y = 520
        if el.kicker:
            fk = c.fit(el.kicker, 820, 80, weight=700)
            self.write(c, el.kicker, 540, y, fk, P["ink2"], 1.0, center=True)
            y += c.tw(el.kicker, fk)[1] + 110
        lines = el.text.split("\n")
        ft = c.fit(max(lines, key=len), 840, 360, max_h=340)   # 2026-10-21: bigger frame-0 headline (was 760/330/320)
        col = P["bad"] if el.tone == "alert" else (P["good"] if el.tone == "good" else P["accent"])
        txt_top = y
        vis = c.shown(el.text_at)
        k_txt = (c.p(el.text_at, 0.45, lambda v: v) if el.text_at is not None else 1.0) if vis else 0
        for ln in lines:
            w_, h_, _ = c.tw(ln, ft)
            cx = 540 if y + h_ < H / 2 else 505
            self.write(c, ln, cx, y, ft, col, k_txt, center=True, stroke=max(3, ft.size // 40))  # 2026-10-21: thicker
            y += h_ + 40
        blk_h = y - txt_top
        # circle drawn around the payoff (motion from frame 0)
        if vis:
            kc = clamp01((c.lt - (c.w(el.text_at) if el.text_at is not None else 0) - (0.45 if el.text_at else 0.0))
                         / 0.7)
            wmax = max(c.tw(ln, ft)[0] for ln in lines)
            self.rcircle(c, 520, txt_top + blk_h / 2 - 10, wmax / 2 + 70, blk_h / 2 + 34, ease_in_out(kc), col, 11, 11)
        y += 50
        if el.sub and c.shown(el.sub_at):
            k = c.p(el.sub_at, 0.4, lambda v: v) if el.sub_at is not None else 1.0
            fs = c.fit(el.sub, 780, 120, max_h=130)
            bb = self.write(c, el.sub, 505, y, fs, P["ink"], k, center=True)
            if k >= 1:
                ku = c.p(el.sub_at, 0.3, delay=0.4) if el.sub_at is not None else 1.0
                self.stroke(c, wobble_path((bb[0], bb[3] + 22), (bb[2], bb[3] + 16), 5, 4), ku, P["accent"], 9)
            y += c.tw(el.sub, fs)[1] + 90
        if el.stamp and c.shown(el.stamp_at):
            k = c.p(el.stamp_at, 0.35, lambda v: v)
            fs2 = c.fit(el.stamp, 600, 76, weight=400)
            bb = self.write(c, el.stamp, 505, min(y + 20, 1380 if not B.CAPTIONS else B.CONTENT_BOTTOM - 105), fs2, P["bad"], k, center=True)
            self.rbox(c, bb[0] - 30, bb[1] - 26, bb[2] + 30, bb[3] + 26, c.p(el.stamp_at, 0.4, delay=0.35), P["bad"], 7, 8)

    # ---------- signature: FLOW drawn live ----------
    def flow(self, c, el):
        P = c.P
        n = len(el.nodes)
        y0 = 490
        if el.title:
            ftl = c.fit(el.title, 820, 90, weight=800)
            self.write(c, el.title, 540, 470, ftl, P["ink"], 1.0, center=True)
            y0 = 620
        y_end = 1330 if el.note else 1450
        if B.CAPTIONS:
            y_end = B.CONTENT_BOTTOM - (150 if el.note else 10)
        span = y_end - y0
        bh = min(210, span / n - 100)
        bw = 540
        xs = [110, 360, 110, 360]
        ys = [y0 + i * (span - bh) / max(1, n - 1) for i in range(n)] if n > 1 else [900]
        col_main = P["good"] if el.good else P["accent"]
        boxes = []
        for i, lab in enumerate(el.nodes):
            ref = el.at[i] if i < len(el.at) else None
            x0 = xs[i % len(xs)] if n > 1 else 270
            y = ys[i]
            x1 = min(x0 + bw, 900 if y + bh > H / 2 else 980)
            boxes.append((x0, y, x1, y + bh))
            if not c.shown(ref):
                continue
            anim = ref is not None or bool(c.seg_idx)
            kb = c.p(ref, 0.28, lambda v: v) if anim else 1.0
            bad_now = el.bad_node == i and el.bad_at is not None and c.shown(el.bad_at)
            tint = mix(P["bg"], P["bad"] if bad_now else col_main, 0.16 if kb > 0 else 0)
            if kb > 0:
                c.draw.rectangle([x0, y, x1, y + bh], fill=tint)          # sticky tint lands ON the word
            self.rbox(c, x0, y, x1, y + bh, kb, BLACK, 20 + i, 10)
            c.mark((x0 - 10, y - 10, x1 + 10, y + bh + 10), f"node:{lab}")
            fl = c.fit(lab, x1 - x0 - 60, 118, max_h=bh * 0.5)
            kt = c.p(ref, 0.3, lambda v: v, delay=0.22) if anim else 1.0
            th = c.tw(lab, fl)[1]
            self.write(c, lab, (x0 + x1) / 2, y + bh / 2 - th / 2, fl, col_main if i else BLACK, kt, center=True)
            if i > 0:
                px0, py0, px1, py1 = boxes[i - 1]
                ka = c.p(ref, 0.3, lambda v: v) if anim else 1.0
                self.rarrow(c, ((px0 + px1) / 2, py1 + 20), ((x0 + x1) / 2, y - 22), ka, P["ink2"], 40 + i, 9)
        if el.bad_node is not None and el.bad_at is not None and c.shown(el.bad_at) and el.bad_node < len(boxes):
            x0, y, x1, y1 = boxes[el.bad_node]
            k = c.p(el.bad_at, 0.35, lambda v: v)
            self.stroke(c, wobble_path((x0 + 20, y + 15), (x1 - 20, y1 - 15), 61, 5), clamp01(k * 2), P["bad"], 13)
            self.stroke(c, wobble_path((x1 - 20, y + 15), (x0 + 20, y1 - 15), 62, 5), clamp01(k * 2 - 1), P["bad"], 13)
            if el.bad_label:
                fb = c.fit(el.bad_label, max(160, x0 - X0 - 20), 88, weight=400)
                if x0 - X0 > 180:
                    lx, ly = X0, (y + y1) / 2 - c.tw(el.bad_label, fb)[1] / 2
                else:
                    lx, ly = x0, y1 + 24
                self.write(c, el.bad_label, lx, ly, fb, P["bad"], c.p(el.bad_at, 0.35, lambda v: v, delay=0.3))
        if el.burst_at is not None and c.shown(el.burst_at) and n > 1:
            d = c.since(el.burst_at)
            ax0, ay0, ax1, ay1 = boxes[0]
            bx0, by0, bx1, by1 = boxes[min(1, n - 1)]
            rng = random.Random(9)
            cnt = int(min(9, 2 + d * 14))
            for j in range(cnt):
                sx = ax0 + 60 + j * (ax1 - ax0 - 120) / 8
                ex = bx0 + 60 + j * (bx1 - bx0 - 120) / 8
                kk = clamp01((d - j * 0.04) / 0.25)
                self.rarrow(c, (sx, ay1 + 18), (ex, by0 - 20), kk, P["bad"], 100 + j, 5)
            if el.burst_label:
                fb = c.fit(el.burst_label, 300, 84, weight=400)
                self.write(c, el.burst_label, min(ax1 + 20, 980 - c.tw(el.burst_label, fb)[0]), ay1 - 10, fb, P["bad"],
                           clamp01(d / 0.35))
        if el.gate and el.gate_at is not None and c.shown(el.gate_at) and n > 1:
            ax0, ay0, ax1, ay1 = boxes[0]
            bx0, by0, bx1, by1 = boxes[1]
            gy = (ay1 + by0) / 2
            k = c.p(el.gate_at, 0.35, lambda v: v)
            gx = 560
            # 2026-10-02: instant highlighter dab behind the lock so the reveal lands ON the word (sync check)
            c.draw.rounded_rectangle([gx - 90, gy - 85, gx + 330, gy + 75], 40, fill=mix(P["bg"], P["good"], 0.22))
            self.rbox(c, gx - 50, gy - 20, gx + 50, gy + 50, k, P["good"], 77, 9)       # padlock body
            self.stroke(c, [(gx - 30 + 60 * t / 20, gy - 20 - 50 * math.sin(math.pi * t / 20)) for t in range(21)],
                        clamp01(k * 1.5 - 0.5), P["good"], 9, pen=False)
            fg = c.fit(el.gate, 300, 76, weight=400)
            self.write(c, el.gate, gx + 80, gy - 20, fg, P["good"], c.p(el.gate_at, 0.3, lambda v: v, delay=0.3))
        if el.note and c.shown(el.note_at):
            fn = c.fit(el.note, 760, 80, weight=700)
            k = c.p(el.note_at, 0.4, lambda v: v) if el.note_at is not None else 1.0
            bb = self.write(c, el.note, 505, 1395 if not B.CAPTIONS else B.CONTENT_BOTTOM - 90, fn, P["good"] if el.good else P["bad"], k, center=True)
            c.draw.rectangle([bb[0] - 10, bb[1] + (bb[3] - bb[1]) * 0.55, bb[0] + (bb[2] - bb[0] + 20) * k, bb[3] + 6],
                             fill=None)

    # ---------- VERSUS: two columns on the board ----------
    def versus(self, c, el):
        P = c.P
        y = 480
        if el.question:
            fq = c.fit(el.question, 860, 88, weight=800)
            self.write(c, el.question, 540, y, fq, P["ink"], 1.0, center=True)
            y += c.tw(el.question, fq)[1] + 70
        self.stroke(c, wobble_path((540, y), (540, B.cb(1440)), 90, 5), c.p(el.a_at, 0.4) if el.a_at else 1, P["ink2"], 8,
                    pen=False)
        for side, (txt, sub, lab, ref) in enumerate(((el.a, el.a_sub, el.a_label, el.a_at),
                                                     (el.b, el.b_sub, el.b_label, el.b_at))):
            if not c.shown(ref):
                continue
            k = c.p(ref, 0.5, lambda v: v) if ref is not None else 1.0
            cx = 305 if side == 0 else 745
            x_r = 510 if side == 0 else 900
            fl = c.fit(lab, 380, 84, weight=400)
            bb = self.write(c, lab, cx, y + 20, fl, P["bad"] if side == 0 else P["good"], k, center=True)
            self.stroke(c, wobble_path((bb[0], bb[3] + 18), (bb[2], bb[3] + 14), 91 + side, 3), clamp01(k * 2 - 1),
                        P["ink"], 7, pen=False)
            words = txt.split()
            lines, cur = [], ""
            ft = c.F(92, 700)
            for wd in words:                           # wrap to the column
                t2 = (cur + " " + wd).strip()
                if c.tw(t2, ft)[0] > (x_r - (cx - (x_r - cx))) - 20 and cur:
                    lines.append(cur); cur = wd
                else:
                    cur = t2
            lines.append(cur)
            fy = y + 200
            colw = 2 * (x_r - cx) - 20
            ft = c.fit(max(lines, key=len), colw, 92, weight=700)
            for ln in lines:
                self.write(c, ln, cx, fy, ft, P["ink"], clamp01(k * 1.5 - 0.3), center=True)
                fy += c.tw(ln, ft)[1] + 30
            if sub:
                fs = c.fit(sub, colw, 58, weight=400)
                self.write(c, sub, cx, fy + 30, fs, P["ink2"], clamp01(k * 2 - 1), center=True)
            if el.winner and el.winner_at is not None and c.shown(el.winner_at):
                kw = c.p(el.winner_at, 0.5, lambda v: v)
                if el.winner == "ab"[side]:
                    self.rcircle(c, cx, (y + 200 + fy) / 2 + 20, colw / 2 + 30, (fy - y) / 2 + 60, kw, P["good"], 93, 11)
                else:
                    self.stroke(c, wobble_path((cx - colw / 2, y + 180), (cx + colw / 2, fy + 40), 94, 6), kw,
                                P["bad"], 13)

    def steps(self, c, el):
        P = c.P
        y = 480
        if el.title:
            ft = c.fit(el.title, 860, 110, weight=800)
            self.write(c, el.title, 540, y, ft, P["ink"], 1.0, center=True)
            y += c.tw(el.title, ft)[1] + 90
        gap = min(220, (1450 - y) / max(1, len(el.items)))
        if B.CAPTIONS and len(el.items) > 1:
            gap = min(gap, (B.CONTENT_BOTTOM - 90 - y) / (len(el.items) - 1))
        for i, it in enumerate(el.items):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = c.p(ref, 0.45, lambda v: v) if ref is not None else 1.0
            yy = y + i * gap
            self.rbox(c, 110, yy, 190, yy + 80, clamp01(k * 2), P["ink"], 200 + i, 8)
            if el.good:
                self.stroke(c, wobble_path((122, yy + 40), (148, yy + 70), 210 + i, 2, 4) +
                            wobble_path((148, yy + 70), (205, yy - 5), 220 + i, 2, 6), clamp01(k * 2 - 0.6),
                            P["good"], 11, pen=False)
            f = c.fit(it, 650, 92, weight=700, max_h=100)
            self.write(c, it, 240, yy + 40 - c.tw(it, f)[1] / 2, f, P["ink"], clamp01(k * 1.4 - 0.2))

    def code(self, c, el):
        """Code on an index card pinned to the board (JetBrains Mono)."""
        P = c.P
        n = len(el.lines)
        f = c.fit(max(el.lines, key=len), 740, 46, mono=True, weight=600)
        lh = int(f.size * 1.6)
        y0 = 560
        c.draw.rectangle([96, y0 - 36, 946, y0 + n * lh + 40], fill=(0, 0, 0, 0) if False else mix(P["bg"], BLACK, 0.12))
        c.draw.rectangle([86, y0 - 46, 936, y0 + n * lh + 30], fill=(255, 255, 250), outline=(210, 205, 190), width=2)
        c.draw.rectangle([470, y0 - 70, 550, y0 - 30], fill=(255, 226, 70))     # tape
        for i, ln in enumerate(el.lines, 1):
            yy = y0 + (i - 1) * lh
            for line_no, kind, w in el.marks:
                if line_no == i and c.shown(w):
                    k = c.p(w, 0.14)
                    col = HILITE if kind == "good" else (255, 170, 160)
                    c.draw.rectangle([96, yy - 10, 96 + 830 * k, yy + lh - 12], fill=col)
                    # hand-drawn tick / cross in the margin, slammed on the word
                    s_ = slam(c.since(w), 1.3)
                    mx, my, r = 880, yy + lh / 2 - 6, 26 * s_
                    if kind == "good":
                        c.draw.line([(mx - r, my), (mx - r * 0.3, my + r * 0.8), (mx + r, my - r)], fill=P["good"],
                                    width=12)
                    else:
                        c.draw.line([(mx - r, my - r), (mx + r, my + r)], fill=P["bad"], width=12)
                        c.draw.line([(mx + r, my - r), (mx - r, my + r)], fill=P["bad"], width=12)
            c.text_l(ln, 120, yy, f, BLACK)
            if el.focus == i and el.focus_at is not None and c.shown(el.focus_at):
                self.rcircle(c, 500, yy + lh / 2 - 8, 420, lh * 0.75, c.p(el.focus_at, 0.5, lambda v: v), P["bad"], 300, 8)
        y1 = y0 + n * lh + 90
        if el.output and c.shown(el.output_at):
            for j, o in enumerate(el.output):
                fo = c.fit(o, 780, 56, mono=True, weight=700)
                self.write(c, o, 110, y1 + j * 80, fo, (P["good"] if getattr(el, "output_tone", "") == "good" else  # 2026-10-19: all lines green (fix output)
                            (P["bad"] if j == len(el.output) - 1 else P["ink2"]) if getattr(el, "output_tone", "") == "bad"
                           else (P["good"] if j == len(el.output) - 1 else P["bad"])),
                           c.p(el.output_at, 0.4, lambda v: v, delay=0.15 * j))
            y1 += 80 * len(el.output) + 20
        if el.label and c.shown(el.label_at):
            fl = c.fit(el.label, 760, 100, weight=400)
            col = P["bad"] if el.label_tone == "bad" else P["good"]
            bb = self.write(c, el.label, 505, min(y1, 1380 if not B.CAPTIONS else B.CONTENT_BOTTOM - 110), fl, col, c.p(el.label_at, 0.35, lambda v: v), center=True)

    def cta(self, c, el):
        P = c.P
        y = 620 + 8 * math.sin(c.lt * 2.2)   # subtle drift on CTA recap (CD 2026-10-20)
        if c.shown(el.at):
            k = c.p(el.at, 0.5, lambda v: v) if el.at is not None else 1.0
            lines = balance(el.text)
            ft = c.fit(max(lines, key=len), 800, 170, max_h=180)
            for ln in lines:
                bb = self.write(c, ln, 540, y, ft, P["accent"], k, center=True)
                y += c.tw(ln, ft)[1] + 40
            self.stroke(c, wobble_path((bb[0], bb[3] + 30), (bb[2], bb[3] + 20), 400, 5), clamp01(k * 2 - 1), P["bad"],
                        12, pen=False)
        if el.sub and c.shown(el.sub_at):
            fs = c.fit(el.sub, 780, 76, weight=700)
            self.write(c, el.sub, 505, y + 120, fs, P["ink"], c.p(el.sub_at, 0.5, lambda v: v) if el.sub_at else 1,
                       center=True)

    # ---------- cover ----------
    def cover(self, spec, out_path, variant=None):
        P = self.palettes.get(variant or self.variant, self.P)
        im = _paper(P["bg"], P["grid"], P["style"]).copy()
        d = ImageDraw.Draw(im)
        chk = CoverCheck()
        lines = split_title(spec.cover_title, 2)
        ft, ws = fit_lines(d, lines, lambda s: load_font(self.pair, s, 800), 880, 260)
        lh = [d.textbbox((0, 0), ln, font=ft)[3] - d.textbbox((0, 0), ln, font=ft)[1] for ln in lines]
        total = sum(lh) + 60 * (len(lines) - 1)
        y = 1000 - total / 2
        boxes = []
        for i, (ln, h_) in enumerate(zip(lines, lh)):
            bb0 = d.textbbox((0, 0), ln, font=ft)
            x = 540 - (bb0[2] - bb0[0]) / 2 - bb0[0]
            bb = draw_text_checked(d, chk, (x, y - bb0[1]), ln, ft, [BLUE, BLACK][i % 2] if len(lines) > 1 else BLUE,
                                   f"title:{ln}")
            boxes.append(bb)
            y += h_ + 60

        class _C:  # minimal ctx for the stroke helpers on the cover
            pass
        cc = _C(); cc.draw = d
        # red circle around the first line + underline under the last
        b0 = boxes[0]
        pts = []
        for i in range(70):
            a = -2.4 + i / 60 * 2 * math.pi
            pts.append(((b0[0] + b0[2]) / 2 + ((b0[2] - b0[0]) / 2 + 50) * math.cos(a),
                        (b0[1] + b0[3]) / 2 + ((b0[3] - b0[1]) / 2 + 45) * math.sin(a)))
        d.line(pts, fill=RED, width=12, joint="curve")
        bl = boxes[-1]
        d.line(wobble_path((bl[0], bl[3] + 34), (bl[2], bl[3] + 26), 3, 5), fill=GREEN, width=14, joint="curve")
        if spec.cover_kicker:
            fk = load_font(self.pair, 76, 700)
            kt = spec.cover_kicker
            bbk = d.textbbox((0, 0), kt, font=fk)
            ky = boxes[0][1] - 160 - (bbk[3] - bbk[1])
            draw_text_checked(d, chk, (540 - (bbk[2] - bbk[0]) / 2 - bbk[0], ky - bbk[1]), kt, fk, RED, "kicker")
        draw_text_checked(d, chk, (540, 1500), "@bytecodemedia", load_font(self.pair, 40, 600), (90, 90, 100),
                          "handle", anchor="mm")
        im.save(out_path)
        return chk.result(ws)
