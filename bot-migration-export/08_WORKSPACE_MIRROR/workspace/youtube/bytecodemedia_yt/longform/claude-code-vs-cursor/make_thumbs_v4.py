from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math
W, H = 1280, 720
FD = "/usr/share/fonts/truetype/sand-box/google/"
ANTON = FD + "Anton/Anton-Regular.ttf"
ORANGE, BLUE, YEL, RED, WHITE = (255, 120, 20), (40, 140, 255), (255, 214, 0), (240, 40, 40), (255, 255, 255)
def F(s): return ImageFont.truetype(ANTON, s)

def bg(cl, cr, split=None):
    im = Image.new("RGB", (W, H), (8, 10, 20))
    g = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse([-300, -100, 640, 900], fill=cl); d.ellipse([640, -100, 1580, 900], fill=cr)
    g = g.filter(ImageFilter.GaussianBlur(160))
    im = Image.blend(im, g, 0.75)
    d = ImageDraw.Draw(im, "RGBA")
    for x in range(0, W, 40):
        for y in range(0, H, 40): d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(255, 255, 255, 25))
    return im

def glow(im, draw_fn, col, r=28, strength=2):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(lay), col)
    gl = lay.filter(ImageFilter.GaussianBlur(r))
    for _ in range(strength): im.paste(gl, (0, 0), gl)

def terminal(im, cx, cy, s, col):
    x0, y0, x1, y1 = cx - s, cy - s * 0.72, cx + s, cy + s * 0.72
    glow(im, lambda d, c: d.rounded_rectangle([x0, y0, x1, y1], int(s * .12), outline=c, width=int(s * .16)), col, int(s * .22), 6)
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle([x0 + 14, y0 + 22, x1 + 14, y1 + 22], int(s * .12), fill=(0, 0, 0, 140))
    d.rounded_rectangle([x0, y0, x1, y1], int(s * .12), fill=(14, 16, 26), outline=col, width=int(s * .05))
    d.line([(x0, y0 + s * .26), (x1, y0 + s * .26)], fill=col, width=int(s * .03))
    for j, c in enumerate((RED, YEL, (60, 220, 100))):
        X = x0 + s * .18 + j * s * .17; r = s * .055; d.ellipse([X - r, y0 + s * .13 - r, X + r, y0 + s * .13 + r], fill=c)
    w = int(s * .1)
    d.line([(x0 + s * .32, cy - s * .12), (x0 + s * .66, cy + s * .14), (x0 + s * .32, cy + s * .4)], fill=col, width=w, joint="curve")
    d.rounded_rectangle([cx - s * .05, cy + s * .32, cx + s * .5, cy + s * .42], 6, fill=WHITE)

def editor(im, cx, cy, s, col):
    x0, y0, x1, y1 = cx - s, cy - s * 0.72, cx + s, cy + s * 0.72
    glow(im, lambda d, c: d.rounded_rectangle([x0, y0, x1, y1], int(s * .12), outline=c, width=int(s * .16)), col, int(s * .22), 6)
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle([x0 + 14, y0 + 22, x1 + 14, y1 + 22], int(s * .12), fill=(0, 0, 0, 140))
    d.rounded_rectangle([x0, y0, x1, y1], int(s * .12), fill=(14, 16, 26), outline=col, width=int(s * .05))
    d.line([(x0 + s * .45, y0), (x0 + s * .45, y1)], fill=col, width=int(s * .03))
    for j in range(4):
        Y = y0 + s * .3 + j * s * .24; d.rounded_rectangle([x0 + s * .1, Y, x0 + s * .34, Y + s * .07], 4, fill=(120, 130, 160))
    for j, (L, c) in enumerate(((1.0, col), (.7, WHITE), (1.2, (60, 220, 100)), (.55, YEL), (.9, WHITE))):
        Y = y0 + s * .22 + j * s * .22; X = x0 + s * .6
        d.rounded_rectangle([X, Y, X + s * L, Y + s * .09], 6, fill=c)

def text(im, t, x, y, size, fill, anchor="mm", stroke=None, shadow=True):
    f = F(size); stroke = stroke or max(6, size // 14)
    d = ImageDraw.Draw(im, "RGBA")
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + 8, y + 12), t, font=f, fill=(0, 0, 0, 230), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 230))
        sh = sh.filter(ImageFilter.GaussianBlur(8)); im.paste(sh, (0, 0), sh)
    d.text((x, y), t, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0))

