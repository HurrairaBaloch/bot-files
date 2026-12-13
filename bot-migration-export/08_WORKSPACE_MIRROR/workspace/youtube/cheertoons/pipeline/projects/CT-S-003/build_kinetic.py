#!/usr/bin/env python3
"""CT-S-003 Kinetic Short — FAST Amy VO, cartoon bounce, near-zero dead air."""

from __future__ import annotations
import json, math, subprocess, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/youtube/cheertoons")
OUT = ROOT / "pipeline/exports/CT-S-003_kinetic"
ICONS = OUT / "icons"
FRAMES = OUT / "frames"
CLIPS = OUT / "clips"
AUDIO = OUT / "audio"
PROJ = ROOT / "pipeline/projects/CT-S-003"
PIPER = ROOT / "pipeline/tools/venv/bin/piper"
VOICE = ROOT / "pipeline/tools/voices/en_US-amy-medium.onnx"
JINGLE = ROOT / "pipeline/audio/music/kenney_jingles/jingles_STEEL/jingles_STEEL01.ogg"
LOGO = ROOT / "brand/logo_1080.png"

CORAL = (255, 107, 107, 255)
YELLOW = (255, 217, 61, 255)
MINT = (107, 203, 119, 255)
VIOLET = (167, 139, 250, 255)
CREAM = (255, 248, 240, 255)
CHARCOAL = (45, 42, 50, 255)
WHITE = (255, 255, 255, 255)
COCOA = (92, 78, 78, 255)
SOFT_CORAL = (255, 180, 180, 255)
SOFT_YELLOW = (255, 236, 160, 255)
SOFT_MINT = (180, 230, 190, 255)
SOFT_VIOLET = (210, 195, 255, 255)

W, H = 1080, 1920
FPS = 30
ICON_SZ = 512
FONT_BOLD = "/usr/share/fonts/truetype/sand-box/google/Montserrat Alternates/MontserratAlternates-ExtraBold.ttf"
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

# FAST pacing (owner notes 2026-09-23)
LENGTH_SCALE = 0.92
MIN_HOLD = 1.05
MAX_HOLD = 1.85
SETTLE = 0.06          # tiny settle; next beat ASAP
GAP = 0.08             # ~80ms between beats (≤150ms)
POP_DUR = 0.22         # snappy cartoon pop
OVERSHOOT = 1.18       # bouncier than CT-S-002

BEATS = [
    dict(id="01_stop", line="Stop studying harder.", caption="STOP STUDYING HARDER", color=SOFT_CORAL, accent=CORAL),
    dict(id="02_this", line="Study like THIS.", caption="STUDY LIKE THIS", color=SOFT_YELLOW, accent=YELLOW),
    dict(id="03_timer", line="Set a 25-minute focus sprint.", caption="25-MIN SPRINT", color=SOFT_MINT, accent=MINT),
    dict(id="04_one", line="One topic. Timer on.", caption="ONE TOPIC", color=SOFT_VIOLET, accent=VIOLET),
    dict(id="05_phone", line="Phone face-down.", caption="PHONE DOWN", color=SOFT_CORAL, accent=CORAL),
    dict(id="06_teach", line="When it rings — teach it out loud.", caption="TEACH IT OUT LOUD", color=SOFT_YELLOW, accent=YELLOW),
    dict(id="07_messy", line="No notes. Messy is fine.", caption="MESSY IS FINE", color=SOFT_MINT, accent=MINT),
    dict(id="08_own", line="If you can teach it, you own it.", caption="YOU OWN IT", color=SOFT_VIOLET, accent=VIOLET),
    dict(id="09_sprint", line="Your next sprint starts now.", caption="START NOW", color=SOFT_MINT, accent=MINT),
    dict(id="10_cta", line="Follow CheerToons for daily cheer.", caption="FOLLOW FOR CHEER", color=SOFT_CORAL, accent=CORAL),
]

def ensure_dirs():
    for p in (ICONS, FRAMES, CLIPS, AUDIO, PROJ):
        p.mkdir(parents=True, exist_ok=True)

def plate(draw, color):
    # chunkier cartoon plate with thick outline ring
    draw.ellipse([40, 40, 472, 472], fill=color)
    draw.ellipse([52, 52, 460, 460], outline=WHITE, width=10)

def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)

