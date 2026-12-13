"""NEWS / SCREENSHOT format: photo-like blurred gradient background that drifts slowly (Ken Burns), with
white "screenshot" cards on top: a breaking-news headline card, a tilted code screenshot, notification / alert
cards for flows, two social posts for A vs B. Editorial serif headlines. Mid-bright, colourful, "real media" feel.
Motion language: cards drop in from the top with a soft shadow, slow push-in, highlighter swipes."""
from __future__ import annotations

import math
import random
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from .base import (balance, Format, W, H, X0, X1, X1_LOW, TOP, BOTTOM, slam, mix, ease_out, ease_back, clamp01, lerp,
                   CoverCheck, draw_text_checked, fit_lines, split_title)
from fonts import load_font, load_mono

WHITE, INK, GREY = (255, 255, 255), (20, 22, 28), (110, 116, 128)
RED = (228, 30, 45)
PAD = 70                      # oversize of the background for the drift


@lru_cache(maxsize=6)
def _photo_bg(variant: str, blobs: tuple, base: tuple, seed: int):
    """Mesh-gradient 'photo': soft colour blobs, blurred, plus film grain. Oversized for a slow drift."""
    w, h = (W + 2 * PAD) // 8, (H + 2 * PAD) // 8
    im = Image.new("RGB", (w, h), base)
    d = ImageDraw.Draw(im)
    rng = random.Random(seed)
    for col in blobs:
        for _ in range(2):
            cx, cy, r = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(w * 0.25, w * 0.55)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    im = im.filter(ImageFilter.GaussianBlur(w * 0.16)).resize((W + 2 * PAD, H + 2 * PAD), Image.BICUBIC)
    arr = np.asarray(im).astype(np.int16)
    noise = np.random.default_rng(seed).integers(-7, 8, size=arr.shape[:2])[..., None]
    return Image.fromarray(np.clip(arr + noise, 0, 255).astype(np.uint8))


@lru_cache(maxsize=64)
def _shadow(w, h, r):
    sh = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([60, 70, w + 60, h + 70], r, fill=(0, 0, 0, 90))
    return sh.filter(ImageFilter.GaussianBlur(22))


