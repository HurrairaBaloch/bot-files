"""FULL-SCREEN CODE format: an IDE fills the whole frame (tabs, gutter, minimap, status bar, terminal panel).
The camera zooms and pans to the bug line; big red/green overlays land on the spoken word. Code lines that would
leave the safe band are drawn as abstract code bars (not text), so the editor still fills the frame."""
from __future__ import annotations
SHOW_GIT_JOKE = False  # 2026-10-21: git joke removed from end screen (was True)
# (was True since 2026-10-18: per-reel opt-out (CD review)

import math
import re
from functools import lru_cache

from PIL import Image, ImageDraw

from .base import (balance, Format, W, H, X0, X1, X1_LOW, TOP, BOTTOM, slam, mix, ease_out, ease_in_out, clamp01, lerp,
                   CoverCheck, draw_text_checked, fit_lines, split_title)
from fonts import load_font, load_mono

KW = {"async", "function", "await", "const", "let", "var", "return", "if", "else", "new", "for", "of", "in", "while",
      "def", "class", "import", "from", "public", "private", "static", "void", "try", "catch", "throw", "true",
      "false", "null", "None", "True", "False", "SELECT", "FROM", "WHERE", "UPDATE", "SET", "AND", "NOT", "NULL",
      "IN", "IS", "func", "go", "chan", "fn", "mut", "impl", "export", "default", "type", "interface"}
TOK = re.compile(r"(\s+|\"[^\"]*\"|'[^']*'|`[^`]*`|//.*|#.*|[A-Za-z_][A-Za-z0-9_]*|\d+|.)")