def bolt(im, cx, cy, s, col=YEL):
    pts = [(cx + .15 * s, cy - s), (cx - .45 * s, cy + .1 * s), (cx - .02 * s, cy + .1 * s), (cx - .2 * s, cy + s), (cx + .45 * s, cy - .15 * s), (cx + .02 * s, cy - .15 * s)]
    glow(im, lambda d, c: d.polygon(pts, fill=c), (255, 160, 0), int(s * .3), 3)
    d = ImageDraw.Draw(im); d.polygon(pts, fill=col, outline=(0, 0, 0)); d.line(pts + [pts[0]], fill=(0, 0, 0), width=6)

def vs_badge(im, cx, cy, r):
    glow(im, lambda d, c: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c), RED, 30, 2)
    d = ImageDraw.Draw(im); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(0, 0, 0), width=8)
    text(im, "VS", cx, cy - 4, int(r * 1.1), WHITE, stroke=6, shadow=False)

def split_bg():
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for x in range(W):
        pass
    L = Image.new("RGB", (W, H), (120, 40, 0)); R_ = Image.new("RGB", (W, H), (0, 40, 130))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(0, 0), (700, 0), (580, H), (0, H)], fill=255)
    im = Image.composite(L, R_, m)
    g = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(g)
    gd.ellipse([-100, 150, 560, 800], fill=(255, 130, 20)); gd.ellipse([720, 150, 1380, 800], fill=(40, 150, 255))
    g = g.filter(ImageFilter.GaussianBlur(140)); im = Image.blend(im, g, .5)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rectangle([0, 0, W, H], fill=0)
    vig = Image.new("RGB", (W, H), (0, 0, 0)); vm = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vm).rectangle([0, 0, W, H], outline=255, width=1); 
    return im


def spark(im, cx, cy, s, col=ORANGE):
    pts = []
    n = 8
    for i in range(2 * n):
        a = math.pi * i / n - math.pi / 2
        r = s if i % 2 == 0 else s * 0.42
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    glow(im, lambda d, c: d.polygon(pts, fill=c), col, int(s * .3), 5)
    d = ImageDraw.Draw(im)
    d.polygon(pts, fill=(255, 140, 50)); d.line(pts + [pts[0]], fill=(0, 0, 0), width=5)
    d.ellipse([cx - s * .2, cy - s * .2, cx + s * .2, cy + s * .2], fill=(255, 210, 150), outline=(0, 0, 0), width=4)

def free_badge(im, cx, cy, r):
    glow(im, lambda d, c: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c), RED, 25, 2)
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(40, 10, 14), outline=RED, width=10)
    k = r * .62
    for a, b in (((cx - k, cy - k), (cx + k, cy + k)), ((cx + k, cy - k), (cx - k, cy + k))):
        d.line([a, b], fill=RED, width=int(r * .26))
    text(im, "FREE?", cx, cy - 4, int(r * .72), WHITE, stroke=7, shadow=False)

def coin(im, cx, cy, r):
    glow(im, lambda d, c: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c), YEL, 20, 2)
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 200, 0), outline=(0, 0, 0), width=6)
    d.ellipse([cx - r * .8, cy - r * .8, cx + r * .8, cy + r * .8], outline=(180, 120, 0), width=4)
    text(im, "$20", cx, cy - 3, int(r * .8), (60, 30, 0), stroke=2, shadow=False)


