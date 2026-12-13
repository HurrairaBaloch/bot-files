#!/usr/bin/env python3
"""CT-S-002 Kinetic Flat-Icon Short — minimalist flat icons, no characters/3D."""

from __future__ import annotations
import json, math, subprocess, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/youtube/cheertoons")
OUT = ROOT / "pipeline/exports/CT-S-002_kinetic"
ICONS = OUT / "icons"
FRAMES = OUT / "frames"
CLIPS = OUT / "clips"
AUDIO = OUT / "audio"
PROJ = ROOT / "pipeline/projects/CT-S-002"
PIPER = ROOT / "pipeline/tools/venv/bin/piper"
VOICE = ROOT / "pipeline/tools/voices/en_US-lessac-medium.onnx"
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
LENGTH_SCALE = 1.22
MIN_HOLD = 3.05
GAP = 0.22

# 10 beats → ~30–36s with holds
BEATS = [
    dict(id="01_mountain", line="Your goal feels huge?", caption="TOO BIG?", color=SOFT_CORAL, accent=CORAL),
    dict(id="02_checklist", line="Almost too big to start?", caption="WHERE TO BEGIN?", color=SOFT_YELLOW, accent=YELLOW),
    dict(id="03_freeze", line="You freeze.", caption="YOU FREEZE", color=SOFT_VIOLET, accent=VIOLET),
    dict(id="04_feet", line="Start where your feet are.", caption="START HERE", color=SOFT_MINT, accent=MINT),
    dict(id="05_notebook", line="Open the notebook.", caption="OPEN IT", color=SOFT_YELLOW, accent=YELLOW),
    dict(id="06_pencil", line="Write just one line.", caption="ONE LINE", color=SOFT_CORAL, accent=CORAL),
    dict(id="07_brave", line="Brave looks ordinary up close.", caption="BRAVE = ORDINARY", color=SOFT_VIOLET, accent=VIOLET),
    dict(id="08_stairs", line="That tiny step today?", caption="TINY STEP", color=SOFT_MINT, accent=MINT),
    dict(id="09_check", line="It still counts.", caption="STILL COUNTS", color=SOFT_YELLOW, accent=YELLOW),
    dict(id="10_cta", line="Follow CheerToons for daily cheer.", caption="FOLLOW FOR CHEER", color=SOFT_CORAL, accent=CORAL),
]

def ensure_dirs():
    for p in (ICONS, FRAMES, CLIPS, AUDIO, PROJ):
        p.mkdir(parents=True, exist_ok=True)

def rounded_rect(draw, xy, r, fill, outline=None, width=0):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)

def plate(draw, color):
    draw.ellipse([48, 48, 464, 464], fill=color)

def draw_mountain(draw):
    plate(draw, SOFT_CORAL)
    draw.polygon([(70, 390), (200, 150), (330, 390)], fill=CORAL)
    draw.polygon([(210, 390), (350, 110), (470, 390)], fill=(230, 80, 80, 255))
    draw.polygon([(200, 150), (168, 205), (232, 205)], fill=WHITE)
    draw.polygon([(350, 110), (318, 165), (382, 165)], fill=WHITE)

def draw_checklist(draw):
    plate(draw, SOFT_YELLOW)
    rounded_rect(draw, [130, 90, 390, 430], 22, WHITE, CHARCOAL, 7)
    items = [(True, CORAL), (False, COCOA), (False, COCOA), (False, COCOA)]
    for i, (done, col) in enumerate(items):
        y = 130 + i * 70
        draw.rectangle([160, y, 195, y + 32], outline=CORAL, width=5)
        if done:
            draw.line([(168, y + 16), (178, y + 26), (192, y + 8)], fill=MINT, width=5)
        draw.line([(220, y + 16), (360, y + 16)], fill=col, width=6)
    # giant "!" badge
    draw.ellipse([350, 60, 450, 160], fill=CORAL)
    try:
        f = ImageFont.truetype(FONT_BOLD, 72)
    except Exception:
        f = ImageFont.load_default()
    draw.text((378, 72), "!", font=f, fill=WHITE)