class Ide(Format):
    id = "ide"
    label = "FULL-SCREEN CODE (IDE fills the frame, camera zoom to the bug line, red/green overlays)"
    fits = ["code", "mistakes", "backend", "general", "vs"]
    beds = ["synth_pulse_118bpm", "lofi_chill_86bpm", "electro_drive_124bpm"]
    sfx_sets = ["digital", "classic"]
    cover_variants = ["dark", "light", "solar"]
    palettes = {
        "dark": {"bg": (30, 31, 36), "chrome": (22, 23, 27), "gutter": (30, 31, 36), "tab": (40, 42, 50),
                 "line_hi": (44, 46, 56), "ink": (225, 228, 235), "ink2": (120, 126, 140), "kw": (198, 120, 221),
                 "str": (152, 195, 121), "num": (209, 154, 102), "fn": (97, 175, 239), "com": (110, 118, 129),
                 "bad": (255, 76, 76), "good": (46, 204, 113), "accent": (97, 175, 239), "term": (16, 17, 20),
                 "bar": (70, 74, 88)},
        "light": {"bg": (255, 255, 255), "chrome": (238, 240, 244), "gutter": (250, 251, 252), "tab": (255, 255, 255),
                  "line_hi": (240, 244, 255), "ink": (36, 41, 47), "ink2": (130, 138, 150), "kw": (207, 34, 46),
                  "str": (10, 48, 105), "num": (5, 80, 174), "fn": (130, 80, 223), "com": (110, 119, 129),
                  "bad": (220, 38, 38), "good": (22, 163, 74), "accent": (9, 105, 218), "term": (246, 248, 250),
                  "bar": (208, 215, 222)},
        "solar": {"bg": (253, 246, 227), "chrome": (238, 232, 213), "gutter": (247, 240, 220), "tab": (253, 246, 227),
                  "line_hi": (238, 232, 213), "ink": (88, 110, 117), "ink2": (147, 161, 161), "kw": (133, 153, 0),
                  "str": (42, 161, 152), "num": (211, 54, 130), "fn": (38, 139, 210), "com": (147, 161, 161),
                  "bad": (220, 50, 47), "good": (60, 150, 40), "accent": (38, 139, 210), "term": (0, 43, 54),
                  "bar": (220, 212, 188)},
    }
    CODE_X = 180          # code text x at zoom 1 (gutter numbers right-aligned before it)
    CODE_TOP = 560        # first code line y at zoom 1

    # ---------- chrome ----------
    def background(self, c):
        P = c.P
        d = c.draw
        d.rectangle([0, 0, W, H], fill=P["bg"])
        d.rectangle([0, 0, W, 400], fill=P["chrome"])                    # window chrome (no text above y=400)
        for i, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
            d.ellipse([60 + i * 56, 330, 96 + i * 56, 366], fill=col)
        d.rectangle([0, 400, W, 500], fill=P["chrome"])                  # tab bar
        d.rectangle([W - 70, 500, W, H], fill=mix(P["bg"], P["chrome"], 0.6))   # minimap strip
        d.rectangle([0, H - 380, W, H], fill=P["chrome"])                # below the safe zone: panel chrome
        self._minimap(c)

    def _minimap(self, c):
        code = self._code_for(c)
        y = 520
        for ln in (code * 3)[:60]:
            ind = (len(ln) - len(ln.lstrip())) * 2
            wdt = min(46, len(ln.strip()) * 1.4)
            if wdt > 0:
                c.draw.rectangle([W - 60 + ind, y, W - 60 + ind + wdt, y + 5], fill=c.P["bar"])
            y += 12

    def _code_for(self, c):
        for s in c.spec.segments:
            if type(s.visual).__name__ == "Code":
                return s.visual.lines
        return ["const x = await fetch(url);", "return x.json();"]

    def overlay(self, c):
        P = c.P
        f = c.F(28, 600)
        fname = self._fname(c)
        # tab (text at y>=420 only)
        tw_ = c.tw(fname, f)[0]
        c.draw.rectangle([0, 412, tw_ + 150, 500], fill=P["tab"])
        c.draw.rectangle([0, 496, tw_ + 150, 500], fill=P["accent"])
        c.text_l(fname, 90, 440, f, P["ink"])
        c.text_l("@bytecodemedia", 90, 1480, c.F(26, 600), P["ink2"])

    def _fname(self, c):
        el = c.el
        if el is not None and type(el).__name__ == "Code":
            return el.file
        for s in c.spec.segments:
            if type(s.visual).__name__ == "Code":
                return s.visual.file
        return "main.js"

    # ---------- syntax-coloured line ----------
    def draw_code_line(self, c, text, x, y, f, bright=1.0):
        P = c.P
        toks = TOK.findall(text)
        xx = x
        for i, tk in enumerate(toks):
            if tk.isspace():
                xx += c.draw.textlength(tk, font=f)
                continue
            col = P["ink"]
            if tk.startswith(("//", "#")):
                col = P["com"]
            elif tk[:1] in "\"'`":
                col = P["str"]
            elif tk.isdigit():
                col = P["num"]
            elif tk in KW:
                col = P["kw"]
            elif re.match(r"[A-Za-z_]", tk) and i + 1 < len(toks) and toks[i + 1] == "(":
                col = P["fn"]
            if bright < 1:
                col = mix(P["bg"], col, bright)
            c.draw.text((xx, y), tk, font=f, fill=col)
            xx += c.draw.textlength(tk, font=f)
        return xx

    def code_bars(self, c, text, x, y, cw, lh, alpha=1.0):
        ind = len(text) - len(text.lstrip())
        words = text.strip().split(" ")
        xx = x + ind * cw
        for wd in words:
            wl = len(wd) * cw
            if wl > 0:
                c.draw.rounded_rectangle([xx, y + lh * 0.25, xx + wl, y + lh * 0.6], radius=4,
                                         fill=mix(c.P["bg"], c.P["bar"], alpha))
            xx += wl + cw

    # ---------- signature: CODE with camera ----------
    def code(self, c, el):
        P = c.P
        n = len(el.lines)
        longest = max(len(l) for l in el.lines)
        size0 = min(46, int(720 / (max(longest, 20) * 0.6)))
        f0 = c.M(size0, 500)
        cw0 = c.draw.textlength("M", font=f0)
        lh0 = size0 * 1.7
        top0 = self.CODE_TOP if not el.output else 560
        # camera: zoom to the focus line on its word
        k = c.p(el.focus_at, 0.55, ease_in_out) if (el.focus and el.focus_at is not None) else (
            1.0 if el.focus else 0.0)
        fl = el.focus or 1
        line_w0 = len(el.lines[fl - 1]) * cw0
        zmax = min(1.6, (X1 - 20 - self.CODE_X) / max(1, line_w0))
        z = 1 + (zmax - 1) * k
        focus_y0 = top0 + (fl - 1) * lh0 + lh0 / 2
        cam_x = lerp(540, self.CODE_X + line_w0 / 2, k)
        cam_y = lerp(focus_y0 if el.focus else top0 + n * lh0 / 2, focus_y0, k)
        scr_x = lerp(540, self.CODE_X + (line_w0 * z) / 2, k)
        scr_y = lerp(cam_y if not el.focus else focus_y0, 780 if not el.output else 700, k)
        if not el.focus:
            cam_y, scr_y = 0, 0

        def S(x, y):
            return (x - cam_x) * z + scr_x, (y - cam_y) * z + scr_y
        fz = c.M(size0 * z, 500)
        fnum = c.M(size0 * z * 0.8, 400)
        cwz = c.draw.textlength("M", font=fz)
        lhz = lh0 * z
        term_top = 1150 if el.output else 1540
        if el.output:   # 2026-10-18: lift the terminal so every real output line stays above the caption band
            from . import base as _B
            n_out = len(el.output)
            term_top = int(min(1150, _B.BOTTOM - (80 + (n_out - 1) * 60 + 52) - 4))
        # context lines above/below the snippet (abstract bars) so the editor fills the frame
        pad_lines = ["import { db } from './db';", "const cache = new Map();", "", "// GET /product/:id",
                     "export async function handler(req) {", "  return get(req.params.id);", "}", ""]
        for j in range(-14, n + 14):
            if 0 <= j < n:
                continue
            ln = pad_lines[j % len(pad_lines)]
            x, y = S(self.CODE_X, top0 + j * lh0)
            if 500 < y < term_top - lhz:
                self.code_bars(c, ln, x, y, cwz, lhz, 0.55)
        # snippet
        for i, ln in enumerate(el.lines, 1):
            x, y = S(self.CODE_X, top0 + (i - 1) * lh0)
            y0, y1 = y - lhz * 0.2, y + lhz * 0.8
            mark = None
            for line_no, kind, w in el.marks:
                if line_no == i and c.shown(w):
                    mark = (kind, c.since(w))
            if mark:
                kind, d = mark
                col = P["bad"] if kind == "bad" else P["good"]
                kk = clamp01(d / 0.07)
                c.draw.rectangle([0, y0, 80 + (W - 150) * kk, y1], fill=mix(P["bg"], col, 0.38))
                c.draw.rectangle([0, y0, 14, y1], fill=col)
            elif el.focus == i and k > 0:
                c.draw.rectangle([0, y0, W - 70, y1], fill=P["line_hi"])
            inside = (y0 > 505 and y1 < term_top - 10 and y1 < BOTTOM)
            right_lim = X1 if y1 < H / 2 else X1_LOW
            line_right = x + len(ln) * cwz
            num = str(i)
            nx = x - 30 * z - c.draw.textlength(num, font=fnum)
            if inside and line_right <= right_lim:
                if nx >= X0:
                    c.draw.text((nx, y + (fz.size - fnum.size) * 0.6), num, font=fnum, fill=P["ink2"])
                dim = 0.45 if (el.focus and k > 0.5 and el.focus != i and not mark) else 1.0
                self.draw_code_line(c, ln, x, y, fz, dim)
            elif 505 < y < term_top - lhz:
                self.code_bars(c, ln, x, y, cwz, lhz, 0.9)
            if mark and inside:            # gutter glyph drawn as shapes (font independent)
                gx, gy = 40, (y0 + y1) / 2
                if mark[0] == "bad":
                    c.draw.ellipse([gx - 14, gy - 14, gx + 14, gy + 14], fill=P["bad"])
                else:
                    c.draw.line([(gx - 14, gy), (gx - 4, gy + 11), (gx + 15, gy - 12)], fill=P["good"], width=7)
        # terminal panel
        if el.output:
            self.terminal(c, el.output, el.output_at, term_top, getattr(el, "output_tone", ""))
        # giant overlay label
        if el.label and c.shown(el.label_at):
            col = P["bad"] if el.label_tone == "bad" else P["good"]
            y_end = S(0, top0 + n * lh0)[1]
            ly = min(y_end + 40, (term_top if el.output else 1500) - 190)
            c.sticker(el.label, 505, ly + 70, c.since(el.label_at), col, (255, 255, 255), size=88, angle=-3,
                      outline=(255, 255, 255), border=6, radius=0.12)

    def terminal(self, c, lines, at, top, tone=""):
        P = c.P
        if at is not None and not c.shown(at):
            c.draw.rectangle([0, top, W, H], fill=mix(P["bg"], P["term"], 0.5))   # docked, empty panel
            return
        k = c.p(at, 0.18) if at is not None else 1.0
        y = top + (1 - k) * 380
        bg = P["term"]
        light = sum(bg) > 500
        c.draw.rectangle([0, y, W, H], fill=bg)
        c.draw.rectangle([0, y, W, y + 4], fill=P["accent"])
        from . import base as _B
        if y + 60 < _B.BOTTOM:
            c.text_l("TERMINAL", 90, y + 22, c.F(26, 700), P["ink2"] if light else (150, 160, 175))
        if k < 1 or at is None and False:
            pass
        fl = c.M(44 if len(lines) <= 2 else 40, 700)
        longest = max(lines, key=len)
        while c.draw.textlength("$ " + longest, font=fl) > 800 and fl.size > 24:
            fl = c.M(fl.size - 2, 700)
        yy = y + 80
        step = 1.5 if len(lines) <= 2 else 1.5 * 40 / fl.size if fl.size else 1.5
        for j, ln in enumerate(lines):
            if at is not None and c.since(at) < 0.12 * j:
                break
            col = P["good"] if re.search(r"\b1\b|ok|pass|✓", ln, re.I) else (P["bad"] if re.search(r"\d{3,}", ln) else (
                P["ink"] if light else (230, 235, 240)))
            # 2026-10-20 prebuild fix: honour Code.output_tone (the "\b1\b" heuristic painted a broken "[1, 2, 3, 4]" green)
            if tone == "good":
                col = P["good"]
            elif tone == "bad":
                col = P["bad"] if j == len(lines) - 1 else (P["ink"] if light else (230, 235, 240))
            if yy + fl.size * 1.2 < _B.BOTTOM:
                c.text_l(ln, 90, yy, fl, col)
            yy += fl.size * step

    # ---------- BIG: giant result over the dimmed editor ----------
    def big(self, c, el):
        P = c.P
        code = self._code_for(c)
        f = c.M(38, 500)
        cw = c.draw.textlength("M", font=f)
        for j in range(22):                          # dimmed editor behind (bars only)
            ln = (code + [""] + code)[j % (2 * len(code) + 1)]
            self.code_bars(c, ln, self.CODE_X, 530 + j * 62 + (-(c.lt * 18) % 62), cw, 62, 0.45)
        # scrim card
        s_in = slam(c.since(el.text_at), 1.15) if el.text_at is not None else 1.0
        col = P["bad"] if el.tone == "alert" else (P["good"] if el.tone == "good" else P["accent"])
        y = 600
        if el.kicker:
            fk = c.fit(el.kicker, 820, 58, mono=True, weight=700)
            kw_, kh, _ = c.tw(el.kicker, fk)
            c.rrect([90, y - 20, 90 + kw_ + 60, y + kh + 26], 14, fill=P["term"])
            c.mark([90, y - 20, 90 + kw_ + 60, y + kh + 26], "kicker")
            c.text_l(el.kicker, 120, y, fk, (230, 235, 240) if sum(P["term"]) < 400 else P["ink"])
            y += kh + 90
        if s_in > 0:
            lines = el.text.split("\n")
            ft = c.fit(max(lines, key=len), 820 / (1.15 if el.text_at is not None else 1), 330, max_h=300)
            for ln in lines:
                f2 = c.F(ft.size * s_in)
                w_, h_, _ = c.tw(ln, f2)
                cx = 540 if y + h_ < H / 2 else 505
                breathe = 1 + 0.01 * math.sin(c.lt * 6)
                f2 = c.F(ft.size * s_in * breathe)
                w_, h_, _ = c.tw(ln, f2)
                c.rrect([cx - w_ / 2 - 30, y - 24, cx + w_ / 2 + 30, y + h_ + 34], 24, fill=mix(P["bg"], col, 0.14))
                c.text_c(ln, cx, y, f2, col)
                y += c.tw(ln, ft)[1] + 70
        if el.sub and c.shown(el.sub_at):
            k = slam(c.since(el.sub_at)) if el.sub_at is not None else 1.0
            fs = c.fit(el.sub, 780, 96, max_h=110)
            c.text_c(el.sub, 505, y + 10, c.F(fs.size * k), P["ink"])
            y += c.tw(el.sub, fs)[1] + 80
        if el.stamp and c.shown(el.stamp_at):
            c.sticker(el.stamp, 560, y + 90, c.since(el.stamp_at), col, (255, 255, 255), size=76, angle=-4,
                      radius=0.12, border=6)
        if c.seg_idx == 0:
            c.zoom = 1.035 - 0.035 * ease_out(c.lt / 0.7)

    # ---------- FLOW: request trace in a terminal ----------
    def flow(self, c, el):
        P = c.P
        c.draw.rectangle([0, 500, W - 70, H - 380], fill=P["term"])
        light = sum(P["term"]) > 500
        base = P["ink"] if light else (225, 230, 238)
        y = 560
        if el.title:
            c.text_l("$ " + el.title, 90, y, c.fit("$ " + el.title, 820, 56, mono=True, weight=700), P["accent"])
            y += 110
        n = len(el.nodes)
        gap = min(230, (1400 - y) / max(1, n))
        for i, lab in enumerate(el.nodes):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = slam(c.since(ref), 1.12) if ref is not None else 1.0
            bad = el.bad_node == i and el.bad_at is not None and c.shown(el.bad_at)
            yy = y + i * gap
            txt = ("x " if bad else "→ ") + lab
            f = c.fit(txt, 780, 84 * k, mono=True, weight=800, max_h=100)
            c.text_l(txt, 110, yy, f, P["bad"] if bad else (P["good"] if el.good else base))
            if bad and el.bad_label:
                c.sticker(el.bad_label, 640, yy + 150, c.since(el.bad_at), P["bad"], (255, 255, 255), size=58,
                          angle=-4, radius=0.12, border=5)
        if el.burst_at is not None and c.shown(el.burst_at):
            d = c.since(el.burst_at)
            cnt = min(10000, int(10 ** min(4, 1 + d * 2.2)))
            s_ = slam(d, 1.15)
            yb = 1290
            c.draw.rectangle([0, yb - 20, W * min(1.0, d / 0.1), yb + 150], fill=mix(P["bg"], P["bad"], 0.35))
            fb = c.M(120 * s_, 800)
            txt = f"x{cnt:,}"
            c.text_c(txt, 505, yb + 65 - c.tw(txt, fb)[1] / 2, fb, P["bad"] if sum(P["bg"]) > 400 else (255, 255, 255))

    # ---------- VERSUS: diff view (- red pane / + green pane) ----------
    def versus(self, c, el):
        P = c.P
        y = 540
        if el.question:
            fq = c.fit("// " + el.question, 820, 54, mono=True, weight=700)
            c.text_l("// " + el.question, 90, y, fq, P["com"])
            y += 100
        hgt = (1480 - y - 40) / 2
        for side, (txt, sub, lab, ref) in enumerate(((el.a, el.a_sub, el.a_label, el.a_at),
                                                     (el.b, el.b_sub, el.b_label, el.b_at))):
            if not c.shown(ref):
                continue
            k = c.p(ref, 0.22) if ref is not None else 1.0
            y0 = y + side * (hgt + 40)
            col = P["bad"] if side == 0 else P["good"]
            win = el.winner and el.winner_at is not None and c.shown(el.winner_at)
            x1 = (W - 70) * k
            c.draw.rectangle([0, y0, x1, y0 + hgt], fill=mix(P["bg"], col, 0.16))
            c.draw.rectangle([0, y0, 16, y0 + hgt], fill=col)
            sign = "-" if side == 0 else "+"
            fl = c.fit(lab, 700, 52, weight=800)
            c.text_l(f"{lab}", 110, y0 + 30, fl, col)
            ft = c.fit(f"{sign} {txt}", 800, 72, mono=True, weight=800, max_h=90)
            c.text_l(f"{sign} {txt}", 110, y0 + 120, ft, P["ink"])
            if sub:
                c.text_l(sub, 110, y0 + 240, c.fit(sub, 780, 48, weight=600), P["ink2"])
            if win and el.winner == "ab"[side]:
                c.sticker("MERGE THIS", 700, y0 + hgt - 60, c.since(el.winner_at), P["good"], (255, 255, 255),
                          size=56, angle=-4, radius=0.12, border=5)

    def steps(self, c, el):
        P = c.P
        c.draw.rectangle([0, 500, W - 70, H - 380], fill=P["term"])
        light = sum(P["term"]) > 500
        y = 560
        if el.title:
            c.text_l("$ " + el.title, 90, y, c.fit("$ " + el.title, 820, 60, mono=True, weight=700), P["accent"])
            y += 130
        gap = min(200, (1450 - y) / max(1, len(el.items)))
        for i, it in enumerate(el.items):
            ref = el.at[i] if i < len(el.at) else None
            if not c.shown(ref):
                continue
            k = slam(c.since(ref), 1.12) if ref is not None else 1.0
            f = c.fit(it, 700, 76 * k, weight=800, max_h=90)
            yy = y + i * gap
            c.draw.line([(100, yy + 40), (122, yy + 62), (160, yy + 16)], fill=P["good"], width=10)
            c.text_l(it, 200, yy, f, P["ink"] if light else (230, 235, 240))

    def cta(self, c, el):
        P = c.P
        y = 640
        if c.shown(el.at):
            import math as _m
            k = slam(c.since(el.at), 1.15) if el.at is not None else 1.0
            k *= 1.0 + 0.025 * _m.sin(c.lt * 2.4)   # subtle breathing motion on CTA recap (CD 2026-10-20)
            lines = balance(el.text)
            ft = c.fit(max(lines, key=len), 820 / 1.15, 190, max_h=200)
            for ln in lines:
                c.text_c(ln, 540, y, c.F(ft.size * k), P["accent"])
                y += c.tw(ln, ft)[1] + 36
            y += 90
        if el.sub and c.shown(el.sub_at):
            # full-width terminal: the share line is TYPED as a commit (continuous motion), then git answers
            d = c.since(el.sub_at)
            y = max(y, 1000)
            cmd = el.sub   # 2026-10-21: no more '$ git commit' joke line; the CTA sub is typed plainly
            fs = c.fit(cmd, 780, 52, mono=True, weight=700)
            lh = int(fs.size * 1.7)
            c.rrect([80, y - 40, 920, y + 4 * lh + 20], 22, fill=P["term"])
            c.mark([80, y - 40, 920, y + 4 * lh + 20], "cta_term")
            n = max(1, min(len(cmd), int(len(cmd) * d / 0.7)))
            typed = cmd[:n]
            box = c.text_l(typed, 110, y, fs, P["good"])
            if n < len(cmd) or int(d * 3) % 2 == 0:
                c.draw.rectangle([box[2] + 6, y - 4, box[2] + 6 + fs.size * 0.55, y + fs.size + 4], fill=P["good"])
            if False and d > 0.85:   # 2026-10-21: git output line removed
                c.text_l("[main 1f00d42] follow @bytecodemedia", 110, y + lh, c.fit("[main 1f00d42] follow @bytecodemedia", 780,
                         fs.size, mono=True, weight=600), (170, 178, 190) if sum(P["term"]) < 400 else (90, 96, 110))
            if d > 1.3 and SHOW_GIT_JOKE:
                c.text_l("1 file changed, 0 bugs shipped", 110, y + 2 * lh,
                         c.fit("1 file changed, 0 bugs shipped", 780, fs.size, mono=True, weight=700), P["good"])

    # ---------- cover: editor screenshot + giant title ----------
    def cover(self, spec, out_path, variant=None):
        P = self.palettes.get(variant or self.variant, self.P)
        im = Image.new("RGB", (W, H), P["bg"])
        d = ImageDraw.Draw(im)
        chk = CoverCheck()
        code = []
        for s in spec.segments:
            if type(s.visual).__name__ == "Code":
                code = s.visual.lines
                break
        code = code or ["const cache = new Map();", "const v = await db.query(key);"]
        f = load_mono(40, 500)
        y = 120
        rows = (code + [""]) * 8
        for j, ln in enumerate(rows[:40]):
            yy = y + j * 64
            if yy > H - 60:
                break
            col = mix(P["bg"], P["ink2"], 0.55)
            if j == 3:
                d.rectangle([0, yy - 8, W, yy + 56], fill=mix(P["bg"], P["bad"], 0.25))
                col = mix(P["bg"], P["ink"], 0.6)
            # abstract code bars (cover text must stay inside the crop, so no real glyphs here)
            ind = (len(ln) - len(ln.lstrip())) * 22
            xx = 150 + ind
            for wd in ln.strip().split(" "):
                wl = len(wd) * 22
                if wl:
                    d.rounded_rectangle([xx, yy + 14, xx + wl, yy + 38], 5, fill=col)
                xx += wl + 22
            d.rectangle([60, yy + 18, 100, yy + 34], fill=mix(P["bg"], P["ink2"], 0.35))
        # scrim behind the title
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        dark = sum(P["bg"]) < 300
        od.rectangle([0, 560, W, 1400], fill=(P["bg"] + (215,)))
        im.paste(ov, (0, 0), ov)
        d = ImageDraw.Draw(im)
        lines = split_title(spec.cover_title, 2)
        ft, ws = fit_lines(d, lines, lambda s: load_font(self.pair, s, 800), 900, 250)
        lh = [d.textbbox((0, 0), ln, font=ft)[3] - d.textbbox((0, 0), ln, font=ft)[1] for ln in lines]
        total = sum(lh) + 40 * (len(lines) - 1)
        yy = 980 - total / 2
        for i, (ln, h_) in enumerate(zip(lines, lh)):
            bb0 = d.textbbox((0, 0), ln, font=ft)
            x = 540 - (bb0[2] - bb0[0]) / 2 - bb0[0]
            draw_text_checked(d, chk, (x, yy - bb0[1]), ln, ft, P["ink"] if i == 0 else P["bad"], f"title:{ln}")
            yy += h_ + 40
        d.rectangle([90, yy + 10, 990, yy + 30], fill=P["good"])
        if spec.cover_kicker:
            fk = load_mono(56, 800)
            kt = f"> {spec.cover_kicker}"
            bb = d.textbbox((0, 0), kt, font=fk)
            ky = 980 - total / 2 - 150
            d.rounded_rectangle([90, ky - 20, 90 + bb[2] - bb[0] + 60, ky + bb[3] - bb[1] + 30], 14, fill=P["term"])
            draw_text_checked(d, chk, (120 - bb[0], ky - bb[1]), kt, fk, P["good"], "kicker")
        draw_text_checked(d, chk, (540, 1500), "@bytecodemedia", load_font(self.pair, 34, 700), P["ink2"], "handle",
                          anchor="mm")
        im.save(out_path)
        return chk.result(ws)
