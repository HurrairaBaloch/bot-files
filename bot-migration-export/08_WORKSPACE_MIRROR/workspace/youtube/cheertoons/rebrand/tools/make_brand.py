"""DRAFT brand assets for proposed rebrand 'Umbrafable' (procedural, Pillow only).
Outputs to /workspace/youtube/cheertoons/rebrand/ . Fonts: Cinzel / Cormorant (SIL OFL)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import numpy as np

OUT = "/workspace/youtube/cheertoons/rebrand/"
G = "/usr/share/fonts/truetype/sand-box/google/"
import glob
def font(family, size, prefer=None):
    files = sorted(glob.glob(G + family + "/*.ttf"))
    if prefer:
        for f in files:
            if prefer.lower() in f.lower(): return ImageFont.truetype(f, size)
    return ImageFont.truetype(files[0], size)

def var_font(family, size, weight):
    f = font(family, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f

VOID = (8, 10, 15); UMBRA = (14, 38, 46); MOON = (205, 214, 222); EMBER = (226, 170, 78); EMBER_DEEP = (176, 92, 36); SPECTRAL = (86, 180, 190)

def radial(w, h, cx, cy, r, inner, outer, power=1.6):
    y, x = np.mgrid[0:h, 0:w]
    d = np.clip(np.sqrt((x-cx)**2 + (y-cy)**2) / r, 0, 1) ** power
    a = np.array(inner)[None, None, :] * (1-d[..., None]) + np.array(outer)[None, None, :] * d[..., None]
    return Image.fromarray(a.astype(np.uint8), "RGB")

def fog(w, h, seed, scale=6, strength=60):
    rng = np.random.default_rng(seed)
    acc = np.zeros((h, w))
    for octave in range(4):
        s = max(2, int(scale * 2**octave))
        small = rng.random((max(2, h*s//w), s))
        layer = np.array(Image.fromarray((small*255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.0
        acc += layer / (2**octave)
    acc = (acc - acc.min()) / (acc.max() - acc.min())
    return Image.fromarray((acc * strength).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(w/200))

def eclipse(size, ring_color=EMBER, glow=True):
    """Umbra eclipse: black disc with glowing corona. Returns RGBA."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    c = size/2; R = size*0.30
    glowl = Image.new("L", (size, size), 0); d = ImageDraw.Draw(glowl)
    for i in range(40, 0, -1):
        rr = R + i*size*0.006
        d.ellipse([c-rr, c-rr, c+rr, c+rr], fill=int(255*(1-i/40)**2.2))
    glowl = glowl.filter(ImageFilter.GaussianBlur(size*0.02))
    col = Image.new("RGBA", (size, size), ring_color + (255,))
    img = Image.composite(col, img, glowl)
    # thin bright rim
    rim = Image.new("L", (size, size), 0); dr = ImageDraw.Draw(rim)
    dr.ellipse([c-R-size*0.008, c-R-size*0.008, c+R+size*0.008, c+R+size*0.008], fill=255)
    rim = rim.filter(ImageFilter.GaussianBlur(size*0.004))
    img = Image.composite(Image.new("RGBA", (size, size), (255, 226, 170, 255)), img, rim)
    # offset black disc (crescent sliver of light on lower-right)
    dk = ImageDraw.Draw(img)
    off = size*0.012
    dk.ellipse([c-R-off, c-R-off, c+R-off, c+R-off], fill=VOID+(255,))
    return img

def logo(size=800, wordmark=True):
    bg = radial(size, size, size/2, size*0.45, size*0.75, UMBRA, VOID)
    f = fog(size, size, 3, strength=38)
    bg = Image.composite(Image.new("RGB", (size, size), (60, 90, 100)), bg, f)
    ec = eclipse(size)
    bg.paste(ec, (0, 0), ec)
    d = ImageDraw.Draw(bg)
    # monogram U with a keyhole-eye inside the eclipse
    fU = var_font("Cinzel", int(size*0.34), 700)
    t = "U"; bb = d.textbbox((0, 0), t, font=fU)
    tw, th = bb[2]-bb[0], bb[3]-bb[1]
    d.text((size/2 - tw/2 - bb[0], size/2 - th/2 - bb[1] - size*0.01), t, font=fU, fill=MOON)
    # small ember star (the 'spark' of the impossible)
    cx, cy, r = size/2, size*0.155, size*0.018
    pts = []
    for k in range(8):
        ang = k*math.pi/4 - math.pi/2
        rr = r*2.4 if k % 2 == 0 else r*0.55
        pts.append((cx + rr*math.cos(ang), cy + rr*math.sin(ang)))
    d.polygon(pts, fill=(255, 222, 160))
    # wordmark under
    if wordmark:
        fw = var_font("Cinzel", int(size*0.075), 600)
        t2 = "UMBRAFABLE"; bb = d.textbbox((0, 0), t2, font=fw)
        d.text((size/2 - (bb[2]-bb[0])/2, size*0.80), t2, font=fw, fill=EMBER)
    return bg

