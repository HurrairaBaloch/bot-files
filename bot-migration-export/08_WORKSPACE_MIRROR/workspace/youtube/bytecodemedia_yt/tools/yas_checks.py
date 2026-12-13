#!/usr/bin/env python3
"""yas_checks.py - run the youtube-agent-skill (YAS) helper scripts as real pipeline steps.

    python3 yas_checks.py <video_folder> [--title "..."] [--thumb "..."] [--long|--short] [--json]

Writes <video_folder>/YAS_REPORT.md and prints a short summary (or JSON with --json).
Steps: title.py (title + alts + thumb text), hookscore.py (first 2 sentences of transcript),
dead air (ffmpeg silencedetect on the mp4 + deadair.py on captions), chapters (validate YouTube
rules; draft with chapters.py when missing; long only), swipe.py (only if competitors.json /
collected.json exists in the folder). retention.py is NOT run here: run it at 48h on a Studio
retention CSV:  python3 <YAS>/yt-retention/retention.py retention.csv --transcript captions.srt
Advisory only: never blocks, never publishes. Exit 0 unless the folder is missing.
"""
import json, os, re, subprocess, sys

YAS = "/workspace/youtube/refs/youtube-agent-skill/skills"
PY = sys.executable

def run(args, timeout=300):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except Exception as e:
        return 99, "", str(e)

def rd(p):
    try: return open(p, encoding="utf-8").read()
    except Exception: return None

def rjson(p):
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return None

def srt_text(p):
    raw = rd(p) or ""
    out = [l.strip() for l in raw.splitlines()
           if l.strip() and "-->" not in l and not l.strip().isdigit() and l.strip() != "WEBVTT"]
    return " ".join(out)

def to_sec(t):
    p = [float(x) for x in t.strip().split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

def find_mp4(d):
    for n in ("video.mp4", "reel.mp4", "final.mp4"):
        if os.path.isfile(os.path.join(d, n)): return os.path.join(d, n)
    c = [f for f in os.listdir(d) if f.endswith(".mp4")]
    return os.path.join(d, sorted(c)[0]) if c else None

def duration(mp4):
    rc, o, _ = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4])
    try: return float(o.strip())
    except Exception: return None

def gather(d, title=None, thumb=None):
    meta = rjson(os.path.join(d, "meta.json")) or {}
    seo = rjson(os.path.join(d, "seo.json")) or {}
    t = title or (rd(os.path.join(d, "title.txt")) or "").strip() or meta.get("title") or seo.get("title")
    alts = meta.get("alt_titles") or seo.get("alternates") or []
    th = thumb or (rd(os.path.join(d, "thumb_text.txt")) or "").strip() or meta.get("thumb_text") or seo.get("thumb_text")
    desc = rd(os.path.join(d, "upload_description.txt")) or rd(os.path.join(d, "description.txt")) or meta.get("description") or seo.get("description") or ""
    tr = rd(os.path.join(d, "transcript.txt"))
    if not tr:
        for n in ("captions.srt", "captions.vtt"):
            if os.path.isfile(os.path.join(d, n)): tr = srt_text(os.path.join(d, n)); break
    if not tr and meta.get("source_path"):  # Shorts queue: fall back to the Reel source project
        sp = meta["source_path"]
        for c in (os.path.join(sp, "transcript.txt"), os.path.join(sp, "..", "script.txt")):
            if os.path.isfile(c):
                tr = rd(c); break
        if not tr:
            for n in ("captions.srt", "captions.vtt"):
                if os.path.isfile(os.path.join(sp, n)): tr = srt_text(os.path.join(sp, n)); break
    tr = "\n".join(l for l in (tr or "").splitlines() if not re.match(r"^\s*(#|\[|[A-Z_ ]{3,}:)", l))
    return meta, seo, t, alts, th, desc, re.sub(r"\s+", " ", tr).strip()

def chapters_from_desc(desc):
    ch = []
    for l in desc.splitlines():
        m = re.match(r"^\s*((?:\d+:)?\d{1,2}:\d{2})\s+(.+)$", l)
        if m: ch.append((to_sec(m.group(1)), m.group(1), m.group(2).strip()))
    return ch

def validate_chapters(ch, dur):
    probs = []
    if len(ch) < 3: probs.append("fewer than 3 chapters")
    if ch and ch[0][0] != 0: probs.append("first chapter is not 0:00")
    for i, c in enumerate(ch):
        end = ch[i + 1][0] if i + 1 < len(ch) else (dur or c[0] + 10)
        if end - c[0] < 10: probs.append("chapter %s '%s' is %.0fs (<10s)" % (c[1], c[2], end - c[0]))
        if len(c[2].split()) > 8: probs.append("chapter %s label >8 words (aim 3-5 word promise)" % c[1])
    return probs