import random
GREEN_D, GREEN_L = (20, 110, 50), (90, 200, 110)
def logo_tile(im, path, cx, cy, size, glowcol, tile=None):
    lg = Image.open(path).convert("RGBA")
    lg.thumbnail((size, size), Image.LANCZOS)
    if tile:
        T = int(size * 1.35)
        glow(im, lambda d, c: d.rounded_rectangle([cx - T/2, cy - T/2, cx + T/2, cy + T/2], int(T*.22), fill=c), glowcol, int(T*.18), 4)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([cx - T/2 + 10, cy - T/2 + 16, cx + T/2 + 10, cy + T/2 + 16], int(T*.22), fill=(0, 0, 0))
        d.rounded_rectangle([cx - T/2, cy - T/2, cx + T/2, cy + T/2], int(T*.22), fill=tile, outline=glowcol, width=8)
    else:
        a = lg.split()[3].filter(ImageFilter.GaussianBlur(1))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = Image.new("RGBA", lg.size, glowcol + (255,)); g.putalpha(a)
        lay.paste(g, (int(cx - lg.width/2), int(cy - lg.height/2)), g); lay = lay.filter(ImageFilter.GaussianBlur(30))
        for _ in range(4): im.paste(lay, (0, 0), lay)
        sh = Image.new("RGBA", lg.size, (0, 0, 0, 200)); sh.putalpha(a.point(lambda v: v * 0.8))
        im.paste(sh, (int(cx - lg.width/2) + 10, int(cy - lg.height/2) + 14), sh)
    im.paste(lg, (int(cx - lg.width/2), int(cy - lg.height/2)), lg)

