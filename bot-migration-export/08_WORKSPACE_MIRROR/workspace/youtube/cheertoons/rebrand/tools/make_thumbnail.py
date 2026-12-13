"""Umbrafable thumbnail template (DRAFT). 1280x720.
Usage: python make_thumbnail.py <keyframe.png> "LINE ONE" "LINE TWO" out.png [--accent ember|spectral]
Rules: 2-4 words, one hero subject (face/creature) on RIGHT 60%, text LEFT, eclipse bug top-left,
bottom-right kept clear (YouTube timestamp). Text: Anton (OFL), white + ember/spectral keyword."""
import sys, glob
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import numpy as np
G = "/usr/share/fonts/truetype/sand-box/google/"
def F(fam, size):
    return ImageFont.truetype(sorted(glob.glob(G+fam+"/*.ttf"))[0], size)
ACC = {"ember": (255, 176, 60), "spectral": (110, 225, 235)}
def make(src, l1, l2, out, accent="ember"):
    W, H = 1280, 720
    im = Image.open(src).convert("RGB")
    # cover-fit, push subject to the right
    s = max(W/im.width, H/im.height); im = im.resize((int(im.width*s)+1, int(im.height*s)+1), Image.LANCZOS)
    x0 = max(0, im.width - W) ; im = im.crop((x0, (im.height-H)//2, x0+W, (im.height-H)//2+H))
    im = ImageEnhance.Contrast(im).enhance(1.25); im = ImageEnhance.Color(im).enhance(1.15)
    # left-side darkening gradient for text legibility + vignette
    a = np.array(im).astype(float)
    xs = np.linspace(0, 1, W)[None, :, None]
    left = np.clip(1.0 - (0.78*(1 - xs/0.62)), 0.22, 1.0)
    yy, xx = np.mgrid[0:H, 0:W]; v = 1 - 0.45*(((xx-W*0.62)/(W*0.75))**2 + ((yy-H/2)/(H*0.8))**2)
    a = a*left*np.clip(v, 0.35, 1)[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    acc = ACC.get(accent, ACC["ember"])
    def block(text, y, size, fill):
        f = F("Anton", size)
        while d.textlength(text, font=f) > W*0.52 and size > 60:
            size -= 6; f = F("Anton", size)
        sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).text((56, y), text, font=f, fill=255, stroke_width=10, stroke_fill=255)
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh)
        ImageDraw.Draw(im).text((56, y), text, font=f, fill=fill, stroke_width=5, stroke_fill=(10, 10, 14))
        return y + int(size*1.12)
    y = block(l1.upper(), 190, 150, (245, 245, 245))
    block(l2.upper(), y, 150, acc)
    # brand bug: small eclipse top-left
    bug = Image.new("RGBA", (70, 70), (0, 0, 0, 0)); bd = ImageDraw.Draw(bug)
    for i in range(10, 0, -1):
        bd.ellipse([35-22-i, 35-22-i, 35+22+i, 35+22+i], fill=acc+(int(20*(1-i/10))+10,))
    bd.ellipse([13, 13, 57, 57], fill=(8, 10, 15, 255), outline=acc+(255,), width=2)
    im.paste(bug, (40, 36), bug)
    im.save(out); return out
if __name__ == "__main__":
    args = sys.argv[1:]; acc = "ember"
    if "--accent" in args:
        i = args.index("--accent"); acc = args[i+1]; args = args[:i]+args[i+2:]
    print(make(args[0], args[1], args[2], args[3], acc))
