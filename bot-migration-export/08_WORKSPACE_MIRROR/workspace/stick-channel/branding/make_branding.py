#!/usr/bin/env python3
"""Generate original YouTube branding for a stick-figure motivational channel.

Usage:
    python make_branding.py --name "MindStick Animated"
    python make_branding.py --name "StickMind Stories" --out /path/to/dir

All artwork is drawn programmatically (no third-party logos or traced art).
Fonts (SIL Open Font License 1.1) live in ./fonts/ next to this script:
  - Bebas Neue Regular  — Copyright © 2010 Dharma Type
  - Montserrat (Bold / SemiBold / Medium) — Copyright 2024 The Montserrat.Git Project Authors
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

# ---------------------------------------------------------------------------
# Brand tokens
# ---------------------------------------------------------------------------
BG = (5, 5, 7)  # near-black charcoal, matches the companion Remotion shorts
ACCENT = (245, 183, 0)  # #F5B700 — the single accent colour (gold)
WHITE = (255, 255, 255)
OFFWHITE = (228, 228, 231)  # #E4E4E7 — neutral tagline, not a second accent
MUTED = (161, 161, 170)
PEAK_DARK = (18, 18, 24)
PEAK_FACE = (32, 32, 40)
PEAK_RIDGE = (48, 46, 40)

AVATAR_SIZE = 800
BANNER_W, BANNER_H = 2560, 1440
SAFE_W, SAFE_H = 1546, 423  # YouTube all-device safe area, centred
SAFE_LEFT = (BANNER_W - SAFE_W) // 2  # 507
SAFE_TOP = (BANNER_H - SAFE_H) // 2  # 508

TAGLINE = "Stick-figure stories that rewire your mindset"

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"


# ---------------------------------------------------------------------------
# Fonts
# ---------------------------------------------------------------------------
def _font(filename: str, size: int) -> ImageFont.FreeTypeFont:
    path = FONTS / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Missing font {path}. Keep the SIL-OFL files in {FONTS}."
        )
    return ImageFont.truetype(str(path), size=size)


def bebas(size: int) -> ImageFont.FreeTypeFont:
    return _font("BebasNeue-Regular.ttf", size)


def montserrat(size: int, weight: str = "medium") -> ImageFont.FreeTypeFont:
    names = {
        "bold": "Montserrat-Bold.ttf",
        "semibold": "Montserrat-SemiBold.ttf",
        "medium": "Montserrat-Medium.ttf",
    }
    return _font(names[weight], size)


# ---------------------------------------------------------------------------
# Drawing primitives
# ---------------------------------------------------------------------------
def _rgba(color, alpha: int = 255) -> tuple[int, int, int, int]:
    if len(color) == 4:
        return color
    return (color[0], color[1], color[2], alpha)


def new_layer(size: tuple[int, int]) -> Image.Image:
    return Image.new("RGBA", size, (0, 0, 0, 0))


def paste(base: Image.Image, layer: Image.Image, dest: tuple[int, int] = (0, 0)) -> None:
    if layer.mode != "RGBA":
        layer = layer.convert("RGBA")
    if base.mode != "RGBA":
        converted = base.convert("RGBA")
        converted.alpha_composite(layer, dest)
        base.paste(converted)
    else:
        base.alpha_composite(layer, dest)


def blur_glow(sprite: Image.Image, radius: float, gain: float = 1.0) -> Image.Image:
    """Blur a sprite and optionally boost its alpha for a glow pass."""
    glow = sprite.filter(ImageFilter.GaussianBlur(radius=radius))
    if gain != 1.0:
        arr = np.array(glow, dtype=np.float32)
        arr[..., 3] = np.clip(arr[..., 3] * gain, 0, 255)
        glow = Image.fromarray(arr.astype(np.uint8), "RGBA")
    return glow


def colorize_white(sprite: Image.Image, color: tuple[int, int, int], alpha_scale: float = 1.0) -> Image.Image:
    """Recolor non-transparent pixels of a (typically white) sprite."""
    arr = np.array(sprite, dtype=np.float32)
    a = arr[..., 3]
    mask = a > 0
    arr[..., 0][mask] = color[0]
    arr[..., 1][mask] = color[1]
    arr[..., 2][mask] = color[2]
    arr[..., 3] = np.clip(a * alpha_scale, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def draw_round_line(
    draw: ImageDraw.ImageDraw,
    a: tuple[float, float],
    b: tuple[float, float],
    fill,
    width: float,
) -> None:
    """Thick line with round caps and a joint circle so limbs read cleanly."""
    w = max(1, int(round(width)))
    draw.line([a, b], fill=fill, width=w, joint="curve")
    r = w / 2
    for x, y in (a, b):
        draw.ellipse((x - r, y - r, x + r, y + r), fill=fill)


def draw_filled_circle(draw: ImageDraw.ImageDraw, c: tuple[float, float], r: float, fill) -> None:
    x, y = c
    draw.ellipse((x - r, y - r, x + r, y + r), fill=fill)


def draw_spark(
    layer: Image.Image,
    cx: float,
    cy: float,
    radius: float,
    color=ACCENT,
    with_glow: bool = True,
) -> None:
    """Original 4-point mind-spark (not a copied logo)."""
    spark = new_layer(layer.size)
    d = ImageDraw.Draw(spark)
    fill = _rgba(color, 255)
    core = _rgba(WHITE, 255)

    def star_points(r_out: float, r_in: float) -> list[tuple[float, float]]:
        pts = []
        for i in range(8):
            ang = math.radians(-90 + i * 45)
            r = r_out if i % 2 == 0 else r_in
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        return pts

    d.polygon(star_points(radius, radius * 0.28), fill=fill)
    # slightly rotated inner star for a denser core
    pts = []
    for i in range(8):
        ang = math.radians(-90 + 22.5 + i * 45)
        r = (radius * 0.55) if i % 2 == 0 else (radius * 0.16)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=fill)
    draw_filled_circle(d, (cx, cy), radius * 0.22, core)

    if with_glow:
        gold_glow = colorize_white(spark, color, 0.95)
        paste(layer, blur_glow(gold_glow, radius * 0.55, gain=1.6))
        paste(layer, blur_glow(gold_glow, radius * 0.22, gain=1.2))
    paste(layer, spark)


# Stick-figure poses in a local rig:
#   hip at (0, 0), +y is down (Pillow space), units are "head-radii-ish" body units.
#   A standing figure is about 2.6 units tall from feet to head-top.
POSES: dict[str, dict[str, tuple[float, float]]] = {
    "summit": {
        # Standing on a peak, right arm reaching a mind-spark above.
        "hip": (0.0, 0.0),
        "neck": (0.02, -1.05),
        "head": (0.04, -1.42),
        "l_hand": (-0.95, -0.35),
        "r_hand": (0.62, -1.92),
        "l_foot": (-0.48, 1.18),
        "r_foot": (0.46, 1.18),
        "spark": (0.70, -2.28),
    },
    "climb": {
        # Leaning into a slope, climbing up-right.
        "hip": (0.0, 0.0),
        "neck": (0.22, -1.00),
        "head": (0.30, -1.36),
        "l_hand": (0.05, -1.72),
        "r_hand": (0.98, -0.78),
        "l_foot": (-0.25, 0.88),
        "r_foot": (0.62, 1.18),
        "spark": None,  # type: ignore
    },
    "stand": {
        "hip": (0.0, 0.0),
        "neck": (0.0, -1.05),
        "head": (0.0, -1.42),
        "l_hand": (-0.85, -0.20),
        "r_hand": (0.85, -0.20),
        "l_foot": (-0.42, 1.18),
        "r_foot": (0.42, 1.18),
        "spark": None,  # type: ignore
    },
    "think": {
        # Relaxed stance, spark above the head (idea).
        "hip": (0.0, 0.0),
        "neck": (-0.02, -1.05),
        "head": (-0.04, -1.42),
        "l_hand": (-0.80, -0.15),
        "r_hand": (0.55, -0.95),
        "l_foot": (-0.40, 1.18),
        "r_foot": (0.44, 1.18),
        "spark": (0.05, -2.15),
    },
}


def pose_points(pose: str, origin: tuple[float, float], scale: float) -> dict[str, tuple[float, float] | None]:
    ox, oy = origin
    out: dict[str, tuple[float, float] | None] = {}
    for k, v in POSES[pose].items():
        if v is None:
            out[k] = None
        else:
            out[k] = (ox + v[0] * scale, oy + v[1] * scale)
    return out


def draw_stick_figure(
    layer: Image.Image,
    origin: tuple[float, float],
    scale: float,
    pose: str = "summit",
    stroke: float | None = None,
    color=WHITE,
    glow: bool = True,
    spark: bool = True,
    spark_scale: float = 0.42,
) -> dict[str, tuple[float, float] | None]:
    """Draw a glowing white stick figure. `origin` is the hip. `scale` is body-unit size in px."""
    pts = pose_points(pose, origin, scale)
    width = stroke if stroke is not None else max(6.0, scale * 0.22)
    head_r = scale * 0.32

    sprite = new_layer(layer.size)
    d = ImageDraw.Draw(sprite)
    fill = _rgba(color, 255)

    hip = pts["hip"]
    neck = pts["neck"]
    head = pts["head"]
    assert hip and neck and head

    # Legs, then torso, then arms, then head (so joints read as one body).
    draw_round_line(d, hip, pts["l_foot"], fill, width)
    draw_round_line(d, hip, pts["r_foot"], fill, width)
    draw_round_line(d, hip, neck, fill, width * 1.05)
    # Shoulders sit a little below the neck.
    sx = neck[0]
    sy = neck[1] + scale * 0.12
    shoulder = (sx, sy)
    draw_round_line(d, shoulder, pts["l_hand"], fill, width)
    draw_round_line(d, shoulder, pts["r_hand"], fill, width)
    draw_filled_circle(d, head, head_r, fill)

    if glow:
        # Soft white bloom, plus a hint of gold bloom so the figure sits in the brand light.
        paste(layer, blur_glow(colorize_white(sprite, ACCENT, 0.55), width * 1.8, gain=1.3))
        paste(layer, blur_glow(sprite, width * 0.9, gain=1.15))
    paste(layer, sprite)

    if spark and pts.get("spark"):
        draw_spark(layer, pts["spark"][0], pts["spark"][1], scale * spark_scale, ACCENT, with_glow=glow)
    return pts


def draw_peak(
    layer: Image.Image,
    summit: tuple[float, float],
    width: float,
    height: float,
    gold_ridge: bool = True,
) -> None:
    """Simple original two-face mountain under a summit point (the figure's feet)."""
    sx, sy = summit
    # Feet sit a few pixels above the literal tip so the figure "stands on" the ridge.
    tip = (sx, sy + 4)
    left = (sx - width * 0.55, sy + height)
    right = (sx + width * 0.50, sy + height)
    # Slightly lower inner shoulder gives a two-face look.
    shoulder = (sx + width * 0.10, sy + height * 0.38)

    mountain = new_layer(layer.size)
    d = ImageDraw.Draw(mountain)
    # Shadow face (left)
    d.polygon([left, tip, shoulder], fill=_rgba(PEAK_DARK, 255))
    # Lit face (right)
    d.polygon([tip, right, (sx + width * 0.22, sy + height), shoulder], fill=_rgba(PEAK_FACE, 255))

    # Soft contact shadow under the peak so it grounds against the void.
    paste(layer, blur_glow(colorize_white(mountain, (0, 0, 0), 0.7), 18, gain=1.0), (0, 0))
    paste(layer, mountain)

    if gold_ridge:
        ridge = new_layer(layer.size)
        rd = ImageDraw.Draw(ridge)
        draw_round_line(rd, (left[0] + width * 0.08, left[1] - height * 0.08), tip, _rgba(ACCENT, 230), max(3, width * 0.018))
        draw_round_line(rd, tip, (right[0] - width * 0.10, right[1] - height * 0.12), _rgba(ACCENT, 160), max(2, width * 0.012))
        paste(layer, blur_glow(ridge, 6, gain=1.3))
        paste(layer, ridge)


def draw_peak_in_circle(
    layer: Image.Image,
    summit: tuple[float, float],
    cx: float,
    cy: float,
    radius: float,
    gold_ridge: bool = True,
) -> None:
    """Avatar peak whose base follows an arc just inside the circular crop.

    YouTube shows the 800×800 file as a circle, so the mountain is built to
    sit fully inside that circle with a small margin.
    """
    sx, sy = summit
    tip = (sx, sy + 4)
    # y-down polar: 0 at +x, pi/2 at the bottom of the circle.
    # ~35° either side of the bottom gives a readable peak that still fills
    # the lower part of the badge.
    theta_l = math.radians(90 + 35)
    theta_r = math.radians(90 - 35)
    left = (cx + radius * math.cos(theta_l), cy + radius * math.sin(theta_l))
    right = (cx + radius * math.cos(theta_r), cy + radius * math.sin(theta_r))
    arc = []
    steps = 16
    for i in range(steps + 1):
        t = theta_l + (theta_r - theta_l) * (i / steps)
        arc.append((cx + radius * math.cos(t), cy + radius * math.sin(t)))
    shoulder = (sx + (right[0] - sx) * 0.22, sy + (right[1] - sy) * 0.42)

    mountain = new_layer(layer.size)
    d = ImageDraw.Draw(mountain)
    d.polygon([tip, left, *arc[: len(arc) // 2 + 1], shoulder], fill=_rgba(PEAK_DARK, 255))
    d.polygon([tip, shoulder, *arc[len(arc) // 2 :], right], fill=_rgba(PEAK_FACE, 255))

    paste(layer, blur_glow(colorize_white(mountain, (0, 0, 0), 0.7), 18, gain=1.0))
    paste(layer, mountain)

    if gold_ridge:
        ridge = new_layer(layer.size)
        rd = ImageDraw.Draw(ridge)
        width = right[0] - left[0]
        # Stop the gold short of the base so the round caps stay inside the circle.
        left_start = (
            tip[0] + (left[0] - tip[0]) * 0.86,
            tip[1] + (left[1] - tip[1]) * 0.86,
        )
        right_end = (
            tip[0] + (right[0] - tip[0]) * 0.82,
            tip[1] + (right[1] - tip[1]) * 0.82,
        )
        draw_round_line(rd, left_start, tip, _rgba(ACCENT, 230), max(3, width * 0.018))
        draw_round_line(rd, tip, right_end, _rgba(ACCENT, 160), max(2, width * 0.012))
        paste(layer, blur_glow(ridge, 6, gain=1.3))
        paste(layer, ridge)


def radial_background(size: tuple[int, int], glow_center: tuple[float, float], glow_radius: float, glow_alpha: float = 0.16) -> Image.Image:
    """Charcoal field with a single soft gold radial glow."""
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = glow_center
    dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    t = np.clip(1.0 - dist / glow_radius, 0, 1) ** 1.6
    # Slightly lift the mid so it isn't a dead black.
    lift = 8 * (1.0 - np.clip(dist / (max(w, h) * 0.85), 0, 1))
    r = np.clip(BG[0] + lift + t * (ACCENT[0] - BG[0]) * glow_alpha, 0, 255)
    g = np.clip(BG[1] + lift + t * (ACCENT[1] - BG[1]) * glow_alpha, 0, 255)
    b = np.clip(BG[2] + lift + t * (ACCENT[2] - BG[2]) * glow_alpha, 0, 255)
    arr = np.dstack([r, g, b]).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


def faint_specks(
    layer: Image.Image,
    count: int,
    seed: int,
    alpha_range=(20, 70),
    radius_range=(1.0, 2.4),
    color=ACCENT,
    clip_circle: tuple[float, float, float] | None = None,
) -> None:
    rng = np.random.default_rng(seed)
    w, h = layer.size
    specks = new_layer((w, h))
    d = ImageDraw.Draw(specks)
    placed = 0
    tries = 0
    while placed < count and tries < count * 20:
        tries += 1
        x = float(rng.uniform(0, w))
        y = float(rng.uniform(0, h))
        if clip_circle is not None:
            ccx, ccy, cr = clip_circle
            if (x - ccx) ** 2 + (y - ccy) ** 2 > cr * cr:
                continue
        rad = float(rng.uniform(*radius_range))
        a = int(rng.integers(alpha_range[0], alpha_range[1] + 1))
        draw_filled_circle(d, (x, y), rad, _rgba(color, a))
        placed += 1
    paste(layer, specks)


# ---------------------------------------------------------------------------
# Avatar
# ---------------------------------------------------------------------------
def render_avatar() -> Image.Image:
    """800×800 mark: stick figure on a peak, reaching a mind-spark. No text."""
    # Draw at 2× and downscale for cleaner limbs.
    s = AVATAR_SIZE * 2
    scale_factor = 2
    img = radial_background((s, s), (s * 0.5, s * 0.42), s * 0.55, glow_alpha=0.22)
    # Keep decorative specks inside the circular crop so they aren't clipped.
    faint_specks(
        img,
        count=36,
        seed=21,
        alpha_range=(18, 55),
        radius_range=(1.5, 3.2),
        clip_circle=(s / 2, s / 2, s * 0.46),
    )

    # Composition is built in 800-space then multiplied by 2.
    # The YouTube crop is a circle of radius 400 (in 800-space). Keep the
    # figure, spark and mountain inside ~328 so the mark still reads at 98px.
    cx = 400 * scale_factor
    body = 118 * scale_factor
    hip_y = 418 * scale_factor
    feet_y = hip_y + 1.18 * body
    draw_peak_in_circle(
        img,
        summit=(cx, feet_y),
        cx=cx,
        cy=400 * scale_factor,
        radius=328 * scale_factor,
        gold_ridge=True,
    )
    draw_stick_figure(
        img,
        origin=(cx, hip_y),
        scale=body,
        pose="summit",
        stroke=28 * scale_factor,
        glow=True,
        spark=True,
        spark_scale=0.46,
    )

    img = img.resize((AVATAR_SIZE, AVATAR_SIZE), Image.Resampling.LANCZOS)
    return img.convert("RGB")


def render_avatar_circle_preview(avatar: Image.Image, size: int = 98) -> Image.Image:
    """Tiny circular crop, for QC of 98px YouTube sidebar / mobile avatars."""
    rgba = avatar.convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(rgba, (0, 0))
    out.putalpha(mask)
    return out


# ---------------------------------------------------------------------------
# Banner
# ---------------------------------------------------------------------------
def _text_size(font: ImageFont.FreeTypeFont, text: str, spacing: int = 0) -> tuple[int, int]:
    # Dummy image for measurement.
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    bbox = d.textbbox((0, 0), text, font=font, spacing=spacing)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def _fit_bebas(text: str, max_width: int, max_size: int, min_size: int = 84) -> ImageFont.FreeTypeFont:
    size = max_size
    while size > min_size:
        font = bebas(size)
        w, _ = _text_size(font, text)
        if w <= max_width:
            return font
        size -= 2
    return bebas(min_size)


def split_channel_name(name: str) -> tuple[str, str | None]:
    parts = name.strip().split()
    if len(parts) >= 2:
        return " ".join(parts[:-1]).upper(), parts[-1].upper()
    return name.strip().upper(), None


def render_banner(name: str) -> Image.Image:
    img = radial_background((BANNER_W, BANNER_H), (BANNER_W / 2, BANNER_H / 2), 1100, glow_alpha=0.18)
    faint_specks(img, count=90, seed=7, alpha_range=(14, 50), radius_range=(1.2, 2.8))

    # TV-only atmosphere: distant peak silhouettes above and below the mid strip.
    sil = new_layer((BANNER_W, BANNER_H))
    sd = ImageDraw.Draw(sil)
    # Upper range (shown on TV, above the desktop strip)
    upper = [
        (0, 430),
        (180, 260),
        (340, 360),
        (520, 180),
        (740, 320),
        (960, 140),
        (1180, 300),
        (1400, 200),
        (1640, 330),
        (1880, 160),
        (2140, 300),
        (2360, 210),
        (2560, 380),
        (2560, 0),
        (0, 0),
    ]
    sd.polygon(upper, fill=_rgba((10, 10, 14), 255))
    # Lower range
    lower = [
        (0, 1080),
        (220, 1220),
        (480, 1120),
        (760, 1320),
        (1100, 1160),
        (1480, 1360),
        (1860, 1180),
        (2220, 1340),
        (2560, 1140),
        (2560, 1440),
        (0, 1440),
    ]
    sd.polygon(lower, fill=_rgba((10, 10, 14), 255))
    paste(img, sil)

    # Soft gold horizon hints along the top and bottom of the mid band (TV + a faint desktop edge).
    horizon = new_layer((BANNER_W, BANNER_H))
    hd = ImageDraw.Draw(horizon)
    hd.rectangle((0, SAFE_TOP - 6, BANNER_W, SAFE_TOP + 2), fill=_rgba(ACCENT, 35))
    hd.rectangle((0, SAFE_TOP + SAFE_H - 2, BANNER_W, SAFE_TOP + SAFE_H + 6), fill=_rgba(ACCENT, 28))
    paste(img, blur_glow(horizon, 12, gain=1.4))

    # Side decorations live in the desktop mid-band (y = SAFE_TOP .. SAFE_TOP+SAFE_H)
    # and to the left/right of the safe area. Peaks may drop below the band (TV),
    # but heads, hands and sparks stay inside it so computer views don't clip them.
    band_top = SAFE_TOP

    # Left: climber on a small slope.
    climb_scale = 80
    # Highest point of the climb pose is the raised left hand ( -1.72 * scale ).
    climb_hip_y = band_top + 18 + 1.72 * climb_scale
    left_peak_summit = (260, climb_hip_y + 1.18 * climb_scale)
    draw_peak(img, summit=left_peak_summit, width=320, height=200, gold_ridge=True)
    draw_stick_figure(
        img,
        origin=(250, climb_hip_y),
        scale=climb_scale,
        pose="climb",
        stroke=15,
        glow=True,
        spark=False,
    )

    # Right: figure on a peak, reaching a mind-spark (echo of the avatar).
    summit_scale = 78
    spark_radius = summit_scale * 0.46
    spark_margin = 16  # glow + crop tolerance
    # spark y = hip_y + (-2.28 * scale); keep spark+radius inside the band.
    summit_hip_y = band_top + spark_margin + spark_radius + 2.28 * summit_scale
    right_peak_summit = (2300, summit_hip_y + 1.18 * summit_scale)
    draw_peak(img, summit=right_peak_summit, width=340, height=210, gold_ridge=True)
    draw_stick_figure(
        img,
        origin=(2300, summit_hip_y),
        scale=summit_scale,
        pose="summit",
        stroke=15,
        glow=True,
        spark=True,
        spark_scale=0.46,
    )

    # A smaller thinking figure further left, still outside the safe box (desktop/TV).
    think_scale = 52
    think_hip_y = band_top + 210
    draw_stick_figure(
        img,
        origin=(425, think_hip_y),
        scale=think_scale,
        pose="think",
        stroke=11,
        glow=True,
        spark=True,
        spark_scale=0.40,
    )

    # ----------------- Safe-area typography -----------------
    first, last = split_channel_name(name)
    display = f"{first} {last}" if last else first

    pad_x, pad_y = 64, 48
    max_text_w = SAFE_W - pad_x * 2

    name_font = _fit_bebas(display, max_text_w, max_size=168, min_size=90)
    name_w, name_h = _text_size(name_font, display)

    # Colour the last word in gold by drawing two runs if we have a split.
    tag_font = montserrat(40, "medium")
    tag_w, tag_h = _text_size(tag_font, TAGLINE)

    rule_h = 4
    gap_name_rule = 22
    gap_rule_tag = 22
    stack_h = name_h + gap_name_rule + rule_h + gap_rule_tag + tag_h

    safe_cx = SAFE_LEFT + SAFE_W / 2
    safe_cy = SAFE_TOP + SAFE_H / 2
    stack_top = int(safe_cy - stack_h / 2)

    # Name (possibly two-tone).
    text_layer = new_layer((BANNER_W, BANNER_H))
    td = ImageDraw.Draw(text_layer)
    name_x = int(safe_cx - name_w / 2)
    # textbbox origin is not always (0,0) for the visual top; use the font's ascent via an offset.
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8))).textbbox((0, 0), display, font=name_font)
    name_y = stack_top - probe[1]

    if last:
        first_text = first + " "
        first_w, _ = _text_size(name_font, first_text)
        td.text((name_x, name_y), first_text, font=name_font, fill=_rgba(WHITE, 255))
        td.text((name_x + first_w, name_y), last, font=name_font, fill=_rgba(ACCENT, 255))
    else:
        td.text((name_x, name_y), display, font=name_font, fill=_rgba(WHITE, 255))

    # Soft glow behind the name so it holds against the dark field on TV.
    paste(img, blur_glow(colorize_white(text_layer, ACCENT, 0.45), 18, gain=1.3))
    paste(img, text_layer)

    # Gold rule under the name, sized to a fraction of the name width.
    rule_w = min(max(int(name_w * 0.42), 280), max_text_w)
    rule_x0 = int(safe_cx - rule_w / 2)
    rule_y0 = stack_top + name_h + gap_name_rule
    rule = new_layer((BANNER_W, BANNER_H))
    rd = ImageDraw.Draw(rule)
    rd.rounded_rectangle((rule_x0, rule_y0, rule_x0 + rule_w, rule_y0 + rule_h), radius=2, fill=_rgba(ACCENT, 255))
    # End sparks on the rule — tiny, still well inside the safe area.
    spark_r = 7
    draw_spark(rule, rule_x0, rule_y0 + rule_h / 2, spark_r, ACCENT, with_glow=True)
    draw_spark(rule, rule_x0 + rule_w, rule_y0 + rule_h / 2, spark_r, ACCENT, with_glow=True)
    paste(img, blur_glow(rule, 6, gain=1.2))
    paste(img, rule)

    # Tagline.
    tag_layer = new_layer((BANNER_W, BANNER_H))
    tad = ImageDraw.Draw(tag_layer)
    tag_probe = ImageDraw.Draw(Image.new("RGB", (8, 8))).textbbox((0, 0), TAGLINE, font=tag_font)
    tag_x = int(safe_cx - tag_w / 2)
    tag_y = rule_y0 + rule_h + gap_rule_tag - tag_probe[1]
    tad.text((tag_x, tag_y), TAGLINE, font=tag_font, fill=_rgba(OFFWHITE, 255))
    paste(img, tag_layer)

    return img.convert("RGB")


def render_safearea_preview(banner: Image.Image) -> Image.Image:
    """QC overlay: outline the 1546×423 all-device safe area (not for upload)."""
    out = banner.convert("RGBA")
    overlay = new_layer(out.size)
    d = ImageDraw.Draw(overlay)
    x0, y0 = SAFE_LEFT, SAFE_TOP
    x1, y1 = SAFE_LEFT + SAFE_W - 1, SAFE_TOP + SAFE_H - 1
    # Translucent wash outside the safe area so the box is obvious.
    d.rectangle((0, 0, BANNER_W, y0 - 1), fill=(0, 0, 0, 110))
    d.rectangle((0, y1 + 1, BANNER_W, BANNER_H), fill=(0, 0, 0, 110))
    d.rectangle((0, y0, x0 - 1, y1), fill=(0, 0, 0, 110))
    d.rectangle((x1 + 1, y0, BANNER_W, y1), fill=(0, 0, 0, 110))
    # Accent outline and corner ticks.
    d.rectangle((x0, y0, x1, y1), outline=_rgba(ACCENT, 230), width=3)
    tick = 28
    col = _rgba(ACCENT, 255)
    for (tx, ty, dx, dy) in (
        (x0, y0, 1, 1),
        (x1, y0, -1, 1),
        (x0, y1, 1, -1),
        (x1, y1, -1, -1),
    ):
        d.line([(tx, ty), (tx + dx * tick, ty)], fill=col, width=5)
        d.line([(tx, ty), (tx, ty + dy * tick)], fill=col, width=5)
    # Label
    font = montserrat(28, "semibold")
    label = f"SAFE AREA  {SAFE_W}×{SAFE_H}  (all devices)"
    bbox = d.textbbox((0, 0), label, font=font)
    lw, lh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    lx, ly = x0, y0 - lh - 16
    if ly < 12:
        ly = y0 + 12
    d.rectangle((lx - 8, ly - 4, lx + lw + 8, ly + lh + 6), fill=(0, 0, 0, 180))
    d.text((lx, ly), label, font=font, fill=_rgba(ACCENT, 255))
    paste(out, overlay)
    return out.convert("RGB")


# ---------------------------------------------------------------------------
# Channel text
# ---------------------------------------------------------------------------
# Channel/video keyword lists follow the claude-youtube metadata skill:
# exact/primary terms first, then variations and long-tails, then broader
# niche terms, then the channel name. Keep the joined string under 500 chars.
CHANNEL_KEYWORDS = [
    "stick figure animation",
    "stick figure motivation",
    "mindset shorts",
    "motivation",
    "discipline",
    "stickman",
    "stick figure",
    "animated shorts",
    "self improvement",
    "habits",
    "focus",
    "personal growth",
    "daily motivation",
    "inspirational stories",
    "mental toughness",
]

# Default per-video tags (Studio upload defaults). Same priority order, plus
# a couple of useful variations. Tags matter most on a brand-new channel.
DEFAULT_TAGS = CHANNEL_KEYWORDS + [
    "stick figure stories",
    "motivational animation",
    "success mindset",
]

# Shorts hashtags: 3-5, most specific to broadest, under 60 characters total
# (claude-youtube shorts-playbook / seo-playbook). Never put these in the title.
HASHTAGS = "#stickfigure #mindset #motivation #discipline #shorts"

# Peak windows from the shorts-first channel template, in the owner's timezone.
PUBLISH_WINDOWS = "12:00–15:00 or 19:00–22:00 Asia/Karachi (PKT)"


def suggested_handle(name: str) -> str:
    return "@" + "".join(ch.lower() for ch in name if ch.isalnum())


def _join(parts: list[str]) -> str:
    return ", ".join(parts)


def _char_count(s: str) -> int:
    return len(s)


def write_channel_text(out_dir: Path, name: str) -> str:
    handle = suggested_handle(name)
    channel_keywords = _join(CHANNEL_KEYWORDS + [name])
    default_tags = _join(DEFAULT_TAGS + [name])
    # About / channel description: 2–3 simple sentences. Primary keywords sit
    # in the first 25 words and the first ~150 characters (the preview).
    description = (
        f"{name} posts short stick-figure stories about mindset, motivation, "
        "and discipline. Each animated Short is a simple lesson under a minute. "
        "New Shorts go up regularly."
    )
    # First two sentences should stand alone as the About preview.
    first_dot = description.find(". ")
    second_dot = description.find(". ", first_dot + 2)
    preview = description[: second_dot + 1] if second_dot != -1 else description
    boilerplate = (
        f"{name} posts short stick-figure animated stories with simple lessons "
        "on mindset and discipline. New Shorts go up regularly."
    )
    desc_template = (
        f"{{HOOK}} — a short stick-figure story about mindset, motivation, and discipline.\n"
        f"\n"
        f"ABOUT THIS CHANNEL:\n"
        f"{boilerplate}\n"
        f"\n"
        f"{HASHTAGS}"
    )
    hashtag_chars = _char_count(HASHTAGS.replace(" ", ""))  # skill: 60-char Shorts cap
    hashtag_chars_with_spaces = _char_count(HASHTAGS)

    body = f"""# {name} — channel text

Copy the blocks below into YouTube Studio when you set the channel up.
Re-run `python make_branding.py --name "Your Name"` to swap the name and handle.
This file is a settings draft only — it does not upload or change any account.

Channel type (claude-youtube skill): **Shorts-first** with an **education**
bent (short stick-figure lessons on mindset, motivation, and discipline).
Size tier: **new** (under 1K subscribers). Primary goal: **growth**.

## Description

Paste this into YouTube Studio → Customization → Basic info (About).
The first two sentences are the search/preview text (150-character target,
primary keywords in the first 25 words).

```
{description}
```

- Full length: {_char_count(description)} characters (limit: 1,000)
- Preview (first two sentences): {_char_count(preview)} characters
- Keywords in the preview: stick-figure stories, mindset, motivation, discipline, animated Short

Keywords: {channel_keywords}

## Channel keywords

Paste into YouTube Studio → Settings → Channel → Advanced settings → Keywords
(comma-separated, 500-character limit). Ordered by the metadata skill:
exact/primary terms, then variations, then broader niche terms, then the
channel name. These help YouTube classify a brand-new channel.

```
{channel_keywords}
```

Character count: {_char_count(channel_keywords)} / 500

## Upload defaults

Set these once under YouTube Studio → Settings → Upload defaults
(and confirm on each Short before publish):

- Country: Pakistan
- Channel and video language: English
- Default upload visibility: Public (schedule if you want a peak window; no Premiere for Shorts)
- License: Standard YouTube License
- Made for kids: No (not made for kids)
- Category: Education (fallback: People & Blogs)
- Default tags: see below (10–15+ terms, under 500 characters; useful on a new channel)
- Recommended publish windows: {PUBLISH_WINDOWS}
- Captions: keep on-screen captions in the video; review YouTube auto-captions after upload
- Music: royalty-free or original only (licensed tracks can take a 50% revenue share and risk Content ID claims)
- Hashtags: 3–5 in the description, never in the title; Shorts hashtag string stays under 60 characters
- Custom thumbnail: set for the channel page and Search; the first frame is the hook in the Shorts feed

## Optional upload templates

### Shorts title (use this)

20–40 characters, 4–6 words, front-load a keyword, no hashtags, no channel-name suffix
(mobile/Shorts titles truncate early). Example patterns: `Why Discipline Beats Talent`,
`Patience vs Impatience`, `The Habit That Wins`.

```
{{HOOK}}
```

### Shorts description (copy-paste)

First 125 characters carry the weight in the Shorts player. Primary keywords
are in that opening line. Channel boilerplate and 3–5 hashtags sit at the end.

```
{desc_template}
```

Hashtags (`{HASHTAGS}`): {hashtag_chars_with_spaces} characters with spaces,
{hashtag_chars} without spaces (Shorts cap: 60).

### Default tags (copy-paste, comma-separated)

```
{default_tags}
```

Character count: {_char_count(default_tags)} / 500

---

## Full channel-settings checklist

Work through this in YouTube Studio after the channel exists. Tick items as
you apply them. Do not change or sign out of any other Google / YouTube account
while you do this.

### Customization → Basic info

- [ ] Channel name: {name}
- [ ] Handle: {handle} (if taken: @stickmindstories, then @stickmanmindset)
- [ ] Description: paste the Description block above
- [ ] Links: add website or social profiles only when the accounts exist (leave empty for now)
- [ ] Contact email on the About page: add only if you want it public

### Customization → Branding

- [ ] Profile picture: `avatar_800.png` (800×800, under 4 MB)
- [ ] Banner image: `banner_2560x1440.png` (2560×1440, under 6 MB)
- [ ] Check YouTube's TV / desktop / mobile previews — all name and tagline text must stay in the centred 1546×423 safe area (`banner_safearea_preview.png` is a QC guide only; do not upload it)
- [ ] Video watermark (optional, mostly for later long-form): the avatar; hide on Shorts if it clutters the frame

### Customization → Layout

- [ ] After the first Short is public, consider setting it as the trailer for new visitors
- [ ] Featured video for returning subscribers: leave until a standout Short exists
- [ ] Add a featured section / playlist later for each recurring series (playlists are treated as SEO assets)

### Settings → Channel → Advanced

- [ ] Country: Pakistan
- [ ] Keywords: paste the Channel keywords block above
- [ ] Channel language / video default language: English

### Settings → Upload defaults

- [ ] Visibility: Public
- [ ] Title: leave blank or use the Shorts `{{HOOK}}` pattern (do not auto-append the channel name)
- [ ] Description: paste the Shorts description template above
- [ ] Tags: paste the Default tags block above
- [ ] Category: Education
- [ ] Language: English
- [ ] License: Standard YouTube License
- [ ] Audience: not made for kids
- [ ] Comments, ratings, and embed: allow (hold potentially inappropriate comments if you prefer)
- [ ] Automatic chapters: optional; most Shorts are too short for chapters (chapters need a 0:00 start, 3+ chapters, 10s each — use only on later long-form)
- [ ] End screen / cards: skip on Shorts; for any later long-form, last 15–20 seconds = next video + Subscribe
- [ ] Paid promotion / altered-content declarations: leave off unless a video needs them
- [ ] Remixing: review and choose once (allowing Shorts remixes can help discovery; turn off if you want tighter control)

### Each Short, before publish (pre-publish SEO)

- [ ] Title is 20–40 characters, keyword early, no hashtags in the title
- [ ] Description opening line contains the topic keyword (first 125 characters)
- [ ] 3–5 hashtags only, at the bottom of the description
- [ ] Tags under 500 characters
- [ ] Custom thumbnail uploaded for the channel page / Search
- [ ] First frame is a strong hook (this is the feed thumbnail)
- [ ] On-screen captions are readable; auto-captions reviewed
- [ ] Audio is royalty-free or original (no Content ID tracks)
- [ ] Audience is not made for kids; category is Education; visibility is Public
- [ ] Publish now, or schedule in {PUBLISH_WINDOWS}

### Later (not required to launch)

- [ ] Recurring format / series naming so viewers recognise the channel at a glance
- [ ] Playlists for each series
- [ ] A long-form “bridge” video once the Shorts audience starts to grow (education + Shorts-first guidance: this is where most watch-time revenue lives)
"""
    path = out_dir / "channel_text.md"
    path.write_text(body, encoding="utf-8")
    return body



# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def generate(name: str, out_dir: Path) -> dict[str, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    name = " ".join(name.split())
    if not name:
        raise ValueError("Channel name must not be empty.")

    avatar = render_avatar()
    banner = render_banner(name)
    preview = render_safearea_preview(banner)
    circle = render_avatar_circle_preview(avatar, 98)

    paths = {
        "avatar": out_dir / "avatar_800.png",
        "avatar_98": out_dir / "avatar_98_preview.png",
        "banner": out_dir / "banner_2560x1440.png",
        "banner_preview": out_dir / "banner_safearea_preview.png",
        "channel_text": out_dir / "channel_text.md",
    }
    avatar.save(paths["avatar"], "PNG", optimize=True)
    circle.save(paths["avatar_98"], "PNG", optimize=True)
    banner.save(paths["banner"], "PNG", optimize=True)
    preview.save(paths["banner_preview"], "PNG", optimize=True)
    write_channel_text(out_dir, name)
    return paths


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate original YouTube stick-channel branding.")
    parser.add_argument("--name", required=True, help="Channel name, e.g. 'MindStick Animated'")
    parser.add_argument(
        "--out",
        default=str(HERE),
        help="Output directory (default: the folder that contains this script)",
    )
    args = parser.parse_args()
    out = Path(args.out).expanduser().resolve()
    paths = generate(args.name, out)
    print(f"Branding for {args.name!r} written to {out}")
    for label, path in paths.items():
        size = path.stat().st_size
        print(f"  {label:16s}  {path}  ({size} bytes)")


if __name__ == "__main__":
    main()