def draw_freeze(draw):
    plate(draw, SOFT_VIOLET)
    pts = [(150, 190), (300, 125), (430, 190), (430, 345), (280, 410), (150, 345)]
    draw.polygon(pts, fill=(200, 220, 255, 255), outline=VIOLET)
    draw.line([(150, 190), (280, 255), (430, 190)], fill=VIOLET, width=5)
    draw.line([(280, 255), (280, 410)], fill=VIOLET, width=5)
    draw.rounded_rectangle([215, 240, 250, 330], 8, fill=VIOLET)
    draw.rounded_rectangle([285, 240, 320, 330], 8, fill=VIOLET)

def draw_feet(draw):
    plate(draw, SOFT_MINT)
    def foot(ox, oy):
        draw.ellipse([ox, oy, ox + 95, oy + 150], fill=MINT)
        draw.ellipse([ox + 12, oy - 28, ox + 78, oy + 42], fill=(90, 185, 105, 255))
        for dx in (10, 32, 54, 74):
            draw.ellipse([ox + dx, oy + 128, ox + dx + 20, oy + 152], fill=(70, 160, 90, 255))
    foot(130, 200)
    foot(290, 250)

def draw_notebook(draw):
    plate(draw, SOFT_YELLOW)
    rounded_rect(draw, [135, 95, 400, 425], 24, CORAL, CHARCOAL, 8)
    draw.rectangle([135, 95, 175, 425], fill=(220, 70, 70, 255))
    for y in (155, 220, 285, 350, 400):
        draw.ellipse([150, y - 14, 185, y + 14], fill=YELLOW, outline=CHARCOAL, width=3)
    for y in (180, 240, 300, 360):
        draw.line([(205, y), (370, y)], fill=WHITE, width=6)

def draw_pencil(draw):
    plate(draw, SOFT_CORAL)
    rounded_rect(draw, [95, 290, 425, 410], 16, WHITE, CHARCOAL, 6)
    draw.line([(125, 350), (280, 350)], fill=CORAL, width=10)
    body = [(275, 115), (400, 200), (378, 232), (253, 147)]
    draw.polygon(body, fill=YELLOW, outline=CHARCOAL)
    draw.polygon([(253, 147), (210, 180), (238, 198), (275, 160)], fill=(232, 190, 120, 255), outline=CHARCOAL)
    draw.polygon([(210, 180), (188, 215), (238, 198)], fill=CHARCOAL)
    draw.polygon([(400, 200), (422, 182), (405, 155), (378, 172)], fill=CORAL, outline=CHARCOAL)