class News(Format):
    id = "news"
    label = "NEWS / SCREENSHOT (photo-gradient BG, breaking headline + screenshot/alert/post cards)"
    fits = ["ai_news", "backend", "general", "vs", "mistakes", "code"]
    beds = ["lofi_chill_86bpm", "synth_pulse_118bpm", "marimba_bounce_100bpm"]
    sfx_sets = ["digital", "classic", "paper"]
    cover_variants = ["sunset", "ocean", "mint", "dusk"]
    palettes = {
        "sunset": {"blobs": ((255, 120, 80), (255, 70, 140), (255, 190, 90), (150, 70, 200)), "base": (240, 110, 110),
                   "bg": (240, 110, 110), "ink": INK, "ink2": GREY, "accent": RED, "hi": (255, 230, 90),
                   "good": (16, 150, 90), "bad": RED, "card": WHITE, "card_ink": INK, "seed": 7},
        "ocean": {"blobs": ((40, 170, 220), (60, 90, 230), (40, 210, 180), (120, 220, 255)), "base": (60, 140, 220),
                  "bg": (60, 140, 220), "ink": INK, "ink2": GREY, "accent": (20, 90, 230), "hi": (255, 226, 80),
                  "good": (16, 150, 90), "bad": RED, "card": WHITE, "card_ink": INK, "seed": 11},
        "mint": {"blobs": ((150, 230, 190), (250, 240, 200), (90, 200, 170), (200, 250, 230)), "base": (170, 230, 200),
                 "bg": (170, 230, 200), "ink": INK, "ink2": GREY, "accent": (10, 130, 100), "hi": (255, 214, 60),
                 "good": (10, 140, 90), "bad": RED, "card": WHITE, "card_ink": INK, "seed": 5},
        "dusk": {"blobs": ((90, 60, 200), (230, 90, 160), (40, 40, 120), (255, 150, 110)), "base": (80, 60, 170),
                 "bg": (80, 60, 170), "ink": INK, "ink2": GREY, "accent": (120, 60, 230), "hi": (255, 220, 90),
                 "good": (16, 150, 90), "bad": RED, "card": WHITE, "card_ink": INK, "seed": 3},
    }

    def _bg(self, P):
        return _photo_bg(self.variant, P["blobs"], P["base"], P["seed"])

    def background(self, c):
        big = self._bg(c.P)
        t = c.t
        ox = int(PAD + PAD * 0.8 * math.sin(t * 0.25))
        oy = int(PAD + PAD * 0.8 * math.cos(t * 0.19))
        c.img.paste(big.crop((ox, oy, ox + W, oy + H)))
        c.redraw()
        if c.seg_idx == 0:
            c.zoom = 1.035 - 0.035 * ease_out(c.lt / 0.8)
        elif c.lt < 0.2:
            c.zoom = 1 + 0.03 * (1 - c.lt / 0.2)

    def scene_in(self, c):
        if c.lt < 0.16:                                   # camera-flash cut
            k = 1 - c.lt / 0.16
            ov = Image.new("RGB", (W, H), WHITE)
            c.img.paste(Image.blend(c.img, ov, 0.55 * k))
            c.redraw()

    def overlay(self, c):
        c.text_l("@bytecodemedia", X0, 1482, c.F(30, 700), WHITE, stroke=2, stroke_fill=mix(c.P["base"], INK, 0.5))

    # ---- helpers ----
    def card(self, c, xy, r=34, fill=WHITE, shadow=True, outline=None):
        x0, y0, x1, y1 = [int(v) for v in xy]
        if shadow:
            sh = _shadow(x1 - x0, y1 - y0, r)
            c.img.paste(sh, (x0 - 60, y0 - 60), sh)
            c.redraw()
        c.rrect([x0, y0, x1, y1], r, fill=fill, outline=outline, width=6 if outline else 2)

    def drop(self, c, ref, dur=0.25):
        """(dy, alpha-ish k) for a card dropping in on its word."""
        if ref is None:
            return 0.0, 1.0
        k = c.p(ref, dur, ease_back)
        return (1 - min(1.0, k)) * -90, k

    def tag(self, c, text, x, y, fill, ink=WHITE, size=40):
        f = c.F(size, 800)
        w_, h_, _ = c.tw(text, f)
        c.rrect([x, y, x + w_ + 44, y + h_ + 30], 10, fill=fill)
        c.mark([x, y, x + w_ + 44, y + h_ + 30], f"tag:{text}")
        c.text_l(text, x + 22, y + 15, f, ink)
        return x + w_ + 44, y + h_ + 30

    # ---------- BIG: breaking-news headline card ----------
    def big(self, c, el):
        P = c.P
        lines = el.text.split("\n")
        ft = c.fit(max(lines, key=len), 780 / (1.2 if el.text_at is not None else 1.0), 330, max_h=320)
        th = sum(c.tw(ln, ft)[1] for ln in lines) + 24 * (len(lines) - 1)
        fs = c.fit(el.sub, 700, 96, max_h=100) if el.sub else None
        sh = c.tw(el.sub, fs)[1] + 50 if fs else 0
        hgt = 150 + th + 90 + sh + 90
        y0 = max(470, 900 - hgt / 2 - 60)
        y1 = min(1330, y0 + hgt)
        self.card(c, [90, y0, 990 if y1 < H / 2 else 930, y1])
        tx, ty = self.tag(c, "BREAKING" if c.seg_idx == 0 else (el.kicker.upper() or "UPDATE")[:18], 130, y0 + 40, RED)
        if c.seg_idx == 0 and el.kicker:
            fk = c.fit(el.kicker, 900 - tx - 60, 40, weight=600)
            c.text_l(el.kicker, tx + 26, y0 + 50, fk, GREY)
        y = y0 + 170
        s = slam(c.since(el.text_at), 1.2) if el.text_at is not None else 1.0
        for ln in lines:
            if s > 0:
                f2 = c.F(ft.size * s, 900)
                c.text_c(ln, 510, y, f2, INK)
            y += c.tw(ln, ft)[1] + 24
        y += 40
        if fs and c.shown(el.sub_at):
            k = c.p(el.sub_at, 0.14) if el.sub_at is not None else 1.0
            sw, shh, _ = c.tw(el.sub, fs)
            c.draw.rectangle([505 - sw / 2 - 20, y - 6, 505 - sw / 2 - 20 + (sw + 40) * k, y + shh + 18], fill=P["hi"])
            c.text_c(el.sub, 505, y, fs, INK)
        if el.stamp and c.shown(el.stamp_at):
            c.sticker(el.stamp, 720, y1 - 10, c.since(el.stamp_at), RED, WHITE, size=78, angle=-6, outline=WHITE)
        # live ticker strip under the card (constant motion)
        if y1 + 160 < 1500:
            fy = c.F(38, 700)
            items = [(el.kicker or el.text).upper(), "DEVELOPING STORY", "@BYTECODEMEDIA"]
            widths = [c.tw(it, fy)[0] + 80 for it in items]
            period = sum(widths)
            c.draw.rectangle([0, y1 + 60, W, y1 + 130], fill=INK)
            off = (c.t * 150) % period
            x = 240 - off
            while x < 990:
                for it, wd in zip(items, widths):
                    if x >= 240 and x + wd - 80 <= (990 if y1 + 130 < H / 2 else 920):
                        c.text_l(it, x, y1 + 78, fy, WHITE)
                    x += wd
            c.draw.rectangle([0, y1 + 60, 220, y1 + 130], fill=RED)
            c.text_l("LIVE", 90, y1 + 78, fy, WHITE)

    # ---------- CODE: tilted-free screenshot window with slow push-in ----------
    def code(self, c, el):
        P = c.P
        n = len(el.lines)
        f = c.fit(max(el.lines, key=len), 740, 48, mono=True, weight=600)
        lh = int(f.size * 1.62)
        dy, _ = self.drop(c, None)
        y0 = 540 if not el.title else 650
        if el.title:
            ft = c.fit(el.title, 860, 90)
            c.text_c(el.title, 540, 450, ft, WHITE, stroke=3, stroke_fill=INK)
        y1 = y0 + 90 + n * lh + 30
        self.card(c, [90, y0, 960, y1], r=26, fill=(250, 250, 252))
        c.rrect([90, y0, 960, y0 + 74], 26, fill=(236, 238, 243))
        c.draw.rectangle([90, y0 + 40, 960, y0 + 74], fill=(236, 238, 243))
        for i, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
            c.draw.ellipse([124 + i * 40, y0 + 24, 150 + i * 40, y0 + 50], fill=col)
        c.text_c(el.file, 525, y0 + 22, c.F(34, 700), GREY)
        for i, ln in enumerate(el.lines, 1):
            yy = y0 + 100 + (i - 1) * lh
            for line_no, kind, w in el.marks:
                if line_no == i and c.shown(w):
                    k = c.p(w, 0.13)
                    col = (255, 236, 120) if kind == "good" else (255, 190, 185)
                    c.draw.rectangle([100, yy - 10, 100 + 850 * k, yy + lh - 14], fill=col)
                    c.draw.rectangle([100, yy - 10, 110, yy + lh - 14], fill=P["good"] if kind == "good" else RED)
            foc = el.focus == i and el.focus_at is not None and c.shown(el.focus_at)
            c.text_l(ln, 124, yy, c.M(f.size * (1.08 if foc else 1.0), 800 if foc else 600), INK)
        if el.focus_at is not None and c.shown(el.focus_at):
            d = c.since(el.focus_at)
            c.zoom = max(c.zoom, 1 + 0.035 * ease_out(min(1.0, d / 0.35)) - (0.035 * max(0, d - 2.5) / 3 if d > 2.5 else 0))
        yo = y1 + 50
        if el.output and c.shown(el.output_at):
            dy2, k = self.drop(c, el.output_at)
            fo = c.fit(max(el.output, key=len), 700, 50, mono=True, weight=700)
            hh = 70 + 70 * len(el.output)
            self.card(c, [110, yo + dy2, 920, yo + hh + dy2], r=24, fill=INK)
            c.text_l("Terminal", 150, yo + 22 + dy2, c.F(30, 700), (160, 166, 180))
            for j, o in enumerate(el.output):
                c.text_l(o, 150, yo + 70 + j * 70 + dy2, fo, (120, 235, 150) if j == len(el.output) - 1 else WHITE)
            yo += hh + 30
        if el.label and c.shown(el.label_at):
            c.sticker(el.label, 505, min(1400, max(yo + 60, y1 + 120)), c.since(el.label_at),
                      RED if el.label_tone == "bad" else P["good"], WHITE, size=78, angle=-4, outline=WHITE)

    # ---------- FLOW: stacked notification / alert cards ----------
    def flow(self, c, el):
        P = c.P
        n = len(el.nodes)
        y_top = 470 if not el.title else 590
        if el.title:
            ft = c.fit(el.title, 860, 90)
            c.text_c(el.title, 540, 440, ft, WHITE, stroke=3, stroke_fill=INK)
        ch = min(250, (1440 - y_top) / n - 50)
        gap = (1440 - y_top - n * ch) / max(1, n - 1) if n > 1 else 0
        gap = min(gap, 170)
        y_top += (1440 - y_top - n * ch - (n - 1) * gap) / 2
        for i, lab in enumerate(el.nodes):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            dy, k = self.drop(c, ref)
            y = y_top + i * (ch + gap) + dy
            lower = y + ch > H / 2
            x1 = 920 if lower else 980
            bad = el.bad_node == i and el.bad_at is not None and c.shown(el.bad_at)
            self.card(c, [100, y, x1, y + ch], r=36, fill=(255, 240, 240) if bad else WHITE,
                      outline=RED if bad else None)
            c.mark([100, y, x1, y + ch], f"notif:{lab}")
            col = RED if bad else (P["good"] if el.good else P["accent"])
            c.draw.ellipse([130, y + ch / 2 - 60, 250, y + ch / 2 + 60], fill=col)
            c.text_c("!" if bad else str(i + 1), 190, y + ch / 2 - 34, c.F(66, 900), WHITE)
            fl = c.fit(max(el.nodes, key=lambda t: c.tw(t, c.F(92, 900))[0]), 600, 92, weight=900, max_h=96)
            c.text_l(lab, 282, y + ch / 2 - c.tw(lab, fl)[1] / 2 - (26 if bad and el.bad_label else 0), fl, INK)
            if bad and el.bad_label:
                fb = c.F(46, 800)
                c.text_l(el.bad_label, 282, y + ch / 2 + 34, fb, RED)
            c.text_l("now", x1 - 90, y + 26, c.F(28, 600), GREY)
        if el.burst_at is not None and c.shown(el.burst_at) and n > 1:
            d = c.since(el.burst_at)
            cnt = min(10000, int(10 ** min(4, 1 + d * 2.4)))
            s_ = slam(d, 1.2)
            txt = f"+{cnt:,}"
            f = c.F(84 * s_, 900)
            w_, h_, _ = c.tw(txt, f)
            y = y_top - h_ / 2 - 10                                  # notification-count badge on the first card
            y = max(y, 440)
            c.rrect([950 - w_ - 50, y - 26, 950, y + h_ + 26], (h_ + 52) / 2, fill=RED, outline=WHITE, width=5)
            c.mark([950 - w_ - 50, y - 26, 950, y + h_ + 26], "badge")
            c.text_l(txt, 950 - w_ - 25, y, f, WHITE)
        if el.gate and el.gate_at is not None and c.shown(el.gate_at):
            c.sticker(el.gate, 540, y_top + ch + gap / 2, c.since(el.gate_at), P["good"], WHITE, size=64, angle=-3)
        if el.note and el.note_at is not None and c.shown(el.note_at):
            c.sticker(el.note, 600, min(1400, y_top + n * (ch + gap)), c.since(el.note_at), P["hi"], INK, size=60,
                      angle=4, outline=INK)

    # ---------- VERSUS: two social posts ----------
    def versus(self, c, el):
        P = c.P
        y = 470
        if el.question:
            fq = c.fit(el.question, 860, 96, max_h=110)
            c.text_c(el.question, 540, y, fq, WHITE, stroke=4, stroke_fill=INK)
            y += c.tw(el.question, fq)[1] + 60
        hgt = (1450 - y - 50) / 2
        win = el.winner and el.winner_at is not None and c.shown(el.winner_at)
        for side, (txt, sub, lab, ref) in enumerate(((el.a, el.a_sub, el.a_label, el.a_at),
                                                     (el.b, el.b_sub, el.b_label, el.b_at))):
            if not c.shown(ref):
                continue
            dy, k = self.drop(c, ref)
            y0 = y + side * (hgt + 50) + dy
            x1 = 980 if y0 + hgt < H / 2 else 920
            is_w = win and el.winner == "ab"[side]
            is_l = win and not is_w
            self.card(c, [100, y0, x1, y0 + hgt], r=34, fill=(245, 245, 245) if is_l else WHITE,
                      outline=P["good"] if is_w else None)
            c.mark([100, y0, x1, y0 + hgt], f"post:{lab}")
            av = P["accent"] if side == 0 else P["good"]
            c.draw.ellipse([134, y0 + 30, 224, y0 + 120], fill=av)
            c.text_c(lab[:1], 179, y0 + 50, c.F(50, 900), WHITE)
            c.text_l(lab.title(), 246, y0 + 40, c.F(40, 800), INK)
            c.text_l("@" + lab.lower().replace(" ", ""), 246, y0 + 90, c.F(30, 600), GREY)
            ft = c.fit(txt, x1 - 190, 96, weight=900, max_h=110)
            c.text_l(txt, 140, y0 + 160, ft, GREY if is_l else INK)
            if sub:
                fs = c.fit(sub, x1 - 190, 52, weight=600)
                c.text_l(sub, 140, y0 + 175 + c.tw(txt, ft)[1] + 20, fs, GREY)
            if is_l:
                kk = clamp01(c.since(el.winner_at) / 0.14)
                c.draw.line([(130, y0 + 185 + 0.45 * c.tw(txt, ft)[1]),
                             (130 + (x1 - 170) * kk, y0 + 185 + 0.45 * c.tw(txt, ft)[1])], fill=RED, width=12)
            if is_w:
                c.sticker("CORRECT", x1 - 170, y0 + 60, c.since(el.winner_at), P["good"], WHITE, size=56, angle=-6)

    def steps(self, c, el):
        P = c.P
        n = len(el.items)
        step = 210
        hgt = 120 + n * step + (150 if el.title else 0)
        y = max(460, 960 - hgt / 2)
        self.card(c, [90, y, 930, min(1470, y + hgt)])
        yy = y + 60
        if el.title:
            self.tag(c, el.title.upper(), 130, yy, RED, size=52)
            yy += 170
        for i, it in enumerate(el.items):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = c.p(ref, 0.14) if ref is not None else 1.0
            f = c.fit(max(el.items, key=lambda t: c.tw(t, c.F(96, 900))[0]), 620, 96, weight=900, max_h=100)
            w_, h_, _ = c.tw(it, f)
            ty = yy + i * step
            c.draw.rectangle([204, ty - 12, 204 + (w_ + 36) * k, ty + h_ + 20], fill=P["hi"] if el.good else (255, 200, 195))
            s_ = slam(c.since(ref), 1.3) if ref is not None else 1.0
            r = 30 * s_
            c.draw.ellipse([160 - r, ty + h_ / 2 - r, 160 + r, ty + h_ / 2 + r], fill=P["good"] if el.good else RED)
            c.text_l(it, 222, ty, f, INK)

    def cta(self, c, el):
        P = c.P
        if c.shown(el.at):
            k = slam(c.since(el.at), 1.15) if el.at is not None else 1.0
            lines = balance(el.text)
            ft = c.fit(max(lines, key=len), 780, 170, max_h=180)
            self.card(c, [90, 560, 990, 1000])
            self.tag(c, "THE TAKEAWAY", 130, 600, RED)
            y = 740
            for ln in lines:
                c.text_c(ln, 540, y, c.F(ft.size * k, 900), INK)
                y += c.tw(ln, ft)[1] + 30
        if el.sub and c.shown(el.sub_at):
            dy, k = self.drop(c, el.sub_at)
            fs = c.fit(el.sub, 660, 64, weight=800)
            w_, h_, _ = c.tw(el.sub, fs)
            c.rrect([505 - w_ / 2 - 50, 1160 + dy, 505 + w_ / 2 + 50, 1160 + h_ + 60 + dy], (h_ + 60) / 2, fill=INK)
            c.mark([505 - w_ / 2 - 50, 1160 + dy, 505 + w_ / 2 + 50, 1160 + h_ + 60 + dy], "cta_sub")
            c.text_c(el.sub, 505, 1190 + dy, fs, WHITE)

    # ---------- cover: photo gradient + giant headline on a tilted white screenshot card ----------
    def cover(self, spec, out_path, variant=None):
        P = self.palettes.get(variant or self.variant, self.P)
        im = _photo_bg(variant or self.variant, P["blobs"], P["base"], P["seed"]).crop((PAD, PAD, PAD + W, PAD + H))
        chk = CoverCheck()
        lines = split_title(spec.cover_title.upper(), 2)
        tmpd = ImageDraw.Draw(im)
        ft, ws = fit_lines(tmpd, lines, lambda s: load_font(self.pair, s, 900), 780, 250)
        hs = [tmpd.textbbox((0, 0), ln, font=ft)[3] - tmpd.textbbox((0, 0), ln, font=ft)[1] for ln in lines]
        tot = sum(hs) + 40 * (len(lines) - 1)
        cw, chh = 900, int(tot + 300)
        card = Image.new("RGBA", (cw + 160, chh + 160), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([80, 95, 80 + cw, 95 + chh], 40, fill=(0, 0, 0, 110))
        card = card.filter(ImageFilter.GaussianBlur(20))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([80, 80, 80 + cw, 80 + chh], 40, fill=WHITE + (255,))
        fk = load_font(self.pair, 44, 800)
        cd.rounded_rectangle([130, 130, 130 + cd.textbbox((0, 0), "BREAKING", font=fk)[2] + 44, 204], 10,
                             fill=RED + (255,))
        cd.text((152, 146), "BREAKING", font=fk, fill=WHITE + (255,))
        y = 250
        for ln, h_ in zip(lines, hs):
            bb = cd.textbbox((0, 0), ln, font=ft)
            cd.text((80 + cw / 2 - (bb[2] - bb[0]) / 2 - bb[0], y - bb[1]), ln, font=ft, fill=INK + (255,))
            y += h_ + 40
        ang = 2.5
        rot = card.rotate(ang, resample=Image.BICUBIC, expand=True)
        x0, y0 = (W - rot.width) // 2, 960 - rot.height // 2
        im.paste(rot, (x0, y0), rot)
        d = ImageDraw.Draw(im)
        # text boxes for the check (rotated card: use its bounding box minus the shadow margin)
        # title text box (card coords -> frame, padded for the 2.5 deg tilt); the card itself is background
        ccx, ccy = card.width / 2, card.height / 2
        tl = max(ws) / 2 + 24
        chk.add((540 - tl, 960 - ccy + 250 - 36, 540 + tl, 960 - ccy + y + 36), "title")
        chk.add((540 - ccx + 130 - 20, 960 - ccy + 130 - 30, 540 - ccx + 330, 960 - ccy + 204 + 30), "breaking_tag")
        if spec.cover_kicker:
            fk2 = load_font(self.pair, 58, 800)
            kt = spec.cover_kicker
            bb = d.textbbox((0, 0), kt, font=fk2)
            ky = y0 + rot.height - 20
            if ky + (bb[3] - bb[1]) + 40 < 1560:
                d.rounded_rectangle([540 - (bb[2] - bb[0]) / 2 - 36, ky - 20, 540 + (bb[2] - bb[0]) / 2 + 36,
                                     ky + bb[3] - bb[1] + 26], 16, fill=P["hi"])
                draw_text_checked(d, chk, (540 - (bb[2] - bb[0]) / 2 - bb[0], ky - bb[1]), kt, fk2, INK, "kicker")
        draw_text_checked(d, chk, (540, 1530), "@bytecodemedia", load_font(self.pair, 34, 700), WHITE, "handle",
                          anchor="mm", stroke=2, stroke_fill=mix(P["base"], INK, 0.5))
        im.save(out_path)
        return chk.result(ws)
