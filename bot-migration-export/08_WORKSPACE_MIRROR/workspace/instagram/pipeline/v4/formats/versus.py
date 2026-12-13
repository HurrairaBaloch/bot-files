"""SPLIT / "YOU vs SENIOR DEV" / QUIZ format: two saturated halves split by a tilted divider with a VS badge,
huge A/B choices that slide in on their words, the loser gets crossed out, the winner gets the check.
Motion language: horizontal slides + wipes, countdown ring on the VS badge."""
from __future__ import annotations

import math
from functools import lru_cache

from PIL import Image, ImageDraw

from .base import (balance, Format, W, H, X0, X1, X1_LOW, TOP, BOTTOM, slam, mix, ease_out, ease_in_out, ease_back, clamp01,
                   lerp, CoverCheck, draw_text_checked, fit_lines, split_title)
from fonts import load_font
from . import base as B

WHITE, INK = (255, 255, 255), (18, 18, 24)
SPLIT_L, SPLIT_R = 930, 990          # divider y at the left / right edge


@lru_cache(maxsize=6)
def _split_bg(a, b):
    im = Image.new("RGB", (W, H), a)
    d = ImageDraw.Draw(im)
    d.polygon([(0, SPLIT_L), (W, SPLIT_R), (W, H), (0, H)], fill=b)
    for i in range(-H, W + H, 70):                      # diagonal texture stripes (subtle)
        d.line([(i, 0), (i + H * 0.6, H)], fill=mix(a, WHITE, 0.07), width=18)
    d.polygon([(0, SPLIT_L), (W, SPLIT_R), (W, H), (0, H)], fill=b)
    for i in range(-H, W + H, 70):
        d.line([(i, H), (i + H * 0.6, 0)], fill=mix(b, WHITE, 0.07), width=18)
    d.polygon([(0, 0), (W, 0), (W, SPLIT_R), (0, SPLIT_L)], fill=None)
    im2 = Image.new("RGB", (W, H), a)
    d2 = ImageDraw.Draw(im2)
    for i in range(-H, W + H, 70):
        d2.line([(i, 0), (i + H * 0.6, H)], fill=mix(a, WHITE, 0.07), width=18)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon([(0, 0), (W, 0), (W, SPLIT_R), (0, SPLIT_L)], fill=255)
    im.paste(im2, (0, 0), mask)
    d = ImageDraw.Draw(im)
    d.line([(0, SPLIT_L), (W, SPLIT_R)], fill=WHITE, width=16)
    return im