def draw_brave(draw):
    plate(draw, SOFT_VIOLET)
    draw.ellipse([105, 105, 405, 405], outline=VIOLET, width=10)
    def heart(cx, cy, s, fill):
        draw.ellipse([cx - s, cy - s // 2, cx, cy + s // 2], fill=fill)
        draw.ellipse([cx, cy - s // 2, cx + s, cy + s // 2], fill=fill)
        draw.polygon([(cx - s, cy), (cx + s, cy), (cx, cy + int(s * 1.35))], fill=fill)
    heart(215, 245, 72, CORAL)
    shield = [(315, 195), (405, 218), (392, 325), (360, 370), (328, 325)]
    draw.polygon(shield, fill=MINT, outline=CHARCOAL)
    draw.line([(360, 228), (360, 340)], fill=WHITE, width=7)
    draw.line([(332, 275), (388, 275)], fill=WHITE, width=7)

def draw_stairs(draw):
    plate(draw, SOFT_MINT)
    steps = [(110, 350, 220, 410), (220, 285, 330, 410), (330, 220, 440, 410)]
    cols = [MINT, (90, 185, 105, 255), (70, 160, 90, 255)]
    for (x0, y0, x1, y1), c in zip(steps, cols):
        draw.rectangle([x0, y0, x1, y1], fill=c, outline=CHARCOAL, width=5)
    # small foot on first step
    draw.ellipse([130, 310, 195, 355], fill=CORAL)

def draw_check(draw):
    plate(draw, SOFT_YELLOW)
    draw.ellipse([110, 110, 400, 400], fill=MINT, outline=CHARCOAL, width=10)
    draw.line([(175, 255), (235, 320), (350, 175)], fill=WHITE, width=28)

def draw_cta(draw):
    plate(draw, SOFT_CORAL)
    draw.polygon([(130, 215), (130, 305), (240, 282), (240, 238)], fill=CORAL, outline=CHARCOAL)
    draw.ellipse([90, 205, 155, 315], fill=CORAL, outline=CHARCOAL, width=5)
    for r in (45, 80, 115):
        draw.arc([240, 215 - r // 2, 240 + r, 300 + r // 2], -55, 55, fill=VIOLET, width=9)
    def star(cx, cy, r, fill):
        pts = []
        for i in range(10):
            ang = math.radians(-90 + i * 36)
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=fill)
    star(385, 155, 38, YELLOW)
    star(400, 330, 28, MINT)
    star(295, 135, 22, VIOLET)

ICON_DRAWERS = {
    "01_mountain": draw_mountain,
    "02_checklist": draw_checklist,
    "03_freeze": draw_freeze,
    "04_feet": draw_feet,
    "05_notebook": draw_notebook,
    "06_pencil": draw_pencil,
    "07_brave": draw_brave,
    "08_stairs": draw_stairs,
    "09_check": draw_check,
    "10_cta": draw_cta,
}

def make_icons():
    for bid, fn in ICON_DRAWERS.items():
        img = Image.new("RGBA", (ICON_SZ, ICON_SZ), (0, 0, 0, 0))
        fn(ImageDraw.Draw(img))
        img.save(ICONS / f"{bid}.png")
        print(f"icon {bid}")

def ease_out_back(t):
    c1 = 1.70158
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
        hold = max(MIN_HOLD, dur + 0.55)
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
    drift = int(28 * math.sin(frame_i / max(1, total) * math.pi * 2))
    cx, cy = W // 2 + drift, H // 2 - 140
    for r, a in ((720, 48), (500, 68), (320, 88)):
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
    # clean prior frames
    if out_dir.exists():
        for old in out_dir.glob("*.jpg"):
            old.unlink()
    out_dir.mkdir(parents=True, exist_ok=True)
    n = max(1, int(round(hold * FPS)))
    try:
        font_big = ImageFont.truetype(FONT_BOLD, 74)
    except Exception:
        font_big = ImageFont.truetype(FONT_REG, 74)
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
        pop_t = min(1.0, (fi / FPS) / 0.36)
        scale = 0.70 + 0.30 * ease_out_back(pop_t)
        scale = min(scale, 1.09)
        if pop_t >= 1.0:
            scale = 1.0 + 0.016 * math.sin((fi / FPS) * 2.8)

        slide_y = 0
        if beat["id"] in ("03_freeze", "04_feet"):
            slide_y = int((1 - ease_out_cubic(pop_t)) * 90)

        zoom = 1.0 + 0.028 * t
        bg = gradient_bg(beat["color"], fi, n)
        canvas = bg.convert("RGBA")

        iw = int(ICON_SZ * scale * 1.12)
        icon_r = icon.resize((iw, iw), Image.LANCZOS)
        ix = (W - iw) // 2
        iy = int(H * 0.30) - iw // 2 + slide_y
        canvas.paste(icon_r, (ix, iy), icon_r)

        if beat["id"] == "06_pencil":
            progress = ease_out_cubic(min(1.0, max(0, (fi / FPS - 0.35) / 1.0)))
            if progress > 0.02:
                line_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ld = ImageDraw.Draw(line_layer)
                lx0, ly = W // 2 - 230, int(H * 0.56)
                ld.line([(lx0, ly), (lx0 + int(460 * progress), ly)], fill=CORAL, width=14)
                canvas = Image.alpha_composite(canvas, line_layer)

        if logo and pop_t > 0.25:
            lw, lh = logo.size
            canvas.paste(logo, ((W - lw) // 2, int(H * 0.10)), logo)

        cap_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(cap_layer)
        cap_alpha = int(255 * ease_out_cubic(min(1.0, (fi / FPS) / 0.22)))
        lines = wrap_text(beat["caption"], font_big, W - 140, cd)
        line_h = 88
        total_h = line_h * len(lines)
        y0 = int(H * 0.70) - total_h // 2
        for li, line in enumerate(lines):
            tw = cd.textlength(line, font=font_big)
            x = (W - tw) / 2
            y = y0 + li * line_h
            pill_img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            pd = ImageDraw.Draw(pill_img)
            pd.rounded_rectangle(
                [x - 34, y - 14, x + tw + 34, y + 68],
                radius=26, fill=(*WHITE[:3], min(235, cap_alpha)),
            )
            cap_layer = Image.alpha_composite(cap_layer, pill_img)
            cd = ImageDraw.Draw(cap_layer)
            cd.text((x, y), line, font=font_big, fill=(*CHARCOAL[:3], cap_alpha))

        cd.text((40, H - 58), "@CheerToonsOfficial", font=font_wm, fill=(*COCOA[:3], 150))
        canvas = Image.alpha_composite(canvas, cap_layer)

        if zoom != 1.0:
            nw, nh = int(W * zoom), int(H * zoom)
            zoomed = canvas.resize((nw, nh), Image.LANCZOS)
            left, top = (nw - W) // 2, (nh - H) // 2
            canvas = zoomed.crop((left, top, left + W, top + H))

        canvas.convert("RGB").save(out_dir / f"f_{fi:04d}.jpg", quality=91, optimize=True)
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
    delay_ms = max(0, int((video_dur - 1.35) * 1000))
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
            end = start + dur + 0.12
            f.write(f"{i}\n{ts(start)} --> {ts(end)}\n{b['line']}\n\n")

def make_thumb():
    beat = BEATS[0]
    bg = gradient_bg(beat["color"], 0, 1)
    canvas = bg.convert("RGBA")
    icon = Image.open(ICONS / f"{beat['id']}.png").convert("RGBA").resize((620, 620), Image.LANCZOS)
    canvas.paste(icon, ((W - 620) // 2, 400), icon)
    cd = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(FONT_BOLD, 96)
    text = "TOO BIG?"
    tw = cd.textlength(text, font=font)
    x, y = (W - tw) / 2, 1160
    cd.rounded_rectangle([x - 40, y - 18, x + tw + 40, y + 108], 30, fill=WHITE)
    cd.text((x, y), text, font=font, fill=CHARCOAL)
    font2 = ImageFont.truetype(FONT_BOLD, 46)
    sub = "one tiny step"
    tw2 = cd.textlength(sub, font=font2)
    cd.text(((W - tw2) / 2, 1305), sub, font=font2, fill=CORAL)
    canvas.convert("RGB").save(OUT / "CT-S-002_thumb.jpg", quality=93)

def main():
    ensure_dirs()
    # wipe old beat dirs so frame counts don't leak
    for d in list(FRAMES.glob("beat_*")) + list(CLIPS.glob("beat_*.mp4")):
        if d.is_dir():
            for f in d.glob("*"):
                f.unlink()
            d.rmdir()
        elif d.is_file():
            d.unlink()
    print("=== icons ===")
    make_icons()
    print("=== VO ===")
    line_results = gen_vo_lines()
    voice = AUDIO / "voice.wav"
    starts, total_dur = concat_wavs(line_results, voice)
    print(f"VO timeline {total_dur:.2f}s")
    print("=== frames ===")
    clip_paths = []
    for i, (b, wav, dur, hold) in enumerate(line_results):
        # Match audio timeline: hold + inter-beat gap (except last)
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
    final = OUT / "CT-S-002_final.mp4"
    mux(silent, mix, final)
    write_srt(line_results, starts, OUT / "CT-S-002.srt")
    make_thumb()
    subprocess.run(["cp", "-f", str(voice), str(OUT / "voice.wav")])
    print(f"FINAL {final} duration={vdur:.2f}s")

if __name__ == "__main__":
    main()
