import sys, glob, numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation
def check(path, crop_overlay=True):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    mx, mn = a.max(2), a.min(2); sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    fig = (mn > 0.85) & (sat < 0.08)
    if crop_overlay:  # ignore overlay text bands (hook, HUD, captions/CTA) where white text lives
        fig[:560] = False; fig[1250:1480] = False
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = mx - mn + 1e-6
    h = np.where(mx == r, (60 * ((g - b) / d)) % 360, np.where(mx == g, 60 * ((b - r) / d) + 120, 60 * ((r - g) / d) + 240))
    yel = (h >= 30) & (h <= 65) & (sat > 0.35) & (mx > 0.35)
    near = binary_dilation(fig, iterations=24)
    return int((yel & near).sum()), int(fig.sum())
tot = 0; worst = (0, "")
files = sorted(glob.glob(sys.argv[1]))
for f in files:
    n, fp = check(f, crop_overlay=len(sys.argv) < 3)
    tot += n
    if n > worst[0]: worst = (n, f)
    if n: print("YELLOW", f, n)
print("frames", len(files), "total yellow px near figure", tot, "worst", worst)