class VersusFmt(Format):
    id = "versus"
    label = "SPLIT / YOU vs SENIOR DEV / QUIZ (two bright halves, A/B choices, winner reveal)"
    fits = ["vs", "code", "mistakes", "backend", "general", "ai_news"]
    beds = ["quiz_pizzicato_96bpm", "electro_drive_124bpm", "marimba_bounce_100bpm"]
    sfx_sets = ["gameshow", "punchy"]
    cover_variants = ["redteal", "orangeblue", "purplelime"]
    palettes = {
        "redteal": {"A": (242, 72, 72), "B": (14, 178, 140), "bg": (242, 72, 72), "ink": WHITE, "ink2": (255, 235, 235),
                    "accent": (255, 214, 10), "bad": (200, 20, 40), "good": (14, 160, 110), "card": WHITE,
                    "card_ink": INK},
        "orangeblue": {"A": (255, 128, 30), "B": (40, 110, 255), "bg": (255, 128, 30), "ink": WHITE,
                       "ink2": (255, 240, 225), "accent": (255, 230, 60), "bad": (210, 40, 30), "good": (20, 160, 90),
                       "card": WHITE, "card_ink": INK},
        "purplelime": {"A": (140, 70, 255), "B": (120, 200, 20), "bg": (140, 70, 255), "ink": WHITE,
                       "ink2": (240, 230, 255), "accent": (255, 220, 40), "bad": (220, 40, 60), "good": (40, 150, 40),
                       "card": WHITE, "card_ink": INK},
    }

    def background(self, c):
        c.img.paste(_split_bg(c.P["A"], c.P["B"]))
        c.redraw()

    def scene_in(self, c):
        if c.lt < 0.2:                                   # white wipe sweeping left -> right
            k = ease_out(c.lt / 0.2)
            x = W * k
            c.draw.polygon([(x - 160, 0), (x + 40, 0), (x - 40, H), (x - 240, H)], fill=WHITE)

    def overlay(self, c):
        c.text_l("@bytecodemedia", X0, 1480, c.F(30, 700), WHITE)

    def vs_badge(self, c, k=1.0, ring=None):
        cx, cy = 540, (SPLIT_L + SPLIT_R) / 2
        r = 92 * (ease_back(k) if k < 1 else 1)
        if r <= 2:
            return
        c.draw.ellipse([cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10], fill=INK)
        c.draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c.P["accent"])
        if ring is not None:
            c.draw.arc([cx - r - 26, cy - r - 26, cx + r + 26, cy + r + 26], -90, -90 + 360 * ring, fill=WHITE, width=14)
        f = c.F(84 * (r / 92), 900)
        w_, h_, _ = c.tw("VS", f)
        c.text_c("VS", cx, cy - h_ / 2, f, INK)

    def pill(self, c, text, cx, top, size, fill, ink):
        f = c.F(size, 900)
        w_, h_, _ = c.tw(text, f)
        c.rrect([cx - w_ / 2 - 34, top - 18, cx + w_ / 2 + 34, top + h_ + 22], (h_ + 40) / 2, fill=fill)
        c.mark([cx - w_ / 2 - 34, top - 18, cx + w_ / 2 + 34, top + h_ + 22], f"pill:{text}")
        c.text_c(text, cx, top, f, ink)
        return top + h_ + 22

    # ---------- signature: VERSUS ----------
    def versus(self, c, el):
        P = c.P
        win = el.winner and el.winner_at is not None and c.shown(el.winner_at)
        ring = None
        if el.b_at is not None and el.winner_at is not None and c.shown(el.b_at) and not win:
            t0, t1 = c.w(el.b_at), c.w(el.winner_at)
            ring = 1 - clamp01((c.lt - t0) / max(0.3, t1 - t0))
        for side, (txt, sub, lab, ref) in enumerate(((el.a, el.a_sub, el.a_label, el.a_at),
                                                     (el.b, el.b_sub, el.b_label, el.b_at))):
            if not c.shown(ref):
                continue
            k = c.p(ref, 0.22, ease_out) if ref is not None else 1.0
            s_ = slam(c.since(ref), 1.18) if ref is not None else 1.0
            top = 470 if side == 0 else 1080
            bottom = 870 if side == 0 else B.cb(1480)
            # dark band wipes in from the side (shape only, so no text ever leaves the safe zone)
            band = mix(P["A" if side == 0 else "B"], INK, 0.22)
            if side == 0:
                c.draw.polygon([(0, top - 40), (W * k, top - 40), (W * k, bottom + 10), (0, bottom + 10)], fill=band)
            else:
                c.draw.polygon([(W * (1 - k), top - 30), (W, top - 30), (W, bottom + 30), (W * (1 - k), bottom + 30)],
                               fill=band)
            dx = 0
            is_w = win and el.winner == "ab"[side]
            is_l = win and not is_w
            cx = (540 if side == 0 else 505) + dx
            letter = "AB"[side]
            y = self.pill(c, f"{letter}  {lab}", cx, top, 50, INK if not is_l else mix(INK, WHITE, 0.4),
                          P["accent"] if not is_l else (200, 200, 200))
            mw = (780 if side == 0 else 740) / 1.18
            room = (bottom - (y + 36)) - (90 if (is_w or sub) else 20)
            size = 120
            while True:
                lines = self._wrap(c, txt, mw, size)
                ft0 = c.fit(max(lines, key=len), mw, size, max_h=size * 1.1)
                hh = sum(c.tw(ln, ft0)[1] + 22 for ln in lines)
                if hh <= room or size <= 60:
                    break
                size -= 6
            ft = c.F(ft0.size * s_, 900)
            yy = y + 36
            for ln in lines:
                col = WHITE if not is_l else mix(WHITE, P["A" if side == 0 else "B"], 0.55)
                c.text_c(ln, cx, yy, ft, col)
                yy += c.tw(ln, ft)[1] + 22
            if sub and not is_w:
                fs = c.fit(sub, 740, 58, weight=700)
                if yy + c.tw(sub, fs)[1] < bottom:
                    c.text_c(sub, cx, yy + 12, fs, P["ink2"] if not is_l else mix(WHITE, P["A"], 0.5))
            if is_l:
                kk = clamp01(c.since(el.winner_at) / 0.15)
                c.draw.line([(140, top + 40), (140 + (800 - 140) * kk, top + 40 + (bottom - top - 60) * kk)],
                            fill=INK, width=20)
                c.draw.line([(800, top + 40), (800 - (800 - 140) * kk, top + 40 + (bottom - top - 60) * kk)],
                            fill=INK, width=20)
            if is_w:   # 2026-10-21: CORRECT badge on the pill row (green), never over the option text
                self.pill(c, f"{letter}  CORRECT", cx, top, 50, P["good"], WHITE)
        if el.question and (el.a_at is None or not c.shown(el.a_at)):
            # big question fills the frame until the A option lands
            words = el.question.split()
            half = (len(words) + 1) // 2
            qlines = [" ".join(words[:half]), " ".join(words[half:])] if len(words) > 2 else [el.question]
            fq = c.fit(max(qlines, key=len), 690, 130, max_h=140)
            fq = c.F(fq.size * slam(c.lt, 1.15), 900)
            for i, ln in enumerate(qlines):
                c.text_c(ln, 540, 960 + (i - (len(qlines) - 1) / 2) * 170, fq, WHITE, stroke=6, stroke_fill=INK)
        self.vs_badge(c, c.p(el.a_at, 0.3) if el.a_at is not None else 1.0, ring)

    def _wrap(self, c, text, max_w, size):
        f = c.F(size, 900)
        words, lines, cur = text.split(), [], ""
        for wd in words:
            t2 = (cur + " " + wd).strip()
            if c.tw(t2, f)[0] > max_w and cur:
                lines.append(cur); cur = wd
            else:
                cur = t2
        lines.append(cur)
        return lines[:3]

    # ---------- BIG: giant number across the split ----------
    def big(self, c, el):
        P = c.P
        y = 650 if el.stamp else 500     # 2026-10-21: room for the stamp ABOVE the kicker (never over headline/sub)
        kick_top = y
        if el.kicker:
            y = self.pill(c, el.kicker, 540, y, 56, INK, P["accent"]) + 60
        lines = el.text.split("\n")
        s = slam(c.since(el.text_at), 1.2) if el.text_at is not None else 1.0 + 0.012 * math.sin(c.lt * 6)
        ft = c.fit(max(lines, key=len), 820 / (1.2 if el.text_at is not None else 1), 340, max_h=320)
        th = sum(c.tw(ln, ft)[1] for ln in lines) + 20 * (len(lines) - 1)
        y = max(y, (SPLIT_L + SPLIT_R) / 2 - th / 2)
        if s > 0:
            for ln in lines:
                f2 = c.F(ft.size * s, 900)
                w_, h_, _ = c.tw(ln, f2)
                cx = 540 if y + h_ * 1.05 < H / 2 - 20 else 505   # lower half: keep clear of FB/IG buttons
                c.text_c(ln, cx + 10, y + 12, f2, INK)                       # hard shadow
                c.text_c(ln, cx, y, f2, WHITE, stroke=8, stroke_fill=INK)
                y += c.tw(ln, ft)[1] + 20
        y += 70
        if el.sub and c.shown(el.sub_at):
            k = slam(c.since(el.sub_at)) if el.sub_at is not None else 1.0
            fs = c.fit(el.sub, 760 / 1.28, 110, max_h=120)
            c.text_c(el.sub, 505, y, c.F(fs.size * k, 900), WHITE, stroke=5, stroke_fill=INK)
            y += c.tw(el.sub, c.F(fs.size * max(k, 1.0), 900))[1] + 60
        if el.stamp and c.shown(el.stamp_at):
            # 2026-10-21: stamp sits ABOVE the kicker so it can never cover the headline/sub (contrast) text
            c.sticker(el.stamp, 540, kick_top - 95, c.since(el.stamp_at), P["accent"], INK, size=76, angle=-6, outline=INK)
        if c.seg_idx == 0:
            c.zoom = 1.035 - 0.035 * ease_out(c.lt / 0.7)

    # ---------- CODE: bold white code slab on the split, A/B-style red/green verdict bands ----------
    def code(self, c, el):
        P = c.P
        n = len(el.lines)
        f = c.fit(max(el.lines, key=len), 740, 50, mono=True, weight=700)
        lh = int(f.size * 1.62)
        y0 = 560 if not el.title else 640
        if el.title:
            self.pill(c, el.title, 540, 450, 56, INK, P["accent"])
        else:
            self.pill(c, el.file, 540, 450, 50, INK, P["accent"])
        y1 = y0 + n * lh + 50
        c.rrect([96 + 14, y0 - 30 + 16, 950 + 14, y1 + 16], 30, fill=INK)            # hard shadow
        c.rrect([96, y0 - 30, 950, y1], 30, fill=WHITE, outline=INK, width=8)
        for i, ln in enumerate(el.lines, 1):
            yy = y0 + (i - 1) * lh
            for line_no, kind, w in el.marks:
                if line_no == i and c.shown(w):
                    k = c.p(w, 0.12)
                    col = mix(P["good"], WHITE, 0.55) if kind == "good" else mix(P["bad"], WHITE, 0.55)
                    c.draw.rectangle([104, yy - 10, 104 + 838 * k, yy + lh - 14], fill=col)
                    s_ = slam(c.since(w), 1.3)                # A/B verdict chip in the margin
                    r = 34 * s_
                    cx_, cy_ = 880, yy + lh / 2 - 8
                    c.draw.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=P["good"] if kind == "good" else P["bad"],
                                   outline=INK, width=5)
            foc = el.focus == i and el.focus_at is not None and c.shown(el.focus_at)
            if foc:                                          # arrow slams in from the left edge onto the line
                k = c.p(el.focus_at, 0.18)
                ax = 20 + 60 * k
                c.draw.polygon([(ax - 40, yy + lh / 2 - 34), (ax + 26, yy + lh / 2 - 8), (ax - 40, yy + lh / 2 + 18)],
                               fill=P["accent"], outline=INK)
            c.text_l(ln, 124, yy, c.M(f.size * (1.08 if foc else 1.0), 800 if foc else 700), INK)
        yo = y1 + 60
        if el.output and c.shown(el.output_at):
            fo = c.fit(max(el.output, key=len), 700, 54, mono=True, weight=800)
            hh = len(el.output) * 76 + 40
            k = c.p(el.output_at, 0.2)
            c.rrect([96, yo, 96 + 824 * max(k, 0.02), yo + hh], 22, fill=INK)
            for j, o in enumerate(el.output):
                if k > 0.9:
                    c.text_l(o, 130, yo + 26 + j * 76, fo, P["accent"] if j == len(el.output) - 1 else WHITE)
            yo += hh + 30
        if el.label and c.shown(el.label_at):
            c.sticker(el.label, 505, min(B.cb(1400), max(yo + 80, y1 + 140)), c.since(el.label_at),
                      P["bad"] if el.label_tone == "bad" else P["good"], WHITE, size=80, angle=-6, outline=INK, border=8)
        if el.focus_at is not None:
            d = c.since(el.focus_at)
            if 0 <= d < 0.2:
                c.zoom = max(c.zoom, 1 + 0.03 * (1 - d / 0.2))

    # ---------- FLOW: stacked giant pills across both halves, fat INK arrows ----------
    def flow(self, c, el):
        P = c.P
        n = len(el.nodes)
        y_top = 480 if not el.title else 600
        if el.title:
            self.pill(c, el.title, 540, 450, 56, INK, P["accent"])
        span = B.cb(1440) - y_top
        bh = min(190, span / n - 80)
        ys = [y_top + i * (span - bh) / max(1, n - 1) for i in range(n)] if n > 1 else [900 - bh / 2]
        for i, lab in enumerate(el.nodes):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = slam(c.since(ref), 1.1) if ref is not None else 1.0
            y = ys[i]
            lower = y + bh > H / 2
            x0, x1 = (150, 860) if lower else (150, 930)
            bad = el.bad_node == i and el.bad_at is not None and c.shown(el.bad_at)
            fill = P["bad"] if bad else (mix(P["good"], WHITE, 0.2) if el.good else WHITE)
            ink = WHITE if bad else INK
            cx, cy = (x0 + x1) / 2, y + bh / 2
            hw, hh = (x1 - x0) / 2 * k, bh / 2 * k
            if i == n - 1 and k > 1:                       # 2026-10-15: bottom node grows upward (caption band)
                cy = y + bh - hh - 14
            c.rrect([cx - hw + 12, cy - hh + 14, cx + hw + 12, cy + hh + 14], hh, fill=INK)
            c.rrect([cx - hw, cy - hh, cx + hw, cy + hh], hh, fill=fill, outline=INK, width=8)
            c.mark([cx - hw, cy - hh, cx + hw, cy + hh], f"node:{lab}")
            f0 = c.fit(lab, (x1 - x0) - 120, 100, weight=900, max_h=bh * 0.55)
            f = c.F(f0.size * k, 900)
            c.text_c(lab, cx, cy - c.tw(lab, f)[1] / 2, f, ink)
            if bad:
                kk = clamp01(c.since(el.bad_at) / 0.14)
                if getattr(el, "bad_strike", True):
                  c.draw.line([(x0 + 20, y + 10), (x0 + 20 + (x1 - x0 - 40) * kk, y + 10 + (bh - 20) * kk)], fill=INK,
                            width=18)
                if el.bad_label:
                    c.sticker(el.bad_label, x1 - 160, y - 8, c.since(el.bad_at), P["accent"], INK, size=66, angle=-6,
                              outline=INK)
            if i > 0 and (ref is None or c.shown(ref)):
                ya, yb = ys[i - 1] + bh + 16, y - 16
                c.arrow(505, ya, 505, yb, INK, 16, c.p(ref, 0.2) if ref is not None else 1.0, head=34)
        if el.burst_at is not None and c.shown(el.burst_at) and n > 1:
            d = c.since(el.burst_at)
            ya, yb = ys[0] + bh, ys[1]
            for j in range(26):                               # request dots rushing down the first edge
                ph = (d * 2.2 + j / 26) % 1.0
                x = 505 + ((j * 53) % 360 - 180) * (1 - ph)
                y = ya + (yb - ya) * ph
                c.draw.ellipse([x - 13, y - 13, x + 13, y + 13], fill=P["accent"], outline=INK, width=3)
            if el.burst_label:
                c.sticker(el.burst_label, 720, (ya + yb) / 2, d, P["accent"], INK, size=64, angle=-5, outline=INK)
        if el.gate and el.gate_at is not None and c.shown(el.gate_at) and n > 1:
            ya, yb = ys[0] + bh, ys[1]
            c.sticker(el.gate, 505, (ya + yb) / 2, c.since(el.gate_at), P["good"], WHITE, size=64, angle=0, outline=INK)
        if el.note and el.note_at is not None and c.shown(el.note_at):
            c.sticker(el.note, 640, ((ys[-2] + bh + ys[-1]) / 2) if n > 1 else ys[-1] - 40,  # 2026-10-21: in the gap, off node text
                      c.since(el.note_at), P["accent"], INK, size=54, angle=0, outline=INK)
        for ref in [el.bad_at, el.burst_at] + list(el.at):
            if ref is None:
                continue
            d = c.since(ref)
            if 0 <= d < 0.18:
                c.zoom = max(c.zoom, 1 + 0.03 * (1 - d / 0.18))

    # ---------- STEPS: quiz answer buttons ----------
    def steps(self, c, el):
        P = c.P
        y = 480
        if el.title:
            y = self.pill(c, el.title, 540, y, 60, INK, P["accent"]) + 70
        gap = min(230, (B.cb(1460) - y) / max(1, len(el.items)))
        bh_ = min(170, gap - 18)
        for i, it in enumerate(el.items):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = c.p(ref, 0.25) if ref is not None else 1.0
            yy = y + i * gap
            x1 = 900 if yy + bh_ > H / 2 else 980
            dx = 0                                   # 2026-10-02: drop-in (no off-screen slide = safe zone on every frame)
            yy = yy - (1 - k) * 90
            q = bh_ / 170                            # 2026-10-06: buttons shrink a little when captions need the band
            c.rrect([100 + dx, yy, x1 + dx, yy + bh_], bh_ / 2, fill=WHITE)
            c.mark([100 + dx, yy, x1 + dx, yy + bh_], f"btn:{i}")
            c.draw.ellipse([118 + dx, yy + 18 * q, 118 + 134 * q + dx, yy + 152 * q], fill=P["good"] if el.good else P["A"])
            fl = c.F(80 * q, 900)
            c.text_c("ABCD"[i], 118 + 67 * q + dx, yy + bh_ / 2 - c.tw("A", fl)[1] / 2, fl, WHITE)
            f = c.fit(it, x1 - 320, 80 * q, weight=900, max_h=90 * q)
            c.text_l(it, 280 + dx, yy + bh_ / 2 - c.tw(it, f)[1] / 2, f, INK)

    def cta(self, c, el):
        P = c.P
        if c.shown(el.at):
            k = slam(c.since(el.at), 1.2) if el.at is not None else 1.0
            lines = balance(el.text)
            # 2026-10-19 prebuild fix: fit by the WIDEST line in pixels (not the most characters) and leave room for the
            # 1.2x slam pop, so 2-line CTAs like "list or\nString?" can't overflow the lower-right button column.
            ft = min((c.fit(ln, 660, 200, max_h=210) for ln in lines), key=lambda f: f.size)
            y = 620
            for ln in lines:
                c.text_c(ln, 540, y, c.F(ft.size * k, 900), WHITE, stroke=7, stroke_fill=INK)
                y += c.tw(ln, ft)[1] + 30
        if el.sub and c.shown(el.sub_at):
            self.pill(c, el.sub, 505, 1200, 60, INK, P["accent"])

    # ---------- cover ----------
    def cover(self, spec, out_path, variant=None):
        P = self.palettes.get(variant or self.variant, self.P)
        im = _split_bg(P["A"], P["B"]).copy()
        d = ImageDraw.Draw(im)
        chk = CoverCheck()
        words = spec.cover_title.split()
        if " vs " in f" {spec.cover_title.lower()} ":
            i = [w.lower() for w in words].index("vs")
            lines = [" ".join(words[:i]), " ".join(words[i + 1:])]
        else:
            lines = split_title(spec.cover_title.upper(), 2)
        is_vs = " vs " in f" {spec.cover_title.lower()} "
        ft, ws = fit_lines(d, lines, lambda s: load_font(self.pair, s, 900), 880, 400 if is_vs else 250)
        if is_vs:
            centers = [640, 1290]
        else:
            hs = [d.textbbox((0, 0), ln, font=ft)[3] - d.textbbox((0, 0), ln, font=ft)[1] for ln in lines]
            tot = sum(hs) + 50 * (len(lines) - 1)
            yy0, centers = 960 - tot / 2, []
            for h_ in hs:
                centers.append(yy0 + h_ / 2); yy0 += h_ + 50
        for ln, cy in zip(lines, centers):
            bb0 = d.textbbox((0, 0), ln, font=ft)
            x = 540 - (bb0[2] - bb0[0]) / 2 - bb0[0]
            y = cy - (bb0[3] - bb0[1]) / 2 - bb0[1]
            draw_text_checked(d, chk, (x + 12, y + 14), ln, ft, INK, "shadow")
            draw_text_checked(d, chk, (x, y), ln, ft, WHITE, f"title:{ln}", stroke=9, stroke_fill=INK)
        if is_vs:
            cx, cy = 540, (SPLIT_L + SPLIT_R) / 2
            d.ellipse([cx - 110, cy - 110, cx + 110, cy + 110], fill=INK)
            d.ellipse([cx - 98, cy - 98, cx + 98, cy + 98], fill=P["accent"])
            draw_text_checked(d, chk, (cx, cy), "VS", load_font(self.pair, 96, 900), INK, "badge", anchor="mm")
        else:                                            # A / B answer chips under the title (quiz look)
            fb = load_font(self.pair, 64, 900)
            for i, (lab, col) in enumerate((("A", P["A"]), ("B", P["B"]))):
                bx = 360 + i * 360
                by = 1360
                d.ellipse([bx - 70, by - 70, bx + 70, by + 70], fill=WHITE, outline=INK, width=8)
                draw_text_checked(d, chk, (bx, by), lab, fb, col, f"chip:{lab}", anchor="mm")
        if spec.cover_kicker:
            fk = load_font(self.pair, 50, 900)
            kt = spec.cover_kicker.upper()
            bb = d.textbbox((0, 0), kt, font=fk)
            kw, kh = bb[2] - bb[0], bb[3] - bb[1]
            ky = 420
            d.rounded_rectangle([540 - kw / 2 - 34, ky - 18, 540 + kw / 2 + 34, ky + kh + 22], (kh + 40) / 2, fill=INK)
            draw_text_checked(d, chk, (540 - kw / 2 - bb[0], ky - bb[1]), kt, fk, P["accent"], "kicker")
        draw_text_checked(d, chk, (540, 1520), "@bytecodemedia", load_font(self.pair, 34, 700), WHITE, "handle",
                          anchor="mm")
        im.save(out_path)
        return chk.result(ws)
