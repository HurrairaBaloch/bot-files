"""Logos (Simple Icons, CC0, cached in assets/logos) and flat generic icons drawn with Pillow."""
from __future__ import annotations

import math
import urllib.request
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw

from theme import TECH, V5

LOGO_DIR = V5 / "assets" / "logos"
SI_URL = "https://cdn.jsdelivr.net/npm/simple-icons@16/icons/{slug}.svg"


def logo_svg(slug: str) -> Path:
    LOGO_DIR.mkdir(parents=True, exist_ok=True)
    p = LOGO_DIR / f"{slug}.svg"
    if not p.exists() or p.stat().st_size < 100:
        req = urllib.request.Request(SI_URL.format(slug=slug), headers={"User-Agent": "bcm-v5"})
        p.write_bytes(urllib.request.urlopen(req, timeout=30).read())
    return p


@lru_cache(maxsize=64)
def logo_png(tech: str, size: int) -> Image.Image:
    """Brand-coloured logo, RGBA, size x size (transparent bg)."""
    slug, _, hexc, _, _ = TECH[tech]
    cache = LOGO_DIR / f"{slug}_{size}.png"
    if not cache.exists():
        import resvg_py
        svg = logo_svg(slug).read_text()
        col = hexc if tech not in ("javascript",) else "#1A1A1A"  # JS yellow square needs dark glyph on white plate
        if tech == "javascript":
            svg = svg.replace("<path ", '<path fill="#F7DF1E" ', 1)
        else:
            svg = svg.replace("<path ", f'<path fill="{col}" ', 1)
        cache.write_bytes(bytes(resvg_py.svg_to_bytes(svg_string=svg, width=size, height=size)))
    return Image.open(cache).convert("RGBA")


