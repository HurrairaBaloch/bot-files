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

# V1 text left, icons right
im = bg((150, 50, 0), (0, 40, 150))
text(im, "STOP", 330, 210, 240, WHITE); text(im, "OVERPAYING", 330, 450, 150, YEL)
spark(im, 820, 220, 140); editor(im, 1110, 230, 120, BLUE)
text(im, "VS", 965, 230, 70, WHITE, stroke=6)
free_badge(im, 860, 520, 100); coin(im, 1110, 480, 60)
im.save("thumb_v3_1.png")

# V2 icons top split with VS, text bottom-left
im = bg((160, 60, 0), (0, 50, 170))
spark(im, 330, 200, 150); editor(im, 950, 210, 150, BLUE)
vs_badge(im, 640, 210, 70)
text(im, "STOP", 290, 455, 170, WHITE); text(im, "OVERPAYING", 410, 625, 150, RED)
free_badge(im, 1060, 450, 95); coin(im, 640, 380, 50)
im.save("thumb_v3_2.png")
g = Image.new("RGB", (1300, 380), (20, 20, 20))
for i in range(2): g.paste(Image.open(f"thumb_v3_{i+1}.png").resize((640, 360)), (10 + i * 650, 10))
g.save("qa_stills/v3_grid.png")
