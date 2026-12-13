"""BOLD MEME format: bright flat background, giant 140-280 px poster type that fills the frame, neo-brutalist cards
(thick black outline + offset shadow), slam cuts with a zoom punch. Mean luma ~180-220 (vs v2's 34-38)."""
from __future__ import annotations

import math
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont

from .base import (balance, Format, Ctx, W, H, X0, X1, X1_LOW, TOP, BOTTOM, slam, mix, ease_out, clamp01, CoverCheck,
                   draw_text_checked, fit_lines, split_title)
from fonts import load_font

BLACK = (14, 14, 16)
WHITE = (255, 255, 255)


@lru_cache(maxsize=8)
def _bg_layer(bg, dot):
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    for y in range(0, H, 36):                 # halftone fading from the top-right corner
        for x in range(0, W, 36):
            k = max(0.0, 1 - math.hypot(x - W, y) / 1300)
            r = 9 * k
            if r > 1:
                ox = 18 if (y // 36) % 2 else 0
                d.ellipse([x + ox - r, y - r, x + ox + r, y + r], fill=dot)
    for y in range(H - 520, H, 36):           # and from the bottom-left
        for x in range(0, W, 36):
            k = max(0.0, 1 - math.hypot(x, y - H) / 900)
            r = 8 * k
            if r > 1:
                d.ellipse([x - r, y - r, x + r, y + r], fill=dot)
    return im


class Meme(Format):
    id = "meme"
    label = "BOLD MEME (bright BG, giant poster type, slam cuts)"
    fits = ["any"]
    beds = ["electro_drive_124bpm", "marimba_bounce_100bpm", "bcm_upbeat_loop_112bpm"]
    sfx_sets = ["punchy", "gameshow"]
    cover_variants = ["yellow", "pink", "lime", "white"]
    palettes = {
        "yellow": {"bg": (255, 214, 10), "bg2": (255, 255, 255), "dot": (240, 190, 0), "ink": BLACK, "ink2": (70, 55, 0),
                   "accent": BLACK, "hi": (255, 59, 48), "good": (0, 150, 80), "bad": (235, 40, 40), "card": WHITE,
                   "card_ink": BLACK},
        "pink": {"bg": (255, 105, 180), "bg2": (255, 236, 90), "dot": (240, 80, 160), "ink": BLACK, "ink2": (90, 10, 50),
                 "accent": BLACK, "hi": (255, 236, 60), "good": (0, 140, 80), "bad": (220, 20, 40), "card": WHITE,
                 "card_ink": BLACK},
        "lime": {"bg": (196, 245, 60), "bg2": (255, 255, 255), "dot": (170, 222, 40), "ink": BLACK, "ink2": (40, 70, 0),
                 "accent": BLACK, "hi": (120, 60, 255), "good": (0, 130, 70), "bad": (230, 40, 40), "card": WHITE,
                 "card_ink": BLACK},
        "white": {"bg": (248, 246, 240), "bg2": (255, 214, 10), "dot": (228, 224, 214), "ink": BLACK,
                  "ink2": (80, 80, 80), "accent": BLACK, "hi": (255, 59, 48), "good": (0, 150, 80), "bad": (235, 40, 40),
                  "card": WHITE, "card_ink": BLACK},
    }

    def background(self, c):
        alt = c.seg_idx is not None and c.seg_idx % 2 == 1
        bg = c.P["bg2"] if alt else c.P["bg"]
        dot = mix(bg, BLACK, 0.07)
        c.img.paste(_bg_layer(bg, dot))
        c.redraw()
        # scene-start zoom punch (hard cut feel)
        if c.seg_idx and c.lt < 0.18:
            c.zoom = 1 + 0.045 * (1 - c.lt / 0.18)
        elif c.seg_idx == 0:
            c.zoom = 1.04 - 0.04 * ease_out(c.lt / 0.7)      # hook: payoff fully visible on frame 0, settles in

    def overlay(self, c):
        f = c.F(30, 700)
        c.text_l("@bytecodemedia", X0 + 24, 1478, f, mix(c.P["ink"], c.P["bg"], 0.45))

    # neo-brutal box: black outline + offset shadow
    def nbox(self, c, xy, fill, r=26, sh=14, width=7):
        x0, y0, x1, y1 = xy
        c.rrect([x0 + sh, y0 + sh, x1 + sh, y1 + sh], r, fill=BLACK)
        c.rrect([x0, y0, x1, y1], r, fill=fill, outline=BLACK, width=width)

    def _punch_zoom(self, c, refs):
        for ref in refs:
            if ref is None:
                continue
            d = c.since(ref)
            if 0 <= d < 0.2:
                c.zoom = max(c.zoom, 1 + 0.04 * (1 - d / 0.2))

    # ---------- signature: BIG ----------
    def big(self, c, el):
        P = c.P
        self._punch_zoom(c, [el.text_at, el.stamp_at])
        blocks = []
        if el.kicker:
            blocks.append(("kicker", el.kicker, None))
        blocks.append(("text", el.text, el.text_at))
        if el.sub:
            blocks.append(("sub", el.sub, el.sub_at))
        # sizes
        fk = c.fit(el.kicker, 800, 64, weight=700) if el.kicker else None
        lines = el.text.split("\n")
        ft = c.fit(max(lines, key=len), 820 / (1.25 if el.text_at is not None else 1.0), 360, max_h=330)
        fs = c.fit(el.sub, 680, 150, max_h=150) if el.sub else None   # 680 * 1.12 slam + pads fits the lower lane
        th = sum(c.tw(ln, ft)[1] for ln in lines) + 30 * (len(lines) - 1)
        total = (c.tw(el.kicker, fk)[1] + 60 if fk else 0) + th + ((c.tw(el.sub, fs)[1] + 90) if fs else 0) \
            + (170 if el.stamp else 0)
        y = max(TOP + 20, 930 - total / 2 - 60)
        if fk:                                         # black label bar, meme-top-text style
            kw, kh, _ = c.tw(el.kicker, fk)
            c.rrect([540 - kw / 2 - 28, y - 18, 540 + kw / 2 + 28, y + kh + 22], 14, fill=BLACK)
            c.mark([540 - kw / 2 - 28, y - 18, 540 + kw / 2 + 28, y + kh + 22], "kicker")
            c.text_c(el.kicker, 540, y, fk, P["bg"])
            y += kh + 60
        s = slam(c.since(el.text_at), 1.25) if el.text_at is not None else 1.0 + 0.012 * math.sin(c.lt * 5)
        col = P["ink"]
        for ln in lines:
            lh = c.tw(ln, ft)[1]
            if s > 0:
                f2 = c.F(ft.size * s)
                bb = c.tw(ln, f2)
                cy = y + lh / 2
                cx = 540 if cy + bb[1] / 2 < H / 2 else 505
                box = c.text_c(ln, cx, cy - bb[1] / 2, f2, col)
                if el.tone == "good":              # green marker underline under "fix" lines
                    c.draw.rectangle([box[0], box[3] + 8, box[2], box[3] + 26], fill=P["good"])
            y += lh + 30
        if fs and c.shown(el.sub_at):
            k = slam(c.since(el.sub_at), 1.12) if el.sub_at is not None else 1.0
            y += 50
            sw, sh_, _ = c.tw(el.sub, fs)
            cx = 540 if y + sh_ < H / 2 else 505
            if k > 0:
                fk2 = c.F(fs.size * k)
                w2, h2, _ = c.tw(el.sub, fk2)
                self.nbox(c, [cx - w2 / 2 - 34, y - 26, cx + w2 / 2 + 34, y + h2 + 30], P["hi"], r=18, sh=12)
                c.mark([cx - w2 / 2 - 34, y - 26, cx + w2 / 2 + 34, y + h2 + 30], "sub")
                c.text_c(el.sub, cx, y, fk2, WHITE if P["hi"] != (255, 236, 60) else BLACK)
            y += sh_ + 60
        if el.stamp and c.shown(el.stamp_at):
            c.sticker(el.stamp, 620, y + 40, c.since(el.stamp_at), P["bad"], WHITE, size=84, angle=-7,
                      outline=BLACK, border=8)

    # ---------- code: neo-brutal card, big mono ----------
    def code(self, c, el):
        P = c.P
        self._punch_zoom(c, [el.label_at, el.focus_at])
        n = len(el.lines)
        f = c.fit(max(el.lines, key=len), 780, 50, mono=True, weight=700)
        lh = int(f.size * 1.6)
        y0 = 520 if not el.title else 640
        if el.title:
            c.text_c(el.title, 540, 450, c.fit(el.title, 860, 110), P["ink"])
        y1 = y0 + n * lh + 60
        self.nbox(c, [90, y0, 960, y1], P["card"])
        for i, ln in enumerate(el.lines, 1):
            yy = y0 + 30 + (i - 1) * lh
            for line_no, kind, w in el.marks:
                if line_no == i and c.shown(w):
                    k = clamp01(c.since(w) / 0.15)
                    col = (255, 214, 10) if kind == "good" and P["bg"] != (255, 214, 10) else (
                        (120, 235, 150) if kind == "good" else (255, 120, 110))
                    c.draw.rectangle([100, yy - 8, 100 + 850 * k, yy + lh - 14], fill=col)
            foc = el.focus == i and c.shown(el.focus_at) and el.focus_at is not None
            c.text_l(ln, 120, yy, c.M(f.size * (1.06 if foc else 1.0), 800 if foc else 700), BLACK)
        if el.output and c.shown(el.output_at):
            yy = y1 + 50
            for j, o in enumerate(el.output):
                fo = c.fit(o, 760, 56, mono=True, weight=800)
                c.text_l(o, 110, yy + j * 76, fo, P["ink"])
        if el.label and c.shown(el.label_at):
            c.sticker(el.label, 505, min(1390, y1 + 200 + 76 * len(el.output)), c.since(el.label_at),
                      P["bad"] if el.label_tone == "bad" else P["good"], WHITE, size=84, angle=-5, outline=BLACK,
                      border=8)

    # ---------- flow: stacked giant boxes + fat arrows ----------
    def flow(self, c, el):
        P = c.P
        self._punch_zoom(c, [el.bad_at, el.gate_at])
        n = len(el.nodes)
        y_top = 470 if not el.title else 600
        if el.title:
            c.text_c(el.title, 540, 450, c.fit(el.title, 860, 100), P["ink"])
        span = 1450 - y_top
        bh = min(190, span / n - 70)
        ys = [y_top + i * (span - bh) / max(1, n - 1) for i in range(n)] if n > 1 else [900 - bh / 2]
        for i, lab in enumerate(el.nodes):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = slam(c.since(ref), 1.2) if ref is not None else 1.0
            bad = el.bad_node == i and el.bad_at is not None and c.shown(el.bad_at)
            y = ys[i]
            cx = 505 if y + bh > H / 2 else 540
            bw = 760
            fill = (255, 200, 195) if bad else ((200, 245, 210) if el.good else P["card"])
            self.nbox(c, [cx - bw / 2, y, cx + bw / 2, y + bh], fill)
            c.mark([cx - bw / 2, y, cx + bw / 2, y + bh], f"node:{lab}")
            f0 = c.fit(lab, 600, 110, max_h=bh * 0.6)
            f = c.F(f0.size * k)
            tw_, th_, _ = c.tw(lab, f)
            c.text_c(lab, cx, y + bh / 2 - th_ / 2, f, BLACK)
            if bad:
                kk = clamp01(c.since(el.bad_at) / 0.14)
                x0, x1 = cx - 330, cx + 330
                c.draw.line([(x0, y + 10), (x0 + (x1 - x0) * kk, y + 10 + (bh - 20) * kk)], fill=P["bad"], width=22)
                c.draw.line([(x1, y + 10), (x1 - (x1 - x0) * kk, y + 10 + (bh - 20) * kk)], fill=P["bad"], width=22)
                if el.bad_label:
                    c.sticker(el.bad_label, cx + 250, y - 8, c.since(el.bad_at), P["bad"], WHITE, size=64,
                              angle=8, outline=BLACK, border=7)
            if i > 0:
                ax = cx
                c.arrow(ax, ys[i - 1] + bh + 22, ax, y - 18, BLACK, 16, c.p(ref, 0.2) if ref else 1.0, head=40)
        if el.burst_at is not None and c.shown(el.burst_at) and n > 1:
            d = c.since(el.burst_at)
            import random
            rnd = random.Random(7)
            for j in range(70):
                ph = (d * 1.6 + j / 70) % 1.0
                x = 505 + rnd.uniform(-330, 330)
                yy = ys[0] + bh + 20 + ph * (ys[1] - ys[0] - bh - 40)
                r = rnd.uniform(7, 12)
                c.draw.ellipse([x - r, yy - r, x + r, yy + r], fill=P["hi"] if j % 3 else BLACK)
            if el.burst_label:
                c.sticker(el.burst_label, 700, (ys[0] + bh + ys[1]) / 2, d, P["hi"],
                          WHITE if P["hi"] != (255, 236, 60) else BLACK, size=70, angle=-7, outline=BLACK, border=7)
        if el.gate and el.gate_at is not None and c.shown(el.gate_at) and n > 1:
            c.sticker(el.gate, 780, (ys[0] + bh + ys[1]) / 2, c.since(el.gate_at), P["good"], WHITE, size=70,
                      angle=6, outline=BLACK, border=7)
        if el.note and c.shown(el.note_at):
            c.sticker(el.note, 330, 1420, c.since(el.note_at) if el.note_at else 9, P["hi"], BLACK, size=60, angle=-4,
                      outline=BLACK, border=6)

    # ---------- versus ----------
    def versus(self, c, el):
        P = c.P
        self._punch_zoom(c, [el.winner_at])
        if el.question:
            c.text_c(el.question, 540, 440, c.fit(el.question, 860, 96), P["ink"])
        top = 580 if el.question else 470
        hgt = (1470 - top - 60) / 2
        for side, (txt, sub, lab, ref) in enumerate(((el.a, el.a_sub, el.a_label, el.a_at),
                                                     (el.b, el.b_sub, el.b_label, el.b_at))):
            if not c.shown(ref):
                continue
            k = slam(c.since(ref), 1.15) if ref is not None else 1.0
            y0 = top + side * (hgt + 60)
            win = el.winner and el.winner_at is not None and c.shown(el.winner_at)
            is_w = win and el.winner == "ab"[side]
            fill = (200, 245, 210) if is_w else ((235, 235, 235) if win else P["card"])
            x1 = 960 if y0 + hgt < H / 2 else 900
            self.nbox(c, [100, y0, x1, y0 + hgt * k], fill)
            c.mark([100, y0, x1, y0 + hgt * k], f"vs:{lab}")
            cx = (100 + x1) / 2
            fl = c.fit(lab, x1 - 180, 64, weight=700)
            lw, lh_, _ = c.tw(lab, fl)
            c.rrect([cx - lw / 2 - 24, y0 - 34, cx + lw / 2 + 24, y0 + lh_ + 10], 12, fill=BLACK)
            c.text_c(lab, cx, y0 - 18, fl, P["bg"] if P["bg"] != (248, 246, 240) else (255, 214, 10))
            ft = c.fit(txt, x1 - 200, 120, max_h=130)
            c.text_c(txt, cx, y0 + 90, ft, BLACK if not (win and not is_w) else (140, 140, 140))
            if sub:
                c.text_c(sub, cx, y0 + 110 + c.tw(txt, ft)[1] + 30, c.fit(sub, x1 - 200, 60, weight=700),
                         (60, 60, 60))
            if win and not is_w:
                c.draw.line([(130, y0 + hgt * 0.5), (x1 - 30, y0 + hgt * 0.5)], fill=P["bad"], width=16)
            if is_w:
                c.sticker("✓ " if False else "WINNER", x1 - 120, y0 + hgt - 20, c.since(el.winner_at), P["good"], WHITE,
                          size=60, angle=-8, outline=BLACK, border=6)

    def steps(self, c, el):
        P = c.P
        y = 470
        if el.title:
            ft = c.fit(el.title, 860, 120)
            c.text_c(el.title, 540, y, ft, P["ink"])
            y += c.tw(el.title, ft)[1] + 70
        n = len(el.items)
        gap = min(230, (1450 - y) / max(1, n))
        for i, it in enumerate(el.items):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = slam(c.since(ref), 1.2) if ref is not None else 1.0
            yy = y + i * gap
            self.nbox(c, [100, yy, 100 + 110 * k, yy + 110 * k], P["good"] if el.good else P["bad"], r=18, sh=8)
            c.draw.line([(125, yy + 58), (148, yy + 82), (190, yy + 32)], fill=WHITE, width=12) if el.good else None
            f = c.fit(it, 680, 96 * k, max_h=110)
            c.text_l(it, 250, yy + 55 - c.tw(it, f)[1] / 2, f, BLACK)

    def cta(self, c, el):
        P = c.P
        self._punch_zoom(c, [el.at])
        if c.shown(el.at):
            k = slam(c.since(el.at), 1.25) if el.at is not None else 1.0
            lines = balance(el.text)
            f = c.fit(max(lines, key=len), 820 / 1.25, 230, max_h=230)
            y = 560
            for ln in lines:
                c.text_c(ln, 540, y, c.F(f.size * k), P["ink"])
                y += c.tw(ln, f)[1] + 30
        if el.sub and c.shown(el.sub_at):
            k = slam(c.since(el.sub_at), 1.12) if el.sub_at is not None else 1.0
            fs = c.fit(el.sub, 660, 80, weight=700)
            w_, h_, _ = c.tw(el.sub, c.F(fs.size * max(k, 0.01), 700))
            self.nbox(c, [505 - w_ / 2 - 40, 1180, 505 + w_ / 2 + 40, 1180 + h_ + 60], P["hi"], r=20, sh=10)
            c.mark([505 - w_ / 2 - 40, 1180, 505 + w_ / 2 + 40, 1180 + h_ + 60], "cta_sub")
            c.text_c(el.sub, 505, 1210, c.F(fs.size * k, 700), WHITE if P["hi"] != (255, 236, 60) else BLACK)

    # ---------- cover ----------
    def cover(self, spec, out_path, variant=None):
        P = self.palettes.get(variant or self.variant, self.P)
        im = _bg_layer(P["bg"], P["dot"]).copy()
        d = ImageDraw.Draw(im)
        chk = CoverCheck()
        lines = split_title(spec.cover_title.upper(), 3)
        f, ws = fit_lines(d, lines, lambda s: load_font(self.pair, s, 800), 900, 330)
        lh = [d.textbbox((0, 0), ln, font=f)[3] - d.textbbox((0, 0), ln, font=f)[1] for ln in lines]
        total = sum(lh) + 34 * (len(lines) - 1)
        y = 960 - total / 2
        for ln, h_ in zip(lines, lh):
            bb0 = d.textbbox((0, 0), ln, font=f)
            x = 540 - (bb0[2] - bb0[0]) / 2 - bb0[0]
            draw_text_checked(d, chk, (x + 12, y - bb0[1] + 12), ln, f, P["dot"], "shadow")
            draw_text_checked(d, chk, (x, y - bb0[1]), ln, f, BLACK, f"title:{ln}")
            y += h_ + 34
        if spec.cover_kicker:
            fk = load_font(self.pair, 64, 700)
            tmp = Image.new("RGBA", (1000, 200), (0, 0, 0, 0))
            td = ImageDraw.Draw(tmp)
            bb = td.textbbox((0, 0), spec.cover_kicker.upper(), font=fk)
            wk, hk = bb[2] - bb[0], bb[3] - bb[1]
            td.rounded_rectangle([0, 0, wk + 60, hk + 44], 16, fill=P["hi"] + (255,), outline=BLACK + (255,), width=6)
            td.text((30 - bb[0], 22 - bb[1]), spec.cover_kicker.upper(), font=fk,
                    fill=(WHITE if P["hi"] != (255, 236, 60) else BLACK) + (255,))
            tmp = tmp.crop((0, 0, wk + 61, hk + 45)).rotate(-5, expand=True, resample=Image.BICUBIC)
            ky = int(960 - total / 2 - tmp.height - 40)
            kx = int(540 - tmp.width / 2)
            im.paste(tmp, (kx, ky), tmp)
            chk.add((kx, ky, kx + tmp.width, ky + tmp.height), "kicker")
        fh = load_font(self.pair, 34, 700)
        draw_text_checked(d, chk, (540, 1500), "@bytecodemedia", fh, BLACK, "handle", anchor="mm")
        im.save(out_path)
        return chk.result(ws)
