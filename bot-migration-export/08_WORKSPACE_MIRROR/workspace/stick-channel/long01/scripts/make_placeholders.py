#!/usr/bin/env python3
"""Generate placeholder visuals (3 stills + 1 video clip) into a folder, for smoke tests only."""
import subprocess, sys, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets"); out.mkdir(parents=True, exist_ok=True)
F = "/workspace/stick-channel/branding/fonts/BebasNeue-Regular.ttf"
pals = [((18, 24, 58), (240, 140, 40)), ((10, 40, 50), (80, 200, 190)), ((40, 14, 40), (230, 90, 120))]
for i, (a, b) in enumerate(pals):
    W, H = 2400, 1350
    im = Image.new("RGB", (W, H)); px = im.load()
    for y in range(H):
        for x in range(0, W):
            k = (y / H) * 0.8 + (x / W) * 0.2
            px[x, y] = tuple(int(a[c] + (b[c] - a[c]) * k) for c in range(3))
    d = ImageDraw.Draw(im)
    for r in range(5):
        d.ellipse([W * (0.2 + 0.12 * r) - 260, H * 0.5 - 260 + 60 * math.sin(r + i), W * (0.2 + 0.12 * r) + 260, H * 0.5 + 260 + 60 * math.sin(r + i)], outline=(255, 255, 255), width=6)
    d.text((70, 60), f"PLACEHOLDER STILL {i+1}", font=ImageFont.truetype(F, 90), fill=(255, 255, 255))
    im.save(out / f"p{i+1}_still.jpg", quality=92)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "gradients=s=1920x1080:d=8:r=30:speed=0.04:c0=0x0b3a5e:c1=0xf5b700:nb_colors=2", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", str(out / "p4_clip.mp4")], check=True)
print("ok", sorted(x.name for x in out.iterdir()))
