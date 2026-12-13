#!/usr/bin/env python3
"""Build @bytecodemedia MCP beginner carousel — locked design system."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path("/workspace/instagram/drafts/post-05-what-is-mcp")
OUT.mkdir(parents=True, exist_ok=True)
W = H = 1080

BG = (8, 10, 16)
CARD = (18, 22, 32)
PURPLE = (168, 85, 247)       # #A855F7
PURPLE_SOFT = (196, 156, 255)
PURPLE_BORDER = (124, 92, 255)
TEAL = (74, 222, 128)         # #4ADE80
YELLOW = (250, 204, 21)
WHITE = (255, 255, 255)
GRAY = (156, 163, 175)
MUTED = (107, 114, 128)
BADGE_BG = (24, 16, 40)

def font(size, weight="Bold"):
    # Prefer Inter / Montserrat
    candidates = [
        f"/usr/share/fonts/truetype/sand-box/Inter-{weight}.ttf",
        f"/usr/share/fonts/truetype/inter/Inter-{weight}.ttf",
        f"/usr/share/fonts/truetype/Montserrat/Montserrat-{weight}.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if weight != "Regular" else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    # Also search common sand-box paths
    for p in Path("/usr/share/fonts").rglob(f"*Inter*{weight}*.ttf"):
        candidates.insert(0, str(p))
    for p in Path("/usr/share/fonts").rglob(f"*Montserrat*{weight}*.ttf"):
        candidates.insert(0, str(p))
    for c in candidates:
        try:
            return ImageFont.truetype(c, size)
        except Exception:
            continue
    return ImageFont.load_default()

# Resolve fonts once
F_TITLE = font(72, "Bold")
F_H2 = font(56, "Bold")
F_BODY = font(40, "SemiBold")
F_BODY_REG = font(36, "Regular")
F_SMALL = font(28, "Medium")
F_BADGE = font(22, "Bold")
F_FOOT = font(24, "Medium")
F_BIG = font(48, "Bold")

# Fallback SemiBold/Medium if missing
def ftry(size, names):
    for n in names:
        for p in Path("/usr/share/fonts").rglob(f"*{n}*.ttf"):
            try:
                return ImageFont.truetype(str(p), size)
            except Exception:
                pass
    return font(size, "Bold")

F_BODY = ftry(40, ["Inter-SemiBold", "Inter-Bold", "Montserrat-SemiBold", "Montserrat-Bold"])
F_BODY_REG = ftry(36, ["Inter-Regular", "Inter-Medium", "Montserrat-Regular", "DejaVuSans"])
F_SMALL = ftry(28, ["Inter-Medium", "Inter-Regular", "Montserrat-Medium"])
F_BADGE = ftry(22, ["Inter-Bold", "Montserrat-Bold"])
F_FOOT = ftry(24, ["Inter-Medium", "Inter-Regular", "Montserrat-Medium"])
F_TITLE = ftry(72, ["Inter-Bold", "Montserrat-Bold"])
F_H2 = ftry(56, ["Inter-Bold", "Montserrat-Bold"])
F_BIG = ftry(48, ["Inter-Bold", "Montserrat-Bold"])
F_XL = ftry(64, ["Inter-Bold", "Montserrat-Bold"])

def new_slide():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # top accent bar
    d.rectangle([0, 0, W, 8], fill=PURPLE_BORDER)
    return im, d

def badge(d, text="BEGINNER  •  MCP"):
    pad_x, pad_y = 22, 12
    bb = d.textbbox((0, 0), text, font=F_BADGE)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x, y = 64, 48
    d.rounded_rectangle([x, y, x + tw + pad_x * 2, y + th + pad_y * 2], radius=20, outline=PURPLE, width=2, fill=BADGE_BG)
    d.text((x + pad_x, y + pad_y - 1), text, font=F_BADGE, fill=PURPLE_SOFT)

def footer(d, page, total=5):
    d.text((64, H - 64), "@bytecodemedia", font=F_FOOT, fill=MUTED)
    label = f"{page}/{total}"
    bb = d.textbbox((0, 0), label, font=F_FOOT)
    d.text((W - 64 - (bb[2] - bb[0]), H - 64), label, font=F_FOOT, fill=MUTED)

def card(d, xyxy, outline=None, width=2):
    d.rounded_rectangle(xyxy, radius=28, fill=CARD, outline=outline or (40, 44, 56), width=width)

def text_width(d, text, fnt):
    bb = d.textbbox((0, 0), text, font=fnt)
    return bb[2] - bb[0]

def wrap_text(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_width(d, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(d, lines, x, y, fnt, fill, gap=12, center=False):
    cy = y
    for line in lines:
        if isinstance(line, (list, tuple)) and line and isinstance(line[0], tuple):
            # list of (text, color) segments on one line — left aligned from x
            cx = x
            if center:
                total = sum(text_width(d, t, fnt) for t, _ in line)
                cx = (W - total) // 2
            for t, c in line:
                d.text((cx, cy), t, font=fnt, fill=c)
                cx += text_width(d, t, fnt)
        else:
            tx = x
            if center:
                tx = (W - text_width(d, line, fnt)) // 2
            d.text((tx, cy), line, font=fnt, fill=fill)
        bb = d.textbbox((0, 0), "Ag", font=fnt)
        cy += (bb[3] - bb[1]) + gap
    return cy

# ---- Slide 1: Hook ----
im, d = new_slide()
badge(d)
d.text((64, 130), "What is", font=F_TITLE, fill=WHITE)
d.text((64, 210), "MCP?", font=F_TITLE, fill=PURPLE_SOFT)
d.text((64, 300), "Plain English. One idea.", font=F_SMALL, fill=GRAY)

card(d, [64, 380, 1016, 820], outline=PURPLE, width=3)
d.text((100, 430), "Custom glue = N × M mess", font=F_BIG, fill=WHITE)
d.text((100, 510), "MCP = one plug for tools", font=F_BIG, fill=TEAL)
lines = wrap_text(d, "An open standard so AI apps discover and use tools, data, and prompts the same way.", F_BODY_REG, 860)
draw_lines(d, lines, 100, 620, F_BODY_REG, GRAY, gap=10)
footer(d, 1)
im.save(OUT / "01.png", quality=95)

# ---- Slide 2: Definition ----
im, d = new_slide()
badge(d)
d.text((64, 130), "Simple definition", font=F_H2, fill=PURPLE_SOFT)
lines = [
    [("MCP = ", WHITE), ("Model Context", TEAL)],
    [("Protocol", TEAL), (" — a shared", WHITE)],
    [("language between AI apps", WHITE)],
    [("and the outside world.", WHITE)],
]
draw_lines(d, lines, 64, 240, F_BIG, WHITE, gap=14)

card(d, [64, 520, 1016, 860])
d.text((100, 560), "Think USB-C for AI", font=F_BIG, fill=YELLOW)
sub = wrap_text(d, "One connector shape. Many tools. Any compliant agent can plug in.", F_BODY_REG, 860)
draw_lines(d, sub, 100, 650, F_BODY_REG, GRAY, gap=10)
footer(d, 2)
im.save(OUT / "02.png", quality=95)

# ---- Slide 3: Three primitives ----
im, d = new_slide()
badge(d)
d.text((64, 130), "3 building blocks", font=F_H2, fill=PURPLE_SOFT)

items = [
    ("Tools", TEAL, "Actions the model can run\n(APIs, files, DB queries)"),
    ("Resources", YELLOW, "Read-only context\n(docs, schemas, records)"),
    ("Prompts", PURPLE_SOFT, "Reusable templates\n(workflows, few-shots)"),
]
y0 = 230
for title, color, desc in items:
    card(d, [64, y0, 1016, y0 + 180], outline=(40, 44, 56))
    d.ellipse([100, y0 + 70, 124, y0 + 94], fill=color)
    d.text((150, y0 + 36), title, font=F_BIG, fill=color)
    for i, line in enumerate(desc.split("\n")):
        d.text((150, y0 + 100 + i * 36), line, font=F_SMALL, fill=GRAY)
    y0 += 200
footer(d, 3)
im.save(OUT / "03.png", quality=95)

# ---- Slide 4: Why it matters ----
im, d = new_slide()
badge(d)
d.text((64, 130), "Why it matters", font=F_H2, fill=PURPLE_SOFT)

# Before / After cards
card(d, [64, 240, 508, 780], outline=(60, 64, 78))
d.text((100, 280), "Before", font=F_BIG, fill=GRAY)
before = [
    "Every agent × every tool",
    "= custom integration",
    "",
    "Fragile glue code",
    "Hard to reuse",
]
draw_lines(d, before, 100, 360, F_BODY_REG, WHITE, gap=16)

card(d, [572, 240, 1016, 780], outline=PURPLE, width=3)
d.text((608, 280), "With MCP", font=F_BIG, fill=TEAL)
after = [
    "Any MCP client",
    "↔ any MCP server",
    "",
    "Discover via tools/list",
    "Compose freely",
]
draw_lines(d, after, 608, 360, F_BODY_REG, WHITE, gap=16)
footer(d, 4)
im.save(OUT / "04.png", quality=95)

# ---- Slide 5: Takeaway ----
im, d = new_slide()
badge(d)
d.text((64, 130), "Takeaway", font=F_H2, fill=PURPLE_SOFT)

lines = [
    [("MCP = ", WHITE), ("USB-C for AI tools", TEAL)],
]
draw_lines(d, lines, 64, 240, F_XL, WHITE, gap=18)
lines2 = [
    "Agents plug into servers →",
    "get tools + data + prompts",
    "without custom glue.",
]
draw_lines(d, lines2, 64, 340, F_BIG, WHITE, gap=14)

card(d, [64, 560, 1016, 820], outline=PURPLE, width=2)
d.text((100, 610), "Save this if you're learning AI.", font=F_BIG, fill=YELLOW)
d.text((100, 700), "Follow @bytecodemedia for more.", font=F_BODY_REG, fill=GRAY)
footer(d, 5)
im.save(OUT / "05.png", quality=95)

print("Wrote:", sorted(p.name for p in OUT.glob("*.png")))
