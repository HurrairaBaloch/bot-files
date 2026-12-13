#!/usr/bin/env python3
"""plan_timeline.py — auto-cut a timeline.json from timings.json + whatever is in assets/.
Scene boundaries land on sentence ends nearest to --scene-len multiples. Assets are used in order
(assets/manifest.json, if present, is a list of {file, motion?, dim?, grade?, titles?: [...]} and wins;
otherwise sorted files in assets/ cycle). Hand-edit timeline.json afterwards — it's plain data.
Usage: python scripts/plan_timeline.py [--scene-len 9] [--transition crossfade|cut|dip] [--titles titles.json]
 titles.json = [{"text":"...","start":3.0,"end":6.0,"style":"kinetic","emphasis":["WORD"]}, ...] (global, not tied to scenes)
"""
import argparse, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
MOTIONS = ["push-in", "pan-left", "push-out", "pan-right", "drift", "pan-up", "push-in", "pan-down"]
EXT_V = {".mp4", ".mov", ".webm", ".mkv"}; EXT_I = {".jpg", ".jpeg", ".png", ".webp"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--timings", default=str(ROOT / "audio" / "timings.json"))
    ap.add_argument("--scene-len", type=float, default=9.0)
    ap.add_argument("--transition", default="crossfade"); ap.add_argument("--tdur", type=float, default=0.6)
    ap.add_argument("--titles", default=None)
    ap.add_argument("--dim", type=float, default=0.18)
    a = ap.parse_args()
    T = json.loads(Path(a.timings).read_text()); dur = T["duration"]; words = T["words"]
    man = ROOT / "assets" / "manifest.json"
    if man.exists(): items = json.loads(man.read_text())
    else:
        files = sorted(p.name for p in (ROOT / "assets").iterdir() if p.suffix.lower() in EXT_V | EXT_I)
        items = [{"file": f} for f in files]
    if not items: raise SystemExit("no assets in assets/")
    # candidate cut points = sentence-ending word ends (+ paragraph ends)
    cuts = [w["end"] + 0.15 for w in words if re.search(r"[.!?]$", w["w"])]
    bounds, nxt = [0.0], a.scene_len
    for c in cuts:
        if c >= nxt - a.scene_len * 0.35 and c - bounds[-1] >= a.scene_len * 0.55 and dur - c > a.scene_len * 0.4:
            bounds.append(c); nxt = c + a.scene_len
    bounds.append(dur)
    scenes = []
    for i in range(len(bounds) - 1):
        it = dict(items[i % len(items)])
        f = it.pop("file")
        kind = "video" if Path(f).suffix.lower() in EXT_V else "image"
        s = {"id": f"s{i+1:02d}", "start": round(bounds[i], 3), "end": round(bounds[i + 1], 3), "asset": f"assets/{f}", "kind": kind,
             "motion": it.pop("motion", MOTIONS[i % len(MOTIONS)]), "motionAmount": 0.12, "dim": it.pop("dim", a.dim),
             "transition": "cut" if i == 0 else it.pop("transition", a.transition), "transitionDur": a.tdur}
        s.update(it); scenes.append(s)
    tl = {"fps": 30, "width": 1920, "height": 1080, "duration": round(dur, 3), "audio": "audio/master.wav",
          "style": {"captionBottom": 170, "captionSize": 64, "vignette": 0.45, "scrim": 0.5, "gold": "#F5B700"}, "scenes": scenes}
    if a.titles: tl["titles"] = json.loads(Path(a.titles).read_text())
    (ROOT / "timeline.json").write_text(json.dumps(tl, indent=1))
    print(f"{len(scenes)} scenes over {dur:.1f}s ({len(items)} assets, cycling) -> timeline.json")

if __name__ == "__main__":
    main()