@lru_cache(maxsize=64)
def logo_plate(tech: str, size: int, radius_frac: float = 0.24) -> Image.Image:
    """Official logo on a rounded white plate (RGBA)."""
    s4 = size * 2
    im = Image.new("RGBA", (s4, s4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, s4 - 1, s4 - 1), int(s4 * radius_frac), fill=(255, 255, 255, 255))
    lg = logo_png(tech, int(s4 * 0.66))
    im.alpha_composite(lg, ((s4 - lg.width) // 2, (s4 - lg.height) // 2))
    return im.resize((size, size), Image.LANCZOS)


GENERIC = ["database", "server", "cloud", "container", "browser", "user", "lock", "gear", "api", "queue", "cache",
           "terminal", "git", "network", "shield", "globe", "file", "code", "check", "cross", "loop", "page"]


def _icon_glyph(name: str, S: int, col=(255, 255, 255, 255)) -> Image.Image:
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    w = max(4, S // 14)
    c = S / 2
    if name == "database":
        x0, x1, h = S * .22, S * .78, S * .13
        for k in range(3):
            y = S * .22 + k * S * .19
            d.rounded_rectangle((x0, y, x1, y + S * .2), int(S * .06), outline=col, width=w)
        d.ellipse((x0, S * .15, x1, S * .15 + 2 * h), fill=col)
    elif name == "server":
        for k in range(3):
            y = S * .18 + k * S * .23
            d.rounded_rectangle((S * .18, y, S * .82, y + S * .18), int(S * .04), outline=col, width=w)
            d.ellipse((S * .66, y + S * .06, S * .72, y + S * .12), fill=col)
    elif name == "cloud":
        d.ellipse((S * .18, S * .42, S * .48, S * .72), fill=col)
        d.ellipse((S * .32, S * .26, S * .68, S * .62), fill=col)
        d.ellipse((S * .52, S * .40, S * .84, S * .72), fill=col)
        d.rectangle((S * .33, S * .55, S * .68, S * .72), fill=col)
    elif name == "container":
        d.rounded_rectangle((S * .16, S * .3, S * .84, S * .76), int(S * .04), outline=col, width=w)
        for k in range(4):
            x = S * .28 + k * S * .14
            d.line((x, S * .38, x, S * .68), fill=col, width=w)
    elif name in ("browser", "page"):
        d.rounded_rectangle((S * .14, S * .2, S * .86, S * .8), int(S * .06), outline=col, width=w)
        d.line((S * .14, S * .34, S * .86, S * .34), fill=col, width=w)
        for k in range(3):
            d.ellipse((S * (.2 + k * .07), S * .25, S * (.24 + k * .07), S * .29), fill=col)
        if name == "page":
            for k in range(3):
                d.line((S * .26, S * (.46 + k * .1), S * (.74 - k * .1), S * (.46 + k * .1)), fill=col, width=w)
    elif name == "user":
        d.ellipse((S * .36, S * .16, S * .64, S * .44), fill=col)
        d.pieslice((S * .2, S * .5, S * .8, S * 1.06), 180, 360, fill=col)
    elif name == "lock":
        d.arc((S * .32, S * .14, S * .68, S * .54), 180, 360, fill=col, width=w + 2)
        d.line((S * .32, S * .34, S * .32, S * .46), fill=col, width=w + 2)
        d.line((S * .68, S * .34, S * .68, S * .46), fill=col, width=w + 2)
        d.rounded_rectangle((S * .24, S * .44, S * .76, S * .84), int(S * .06), fill=col)
    elif name == "gear":
        for k in range(8):
            a = k * math.pi / 4
            d.line((c, c, c + math.cos(a) * S * .36, c + math.sin(a) * S * .36), fill=col, width=int(S * .12))
        d.ellipse((S * .24, S * .24, S * .76, S * .76), fill=col)
        d.ellipse((S * .39, S * .39, S * .61, S * .61), fill=(0, 0, 0, 0))
    elif name == "api":
        from theme import font
        f = font(("JetBrains Mono", 800), int(S * .5))
        d.text((c, c), "{ }", font=f, fill=col, anchor="mm")
    elif name == "code":
        from theme import font
        f = font(("JetBrains Mono", 800), int(S * .42))
        d.text((c, c), "</>", font=f, fill=col, anchor="mm")
    elif name == "queue":
        for k in range(4):
            x = S * .14 + k * S * .19
            d.rounded_rectangle((x, S * .36, x + S * .14, S * .64), int(S * .03), fill=col)
        d.polygon([(S * .9, c), (S * .82, S * .42), (S * .82, S * .58)], fill=col)
    elif name == "cache":
        d.polygon([(S * .56, S * .1), (S * .24, S * .56), (S * .48, S * .56), (S * .42, S * .9), (S * .76, S * .42),
                   (S * .52, S * .42)], fill=col)
    elif name == "terminal":
        d.rounded_rectangle((S * .12, S * .2, S * .88, S * .8), int(S * .06), outline=col, width=w)
        d.line((S * .26, S * .4, S * .4, S * .5, S * .26, S * .6), fill=col, width=w)
        d.line((S * .46, S * .62, S * .66, S * .62), fill=col, width=w)
    elif name == "git":
        d.line((S * .32, S * .2, S * .32, S * .8), fill=col, width=w)
        d.line((S * .32, S * .62, S * .68, S * .38), fill=col, width=w)
        for (x, y) in ((.32, .2), (.32, .8), (.68, .34)):
            d.ellipse((S * (x - .08), S * (y - .08), S * (x + .08), S * (y + .08)), fill=col)
    elif name == "network":
        pts = [(c, S * .2), (S * .22, S * .72), (S * .78, S * .72), (c, c)]
        for a in pts[:3]:
            d.line((a, pts[3]), fill=col, width=w)
        for (x, y) in pts:
            d.ellipse((x - S * .09, y - S * .09, x + S * .09, y + S * .09), fill=col)
    elif name == "shield":
        d.polygon([(c, S * .12), (S * .8, S * .26), (S * .74, S * .62), (c, S * .88), (S * .26, S * .62),
                   (S * .2, S * .26)], fill=col)
    elif name == "globe":
        d.ellipse((S * .16, S * .16, S * .84, S * .84), outline=col, width=w)
        d.ellipse((S * .36, S * .16, S * .64, S * .84), outline=col, width=w)
        d.line((S * .16, c, S * .84, c), fill=col, width=w)
    elif name == "file":
        d.polygon([(S * .26, S * .12), (S * .6, S * .12), (S * .76, S * .28), (S * .76, S * .88), (S * .26, S * .88)],
                  outline=col, width=w)
        for k in range(3):
            d.line((S * .34, S * (.46 + k * .12), S * .68, S * (.46 + k * .12)), fill=col, width=w)
    elif name == "check":
        d.line((S * .2, S * .52, S * .42, S * .74, S * .82, S * .28), fill=col, width=int(S * .12), joint="curve")
    elif name == "cross":
        d.line((S * .24, S * .24, S * .76, S * .76), fill=col, width=int(S * .12))
        d.line((S * .76, S * .24, S * .24, S * .76), fill=col, width=int(S * .12))
    elif name == "loop":
        d.arc((S * .18, S * .18, S * .82, S * .82), 30, 320, fill=col, width=int(S * .1))
        d.polygon([(S * .86, S * .3), (S * .62, S * .3), (S * .8, S * .5)], fill=col)
    else:
        d.ellipse((S * .3, S * .3, S * .7, S * .7), fill=col)
    return im


@lru_cache(maxsize=128)
def icon_plate(name: str, size: int, color: tuple) -> Image.Image:
    """Flat white glyph on a coloured rounded plate (RGBA)."""
    S = size * 3
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, S - 1, S - 1), int(S * .24), fill=tuple(color) + (255,))
    g = _icon_glyph(name if name in GENERIC else "dot", int(S * .72))
    im.alpha_composite(g, ((S - g.width) // 2, (S - g.height) // 2))
    return im.resize((size, size), Image.LANCZOS)


def plate_for(key: str, size: int, color: tuple) -> Image.Image:
    """key = tech id (logo) or generic icon name."""
    from theme import norm_tech
    t = norm_tech(key) if key else None
    if t:
        return logo_plate(t, size)
    return icon_plate(key or "dot", size, tuple(color))