def main(argv):
    a = list(argv)
    as_json = "--json" in a
    def opt(k):
        if k in a:
            i = a.index(k); v = a[i + 1]; del a[i:i + 2]; return v
    title, thumb = opt("--title"), opt("--thumb")
    force = "long" if "--long" in a else "short" if "--short" in a else None
    a = [x for x in a if not x.startswith("--")]
    if not a or not os.path.isdir(a[0]): print(__doc__); return 1
    d = os.path.abspath(a[0])
    meta, seo, t, alts, th, desc, tr = gather(d, title, thumb)
    mp4 = find_mp4(d); dur = duration(mp4) if mp4 else None
    kind = force or ("short" if (dur and dur <= 180 and os.path.basename(mp4 or "") != "video.mp4") or "/shorts_queue/" in d else "long")
    R = {"folder": d, "kind": kind, "duration_s": dur, "mp4": mp4, "steps": {}}
    md = ["# YAS_REPORT (youtube-agent-skill checks)", "", "Folder: `%s`  kind: **%s**  duration: %s s" % (d, kind, "%.1f" % dur if dur else "?"), ""]
    flags = []

    # 1 title.py
    titles = [x for x in [t] + list(alts) if x]
    if titles:
        res = []
        for i, x in enumerate(titles):
            cmd = [PY, f"{YAS}/yt-package/title.py", "--title", x, "--json"]
            if th and i == 0: cmd += ["--thumb", th]
            rc, o, e = run(cmd)
            try: r = json.loads(o)[0]
            except Exception: r = {"title": x, "error": (e or o)[-300:]}
            r["role"] = "main" if i == 0 else "alt"; res.append(r)
        R["steps"]["title"] = res
        md += ["## 1. Title + thumbnail (title.py)", "Thumb text: %s" % (th or "_not provided (add thumb_text.txt or --thumb)_"), ""]
        for r in res:
            md.append("- [%s] **%s** — score %s; issues: %s" % (r["role"], r.get("title"), r.get("score", "ERR"),
                      "; ".join(f"{k}: {v}" for k, v in r.get("issues", [])) or "none"))
        if res[0].get("score", 0) < 70: flags.append("title score %s < 70" % res[0].get("score"))
        if th and len(th.split()) > 3: flags.append("thumbnail text >3 words (%s)" % th)
    else:
        md += ["## 1. Title", "_no title found_"]; flags.append("no title found")

    # 2 hookscore.py on first 2 sentences
    md += ["", "## 2. Hook (hookscore.py, first 2 sentences)"]
    if tr:
        sents = re.split(r"(?<=[.?!])\s+", tr)
        hooks = [s for s in sents[:2] if s.strip()] + ([" ".join(sents[:2])] if len(sents) > 1 else [])
        rc, o, e = run([PY, f"{YAS}/yt-script/hookscore.py", "--json", "--hook", hooks[0]])
        res = []
        for h in hooks:
            rc, o, e = run([PY, f"{YAS}/yt-script/hookscore.py", "--json", "--hook", h])
            try: res.append(json.loads(o)[0])
            except Exception: res.append({"hook": h, "error": (e or o)[-300:]})
        R["steps"]["hook"] = res
        for r in res:
            p = r.get("properties", {})
            weak = min(p, key=p.get) if p else "?"
            md.append("- \"%s\" — **%s %s**, formula %s, weakest %s (%s)" % (r.get("hook"), r.get("verdict", "ERR"), r.get("band", ""),
                      r.get("formula", "?"), weak, p.get(weak, "?")))
        if res and res[-1].get("verdict", 0) < 55: flags.append("hook WEAK (%s): strengthen first line (advisory; score is a hint, not a gate)" % res[-1].get("verdict"))
    else:
        md.append("_no transcript.txt / captions found_"); flags.append("no transcript for hook score")

    # 3 dead air: ffmpeg silencedetect on mp4 + deadair.py on captions
    md += ["", "## 3. Dead air"]
    da = {}
    if mp4:
        rc, o, e = run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-af", "silencedetect=noise=-40dB:d=0.7", "-f", "null", "-"], timeout=600)
        sil = []
        for m in re.finditer(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", e):
            end, sd = float(m.group(1)), float(m.group(2)); sil.append((round(end - sd, 2), round(end, 2), round(sd, 2)))
        da["mp4_silences"] = sil
        tot = sum(s[2] for s in sil)
        md.append("- mp4 silencedetect (<-40 dB, ≥0.7 s): %d gaps, %.1f s total%s" % (len(sil), tot, "" if not sil else ": " + ", ".join("%.1f–%.1fs (%.1fs)" % s for s in sil[:12])))
        lead = [s for s in sil if s[0] < 0.5]
        if lead: flags.append("silence at start (%.1fs): hook must start <1s" % lead[0][2])
        if [s for s in sil if s[2] >= 1.5 and s[0] >= 0.5]: flags.append("silence ≥1.5s mid-video (check it's an intended beat)")
    srt = next((os.path.join(d, n) for n in ("captions.srt", "captions.vtt") if os.path.isfile(os.path.join(d, n))), None)
    if srt:
        rc, o, e = run([PY, f"{YAS}/yt-edit/deadair.py", srt, "--json"])
        try:
            j = json.loads(o); da["deadair_py"] = {"cuts": len(j["cuts"]), "removed": j["removed"], "kinds": {k: sum(1 for c in j["cuts"] if c["kind"] == k) for k in ("DEAD", "FILLER", "REPEAT")}}
            md.append("- deadair.py on %s: %d cuts (%s), %.2f s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)" %
                      (os.path.basename(srt), len(j["cuts"]), ", ".join(f"{k} {v}" for k, v in da["deadair_py"]["kinds"].items()), j["removed"]))
            if da["deadair_py"]["kinds"]["REPEAT"]: flags.append("deadair.py found %d REPEAT (restarted sentence)" % da["deadair_py"]["kinds"]["REPEAT"])
        except Exception: md.append("- deadair.py failed: %s" % (e or o)[-200:])
    R["steps"]["deadair"] = da

    # 4 chapters (long only)
    md += ["", "## 4. Chapters"]
    if kind == "long":
        ch = chapters_from_desc(desc)
        if not ch and seo.get("chapters"):
            ch = [(to_sec(c["t"]), c["t"], c["label"]) for c in seo["chapters"]]
        if ch:
            probs = validate_chapters(ch, dur)
            R["steps"]["chapters"] = {"count": len(ch), "problems": probs}
            md.append("- %d chapters in description: %s" % (len(ch), "VALID (00:00 first, ≥3, ≥10 s each)" if not [p for p in probs if "label" not in p] else "INVALID"))
            md += ["  - " + p for p in probs]
            if [p for p in probs if "label" not in p]: flags.append("chapters invalid: " + "; ".join(p for p in probs if "label" not in p))
        elif srt:
            rc, o, e = run([PY, f"{YAS}/yt-chapters/chapters.py", srt, "--target", "8"])
            R["steps"]["chapters"] = {"count": 0, "draft": o}
            md += ["- no chapters found: DRAFT from chapters.py below (retitle each as a 3-5 word promise, paste into description):", "```", o.strip(), "```"]
            flags.append("long video has no chapters (draft written in report)")
    else:
        md.append("- skipped (Short)")

    # 5 swipe.py
    md += ["", "## 5. Outliers (swipe.py)"]
    sw = next((os.path.join(d, n) for n in ("competitors.json", "collected.json") if os.path.isfile(os.path.join(d, n))), None)
    if sw:
        rc, o, e = run([PY, f"{YAS}/yt-viral/swipe.py", sw, "--min", "2.0"])
        md += ["```", (o or e).strip(), "```"]; R["steps"]["swipe"] = o
    else:
        md.append("- skipped: no competitors.json / collected.json in folder (used at topic-research time, see playbook 10.11)")

    md += ["", "## 6. Retention", "- Run at 48h on the Studio retention CSV: `python3 %s/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak)." % YAS]
    R["flags"] = flags
    summary = "YAS: " + ("; ".join(flags) if flags else "no flags")
    R["summary"] = summary
    md[4:4] = ["**Summary:** " + ("no flags" if not flags else ""), *["- ⚠ " + f for f in flags], "", "_Advisory checks: tech expert's APPROVE is still the gate._", ""]
    open(os.path.join(d, "YAS_REPORT.md"), "w").write("\n".join(md) + "\n")
    R["report"] = os.path.join(d, "YAS_REPORT.md")
    print(json.dumps(R, indent=1, ensure_ascii=False) if as_json else summary + "\n-> " + R["report"])
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
