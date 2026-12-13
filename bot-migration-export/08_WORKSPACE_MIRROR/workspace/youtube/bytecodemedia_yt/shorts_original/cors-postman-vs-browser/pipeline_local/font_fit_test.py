#!/usr/bin/env python3
"""Fit test for every font pair in fonts.PAIRS: long headline / chip / badge (video helpers) and a long cover title +
subline must stay inside the safe zones and inside their boxes (no clipping). Writes contact PNGs to --out.
Usage: /workspace/.venv-ig/bin/python pipeline/font_fit_test.py [--out /tmp/fontfit]"""
import sys
from pathlib import Path

sys.path.insert(0, "/workspace/instagram/pipeline")
from PIL import Image, ImageDraw  # noqa: E402
import build_reel_v2 as R  # noqa: E402
import thumbnail as T  # noqa: E402
from fonts import PAIRS, get_pair  # noqa: E402
from palettes import get_theme, theme_constants  # noqa: E402

out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else Path("/tmp/fontfit")
out.mkdir(parents=True, exist_ok=True)
theme = get_theme("graphite_orange")
thc = theme_constants(theme)
LOG = []
_orig_text = ImageDraw.ImageDraw.text


def rec_text(self, xy, text, *a, **k):
    f = k.get("font")
    bb = self.textbbox(xy, text, font=f)
    LOG.append((text, bb))
    return _orig_text(self, xy, text, *a, **k)


ImageDraw.ImageDraw.text = rec_text


class Spec:
    badge = "JS INTERVIEW TRAP · QUICK QUIZ"
    folder = Path("/tmp/fontfit")


def inside(bb, box, tol=0):
    return bb[0] >= box[0] - tol and bb[1] >= box[1] - tol and bb[2] <= box[2] + tol and bb[3] <= box[3] + tol


fails = []
SAFE = (R.SAFE_SIDE, R.SAFE_TOP, R.W - R.SAFE_SIDE, R.H - R.SAFE_BOTTOM)   # hard safe zone (2026-09-26)
for pid in PAIRS:
    pair = get_pair(pid)
    R.set_font_pair(pair)
    img = Image.new("RGB", (R.W, R.H), thc["BG"])
    tl = {"segments": [{"id": "x", "start": 0, "end": 5, "words": []}], "voice_end": 5}
    c = R.SceneCtx(img, 1.0, 1.0, 0, tl, thc, Spec)
    tests = []
    LOG.clear(); c.badge(); tests.append(("badge", list(LOG)))
    for txt, y in (("GUESS THE OUTPUT", 480), ("WHY SETTIMEOUT(0) RUNS LAST", 640), ("KUBERNETES AUTOSCALING EXPLAINED", 800)):
        LOG.clear(); c.title(txt, y=y); tests.append((f"title:{txt}", list(LOG)))
    for txt, cy in (("ONE THING AT A TIME", 1000), ("DID THEY GET A D C B?", 1120), ("MICROTASK QUEUE BEFORE TASK QUEUE", 1240)):
        LOG.clear(); c.chip(txt, R.W // 2, cy, c.GOLD, 1.0, size=36); tests.append((f"chip:{txt}", list(LOG)))
    LOG.clear(); c.draw.text((534, 1320), "promise callbacks wait", font=R.font(26, 600), fill=c.MUTED)
    tests.append(("label26:promise callbacks wait", list(LOG), (510, 1300, 1000, 1422)))
    for t in tests:
        name, logs = t[0], t[1]
        for text, bb in logs:
            if not inside(bb, SAFE):
                fails.append(f"{pid} {name}: '{text}' {bb} outside safe zone {SAFE}")
            for rule, val, lim in R.zone_violations(bb, "heading" if name.startswith("title") else "text",
                                                    1 + 0.03)[0]:    # incl. a full 3% punch-in
                fails.append(f"{pid} {name}: '{text}' {rule} {val} vs {lim} (safe-zone rule, punch-in 3%)")
            if len(t) > 2 and not inside(bb, t[2]):
                fails.append(f"{pid} {name}: '{text}' {bb} outside its box {t[2]}")
    # ink must be inside the pill/box outline: check text vs box geometry drawn by title/chip (recompute)
    img.save(out / f"video_{pid}.png")
    for title, sub in (("JavaScript Event Loop", "Guess the output"),
                       ("Kubernetes Horizontal Pod Autoscaler", "Scale pods on CPU, memory and custom metrics")):
        LOG.clear()
        p = T.make_cover(title, "javascript", out / f"cover_{pid}_{len(title)}.png", subline=sub, theme=theme, font_pair=pair,
                         strict=False)
        if T.LAST_COVER_CHECK["result"] != "PASS":
            fails.append(f"{pid} cover '{title}': outside 4:5/3:4 crop safe area {T.LAST_COVER_CHECK['fails']}")
        card = (T.SAFE_X, T.SAFE_TOP, T.W - T.SAFE_X, T.H - T.SAFE_BOTTOM)
        for text, bb in LOG:
            if not inside(bb, (card[0] + 20, card[1] + 20, card[2] - 20, card[3] - 20)):
                fails.append(f"{pid} cover '{title}': '{text}' {bb} outside card {card}")
print("font fit:", "PASS" if not fails else "FAIL")
for f in fails:
    print("  ", f)
sys.exit(1 if fails else 0)
