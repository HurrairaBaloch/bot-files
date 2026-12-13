"""Merge per-video analysis.json + transcript json into ALL_SUMMARY.json and print a markdown table."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # studio root = parent of 05_scripts
OUT = ROOT / "01_references" / "analysis"
TR = ROOT / "06_transcripts"

rows, summary = [], {}
for d in sorted(OUT.glob("*/analysis.json")):
    name = d.parent.name
    a = json.loads(d.read_text(encoding="utf-8"))
    words = 0
    lang = "-"
    tj = TR / f"{name}.json"
    if tj.exists():
        t = json.loads(tj.read_text(encoding="utf-8"))
        lang = t.get("language", "-")
        words = sum(len(s["words"]) for s in t["segments"])
    dur = a["duration_s"]
    wps = round(words / dur, 2) if dur else 0
    a["words"], a["words_per_sec"], a["language"] = words, wps, lang
    summary[name] = a
    meta = a.get("meta") or {}
    title = (meta.get("title") or "")[:60].replace("|", "/")
    rows.append((name, f"{a['width']}x{a['height']}", f"{dur:.0f}s", a["fps"], a["scene_count"], a["avg_shot_len_s"], words, wps, lang, title))

(OUT / "ALL_SUMMARY.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
print("| video | size | length | fps | cuts | avg shot s | words | words/s | lang | title |")
print("|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print("| " + " | ".join(str(x) for x in r) + " |")
vals = [r for r in rows if r[0].startswith("instagram") and r[8] == "en"]
if vals:
    print("\nreels (english) avg words/s:", round(sum(r[7] for r in vals) / len(vals), 2))
