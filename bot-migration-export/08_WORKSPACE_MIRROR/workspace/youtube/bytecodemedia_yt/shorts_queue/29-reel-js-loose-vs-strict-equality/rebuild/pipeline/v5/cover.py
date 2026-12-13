"""Custom v5 cover (same theme as the video; not a raw frame)."""
from __future__ import annotations

from PIL import Image, ImageDraw, ImageFilter

import icons as IC
import render as R
from theme import font


def make_cover(path, L, pal, fonts, techs, title, kicker, category):
    W, H = L.W, L.H
    img = R.gradient(W, H, pal["bg_top"], pal["bg_bot"], pal["primary"]).copy()
    style = R.BG_STYLES[category][0]
    scene = {"type": "title"}
    ctx = R.Ctx(img, L, pal, fonts, scene, 0, 5.0, {"v0": 0, "vdur": 1, "dur": 1}, [], 10, 2.3)
    R.draw_background(ctx, style)
    d = ctx.d
    # big glow
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((W * 0.1, H * 0.28, W * 0.9, H * 0.62), fill=R.rgba(pal["primary"], 0.28))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img, "RGBA")
    ctx.d = d
    vert = not L.horizontal
    # logos
    sz = 150 if vert else 130
    gap = 44
    tw = len(techs) * sz + (len(techs) - 1) * gap
    ly = 390 if vert else 120
    for i, t in enumerate(techs):
        p = IC.logo_plate(t, sz)
        img.paste(p, (int(W / 2 - tw / 2 + i * (sz + gap)), ly), p)
    # kicker pill (optional since 2026-10-06: cover text max 3 words in total, so the kicker is usually empty)
    ky = ly + sz + 56
    if kicker and kicker.strip():
        f_k = font(fonts["head"], 46 if vert else 40)
        kt = R.U(ctx, kicker)
        kw = f_k.getlength(kt) + 70
        d.rounded_rectangle((W / 2 - kw / 2, ky, W / 2 + kw / 2, ky + 84), 42, fill=R.rgba(pal["accent"], 1))
        ctx.text((W / 2, ky + 42), kt, f_k, R.rgba(R.ink_on(pal["accent"]), 1), anchor="mm", role="cover")
    # title
    maxw = W - 2 * 90
    lines, size = R.wrap(R.U(ctx, title), fonts["head"], 230 if vert else 170, maxw, max_lines=2, minsize=90)
    f = font(fonts["head"], size)
    ty = ky + 84 + 60
    lh = size * 1.02
    bbs = []
    for i, ln in enumerate(lines):
        words = ln.split()
        sp = f.getlength(" ")
        tw2 = sum(f.getlength(w) for w in words) + sp * (len(words) - 1)
        x = W / 2 - tw2 / 2
        for w in words:
            col = pal["accent"] if any(ch.isdigit() for ch in w) else (255, 255, 255)
            bbs.append(ctx.text((x, ty + i * lh), w, f, R.rgba(col, 1), role="cover", stroke=6, stroke_fill=(0, 0, 0)))
            x += f.getlength(w) + sp
    bottom = max(b[3] for b in bbs)
    d.rounded_rectangle((W / 2 - 230, bottom + 34, W / 2 + 230, bottom + 50), 8, fill=R.rgba(pal["primary"], 1))
    # mascot (bigger) + handle
    import dataclasses
    L2 = dataclasses.replace(L, mascot=(W / 2, bottom + 70, 1.1) if vert else (W - 260, H - 360, 1.2))
    ctx.L = L2
    R.draw_mascot(ctx, 0.6)
    fh = font(fonts["body"], 40)
    ctx.text((W / 2, (bottom + 70 + 250) if vert else H - 60), "@bytecodemedia", fh, R.rgba(pal["muted"], 1),
             anchor="ma", role="cover")
    img.save(path)
    # checks: inside 4:5 crop (y 285..1635) + 60 margin, 70 px sides; title width > 50 %
    top = min(b[1] for b, *_ in ctx.rec)
    bot = max(b[3] for b, *_ in ctx.rec)
    left = min(b[0] for b, *_ in ctx.rec)
    right = max(b[2] for b, *_ in ctx.rec)
    tl = min(b[0] for b in bbs); tr = max(b[2] for b in bbs)
    ok = True
    if vert:
        ok = top >= 345 and bot <= 1575 and left >= 70 and right <= W - 70
    wf = (tr - tl) / W
    ok = ok and wf > 0.5
    return {"result": "PASS" if ok else "FAIL", "text_top": int(top), "text_bottom": int(bot),
            "title_width_frac": round(wf, 3), "crop_rule": "4:5 crop y285..1635 with 60px margin, sides 70px"}