def pines(w, h, base_y, seed, color, count=60, hmin=0.12, hmax=0.30):
    rng = random.Random(seed)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rectangle([0, base_y, w, h], fill=color)
    for i in range(count):
        x = rng.uniform(-50, w+50); th = rng.uniform(hmin, hmax)*h; tw = th*rng.uniform(0.22, 0.32)
        tiers = 5
        for k in range(tiers):
            top = base_y - th + k*th/tiers*0.9
            wid = tw*(0.35 + 0.65*(k+1)/tiers)
            d.polygon([(x, top), (x-wid/2, top+th/tiers*1.6), (x+wid/2, top+th/tiers*1.6)], fill=color)
        d.rectangle([x-tw*0.04, base_y-th*0.1, x+tw*0.04, base_y+5], fill=color)
    return layer

def banner(w=2560, h=1440, guides=False):
    bg = radial(w, h, w*0.5, h*0.42, w*0.62, (22, 52, 62), VOID, 1.3)
    f = fog(w, h, 11, scale=5, strength=55)
    bg = Image.composite(Image.new("RGB", (w, h), (90, 120, 130)), bg, f)
    # stars
    d = ImageDraw.Draw(bg); rng = random.Random(5)
    for _ in range(500):
        x, y = rng.randrange(w), rng.randrange(int(h*0.6)); b = rng.randint(90, 220)
        d.point((x, y), fill=(b, b, min(255, b+20)))
    # eclipse moon at right of safe area (inside visible TV/desktop area)
    es = 400; ec = eclipse(es)
    bg.paste(ec, ((w-1546)//2+1546-es+30, int(h/2-es/2)), ec)
    # forest layers
    for i, (col, by, seed, hm) in enumerate([((18, 34, 40, 255), h*0.86, 1, 0.26), ((12, 22, 27, 255), h*0.92, 2, 0.20), ((6, 8, 12, 255), h*0.98, 3, 0.16)]):
        layer = pines(w, h, int(by), seed, col, count=90, hmin=hm*0.5, hmax=hm)
        bg.paste(layer, (0, 0), layer)
    # low fog band
    band = fog(w, h, 21, scale=8, strength=70)
    mask = Image.new("L", (w, h), 0); md = ImageDraw.Draw(mask)
    for y in range(int(h*0.7), h):
        md.line([(0, y), (w, y)], fill=int(255*min(1, (y-h*0.7)/(h*0.2))))
    band = ImageChops.multiply(band, mask)
    bg = Image.composite(Image.new("RGB", (w, h), (120, 150, 160)), bg, band)
    d = ImageDraw.Draw(bg)
    # safe area 1546x423 centered
    sx0, sy0 = (w-1546)//2, (h-423)//2
    fw = var_font("Cinzel", 138, 700)
    t = "UMBRAFABLE"; bb = d.textbbox((0, 0), t, font=fw)
    tx = sx0 + 40; ty = sy0 + 70
    glow = Image.new("L", (w, h), 0); ImageDraw.Draw(glow).text((tx, ty), t, font=fw, fill=200)
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    bg = Image.composite(Image.new("RGB", (w, h), EMBER_DEEP), bg, glow)
    d = ImageDraw.Draw(bg)
    d.text((tx, ty), t, font=fw, fill=MOON)
    ft = var_font("Cormorant Garamond", 58, 500)
    d.text((tx+6, ty+185), "Impossible stories. Dark wonders. Twist endings.", font=ft, fill=EMBER)
    fs = var_font("Cinzel", 34, 500)
    d.text((tx+8, ty+262), "NEW STORY EVERY TUESDAY & FRIDAY", font=fs, fill=(170, 190, 198))
    if guides:
        g = ImageDraw.Draw(bg)
        g.rectangle([sx0, sy0, sx0+1546, sy0+423], outline=(255, 60, 60), width=4)
        g.text((sx0+8, sy0+428), "SAFE AREA 1546x423 (all devices)", font=var_font("Inter", 30, 500), fill=(255, 80, 80))
        tx0, ty0 = (w-2560)//2, (h-423)//2
        g.rectangle([(w-2560)//2+2, (h-423)//2, w-2, (h+423)//2], outline=(255, 200, 0), width=3)
        g.text((20, (h+423)//2+8), "Desktop visible band 2560x423", font=var_font("Inter", 30, 500), fill=(255, 200, 0))
        g.rectangle([(w-1855)//2, (h-423)//2, (w+1855)//2, (h+423)//2], outline=(0, 200, 255), width=3)
        g.text(((w-1855)//2+8, (h-423)//2-40), "Tablet 1855x423", font=var_font("Inter", 30, 500), fill=(0, 200, 255))
        g.text((20, 20), "DRAFT — TV shows full 2560x1440", font=var_font("Inter", 40, 600), fill=(255, 255, 255))
    return bg

if __name__ == "__main__":
    lg = logo(800); lg.save(OUT + "avatar_800_DRAFT.png")
    # circle-crop preview (how YouTube shows it)
    m = Image.new("L", (800, 800), 0); ImageDraw.Draw(m).ellipse([0, 0, 799, 799], fill=255)
    prev = Image.new("RGBA", (800, 800), (255, 255, 255, 0)); prev.paste(lg, (0, 0), m); prev.save(OUT + "avatar_800_circle_preview_DRAFT.png")
    li = logo(800, wordmark=False); li.save(OUT + "avatar_800_icon_only_DRAFT.png")
    li.resize((98, 98), Image.LANCZOS).save(OUT + "avatar_98px_preview_DRAFT.png")
    b = banner(); b.save(OUT + "banner_2560x1440_DRAFT.png")
    banner(guides=True).save(OUT + "banner_2560x1440_safe_area_guides_DRAFT.png")
    print("ok")