def bill(im, cx, cy, w, ang):
    h = w * 0.45
    b = Image.new("RGBA", (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle([10, 10, 10 + w, 10 + h], 8, fill=(120, 190, 120), outline=(10, 60, 25), width=4)
    d.rounded_rectangle([20, 20, w, h], 6, outline=GREEN_D, width=3)
    d.ellipse([10 + w/2 - h*.3, 10 + h*.2, 10 + w/2 + h*.3, 10 + h*.8], fill=(170, 225, 170), outline=GREEN_D, width=3)
    d.text((10 + w/2, 10 + h/2), "$", font=F(int(h*.5)), fill=GREEN_D, anchor="mm")
    for X in (28, w - 8): d.text((X, 10 + h*.28), "20", font=F(int(h*.22)), fill=GREEN_D, anchor="mm")
    b = b.rotate(ang, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", b.size, (0, 0, 0, 0)); sh.putalpha(b.split()[3].point(lambda v: v * .6)); sh = sh.filter(ImageFilter.GaussianBlur(6))
    im.paste(sh, (int(cx - b.width/2) + 8, int(cy - b.height/2) + 12), sh)
    im.paste(b, (int(cx - b.width/2), int(cy - b.height/2)), b)

def gcoin(im, cx, cy, r):
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r + 4, cy - r + 10, cx + r + 4, cy + r + 10], fill=(60, 35, 0))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 196, 30), outline=(120, 70, 0), width=max(3, r // 10))
    d.ellipse([cx - r*.78, cy - r*.78, cx + r*.78, cy + r*.78], outline=(200, 130, 0), width=max(2, r // 14))
    d.pieslice([cx - r*.9, cy - r*.9, cx + r*.9, cy + r*.9], 200, 250, fill=(255, 240, 170))
    d.text((cx, cy), "$", font=F(int(r * 1.1)), fill=(150, 85, 0), anchor="mm")

def warn(im, cx, cy, s):
    pts = [(cx, cy - s), (cx + s * 1.1, cy + s * .8), (cx - s * 1.1, cy + s * .8)]
    glow(im, lambda d, c: d.polygon(pts, fill=c), YEL, 20, 3)
    d = ImageDraw.Draw(im); d.polygon(pts, fill=YEL, outline=(0, 0, 0)); d.line(pts + [pts[0]], fill=(0, 0, 0), width=8, joint="curve")
    d.text((cx, cy + s * .22), "!", font=F(int(s * 1.1)), fill=(0, 0, 0), anchor="mm")

def stamp(im, cx, cy, r, ang=-12):
    S = int(r * 2.6); st = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(st); c0 = S / 2
    d.ellipse([c0 - r, c0 - r, c0 + r, c0 + r], fill=(30, 6, 10, 235), outline=RED, width=12)
    d.ellipse([c0 - r * .84, c0 - r * .84, c0 + r * .84, c0 + r * .84], outline=RED, width=4)
    k = r * .6
    for a, b in (((c0 - k, c0 - k), (c0 + k, c0 + k)), ((c0 + k, c0 - k), (c0 - k, c0 + k))):
        d.line([a, b], fill=RED + (255,), width=int(r * .24))
    d.text((c0, c0), "FREE?", font=F(int(r * .66)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))
    st = st.rotate(ang, resample=Image.BICUBIC)
    glow(im, lambda dd, c: dd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c), RED, 25, 2)
    im.paste(st, (int(cx - S/2), int(cy - S/2)), st)

def banner(im, t, x0, y0, x1, y1, fill, size, tcol=WHITE, ang=0):
    d = ImageDraw.Draw(im)
    d.polygon([(x0 + 14, y0 + 14), (x1 + 14, y0 + 14), (x1 - 16, y1 + 14), (x0 - 16, y1 + 14)], fill=(0, 0, 0))
    d.polygon([(x0, y0), (x1, y0), (x1 - 30, y1), (x0 - 30, y1)], fill=fill, outline=(0, 0, 0))
    d.line([(x0, y0), (x1, y0), (x1 - 30, y1), (x0 - 30, y1), (x0, y0)], fill=(0, 0, 0), width=7)
    text(im, t, (x0 + x1) / 2 - 15, (y0 + y1) / 2 - 3, size, tcol, stroke=6, shadow=False)

def rays_vignette(im, cx, cy, col):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(18):
        a = i * math.pi / 9; a2 = a + 0.09
        d.polygon([(cx, cy), (cx + 1600 * math.cos(a), cy + 1600 * math.sin(a)), (cx + 1600 * math.cos(a2), cy + 1600 * math.sin(a2))], fill=col + (28,))
    lay = lay.filter(ImageFilter.GaussianBlur(6)); im.paste(lay, (0, 0), lay)
    v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse([-200, -160, W + 200, H + 160], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(120)); blk = Image.new("RGB", (W, H), (0, 0, 0))
    out = Image.composite(im, blk, v)
    rnd = random.Random(1); n = Image.effect_noise((W, H), 18).convert("RGB")
    return Image.blend(out, n, 0.04)

CL, CU = "logos/claude_spark.png", "logos/cursor_mark.png"

# V4-1 text left, logos right
im = bg((170, 60, 0), (0, 50, 170)); im = rays_vignette(im, 960, 260, (255, 200, 120))
for (x, y, w, a) in ((760, 600, 210, 18), (1210, 120, 170, -25), (600, 90, 150, 30)): bill(im, x, y, w, a)
logo_tile(im, CL, 805, 250, 165, ORANGE, tile=(28, 18, 16))
logo_tile(im, CU, 1115, 250, 160, BLUE, tile=(235, 242, 255))
text(im, "VS", 965, 255, 90, YEL, stroke=8)
text(im, "STOP", 320, 175, 250, WHITE, stroke=16)
text(im, "OVERPAYING", 320, 420, 138, YEL, stroke=11)
banner(im, "$20 vs $20?", 70, 520, 590, 625, RED, 76)
stamp(im, 890, 515, 105, -10)
gcoin(im, 1080, 470, 58); gcoin(im, 1150, 520, 46); gcoin(im, 1050, 545, 40)
im.save("thumb_v4_1.png")

# V4-2 logos top split with VS, text bottom-left
im = bg((180, 60, 0), (0, 50, 180)); im = rays_vignette(im, 640, 200, (255, 220, 150))
for (x, y, w, a) in ((180, 60, 160, -20), (1130, 80, 170, 22), (640, 360, 150, -8)): bill(im, x, y, w, a)
logo_tile(im, CL, 300, 200, 170, ORANGE, tile=(28, 18, 16))
logo_tile(im, CU, 960, 200, 170, BLUE, tile=(235, 242, 255))
vs_badge(im, 630, 205, 72)
banner(im, "CLAUDE CODE vs CURSOR", 80, 322, 760, 404, RED, 56)
text(im, "STOP", 250, 495, 165, WHITE, stroke=12)
text(im, "OVERPAYING", 395, 640, 135, RED, stroke=11)
stamp(im, 1000, 470, 90, 12)
warn(im, 1180, 350, 55)
gcoin(im, 820, 520, 50); gcoin(im, 870, 590, 40)
im.save("thumb_v4_2.png")
g = Image.new("RGB", (1300, 380), (20, 20, 20))
for i in range(2): g.paste(Image.open(f"thumb_v4_{i+1}.png").resize((640, 360)), (10 + i * 650, 10))
g.save("qa_stills/v4_grid.png")
