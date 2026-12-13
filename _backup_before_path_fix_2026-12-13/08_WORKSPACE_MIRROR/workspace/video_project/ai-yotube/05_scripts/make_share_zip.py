"""Package the studio into one zip you can send to someone.

Left out on purpose: node_modules (recreated with `npm install`), caches, preview junk, raw renders, logs.
Usage: python make_share_zip.py [--no-references]   (--no-references also leaves out the reference .mp4 files)
Output: <parent of studio>/<studio-name>_share_<date>.zip
"""
import os
import sys
import zipfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
no_refs = "--no-references" in sys.argv
out = ROOT.parent / f"{ROOT.name}_share_{date.today().isoformat()}{'_lite' if no_refs else ''}.zip"

SKIP_DIRS = {"node_modules", ".hyperframes", "__pycache__", "_frames", ".remotion", ".git"}
SKIP_SUFFIX = ("_raw.mp4", ".pyc")
SKIP_NAMES = {"_render.log", "tts_test.mp3", "tts_test.vtt", "_list.txt"}
STORE = {".mp4", ".mp3", ".png", ".jpg", ".woff2", ".webm"}  # already compressed


def keep(p: Path) -> bool:
    rel = p.relative_to(ROOT)
    if SKIP_DIRS & set(rel.parts) or p.name in SKIP_NAMES or p.name.endswith(SKIP_SUFFIX):
        return False
    if no_refs and rel.parts[:1] == ("01_references",) and p.suffix == ".mp4":
        return False
    return p != out


files = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]  # never descend into node_modules etc.
    for name in filenames:
        p = Path(dirpath) / name
        if keep(p):
            files.append(p)
with zipfile.ZipFile(out, "w") as z:
    for p in files:
        mode = zipfile.ZIP_STORED if p.suffix.lower() in STORE else zipfile.ZIP_DEFLATED
        z.write(p, Path(ROOT.name) / p.relative_to(ROOT), compress_type=mode)

print(f"{len(files)} files -> {out}  ({out.stat().st_size / 1e6:.1f} MB)")
