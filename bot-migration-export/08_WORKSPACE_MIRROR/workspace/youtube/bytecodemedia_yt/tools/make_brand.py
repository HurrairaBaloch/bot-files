#!/usr/bin/env python3
"""ByteCode Media YouTube brand kit builder (2026-09-27).
Run with: /workspace/.venv-ig/bin/python make_brand.py
Logo = redraw of the @bytecodemedia Instagram profile picture (blue->cyan 'B' monogram + BYTECODE / MEDIA wordmark);
only a 100x100 copy of the original was reachable publicly (_ref/ig_profile_pic_100.jpg).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import io, cairosvg

OUT = Path("/workspace/youtube/bytecodemedia_yt")
FD = Path("/usr/share/fonts/truetype/sand-box/google")
MICHROMA = FD / "Michroma/Michroma-Regular.ttf"
MONT = FD / "Montserrat/Montserrat-VariableFont_wght.ttf"
INTER = FD / "Inter/Inter-VariableFont_opsz,wght.ttf"
MONO = FD / "JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"
ICONS = Path("/workspace/instagram/assets/icons")  # read only

# Brand colours sampled from the IG profile picture
BLUE_DEEP = (0x1B, 0x4F, 0x8F)   # left side of the B
BLUE_MID = (0x0E, 0x86, 0xC0)
CYAN = (0x22, 0xD3, 0xE6)        # right side of the B
NAVY_TEXT = (0x1B, 0x4A, 0x7E)   # BYTECODE wordmark
BG_DARK = (0x0A, 0x12, 0x20)     # dark canvas for banner/thumbnail
BG_DARK2 = (0x0E, 0x1B, 0x30)
WHITE = (245, 248, 255)
MUTED = (0xA9, 0xC3, 0xDB)


def font(path, size, wght=None):
    f = ImageFont.truetype(str(path), size)
    if wght is not None:
        try:
            axes = f.get_variation_axes()
            vals = []
            for a in axes:
                n = a.get("name", b"")
                n = n.decode() if isinstance(n, bytes) else str(n)
                if "eight" in n or n.lower().startswith("wght"):
                    vals.append(wght)
                elif "ptical" in n or n.lower().startswith("opsz"):
                    vals.append(min(max(size, a["minimum"]), a["maximum"]))
                else:
                    vals.append(a.get("default", a["minimum"]))
            f.set_variation_by_axes(vals)
        except Exception:
            pass
    return f


def hgrad(w, h, stops):
    """horizontal gradient image through colour stops [(pos, rgb)...]"""
    g = Image.new("RGB", (w, 1))
    px = g.load()
    for x in range(w):
        t = x / max(1, w - 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]; p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                u = (t - p0) / max(1e-6, p1 - p0)
                px[x, 0] = tuple(int(c0[k] + (c1[k] - c0[k]) * u) for k in range(3))
                break
    return g.resize((w, h))


BRAND_STOPS = [(0, BLUE_DEEP), (0.55, BLUE_MID), (1, CYAN)]


def b_mask(size_h):
    """Mask of the stylised B monogram, height size_h. Built at 4x then downsampled."""
    S = 4
    U = size_h * S / 440.0
    W, H = int(440 * U), int(440 * U)
    m = Image.new("L", (W + 4, H + 4), 0)
    d = ImageDraw.Draw(m)
    def R(x0, y0, x1, y1, r, fill):
        d.rounded_rectangle([x0 * U, y0 * U, x1 * U, y1 * U], radius=r * U, fill=fill,
                            corners=(False, True, True, False))
    t = 72
    R(0, 0, 360, 236, 104, 255)        # upper bowl outer
    R(0, 200, 440, 440, 116, 255)      # lower bowl outer
    R(t, t, 288, 164, 30, 0)           # upper hole
    R(t, 236, 368, 368, 50, 0)         # lower hole
    # "byte" notch: cut through the stem under the top bar + small inset pixel
    d.rectangle([0, 100 * U, t * U, 122 * U], fill=0)   # clean "byte" slit through the stem
    return m.resize((max(1, (W + 4) // S), max(1, (H + 4) // S)), Image.LANCZOS)


def paste_grad(canvas, mask, xy, stops=BRAND_STOPS):
    g = hgrad(mask.size[0], mask.size[1], stops)
    canvas.paste(g, xy, mask)


def text_mask(txt, f, spacing=0, stroke=0):
    """mask for text with optional extra letter spacing (px)."""
    bb = [f.getbbox(ch) for ch in txt]
    widths = [f.getlength(ch) for ch in txt]
    total = int(sum(widths) + spacing * (len(txt) - 1)) + 4 + 2 * stroke
    asc, desc = f.getmetrics()
    m = Image.new("L", (total, asc + desc + 4 + 2 * stroke), 0)
    d = ImageDraw.Draw(m)
    x = 0
    for ch, w in zip(txt, widths):
        d.text((x + stroke, stroke), ch, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
        x += w + spacing
    box = m.getbbox()
    return m.crop(box)


def lockup(width, dark=False):
    """B + BYTECODE + MEDIA lockup, returns RGBA (transparent bg)."""
    fB = font(MICHROMA, 200)
    word = text_mask("BYTECODE", fB, spacing=14, stroke=6)
    scale = width / word.size[0]
    word = word.resize((width, int(word.size[1] * scale)), Image.LANCZOS)
    fM = font(MICHROMA, 200)
    media = text_mask("MEDIA", fM, spacing=150, stroke=3)
    mw = int(width * 0.46)
    media = media.resize((mw, int(media.size[1] * mw / media.size[0])), Image.LANCZOS)
    bh = int(width * 0.44)
    bm = b_mask(bh)
    gap1, gap2 = int(width * 0.075), int(width * 0.05)
    H = bm.size[1] + gap1 + word.size[1] + gap2 + media.size[1]
    im = Image.new("RGBA", (width, H), (0, 0, 0, 0))
    bx = (width - bm.size[0]) // 2
    layer = Image.new("RGB", (width, H), (0, 0, 0))
    alpha = Image.new("L", (width, H), 0)
    # B gradient
    layer.paste(hgrad(bm.size[0], bm.size[1], BRAND_STOPS), (bx, 0), bm); alpha.paste(bm, (bx, 0), bm)
    y = bm.size[1] + gap1
    wc = WHITE if dark else NAVY_TEXT
    layer.paste(Image.new("RGB", word.size, wc), (0, y), word); alpha.paste(word, (0, y), word)
    y += word.size[1] + gap2
    mx = (width - mw) // 2
    layer.paste(hgrad(mw, media.size[1], [(0, (0x2A, 0x7F, 0xB0)), (1, CYAN)]), (mx, y), media)
    alpha.paste(media, (mx, y), media)
    im = layer.convert("RGBA"); im.putalpha(alpha)
    return im


def svg_icon(name, size, color_hex=None):
    raw = (ICONS / name).read_text()
    if color_hex:
        import re
        raw = re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="#{color_hex}"', raw, count=1)
    png = cairosvg.svg2png(bytestring=raw.encode(), output_width=size, output_height=size)
    return Image.open(io.BytesIO(png)).convert("RGBA")


# ---------------------------------------------------------------- avatar
def make_avatar():
    S = 800
    im = Image.new("RGB", (S, S), (255, 255, 255))
    lk = lockup(500)
    im.paste(lk, ((S - lk.size[0]) // 2, (S - lk.size[1]) // 2 + 6), lk)
    im.save(OUT / "avatar_800.png")
    # icon-only alternative (reads better at 48-98 px)
    ic = Image.new("RGB", (S, S), (255, 255, 255))
    bm = b_mask(400)
    paste_grad(ic, bm, ((S - bm.size[0]) // 2 + 6, (S - bm.size[1]) // 2))
    ic.save(OUT / "avatar_800_icon_only_ALT.png")
    # circle-crop preview (what YouTube shows) at 800 + small sizes
    prev = Image.new("RGB", (1500, 860), (24, 24, 24))
    d = ImageDraw.Draw(prev)
    fl = font(INTER, 26, 600)
    for i, (src, label) in enumerate([(im, "avatar_800.png (full lockup)"), (ic, "icon-only ALT")]):
        c = src.resize((560, 560), Image.LANCZOS)
        mk = Image.new("L", (560, 560), 0); ImageDraw.Draw(mk).ellipse([0, 0, 559, 559], fill=255)
        x = 60 + i * 720
        prev.paste(c, (x, 60), mk)
        d.text((x, 640), label, font=fl, fill=(230, 230, 230))
        for j, sz in enumerate([98, 48]):
            s = src.resize((sz, sz), Image.LANCZOS)
            m2 = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m2).ellipse([0, 0, sz - 1, sz - 1], fill=255)
            xx = x + j * 140
            prev.paste(s, (xx, 700), m2)
            d.text((xx, 810), f"{sz}px", font=font(INTER, 20, 500), fill=(170, 170, 170))
    prev.save(OUT / "avatar_circle_preview.png")


# ---------------------------------------------------------------- shared dark background
def dark_bg(W, H, seed=7, code_alpha=34):
    import random
    random.seed(seed)
    bg = Image.new("RGB", (W, H), BG_DARK)
    # vertical gradient
    top = Image.new("RGB", (W, H), BG_DARK2)
    vm = Image.linear_gradient("L").resize((W, H)).point(lambda v: 255 - v)
    bg = Image.composite(top, bg, vm)
    # soft brand glow blobs
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W * 0.18, H * 0.05, W * 0.62, H * 0.95], fill=(14, 70, 140))
    gd.ellipse([W * 0.50, H * 0.15, W * 0.88, H * 0.85], fill=(10, 120, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(W // 9))
    bg = ImageChops.add(bg, glow.point(lambda v: int(v * 0.55)))
    # faint grid
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    step = max(40, W // 40)
    for x in range(0, W, step):
        od.line([(x, 0), (x, H)], fill=(120, 180, 230, 12), width=1)
    for y in range(0, H, step):
        od.line([(0, y), (W, y)], fill=(120, 180, 230, 12), width=1)
    bg = Image.alpha_composite(bg.convert("RGBA"), ov)
    return bg


CODE_LINES = [
    "const cache = new Map();", "await Promise.all(tasks)", "SELECT * FROM users WHERE id = $1;",
    "def retry(fn, n=3):", "docker compose up -d", "git rebase -i HEAD~3", "kubectl get pods",
    "public record User(String id) {}", "fn main() { println!(\"hi\"); }", "curl -X POST /api/v1/orders",
    "if (bucket.tokens > 0) allow();", "model = \"gpt\" | \"claude\" | \"grok\"", "O(log n)",
    "HTTP/1.1 429 Too Many Requests", "redis.set(key, val, EX=60)", "@Transactional", "npm run build",
    "func handler(w http.ResponseWriter)", "SELECT COUNT(*) ...", "import asyncio",
]


def code_rain(im, box_exclude, alpha=40, size=26, seed=3):
    import random
    random.seed(seed)
    W, H = im.size
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    f = font(MONO, size, 500)
    y = 30
    while y < H:
        x = random.randint(-200, 60)
        while x < W:
            t = random.choice(CODE_LINES)
            w = f.getlength(t)
            ex0, ey0, ex1, ey1 = box_exclude
            if not (x + w > ex0 and x < ex1 and y + size > ey0 and y < ey1):
                col = random.choice([(90, 170, 230), (60, 200, 220), (140, 160, 190)])
                od.text((x, y), t, font=f, fill=col + (alpha,))
            x += int(w) + random.randint(80, 220)
        y += int(size * 2.3)
    im.alpha_composite(ov)
    return im


# ---------------------------------------------------------------- banner
SAFE = (507, 508, 2053, 931)  # 1546x423 centred in 2560x1440


def make_banner():
    W, H = 2560, 1440
    im = dark_bg(W, H)
    x0, y0, x1, y1 = SAFE
    code_rain(im, (x0 - 60, y0 - 40, x1 + 60, y1 + 40), alpha=38, size=28)
    d = ImageDraw.Draw(im)
    # content block: B monogram + text, centred as a group inside the safe area
    bm = b_mask(250)
    fT = font(MONT, 128, 800)
    fS = font(INTER, 44, 600)
    fC = font(MONO, 30, 600)
    t1, t2 = "ByteCode", " Media"
    w1, w2 = fT.getlength(t1), fT.getlength(t2)
    tag = "Backend · AI · System Design, explained simply"
    chips = ["coding tips", "dev tools", "AI for devs", "system design"]
    chip_w = [fC.getlength(c) + 56 for c in chips]
    chips_total = sum(chip_w) + 22 * (len(chips) - 1)
    text_w = max(w1 + w2, fS.getlength(tag), chips_total)
    gap = 70
    group_w = bm.size[0] + gap + text_w
    gx = int(x0 + (x1 - x0 - group_w) / 2)
    # vertical: title 128 + 26 + tag 44 + 38 + chips 58
    asc, desc = fT.getmetrics()
    block_h = 150 + 24 + 54 + 40 + 58
    ty = int(y0 + (y1 - y0 - block_h) / 2)
    by = int(y0 + (y1 - y0 - bm.size[1]) / 2)
    # glow behind B
    gl = Image.new("L", im.size, 0)
    gl.paste(bm, (gx, by))
    gl = gl.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.6))
    im.paste(Image.new("RGBA", im.size, (30, 170, 230, 255)), (0, 0), gl)
    tmp = im.convert("RGB"); paste_grad(tmp, bm, (gx, by)); im = tmp.convert("RGBA"); d = ImageDraw.Draw(im)
    tx = gx + bm.size[0] + gap
    # title: ByteCode white + Media gradient
    top_off = fT.getbbox("B")[1]
    d.text((tx, ty - top_off), t1, font=fT, fill=WHITE)
    mm = Image.new("L", im.size, 0)
    ImageDraw.Draw(mm).text((tx + w1, ty - top_off), t2, font=fT, fill=255)
    g = Image.new("RGB", im.size, CYAN)
    gg = hgrad(int(w2) + 10, H, [(0, (0x38, 0xA8, 0xF0)), (1, CYAN)])
    g.paste(gg, (int(tx + w1), 0))
    tmp = im.convert("RGB"); tmp.paste(g, (0, 0), mm); im = tmp.convert("RGBA"); d = ImageDraw.Draw(im)
    cap_h = fT.getbbox("B")[3] - top_off
    y = ty + cap_h + 34
    d.text((tx, y - fS.getbbox("B")[1]), tag, font=fS, fill=MUTED)
    y += 54 + 36
    cx = tx
    for c, cw in zip(chips, chip_w):
        d.rounded_rectangle([cx, y, cx + cw, y + 58], radius=29, fill=(16, 38, 64), outline=(40, 150, 210), width=2)
        tb = fC.getbbox(c)
        d.text((cx + 28, y + (58 - (tb[3] - tb[1])) / 2 - tb[1]), c, font=fC, fill=(170, 225, 245))
        cx += cw + 22
    im = im.convert("RGB")
    im.save(OUT / "banner_2560x1440.png")
    # content bbox check
    return im, (gx, min(ty, by), gx + group_w, max(y + 58, by + bm.size[1]))


def make_guides(banner):
    im = banner.convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    f = font(INTER, 34, 700)
    zones = [
        ((0, 0, 2559, 1439), (255, 80, 80), "TV: full 2560x1440"),
        ((0, 508, 2559, 931), (255, 200, 60), "Desktop max: 2560x423"),
        ((352, 508, 2207, 931), (120, 220, 120), "Tablet: 1855x423"),
        ((507, 508, 2053, 931), (80, 200, 255), "SAFE AREA (all devices): 1546x423"),
    ]
    # dim outside safe
    dim = Image.new("RGBA", im.size, (0, 0, 0, 120))
    hole = Image.new("L", im.size, 255); ImageDraw.Draw(hole).rectangle(zones[3][0], fill=0)
    ov.paste(dim, (0, 0), hole)
    for i, (box, col, lab) in enumerate(zones):
        d.rectangle(box, outline=col + (255,), width=6)
        ty = box[1] + 14 if i != 3 else box[3] + 14
        tx = box[0] + 20
        if i == 1: ty = box[1] - 50
        if i == 2: tx, ty = box[2] - f.getlength(lab) - 20, box[3] + 14
        d.text((tx, ty), lab, font=f, fill=col + (255,))
    Image.alpha_composite(im, ov).convert("RGB").save(OUT / "banner_safe_area_guide.png")


# ---------------------------------------------------------------- thumbnail template
def make_thumb():
    W, H = 1280, 720
    im = dark_bg(W, H, seed=11)
    code_rain(im, (0, 0, 780, 490), alpha=16, size=18, seed=5)
    d = ImageDraw.Draw(im)
    # left accent bar
    bar = hgrad(14, H, [(0, BLUE_MID), (1, CYAN)])
    im.paste(bar.convert("RGBA"), (0, 0))
    # brand mark top-left
    bm = b_mask(56)
    tmp = im.convert("RGB"); paste_grad(tmp, bm, (60, 48)); im = tmp.convert("RGBA"); d = ImageDraw.Draw(im)
    fb = font(MONT, 30, 800)
    d.text((60 + bm.size[0] + 16, 48 + (56 - 30) // 2 - fb.getbbox("B")[1] + 2), "ByteCode Media", font=fb, fill=WHITE)
    # chip
    fc = font(MONO, 26, 700)
    chip = "TUTORIAL · 12 MIN"
    cw = fc.getlength(chip) + 40
    d.rounded_rectangle([60, 150, 60 + cw, 150 + 50], radius=10, fill=CYAN)
    d.text((80, 150 + (50 - 26) // 2 - fc.getbbox("T")[1] + 1), chip, font=fc, fill=BG_DARK)
    # headline (sample topic)
    fh = font(MONT, 104, 900)
    lines = [("REDIS", WHITE), ("CACHING", CYAN)]
    y = 236
    for txt, col in lines:
        off = fh.getbbox(txt)[1]
        # soft shadow
        sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).text((64, y - off + 6), txt, font=fh, fill=200)
        sh = sh.filter(ImageFilter.GaussianBlur(8))
        im.paste(Image.new("RGBA", im.size, (0, 0, 0, 255)), (0, 0), sh)
        d = ImageDraw.Draw(im)
        d.text((60, y - off), txt, font=fh, fill=col)
        y += (fh.getbbox(txt)[3] - off) + 26
    fs = font(INTER, 40, 700)
    d.text((62, y + 14 - fs.getbbox("C")[1]), "Cache-aside, done right", font=fs, fill=MUTED)
    # icon card right
    cx0, cy0, cx1, cy1 = 790, 170, 1180, 560
    gl = Image.new("L", im.size, 0); ImageDraw.Draw(gl).rounded_rectangle([cx0, cy0, cx1, cy1], radius=40, fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.55))
    im.paste(Image.new("RGBA", im.size, (30, 170, 230, 255)), (0, 0), gl)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=40, fill=(14, 28, 48), outline=CYAN, width=4)
    ic = svg_icon("redis.svg", 230)
    im.alpha_composite(ic, ((cx0 + cx1 - 230) // 2, (cy0 + cy1 - 230) // 2))
    im.convert("RGB").save(OUT / "thumbnail_template_1280x720.png")


if __name__ == "__main__":
    make_avatar()
    b, box = make_banner()
    print("banner content bbox", box, "safe", SAFE,
          "inside:", box[0] >= SAFE[0] and box[1] >= SAFE[1] and box[2] <= SAFE[2] and box[3] <= SAFE[3])
    make_guides(b)
    make_thumb()
    print("done")
