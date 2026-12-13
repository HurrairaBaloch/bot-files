#!/usr/bin/env python3
"""Instagram Reel covers — dynamic theme BG + accent + REAL downloaded SVGs (never hand-drawn).

Backgrounds rotate via palettes.pick_next_theme — never hardcode navy for every Reel.
"""
from __future__ import annotations

import urllib.request
from pathlib import Path
from typing import Any, Optional

import cairosvg
from PIL import Image, ImageDraw, ImageFont

from palettes import get_theme, pick_next_theme, theme_constants

W, H = 1080, 1920
# Defaults only — make_cover overrides from the active theme
BG = (0x0B, 0x12, 0x20)
CYAN = (0x22, 0xD3, 0xEE)
WHITE = (245, 248, 255)
MUTED = (140, 160, 180)
DIM = (90, 110, 130)
CARD = (14, 22, 38)

SAFE_TOP = 320        # cover CARD geometry (decorative box); text safety is enforced by the crop check below
SAFE_BOTTOM = 420
SAFE_X = 80

# Safe zone (user, 2026-09-26, top heading was cut off): cover TEXT must survive the feed/grid crops with margin.
# IG/FB feed preview crops a 9:16 cover to 4:5 (1080x1350 centred -> y 285..1635); the profile grid shows 3:4
# (1080x1440 centred -> y 240..1680). Every text bbox must sit inside BOTH crops with COVER_MARGIN, and inside
# COVER_SIDE from the left/right edges. make_cover raises CoverSafeZoneError otherwise (build fails).
CROP_4X5 = (0, (H - 1350) // 2, W, (H + 1350) // 2)     # (0, 285, 1080, 1635)
CROP_3X4 = (0, (H - 1440) // 2, W, (H + 1440) // 2)     # (0, 240, 1080, 1680)
COVER_MARGIN = 60
COVER_SIDE = 70
LAST_COVER_CHECK: dict = {}


class CoverSafeZoneError(RuntimeError):
    pass


def cover_zone_check(boxes):
    """boxes = [(label, (x0,y0,x1,y1))]. Returns a report dict; result PASS if every box is inside both crops."""
    fails = []
    for name, crop in (("4:5", CROP_4X5), ("3:4", CROP_3X4)):
        lo_x, lo_y = crop[0] + COVER_SIDE, crop[1] + COVER_MARGIN
        hi_x, hi_y = crop[2] - COVER_SIDE, crop[3] - COVER_MARGIN
        for label, (x0, y0, x1, y1) in boxes:
            if x0 < lo_x or y0 < lo_y or x1 > hi_x or y1 > hi_y:
                fails.append({"crop": name, "label": label, "bbox": [x0, y0, x1, y1], "allowed": [lo_x, lo_y, hi_x, hi_y]})
    ys0 = [b[1][1] for b in boxes] or [None]
    ys1 = [b[1][3] for b in boxes] or [None]
    return {"crop_4x5": [CROP_4X5[1], CROP_4X5[3]], "crop_3x4": [CROP_3X4[1], CROP_3X4[3]], "margin": COVER_MARGIN,
            "side": COVER_SIDE, "text_top": min(ys0) if boxes else None, "text_bottom": max(ys1) if boxes else None,
            "boxes": [{"label": l, "bbox": list(b)} for l, b in boxes], "fails": fails,
            "result": "PASS" if boxes and not fails else "FAIL"}

ICON_DIR = Path("/workspace/instagram/assets/icons")
ICON_DIR.mkdir(parents=True, exist_ok=True)

# Fonts: the Reel's topic-matched pair from pipeline/fonts.py (user rule 2026-09-25: font per video).
# build_reel_v2 passes font_pair= so the cover uses the SAME fonts as the video frames.
from fonts import get_pair, load_font  # noqa: E402
DEFAULT_PAIR = "montserrat_backend"      # only when a caller passes no font_pair (old callers)
_ACTIVE = {"pair": get_pair(DEFAULT_PAIR)}

# topic_key -> (simpleicons slug, hex accent without #)
TOPIC_ICONS: dict[str, tuple[str, str]] = {
    "docker": ("docker", "2496ED"),
    "redis": ("redis", "DC382D"),
    "postgres": ("postgresql", "4169E1"),
    "postgresql": ("postgresql", "4169E1"),
    "k8s": ("kubernetes", "326CE5"),
    "kubernetes": ("kubernetes", "326CE5"),
    "nginx": ("nginx", "009639"),
    "nodejs": ("nodedotjs", "5FA04E"),
    "node": ("nodedotjs", "5FA04E"),
    "python": ("python", "3776AB"),
    "go": ("go", "00ADD8"),
    "rust": ("rust", "CE422B"),
    "aws": ("amazonaws", "FF9900"),
    "github": ("github", "FFFFFF"),
    "linux": ("linux", "FCC624"),
    "jwt": ("jsonwebtokens", "22D3EE"),  # may 404 — fallback handled
    "graphql": ("graphql", "E10098"),
    "mongodb": ("mongodb", "47A248"),
    "mysql": ("mysql", "4479A1"),
    "react": ("react", "61DAFB"),
    "typescript": ("typescript", "3178C6"),
    "javascript": ("javascript", "F7DF1E"),
    "js": ("javascript", "F7DF1E"),
    "java": ("openjdk", "ED8B00"),
    "openjdk": ("openjdk", "ED8B00"),
    "hashmap": ("openjdk", "ED8B00"),
    "openai": ("openai", "FFFFFF"),
    "anthropic": ("anthropic", "D4A27F"),
    "kafka": ("apachekafka", "231F20"),
    "apachekafka": ("apachekafka", "231F20"),
    "rabbitmq": ("rabbitmq", "FF6600"),
}

# topics without a reliable brand SVG — use Lucide-style from simpleicons alternatives
# or a generic lucide icon downloaded from unpkg
LUCIDE_FALLBACK: dict[str, str] = {
    "jwt": "key-round",
    "mcp": "plug",
    "llm": "brain",
    "api": "unplug",
    "rag": "library",
    "agent": "bot",
    "webhook": "webhook",
    "webhooks": "webhook",
    "cap": "network",
    "captheorem": "network",
    "network": "network",
    "server": "server",
    "distributed": "git-branch",
    "queue": "inbox",
    "queues": "inbox",
    "messagequeue": "inbox",
    "messagequeues": "inbox",
    "jev": "split",
    "decision": "split",
    # 2026-10-18 prebuild: topic-matched generic icons (no brand logos)
    "settimeout": "timer",
    "timer": "timer",
    "eventloop": "timer",
    "patch": "file-pen-line",
    "put": "file-pen-line",
    # 2026-10-19 prebuild: redirect topic icon (generic Lucide, no brand)
    "redirect": "corner-up-right",
    "redirects": "corner-up-right",
    # 2026-10-20 prebuild: topic-matched generic icons (no brand logos)
    "copy": "copy",
    "listcopy": "copy",
    "loop": "repeat",
    "forloop": "repeat",
    "var": "repeat",
    "count": "database",
}

# CD fix 2026-10-16: brand logos / mascots never go on covers -> generic Lucide topic icon instead
LOGO_LIKE: dict[str, str] = {k: "__db" for k in ("postgres", "postgresql", "mysql", "mongodb", "sqlite", "sql", "redis",
                                                 "database", "db", "sqlserver", "mariadb")}
LOGO_LIKE.update({"docker": "__container", "go": "__code", "linux": "__terminal", "rust": "__code", "java": "__code",
                  "openjdk": "__code", "hashmap": "__code", "python": "__code", "kafka": "inbox", "apachekafka": "inbox",
                  "rabbitmq": "inbox", "k8s": "network", "kubernetes": "network", "github": "__code"})
LUCIDE_FALLBACK.update({"__db": "database", "__container": "container", "__code": "code-xml", "__terminal": "terminal"})

SUBLINES = {
    "docker": "Image -> Container",
    "redis": "Cache · Speed",
    "jwt": "Access vs Refresh",
    "mcp": "Tools for Agents",
    "llm": "Large Language Models",
    "api": "Request -> Response",
    "postgres": "Relational Data",
    "k8s": "Orchestration",
    "rag": "Retrieve -> Generate",
    "agent": "Plan · Act · Observe",
    "kafka": "Kafka · RabbitMQ",
    "rabbitmq": "Kafka · RabbitMQ",
    "queue": "Producers · Consumers",
    "cap": "Consistency · Availability",
    "captheorem": "Consistency · Availability",
    "network": "Nodes · Partitions",
}


def _hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _font(size: int, weight: int = 800) -> ImageFont.FreeTypeFont:
    try:
        return load_font(_ACTIVE["pair"], size, weight)
    except Exception:
        return ImageFont.load_default()


def _ts(draw: ImageDraw.ImageDraw, text: str, f) -> tuple[int, int]:
    bb = draw.textbbox((0, 0), text, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def _rr(draw, xy, r, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def _download(url: str, dest: Path) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "bytecodemedia-thumb/1.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
        if not data or len(data) < 40:
            return False
        dest.write_bytes(data)
        return True
    except Exception as e:
        print(f"download failed {url}: {e}")
        return False


def fetch_topic_svg(topic_key: str) -> tuple[Path, str]:
    """Download real SVG for topic. Returns (svg_path, accent_hex). Never draws icons."""
    key = topic_key.lower().strip()
    if key in LOGO_LIKE:          # CD fix 2026-10-16: no mascot/brand logos (e.g. PostgreSQL elephant) on covers
        key = LOGO_LIKE[key]
    ICON_DIR.mkdir(parents=True, exist_ok=True)

    if key in TOPIC_ICONS:
        slug, accent = TOPIC_ICONS[key]
        dest = ICON_DIR / f"{slug}.svg"
        # Simple Icons CDN with brand color baked in
        urls = [
            f"https://cdn.simpleicons.org/{slug}/{accent}",
            f"https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/{slug}.svg",
        ]
        if dest.exists() and dest.stat().st_size > 40:
            return dest, accent
        for url in urls:
            if _download(url, dest):
                return dest, accent

    # Lucide fallback for abstract topics
    lucide = LUCIDE_FALLBACK.get(key, "box")
    accent = "22D3EE"
    dest = ICON_DIR / f"lucide-{lucide}.svg"
    if not (dest.exists() and dest.stat().st_size > 40):
        url = f"https://unpkg.com/lucide-static@0.460.0/icons/{lucide}.svg"
        if not _download(url, dest):
            raise RuntimeError(f"Could not download SVG for topic={key}")
    return dest, accent


def svg_to_png(svg_path: Path, size: int, accent_hex: str) -> Image.Image:
    """Rasterize SVG to RGBA PNG at size. Tints Lucide strokes to accent if needed."""
    raw = svg_path.read_text(encoding="utf-8", errors="ignore")
    # Lucide SVGs use currentColor / stroke — force accent fill/stroke for visibility
    if "lucide" in svg_path.name or "currentColor" in raw:
        hexcol = f"#{accent_hex.lstrip('#')}"
        raw = raw.replace("currentColor", hexcol)
        if "stroke=" not in raw and "fill=" not in raw:
            raw = raw.replace("<svg", f'<svg fill="{hexcol}" stroke="{hexcol}"', 1)
        # write temp tinted
        tinted = svg_path.with_suffix(".tinted.svg")
        tinted.write_text(raw, encoding="utf-8")
        svg_use = tinted
    else:
        svg_use = svg_path

    png_bytes = cairosvg.svg2png(url=str(svg_use), output_width=size, output_height=size)
    from io import BytesIO
    im = Image.open(BytesIO(png_bytes)).convert("RGBA")
    return im


def make_cover(
    title: str,
    topic_key: str,
    out_path: str | Path,
    subline: Optional[str] = None,
    handle: str = "@bytecodemedia",
    theme_id: Optional[str] = None,
    theme: Optional[dict[str, Any]] = None,
    use_topic_accent: bool = False,
    font_pair: Optional[dict[str, Any]] = None,
    strict: bool = True,
) -> Path:
    """Themed cover + REAL downloaded tech SVG icon. Never hand-drawn logos. Never frame grabs.

    Pass theme= from pick_next_theme() so video frames and cover share the same look.
    If neither theme nor theme_id is given, picks the next rotated theme (commits history).
    Safe zone (2026-09-26): every text bbox must be inside the 4:5 and 3:4 centre crops with COVER_MARGIN; the result is in
    LAST_COVER_CHECK and strict=True raises CoverSafeZoneError on a violation.
    """
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    _ACTIVE["pair"] = font_pair or get_pair(DEFAULT_PAIR)
    max_w = W - SAFE_X * 2 - 60          # text must stay inside the card (safe zone) for every font in the pool

    if theme is None:
        theme = get_theme(theme_id) if theme_id else pick_next_theme(commit=True)
    consts = theme_constants(theme)
    bg = consts["BG"]
    card = consts["CARD"]
    theme_accent = consts["ACCENT"]
    dim = consts["DIM"]

    svg_path, accent_hex = fetch_topic_svg(topic_key)
    # Prefer theme accent for a cohesive look; topic brand accent only when requested
    if use_topic_accent:
        accent = _hex_rgb(accent_hex)
        accent_hex_use = accent_hex
    else:
        accent = theme_accent
        accent_hex_use = consts["ACCENT_HEX"]
    key = topic_key.lower()

    img = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(img)
    boxes: list = []           # every text bbox drawn on the cover (safe-zone crop check)

    def put(xy, text, f, fill):
        draw.text(xy, text, font=f, fill=fill)
        boxes.append((text, tuple(int(v) for v in draw.textbbox(xy, text, font=f))))

    for i in range(220):
        a = int(22 * (1 - i / 220))
        c = (min(255, bg[0] + a // 6), min(255, bg[1] + a // 4), min(255, bg[2] + a))
        draw.line([(0, i), (W, i)], fill=c)

    _rr(draw, [SAFE_X, SAFE_TOP, W - SAFE_X, H - SAFE_BOTTOM], r=36, fill=card, outline=accent, width=3)

    # Real SVG icon (large, centered upper third)
    icon_size = 360
    icon = svg_to_png(svg_path, icon_size, accent_hex_use)
    ix = (W - icon_size) // 2
    iy = SAFE_TOP + 120
    img.paste(icon, (ix, iy), icon)
    draw = ImageDraw.Draw(img)

    # Title
    title_y = SAFE_TOP + 520
    words = title.strip().split()
    tl = title.lower().strip()
    if key == "docker" and tl in ("docker", "what is docker", "whats docker", "what's docker"):
        lines = ["WHAT IS", "DOCKER"]
        sizes, colors = [88, 120], [WHITE, accent]
    elif key == "docker" and len(words) <= 3 and "dockerfile" in tl.replace(" ", ""):
        # DOCKERFILE / What is a Dockerfile — keep title as provided
        lines = [title.upper()] if len(words) == 1 else (
            ["WHAT IS A", "DOCKERFILE"] if "dockerfile" in tl else [w.upper() for w in words]
        )
        if len(lines) == 2:
            sizes, colors = [72, 100], [WHITE, accent]
        else:
            sizes, colors = [100], [accent]
    else:
        f_probe = _font(92, 800)
        tw, _ = _ts(draw, title, f_probe)
        if tw > W - SAFE_X * 2 - 60 and len(words) > 1:
            mid = max(1, len(words) // 2)
            lines = [" ".join(words[:mid]), " ".join(words[mid:])]
        else:
            lines = [title]
        sizes = [92] * len(lines)
        colors = [WHITE if i < len(lines) - 1 else accent for i in range(len(lines))]
        if len(lines) == 1:
            colors = [accent]

    y = title_y
    for line, size, col in zip(lines, sizes, colors):
        sz = size
        f_title = _font(sz, 800)
        while sz >= 40:
            f_title = _font(sz, 800)
            tw, th = _ts(draw, line, f_title)
            if tw <= max_w:
                break
            sz -= 4
        tw, th = _ts(draw, line, f_title)
        put(((W - tw) // 2, y), line, f_title, col)
        y += th + 8

    sub = subline if subline is not None else SUBLINES.get(key, "")
    if sub:
        f_sub = _font(40, 600)
        ss = 40
        while _ts(draw, sub.replace("→", "->"), f_sub)[0] > max_w and ss > 26:
            ss -= 2
            f_sub = _font(ss, 600)
        sy = y + 36
        sub_safe = sub.replace("→", "->")
        # Only force Image->Container arrow when subline is actually that pair
        if key == "docker" and "image" in sub_safe.lower() and "container" in sub_safe.lower():
            left, right = "Image", "Container"
            tw_l, th = _ts(draw, left, f_sub)
            tw_r, _ = _ts(draw, right, f_sub)
            gap = 56
            total = tw_l + gap + tw_r
            x0 = (W - total) // 2
            put((x0, sy), left, f_sub, accent)
            ax1 = x0 + tw_l + 10
            ax2 = x0 + tw_l + gap - 10
            amy = sy + th // 2
            draw.line([(ax1, amy), (ax2, amy)], fill=accent, width=4)
            draw.line([(ax2 - 12, amy - 10), (ax2, amy)], fill=accent, width=4)
            draw.line([(ax2 - 12, amy + 10), (ax2, amy)], fill=accent, width=4)
            put((x0 + tw_l + gap, sy), right, f_sub, accent)
        else:
            tw, th = _ts(draw, sub_safe, f_sub)
            put(((W - tw) // 2, sy), sub_safe, f_sub, accent)

    fh = _font(28, 600)
    tw, _ = _ts(draw, handle, fh)
    # handle inside the card bottom (was H - SAFE_BOTTOM + 50 = 1550, under the card and only ~55 px from the 4:5 crop edge)
    put(((W - tw) // 2, H - SAFE_BOTTOM - 80), handle, fh, dim)

    chk = cover_zone_check(boxes)
    LAST_COVER_CHECK.clear()
    LAST_COVER_CHECK.update(chk, path=str(out_path))
    if strict and chk["result"] != "PASS":
        raise CoverSafeZoneError(f"cover text outside the 4:5 / 3:4 crop safe area: {chk['fails']}")

    img.save(out_path, "PNG", optimize=True)
    theme_meta = out_path.parent / "theme.json"
    try:
        theme_meta.write_text(
            __import__("json").dumps(
                {"id": theme["id"], "label": theme.get("label"), "accent_hex": consts["ACCENT_HEX"]},
                indent=2,
            )
            + "\n"
        )
    except Exception:
        pass
    return out_path


# Alias used by older callers
def make_thumbnail(*args, **kwargs):
    return make_cover(*args, **kwargs)


if __name__ == "__main__":
    import sys
    title = sys.argv[1] if len(sys.argv) > 1 else "WHAT IS DOCKER"
    key = sys.argv[2] if len(sys.argv) > 2 else "docker"
    out = sys.argv[3] if len(sys.argv) > 3 else "/workspace/instagram/assets/icons/_test-cover.png"
    p = make_cover(title, key, out)
    print("wrote", p)
    print("svg cache", list(ICON_DIR.glob("*.svg"))[:8])