def draw_stop(draw):
    """Stacked books + STOP hand — scroll-stop hook."""
    plate(draw, SOFT_CORAL)
    books = [
        (95, 310, 380, 375, CORAL),
        (110, 250, 365, 315, YELLOW),
        (125, 190, 350, 255, VIOLET),
        (140, 130, 335, 195, MINT),
    ]
    for x0, y0, x1, y1, c in books:
        draw.rounded_rectangle([x0, y0, x1, y1], 14, fill=c, outline=CHARCOAL, width=7)
        draw.line([(x0 + 22, (y0 + y1) // 2), (x1 - 22, (y0 + y1) // 2)], fill=WHITE, width=6)
    # STOP hand / badge
    draw.ellipse([300, 55, 460, 215], fill=CORAL, outline=CHARCOAL, width=8)
    draw.ellipse([325, 80, 435, 190], fill=WHITE)
    try:
        f = ImageFont.truetype(FONT_BOLD, 36)
    except Exception:
        f = ImageFont.load_default()
    draw.text((338, 110), "STOP", font=f, fill=CORAL)
    star(draw, 120, 90, 26, YELLOW)

def draw_this(draw):
    """Big arrow + sparkles — study like THIS."""
    plate(draw, SOFT_YELLOW)
    # fat cartoon arrow pointing down-right energy
    draw.polygon([(120, 160), (280, 160), (280, 110), (420, 230),
                  (280, 350), (280, 300), (120, 300)], fill=CORAL, outline=CHARCOAL)
    # inner highlight
    draw.polygon([(160, 195), (255, 195), (255, 165), (350, 230),
                  (255, 295), (255, 265), (160, 265)], fill=(255, 140, 140, 255))
    star(draw, 390, 120, 34, VIOLET)
    star(draw, 100, 360, 28, MINT)
    star(draw, 400, 380, 22, YELLOW)

def draw_timer(draw):
    """Chunky timer with 25."""
    plate(draw, SOFT_MINT)
    draw.ellipse([95, 110, 415, 430], fill=WHITE, outline=CHARCOAL, width=10)
    draw.ellipse([120, 135, 390, 405], fill=MINT, outline=CHARCOAL, width=6)
    draw.ellipse([155, 170, 355, 370], fill=WHITE)
    # dial mark
    draw.polygon([(255, 175), (270, 255), (240, 255)], fill=CORAL)
    draw.ellipse([240, 240, 270, 270], fill=CHARCOAL)
    # top button
    draw.rounded_rectangle([230, 70, 280, 120], 10, fill=CORAL, outline=CHARCOAL, width=5)
    draw.arc([210, 55, 300, 100], 200, 340, fill=COCOA, width=10)
    try:
        f = ImageFont.truetype(FONT_BOLD, 72)
    except Exception:
        f = ImageFont.load_default()
    draw.text((195, 285), "25", font=f, fill=CORAL)

def draw_one(draw):
    """Single lightbulb + small timer chip."""
    plate(draw, SOFT_VIOLET)
    draw.ellipse([130, 90, 380, 340], fill=YELLOW, outline=CHARCOAL, width=9)
    draw.ellipse([155, 115, 355, 315], fill=(255, 236, 140, 255))
    draw.arc([200, 170, 310, 260], 200, 340, fill=CORAL, width=8)
    draw.line([(255, 195), (255, 280)], fill=CORAL, width=7)
    draw.rounded_rectangle([205, 330, 305, 380], 10, fill=COCOA, outline=CHARCOAL, width=5)
    draw.rounded_rectangle([215, 380, 295, 420], 8, fill=CHARCOAL)
    # rays
    for ang in (210, 240, 270, 300, 330):
        rad = math.radians(ang)
        x0 = 255 + 140 * math.cos(rad); y0 = 215 + 140 * math.sin(rad)
        x1 = 255 + 185 * math.cos(rad); y1 = 215 + 185 * math.sin(rad)
        draw.line([(x0, y0), (x1, y1)], fill=VIOLET, width=8)
    # "1" chip
    draw.ellipse([360, 320, 455, 415], fill=MINT, outline=CHARCOAL, width=6)
    try:
        f = ImageFont.truetype(FONT_BOLD, 56)
    except Exception:
        f = ImageFont.load_default()
    draw.text((385, 335), "1", font=f, fill=WHITE)

def draw_phone(draw):
    """Phone face-down cartoon."""
    plate(draw, SOFT_CORAL)
    # phone body rotated-ish flat
    draw.rounded_rectangle([140, 130, 370, 400], 36, fill=CHARCOAL, outline=COCOA, width=8)
    draw.rounded_rectangle([160, 155, 350, 360], 24, fill=(70, 65, 80, 255))
    # camera bump (face-down cue)
    draw.ellipse([210, 175, 300, 245], fill=COCOA, outline=CHARCOAL, width=5)
    draw.ellipse([230, 190, 280, 235], fill=(40, 38, 48, 255))
    draw.ellipse([245, 202, 265, 222], fill=VIOLET)
    # DOWN arrow badge
    draw.ellipse([340, 340, 460, 460], fill=MINT, outline=CHARCOAL, width=7)
    draw.polygon([(400, 430), (370, 380), (430, 380)], fill=WHITE)
    draw.rectangle([388, 360, 412, 395], fill=WHITE)

def draw_teach(draw):
    """Megaphone + bell — teach when timer rings."""
    plate(draw, SOFT_YELLOW)
    # megaphone
    draw.polygon([(90, 200), (90, 310), (250, 350), (250, 160)], fill=CORAL, outline=CHARCOAL)
    draw.ellipse([220, 150, 290, 360], fill=YELLOW, outline=CHARCOAL, width=7)
    draw.rounded_rectangle([55, 230, 105, 280], 12, fill=COCOA, outline=CHARCOAL, width=5)
    for r in (40, 75, 110):
        draw.arc([280, 200 - r // 2, 280 + r, 300 + r // 2], -50, 50, fill=VIOLET, width=9)
    # bell
    draw.ellipse([330, 95, 450, 215], fill=MINT, outline=CHARCOAL, width=7)
    draw.polygon([(330, 160), (450, 160), (440, 230), (340, 230)], fill=MINT, outline=CHARCOAL)
    draw.ellipse([375, 220, 405, 250], fill=CORAL, outline=CHARCOAL, width=4)
    draw.arc([360, 70, 420, 110], 200, 340, fill=COCOA, width=8)
    star(draw, 120, 120, 22, YELLOW)

def draw_messy(draw):
    """Closed notes + happy face — messy is fine."""
    plate(draw, SOFT_MINT)
    draw.rounded_rectangle([110, 120, 380, 400], 22, fill=CORAL, outline=CHARCOAL, width=8)
    draw.rectangle([110, 120, 155, 400], fill=(220, 70, 70, 255))
    for y in (170, 230, 290, 350):
        draw.ellipse([122, y - 16, 152, y + 16], fill=YELLOW, outline=CHARCOAL, width=3)
    # scribble lines (messy)
    draw.line([(190, 200), (340, 185)], fill=WHITE, width=7)
    draw.line([(185, 255), (345, 270)], fill=WHITE, width=7)
    draw.line([(195, 315), (330, 300)], fill=WHITE, width=7)
    # smile badge
    draw.ellipse([320, 300, 455, 435], fill=YELLOW, outline=CHARCOAL, width=7)
    draw.ellipse([350, 340, 375, 365], fill=CHARCOAL)
    draw.ellipse([400, 340, 425, 365], fill=CHARCOAL)
    draw.arc([350, 355, 425, 410], 20, 160, fill=CHARCOAL, width=7)

def draw_own(draw):
    """Key + big check stamp."""
    plate(draw, SOFT_VIOLET)
    draw.ellipse([100, 100, 410, 410], outline=VIOLET, width=12)
    draw.ellipse([120, 155, 270, 305], fill=YELLOW, outline=CHARCOAL, width=8)
    draw.ellipse([155, 190, 235, 270], fill=SOFT_YELLOW, outline=CHARCOAL, width=5)
    draw.rounded_rectangle([245, 210, 420, 255], 10, fill=YELLOW, outline=CHARCOAL, width=6)
    draw.rectangle([365, 255, 395, 310], fill=YELLOW, outline=CHARCOAL, width=5)
    draw.rectangle([400, 255, 425, 285], fill=YELLOW, outline=CHARCOAL, width=5)
    draw.ellipse([295, 295, 440, 440], fill=MINT, outline=CHARCOAL, width=8)
    draw.line([(320, 365), (355, 405), (420, 320)], fill=WHITE, width=16)


def draw_sprint(draw):
    """Go sneakers / start flag — next sprint now."""
    plate(draw, SOFT_MINT)
    # flag
    draw.polygon([(120, 100), (120, 250), (280, 175)], fill=CORAL, outline=CHARCOAL)
    draw.rectangle([110, 100, 135, 400], fill=COCOA, outline=CHARCOAL, width=5)
    # sneaker
    draw.ellipse([220, 280, 420, 380], fill=YELLOW, outline=CHARCOAL, width=7)
    draw.polygon([(220, 320), (200, 360), (260, 360), (280, 320)], fill=CORAL, outline=CHARCOAL)
    draw.rounded_rectangle([300, 250, 380, 300], 20, fill=WHITE, outline=CHARCOAL, width=5)
    draw.line([(320, 270), (360, 270)], fill=VIOLET, width=5)
    draw.line([(320, 285), (355, 285)], fill=VIOLET, width=5)
    star(draw, 380, 140, 32, VIOLET)
    star(draw, 160, 320, 24, YELLOW)

def draw_cta(draw):
    plate(draw, SOFT_CORAL)
    draw.polygon([(125, 210), (125, 310), (245, 285), (245, 235)], fill=CORAL, outline=CHARCOAL)
    draw.ellipse([85, 200, 155, 320], fill=CORAL, outline=CHARCOAL, width=6)
    for r in (50, 90, 130):
        draw.arc([245, 210 - r // 2, 245 + r, 310 + r // 2], -55, 55, fill=VIOLET, width=10)
    star(draw, 390, 145, 40, YELLOW)
    star(draw, 405, 340, 30, MINT)
    star(draw, 290, 125, 24, VIOLET)

ICON_DRAWERS = {
    "01_stop": draw_stop,
    "02_this": draw_this,
    "03_timer": draw_timer,
    "04_one": draw_one,
    "05_phone": draw_phone,
    "06_teach": draw_teach,
    "07_messy": draw_messy,
    "08_own": draw_own,
    "09_sprint": draw_sprint,
    "10_cta": draw_cta,
}

def make_icons():
    for bid, fn in ICON_DRAWERS.items():
        img = Image.new("RGBA", (ICON_SZ, ICON_SZ), (0, 0, 0, 0))
        fn(ImageDraw.Draw(img))
        img.save(ICONS / f"{bid}.png")
        print(f"icon {bid}")

def ease_out_back(t, overshoot=1.70158):
    c1 = overshoot
    c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

def ease_out_cubic(t):
    return 1 - (1 - t) ** 3

def wav_duration(path):
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / float(w.getframerate())

def gen_vo_lines():
    results = []
    for i, b in enumerate(BEATS):
        wav = AUDIO / f"line_{i+1:02d}.wav"
        subprocess.run(
            [str(PIPER), "--model", str(VOICE), "--output_file", str(wav),
             "--length_scale", str(LENGTH_SCALE)],
            input=b["line"].encode(), check=True,
        )
        dur = wav_duration(wav)
        # beat ≈ spoken + tiny settle; clamp to punchy range; CTA can be a hair longer
        hold = dur + SETTLE
        if b["id"] == "10_cta":
            hold = max(hold, dur + 0.25)
        else:
            hold = min(MAX_HOLD, max(MIN_HOLD, hold))
        # never shorter than spoken audio
        hold = max(hold, dur + 0.05)
        results.append((b, wav, dur, hold))
        print(f"VO {i+1}: {dur:.2f}s hold={hold:.2f}s — {b['line']}")
    return results

def concat_wavs(line_results, out_path):
    params = None
    chunks = []
    starts = []
    t = 0.0
    for i, (b, wav, dur, hold) in enumerate(line_results):
        with wave.open(str(wav), "rb") as w:
            if params is None:
                params = w.getparams()
            data = w.readframes(w.getnframes())
        starts.append(t)
        chunks.append(data)
        silence_frames = int(params.framerate * max(0, hold - dur))
        if i < len(line_results) - 1:
            silence_frames += int(params.framerate * GAP)
        chunks.append(b"\x00" * (silence_frames * params.sampwidth * params.nchannels))
        t += hold + (GAP if i < len(line_results) - 1 else 0)
    with wave.open(str(out_path), "wb") as out:
        out.setparams(params)
        for c in chunks:
            out.writeframes(c)
    return starts, t

def gradient_bg(accent_soft, frame_i, total):
    img = Image.new("RGB", (W, H), CREAM[:3])
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    drift = int(32 * math.sin(frame_i / max(1, total) * math.pi * 2))
    cx, cy = W // 2 + drift, H // 2 - 140
    for r, a in ((740, 55), (520, 75), (340, 95)):
        od.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*accent_soft[:3], a))
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")

def wrap_text(text, font, max_w, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=font) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def render_beat_frames(beat, hold, beat_idx):
    icon = Image.open(ICONS / f"{beat['id']}.png").convert("RGBA")
    out_dir = FRAMES / f"beat_{beat_idx+1:02d}"
    if out_dir.exists():
        for old in out_dir.glob("*.jpg"):
            old.unlink()
    out_dir.mkdir(parents=True, exist_ok=True)
    n = max(1, int(round(hold * FPS)))
    # Hook beat: slightly larger caption
    cap_size = 70 if beat["id"] == "01_stop" else 74
    try:
        font_big = ImageFont.truetype(FONT_BOLD, cap_size)
    except Exception:
        font_big = ImageFont.truetype(FONT_REG, cap_size)
    try:
        font_wm = ImageFont.truetype(FONT_REG, 28)
    except Exception:
        font_wm = font_big

    logo = None
    if beat["id"] == "10_cta" and LOGO.exists():
        logo = Image.open(LOGO).convert("RGBA")
        logo.thumbnail((200, 200), Image.LANCZOS)

    for fi in range(n):
        t = fi / max(1, n - 1)
        pop_t = min(1.0, (fi / FPS) / POP_DUR)
        # cartoon bounce: start smaller, overshoot harder
        scale = 0.55 + 0.45 * ease_out_back(pop_t, overshoot=2.4)
        scale = min(scale, OVERSHOOT)
        if pop_t >= 1.0:
            # playful residual bounce
            scale = 1.0 + 0.028 * math.sin((fi / FPS - POP_DUR) * 9.0) * math.exp(-(fi / FPS - POP_DUR) * 2.2)

        slide_y = 0
        if beat["id"] in ("05_phone",):
            slide_y = int((1 - ease_out_cubic(pop_t)) * 110)

        zoom = 1.0 + 0.035 * t
        bg = gradient_bg(beat["color"], fi, n)
        canvas = bg.convert("RGBA")

        iw = int(ICON_SZ * scale * 1.15)
        icon_r = icon.resize((iw, iw), Image.LANCZOS)
        ix = (W - iw) // 2
        iy = int(H * 0.30) - iw // 2 + slide_y
        canvas.paste(icon_r, (ix, iy), icon_r)

        if logo and pop_t > 0.2:
            lw, lh = logo.size
            canvas.paste(logo, ((W - lw) // 2, int(H * 0.10)), logo)

        cap_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(cap_layer)
        cap_alpha = int(255 * ease_out_cubic(min(1.0, (fi / FPS) / 0.14)))
        lines = wrap_text(beat["caption"], font_big, W - 120, cd)
        line_h = 86
        total_h = line_h * len(lines)
        y0 = int(H * 0.70) - total_h // 2
        for li, line in enumerate(lines):
            tw = cd.textlength(line, font=font_big)
            x = (W - tw) / 2
            y = y0 + li * line_h
            # caption also pops up slightly
            y_off = int((1 - ease_out_back(min(1.0, pop_t), 1.8)) * 40)
            pill_img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            pd = ImageDraw.Draw(pill_img)
            pd.rounded_rectangle(
                [x - 36, y - 14 + y_off, x + tw + 36, y + 68 + y_off],
                radius=28, fill=(*WHITE[:3], min(240, cap_alpha)),
            )
            # coral accent outline on hook
            if beat["id"] == "01_stop":
                pd.rounded_rectangle(
                    [x - 36, y - 14 + y_off, x + tw + 36, y + 68 + y_off],
                    radius=28, outline=(*CORAL[:3], min(220, cap_alpha)), width=5,
                )
            cap_layer = Image.alpha_composite(cap_layer, pill_img)
            cd = ImageDraw.Draw(cap_layer)
            cd.text((x, y + y_off), line, font=font_big, fill=(*CHARCOAL[:3], cap_alpha))

        cd.text((40, H - 58), "@CheerToonsOfficial", font=font_wm, fill=(*COCOA[:3], 150))
        canvas = Image.alpha_composite(canvas, cap_layer)

        if zoom != 1.0:
            nw, nh = int(W * zoom), int(H * zoom)
            zoomed = canvas.resize((nw, nh), Image.LANCZOS)
            left, top = (nw - W) // 2, (nh - H) // 2
            canvas = zoomed.crop((left, top, left + W, top + H))

        canvas.convert("RGB").save(out_dir / f"f_{fi:04d}.jpg", quality=90, optimize=True)
    return n

def frames_to_clip(beat_idx, out_mp4):
    pattern = str(FRAMES / f"beat_{beat_idx+1:02d}" / "f_%04d.jpg")
    subprocess.run(
        ["ffmpeg", "-y", "-framerate", str(FPS), "-i", pattern,
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", str(FPS), str(out_mp4)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

def concat_clips(clip_paths, out_path):
    lst = PROJ / "concat.txt"
    with open(lst, "w") as f:
        for p in clip_paths:
            f.write(f"file '{p}'\n")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(out_path)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

def mix_audio(voice_wav, out_mix, video_dur):
    jingle_wav = AUDIO / "jingle.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(JINGLE), "-ar", "22050", "-ac", "1", str(jingle_wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    delay_ms = max(0, int((video_dur - 1.2) * 1000))
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(voice_wav), "-i", str(jingle_wav),
         "-filter_complex",
         f"[1:a]volume=0.18,adelay={delay_ms}|{delay_ms}[j];"
         f"[0:a][j]amix=inputs=2:duration=first:dropout_transition=0[a]",
         "-map", "[a]", str(out_mix)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

def mux(video, audio, out_mp4):
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(video), "-i", str(audio),
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out_mp4)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

def write_srt(line_results, starts, path):
    def ts(s):
        h = int(s // 3600); m = int((s % 3600) // 60); sec = int(s % 60); ms = int((s % 1) * 1000)
        return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"
    with open(path, "w") as f:
        for i, ((b, wav, dur, hold), start) in enumerate(zip(line_results, starts), 1):
            end = start + dur + 0.08
            f.write(f"{i}\n{ts(start)} --> {ts(end)}\n{b['line']}\n\n")

def make_thumb():
    beat = BEATS[0]
    bg = gradient_bg(beat["color"], 0, 1)
    canvas = bg.convert("RGBA")
    icon = Image.open(ICONS / f"{beat['id']}.png").convert("RGBA").resize((640, 640), Image.LANCZOS)
    canvas.paste(icon, ((W - 640) // 2, 320), icon)
    cd = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(FONT_BOLD, 72)
    lines = ["STOP STUDYING", "HARDER"]
    y = 1050
    for line in lines:
        tw = cd.textlength(line, font=font)
        x = (W - tw) / 2
        cd.rounded_rectangle([x - 36, y - 12, x + tw + 36, y + 82], 28, fill=WHITE, outline=CORAL, width=5)
        cd.text((x, y), line, font=font, fill=CHARCOAL)
        y += 100
    font2 = ImageFont.truetype(FONT_BOLD, 44)
    sub = "study like THIS"
    tw2 = cd.textlength(sub, font=font2)
    cd.text(((W - tw2) / 2, y + 10), sub, font=font2, fill=CORAL)
    canvas.convert("RGB").save(OUT / "CT-S-003_thumb.jpg", quality=93)

def main():
    ensure_dirs()
    # wipe old beats/icons from prior slow build
    for old in ICONS.glob("*.png"):
        old.unlink()
    for d in list(FRAMES.glob("beat_*")) + list(CLIPS.glob("beat_*.mp4")):
        if d.is_dir():
            for f in d.glob("*"):
                f.unlink()
            d.rmdir()
        elif d.is_file():
            d.unlink()
    print("=== icons (cartoon) ===")
    make_icons()
    print("=== VO (Amy 0.92) ===")
    line_results = gen_vo_lines()
    voice = AUDIO / "voice.wav"
    starts, total_dur = concat_wavs(line_results, voice)
    print(f"VO timeline {total_dur:.2f}s")
    print("=== frames ===")
    clip_paths = []
    for i, (b, wav, dur, hold) in enumerate(line_results):
        vis = hold + (GAP if i < len(line_results) - 1 else 0)
        n = render_beat_frames(b, vis, i)
        clip = CLIPS / f"beat_{i+1:02d}.mp4"
        frames_to_clip(i, clip)
        clip_paths.append(clip)
        print(f"clip {i+1}: {n}f ({n/FPS:.2f}s) vis={vis:.2f}")
    silent = PROJ / "video_silent.mp4"
    concat_clips(clip_paths, silent)
    vdur = float(json.loads(subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(silent)]
    ))["format"]["duration"])
    mix = AUDIO / "mix.wav"
    mix_audio(voice, mix, vdur)
    final = OUT / "CT-S-003_final.mp4"
    mux(silent, mix, final)
    write_srt(line_results, starts, OUT / "CT-S-003.srt")
    make_thumb()
    subprocess.run(["cp", "-f", str(voice), str(OUT / "voice.wav")])
    print(f"FINAL {final} duration={vdur:.2f}s")

if __name__ == "__main__":
    main()
