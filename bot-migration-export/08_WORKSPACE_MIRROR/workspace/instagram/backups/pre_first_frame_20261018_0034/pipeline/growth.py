#!/usr/bin/env python3
"""Growth tooling for @bytecodemedia Reels / Shorts (added 2026-10-15). CPU only, free sources.
  keywords  : YouTube + Google autocomplete (suggestqueries) + Google Trends (pytrends 4.9.2) -> demand score, best search phrase
  covers    : 3 cover variants via thumbnail.make_cover, auto-pick by readability/contrast score (Pillow)
  retention : pattern-interrupt gate (max static gap <=3s; aim ~2s beats) + filler-free / curiosity hook checks + IG completion >25% target log
  comment   : pinned first-comment question -> out/first_comment.txt
CLI:
  growth.py keywords "python mutable default" [--json f]
  growth.py validate-topic "<topic>"          (exit 1 if low demand)
  growth.py hooks "<topic>" "<mistake>" [--out reels/<slug>/out]  (5 scored variants, auto-pick best -> hooks.txt)
  growth.py covers --out reels/<slug>/out --title "..." --topic python [--alt "..." --alt "..."]
  growth.py retention reels/<slug>/out/reel.mp4 --hook "..."
  growth.py comment --out reels/<slug>/out --topic "..." [--options "A|B"]
  growth.py captions --platform ig|fb --line1 "..." --cta "..." --topic "..." [--out dir]
"""
from __future__ import annotations
import re
import argparse, json, re, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "Mozilla/5.0"}
BEGINNER = ("interview", "beginner", "explained", "vs", "what is", "how", "why", "difference", "error", "tutorial")

def suggest(q: str, ds: str = "") -> list[str]:
    url = "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&q=" + urllib.parse.quote(q) + (f"&ds={ds}" if ds else "")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=8) as r:
            return json.loads(r.read().decode("utf-8", "ignore"))[1]
    except Exception:
        return []

def trends(terms: list[str]) -> dict:
    try:
        from pytrends.request import TrendReq
        p = TrendReq(hl="en-US", tz=300, timeout=(5, 10)); p.build_payload(terms[:5], timeframe="today 3-m")
        df = p.interest_over_time()
        return {t: round(float(df[t].mean()), 1) for t in terms[:5] if t in df}
    except Exception as e:
        return {"_error": str(e)[:120]}

def keywords(topic: str) -> dict:
    yt = suggest(topic, "yt"); g = suggest(topic)
    yti = suggest(topic + " interview", "yt")
    phrases = list(dict.fromkeys(yt + yti + g))
    beg = [p for p in phrases if any(b in p for b in BEGINNER)]
    best = (yt or g or [topic])[0]
    tr = trends(list(dict.fromkeys([topic, best])))
    tv = max([v for k, v in tr.items() if not k.startswith("_")] or [0])
    score = min(100, len(yt) * 5 + len(yti) * 3 + len(beg) * 2 + int(tv))
    return {"topic": topic, "demand_score": score, "best_search_phrase": best, "yt_suggest": yt, "yt_interview": yti,
            "google_suggest": g, "beginner_phrases": beg[:10], "trends_3m_mean": tr,
            "verdict": "HIGH" if score >= 55 else "OK" if score >= 35 else "LOW"}

# ---------- retention helpers + 5-hook auto-pick (2026-10-16 16:15) ----------
FILLER_RE = re.compile(
    r"^\s*(hey\s+(guys|everyone|folks)|hi\s+(guys|everyone|folks)|hello\b|welcome\b|"
    r"today\s+we(\'ll|\s+will)?|in\s+this\s+video|let\'?s\s+(talk|learn|dive|start)|"
    r"what\'?s\s+up|good\s+(morning|evening)|my\s+name\s+is|this\s+is\s+\w+\s+here|"
    r"subscribe|like\s+and\s+subscribe|before\s+we\s+(start|begin)|first\s+of\s+all)\b",
    re.I,
)
CURIOSITY = re.compile(r"\b(why|watch|wrong|trap|break|bug|secret|here's|until|but|actually|catch|stop|fix|nobody)\b|\?", re.I)
HOOK_FORMULAS = ("negative_contrast", "outcome_preview", "specific_problem", "curiosity_gap", "stakes_address")


def hooks(topic: str, mistake: str) -> list[str]:
    """Five hook formulas (growth tips 2026-10-16). Prefer calling hooks_scored()."""
    return [h["text"] for h in _hook_variants(topic, mistake)]


def _short_label(topic: str, mistake: str) -> str:
    """Prefer the concrete mistake; else strip leading Why/When/What from a long topic title."""
    m = (mistake or "").strip()
    if m and m.lower() not in (topic or "").lower():
        return m
    if m:
        return m
    t = (topic or "this").strip()
    t2 = re.sub(r"^(why|when|what|how|which)\s+", "", t, flags=re.I).strip()
    # trim to ~6 words for spoken naturalness
    words = t2.split()
    return " ".join(words[:6]) if words else "this"


def _hook_variants(topic: str, mistake: str) -> list[dict]:
    label = _short_label(topic, mistake)
    return [
        {"formula": "negative_contrast",
         "text": f"Stop writing {label} like this — it silently breaks your code and you won't see why."},
        {"formula": "outcome_preview",
         "text": f"Watch {label} blow up on the second call. Then you'll see the one-line fix."},
        {"formula": "specific_problem",
         "text": f"Your {label} keeps failing in prod. Here's the fix nobody mentions in tutorials."},
        {"formula": "curiosity_gap",
         "text": f"Why does {label} look fine until it isn't? You'll catch the trap in under a minute."},
        {"formula": "stakes_address",
         "text": f"You'd fail this {label} interview question. Most people miss the trap until it's too late."},
    ]


def hooks_scored(topic: str, mistake: str, out: str | Path | None = None, custom: list[dict] | None = None) -> dict:
    """Generate 5 hooks, score, auto-pick best. Optionally write out/hooks.txt for the CD pack.
    2026-10-17: `custom` = 5 topic-written variants ({formula, text}, one per HOOK_FORMULAS entry) scored + auto-picked
    by the same rules; used when the generic templates read wrong/misleading for the topic (C5)."""
    from viral_checks import hook_score, check_hook
    variants = []
    src = custom if custom else _hook_variants(topic, mistake)
    if custom and len(custom) != 5:
        raise SystemExit("custom hooks: need exactly 5 variants")
    for v in src:
        h = curiosity_rewrite(v["text"])
        hs = hook_score(h)
        fails = hook_retention(h) + (check_hook(h) if custom else [])
        variants.append({
            "formula": v["formula"], "text": h, "score": hs["score"], "band": hs["band"],
            "parts": hs["parts"], "fails": fails, "eligible": not fails,
        })
    eligible = [x for x in variants if x["eligible"]] or list(variants)
    picked = max(eligible, key=lambda x: x["score"])
    result = {
        "topic": topic, "mistake": mistake, "variants": variants, "picked": picked,
        "note": "auto-picked highest hook_score among variants that pass filler+curiosity; do not ask Waqas",
        "source": "custom topic variants (growth.py hooks --custom)" if custom else "growth.py templates",
    }
    if out:
        outd = Path(out); outd.mkdir(parents=True, exist_ok=True)
        lines = [
            f"topic: {topic}",
            f"mistake: {mistake}",
            f"picked_formula: {picked['formula']}",
            f"picked_score: {picked['score']} {picked['band']}",
            f"picked: {picked['text']}",
            f"source: {result['source']}",
            "",
            "all_variants:",
        ]
        for i, v in enumerate(variants, 1):
            tag = "PICKED" if v is picked or v["text"] == picked["text"] else ("FAIL" if v["fails"] else "ok")
            lines.append(f"{i}. [{v['formula']}] score={v['score']} {v['band']} ({tag})")
            lines.append(f"   {v['text']}")
            if v["fails"]:
                lines.append(f"   fails: {'; '.join(v['fails'])}")
        (outd / "hooks.txt").write_text("\n".join(lines) + "\n")
        (outd / "hooks.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def hook_retention(h: str) -> list[str]:
    errs = []
    if not (h or "").strip():
        return ["hook is empty"]
    if FILLER_RE.search(h):
        errs.append("hook starts with filler (greeting/intro/in this video) — payoff must be first 1s")
    if not CURIOSITY.search(h):
        errs.append("hook has no open loop/curiosity gap (why/wrong/trap/break/stop/?)")
    # First spoken words must not be soft openers even mid-phrase
    first3 = " ".join(re.findall(r"[A-Za-z']+", h)[:3]).lower()
    if first3.startswith(("hey ", "hi ", "hello", "welcome", "today", "so today")):
        errs.append("first spoken words are filler")
    return errs


def curiosity_rewrite(h: str) -> str:
    h = re.sub(
        r"^(today we('ll| will)? (learn|talk about)|in this video,?|hey guys,?|let's talk about)\s*",
        "", h, flags=re.I,
    ).strip()
    return h if hook_retention(h) == [] else f"{h.rstrip('.')}, but there's a catch you won't expect."



# ---------- 48h review fix 2026-10-17: early-payoff structure gate ----------
CONCRETE_SEG_IDS = ("demo", "bug", "step1", "problem", "code", "output", "wrong")
def early_payoff_check(video: str) -> dict:
    """FB 48h data (Oct 15-16): ~80% still watching at 3s but only ~22% by 7s; drop at 0:05-0:08,
    right where a second hook + restated question played and the actual bug only appeared at ~28s.
    Rule: the broken output/demo must be on screen by 6s (hard fail >10s); no hook2 + restated question."""
    bs = Path(video).with_name("build_summary.json")
    fails, warns = [], []
    try:
        segs = json.loads(bs.read_text()).get("segments") or []
    except Exception:
        segs = []
    if not segs:
        return {"fails": [], "warns": ["early_payoff_check: no segments in build_summary.json (manual check: bug/output visible by 6s)"]}
    ids = [str(x.get("id", "")).lower() for x in segs]
    first = next((x for x in segs if any(str(x.get("id", "")).lower().startswith(k) for k in CONCRETE_SEG_IDS)), None)
    pre = ids[: ids.index(str(first.get("id")).lower())] if first else ids
    if "hook2" in pre and ("q" in pre or "question" in pre):
        fails.append("early_payoff: double intro (hook2 + restated question) before the problem is shown; cut one")
    if first is None:
        warns.append("early_payoff: no demo/bug/step1 segment found")
    else:
        t = float(first.get("start") or 0)
        if t > 10:
            fails.append(f"early_payoff: first concrete scene '{first.get('id')}' starts at {t:.1f}s (>10s); show the broken output by 6s")
        elif t > 6:
            warns.append(f"early_payoff: first concrete scene starts at {t:.1f}s (target <=6s)")
    # Already-built/approved Reels (rendered before this rule) are advisory only, never held.
    try:
        import datetime as _dt
        if Path(video).stat().st_mtime < _dt.datetime(2026, 10, 17, 12, 0).timestamp():
            warns += [f + " [advisory: built before 2026-10-17 12:00 rule]" for f in fails]
            fails = []
    except Exception:
        pass
    return {"fails": fails, "warns": warns}

def retention(video: str, hook: str = "") -> dict:
    """Publish blocker: pacing + filler-free hook. Also logs IG completion target >25%."""
    rep = Path(video).with_name("pacing_report.json")
    r = subprocess.run(
        [sys.executable, str(HERE / "pacing_check.py"), video, "--json", str(rep)],
        capture_output=True, text=True,
    )
    fails = [] if r.returncode == 0 else [
        "pacing_check FAIL (static gap >3s / dead air / frame0): " + (r.stdout or r.stderr)[-300:]
    ]
    fails += hook_retention(hook) if hook else []
    _ep = early_payoff_check(video)
    fails += _ep["fails"]
    # Advisory pacing: aim ~2s beats (hard fail stays at 3s in pacing_check)
    pacing_warn = list(_ep["warns"])
    gap = None
    if rep.exists():
        try:
            pj = json.loads(rep.read_text())
            gap = (pj.get("max_static_gap") or {}).get("value")
            if gap is not None and float(gap) > 2.0:
                pacing_warn.append(f"max_static_gap {gap}s > 2.0s target (hard fail only at >3s)")
        except Exception:
            pass
    targets = {
        "ig_completion_rate_target": 0.25,
        "ig_completion_note": "Meta pushes Reels with completion >25%; optimise % watched, not total watch time",
        "pacing_beat_target_s": 2.0,
        "pacing_hard_fail_s": 3.0,
        "length_s": "35-55 (always under 60, clarity first)",
        "max_static_gap_s": gap,
        "pacing_warns": pacing_warn,
    }
    out_targets = Path(video).with_name("growth_targets.json")
    try:
        out_targets.write_text(json.dumps(targets, indent=2) + "\n")
    except Exception:
        pass
    return {
        "retention_ok": not fails,
        "fails": fails,
        "pacing_warns": pacing_warn,
        "growth_targets": targets,
    }


# ---------- platform-native captions (2026-10-16 16:15; hashtags + YT line unchanged) ----------
def platform_captions(line1: str, cta: str, platform: str, topic: str = "") -> dict:
    """Return IG (conversational) and FB (direct + ends with question) body lines.
    Does not touch hashtags or the YouTube deep-dive line."""
    base = (line1 or topic or "").strip().rstrip(".")
    cta_clean = (cta or "Send this to a friend who codes.").strip()
    ig_line1 = base if base else topic
    # Conversational IG: soft lead-in without filler greetings
    if not re.search(r"\byou\b", ig_line1, re.I):
        ig_line1 = f"Ever hit this? {ig_line1}"
    ig_cta = cta_clean if cta_clean else "Save this for your next interview."
    # Facebook: direct + must end with a question
    fb_line1 = base
    fb_cta = cta_clean
    if not fb_cta.rstrip().endswith("?"):
        # one question CTA for FB
        short = topic or base or "this"
        fb_cta = f"Have you hit this {short} bug before?"
    return {
        "instagram": {"line1": ig_line1, "cta": ig_cta, "tone": "conversational"},
        "facebook": {"line1": fb_line1, "cta": fb_cta, "tone": "direct_question"},
        "picked": "facebook" if str(platform).lower() in ("fb", "facebook") else "instagram",
    }


def write_platform_caption(out: str, line1: str, cta: str, tags: list[str], platform: str,
                           topic: str = "", slug: str = "") -> str:
    """Build platform-native caption into out/caption_seo.txt via viral_checks.compose_caption."""
    from viral_checks import compose_caption
    pc = platform_captions(line1, cta, platform, topic=topic)
    key = "facebook" if str(platform).lower() in ("fb", "facebook") else "instagram"
    body = pc[key]
    text = compose_caption(body["line1"], body["cta"], tags, topic=topic or line1,
                           platform=platform, slug=slug, record_yt=True)
    outd = Path(out); outd.mkdir(parents=True, exist_ok=True)
    (outd / "caption_seo.txt").write_text(text if text.endswith("\n") else text + "\n")
    (outd / "caption_platform.json").write_text(json.dumps(pc, indent=2) + "\n")
    return text

# ---------- covers ----------
def _lum(c): 
    c = [x / 255 for x in c]; c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def cover_score(path: Path, title: str) -> float:
    from PIL import Image, ImageFilter, ImageStat
    im = Image.open(path).convert("RGB"); sm = im.resize((270, 480))
    g = sm.convert("L"); px = sorted(g.getdata())
    dark = sm.getpixel((0, 0)); lo, hi = px[len(px) // 50], px[-len(px) // 50]
    contrast = (hi / 255 + .05) / (lo / 255 + .05)                   # global 2/98 percentile contrast ratio
    centre = g.crop((40, 120, 230, 360)); edge = ImageStat.Stat(centre.filter(ImageFilter.FIND_EDGES)).mean[0]
    words = len(title.split()); brevity = 10 if words <= 3 else 5 if words <= 5 else 0
    return round(min(contrast, 21) * 3 + min(edge, 40) * .8 + brevity, 2)

def covers(out: str, title: str, topic: str, alts: list[str]) -> dict:
    import thumbnail as T
    outd = Path(out); (outd / "covers").mkdir(parents=True, exist_ok=True)
    titles = list(dict.fromkeys([title] + alts))[:3]
    while len(titles) < 3: titles.append(titles[0])
    res = []
    for i, t in enumerate(titles):
        p = outd / "covers" / f"cover_{'abc'[i]}.png"
        try:
            T.make_cover(t, topic, p, strict=True); res.append({"file": str(p), "title": t, "score": cover_score(p, t)})
        except Exception as e:
            res.append({"file": str(p), "title": t, "error": str(e)[:150]})
    ok = [r for r in res if "score" in r]
    if not ok: raise SystemExit("no cover variant passed")
    best = max(ok, key=lambda r: r["score"])
    import shutil; shutil.copy(best["file"], outd / "cover.png")
    j = {"variants": res, "picked": best}; (outd / "cover_ab.json").write_text(json.dumps(j, indent=2)); return j

# ---------- first comment ----------
def comment(out: str, topic: str, options: str = "") -> str:
    q = f"Quick one: {options.replace('|', ' or ')}? Answer in one word 👇" if options else \
        f"Have you hit this {topic} bug before? Reply YES or NO 👇"
    q += "\nSave this for your next interview and send it to a dev friend."
    Path(out, "first_comment.txt").write_text(q + "\n"); return q

# ---------- C4 script variety (Creative Director fix 2026-10-16) ----------
STOCK_PHRASES = [r"\byour \w+ says\b", r"\bthis is the classic\b.*\binterview", r"^\s*picture\b", r"\bpicture this\b",
                 r"\bstep one\b", r"\bstep two\b", r"^\s*recap\b", r"\brecap[:,.]", r"\bone word\b[:.]?\s*$"]
REELS_DIR = Path(__file__).resolve().parent.parent / "reels"


def _grams(t: str, n: int = 3) -> set:
    w = re.findall(r"[a-z0-9']+", t.lower()); return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def script_variety(text: str, exclude: str = "", last: int = 5, max_overlap: float = 0.30) -> dict:
    """Flag stock phrases and >30% word-trigram overlap with each of the last 5 reels' script.txt."""
    stock = [p for p in STOCK_PHRASES for ln in text.splitlines() if re.search(p, ln, re.I)]
    prev = sorted((f for f in REELS_DIR.glob("*/script.txt") if f.parent.name != exclude),
                  key=lambda f: f.stat().st_mtime, reverse=True)[:last]
    g = _grams(text); ov = {}
    for f in prev:
        ov[f.parent.name] = round(len(g & _grams(f.read_text())) / max(1, len(g)), 3)
    worst = max(ov.values(), default=0.0)
    return {"ok": not stock and worst <= max_overlap, "stock_phrases": sorted(set(stock)), "overlap": ov,
            "max_overlap": worst, "limit": max_overlap}


# ---------- YouTube long-form deep-dive link (user rule 2026-10-16 12:55) ----------
# Caption text ONLY (never inside the video). Line: "Full deep dive on YouTube: <URL>"
YT_LINKS_PATH = HERE / "yt_longform_links.json"
YT_LOG_PATH = HERE / "yt_link_log.json"
YT_LINE_PREFIX = "Full deep dive on YouTube: "


def _load_yt_videos() -> list[dict]:
    if not YT_LINKS_PATH.exists():
        return []
    data = json.loads(YT_LINKS_PATH.read_text())
    return list(data.get("videos") or [])


def _load_yt_log() -> dict:
    if not YT_LOG_PATH.exists():
        return {"picks": []}
    try:
        return json.loads(YT_LOG_PATH.read_text())
    except Exception:
        return {"picks": []}


def _last_yt_url() -> str:
    picks = _load_yt_log().get("picks") or []
    return (picks[-1].get("url") if picks else "") or ""


_YT_STOP = {"the", "and", "for", "you", "your", "with", "that", "this", "from", "what", "when",
           "how", "why", "use", "uses", "using", "vs", "one", "into", "answer", "answers",
           "interview", "explained", "tutorial", "guide", "part", "rules", "wins", "which"}


def _score_yt(topic: str, video: dict) -> int:
    t = (topic or "").lower()
    score = 0
    for kw in video.get("keywords") or []:
        k = kw.lower().strip()
        if not k or len(k) < 4:
            continue
        if k in t:
            # Longer phrase matches dominate weak single words
            score += 5 + min(len(k), 40) // 2
    title = (video.get("title") or "").lower()
    for tok in re.findall(r"[a-z0-9+]{4,}", title):
        if tok in _YT_STOP:
            continue
        if tok in t:
            score += 2
    return score


def pick_yt_longform(topic: str = "", platform: str = "", slug: str = "", record: bool = True) -> dict | None:
    """Pick best-matching long video for topic; else rotate. Never repeat the previous URL (either platform)."""
    videos = _load_yt_videos()
    if not videos:
        return None
    last = _last_yt_url()
    candidates = [v for v in videos if v.get("url") and v["url"] != last] or list(videos)
    scored = sorted(candidates, key=lambda v: _score_yt(topic, v), reverse=True)
    best_score = _score_yt(topic, scored[0]) if scored else 0
    if best_score > 0:
        pick = scored[0]
        reason = "keyword_match"
    else:
        # rotate: next after last in full list order
        urls = [v["url"] for v in videos]
        if last in urls:
            idx = (urls.index(last) + 1) % len(urls)
            pick = videos[idx]
            if pick["url"] == last and len(videos) > 1:
                pick = videos[(idx + 1) % len(videos)]
        else:
            pick = candidates[0]
        reason = "rotate"
    entry = {
        "url": pick["url"],
        "id": pick.get("id"),
        "slug": pick.get("slug"),
        "title": pick.get("title"),
        "topic": topic,
        "platform": platform,
        "reel_slug": slug,
        "reason": reason,
        "score": best_score if reason == "keyword_match" else 0,
    }
    if record:
        from datetime import datetime, timezone, timedelta
        pkt = timezone(timedelta(hours=5))
        entry["at"] = datetime.now(pkt).strftime("%Y-%m-%dT%H:%M:%S+05:00")
        log = _load_yt_log()
        log.setdefault("picks", []).append(entry)
        YT_LOG_PATH.write_text(json.dumps(log, indent=2) + "\n")
    return entry


def yt_deep_dive_line(topic: str = "", platform: str = "", slug: str = "", record: bool = True) -> str:
    """Return 'Full deep dive on YouTube: <URL>' or '' if no catalog."""
    pick = pick_yt_longform(topic, platform=platform, slug=slug, record=record)
    return f"{YT_LINE_PREFIX}{pick['url']}" if pick else ""


def append_yt_deep_dive(caption: str, topic: str = "", platform: str = "", slug: str = "",
                        record: bool = True) -> str:
    """Insert the deep-dive line just before the hashtag block (keeps 5 hashtags working). Idempotent."""
    if not caption:
        return caption
    if YT_LINE_PREFIX in caption:
        return caption if caption.endswith("\n") else caption + "\n"
    line = yt_deep_dive_line(topic, platform=platform, slug=slug, record=record)
    if not line:
        return caption if caption.endswith("\n") else caption + "\n"
    lines = caption.replace("\r\n", "\n").rstrip("\n").split("\n")
    # Find first hashtag-only line
    insert_at = len(lines)
    for i, ln in enumerate(lines):
        s = ln.strip()
        if s.startswith("#") and re.match(r"^(#\w+\s*)+$", s):
            insert_at = i
            break
    # Ensure a blank line before the deep-dive and before hashtags
    out = lines[:insert_at]
    while out and out[-1] == "":
        out.pop()
    out.append("")
    out.append(line)
    out.append("")
    out.extend(lines[insert_at:])
    return "\n".join(out).rstrip() + "\n"

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("keywords"); a.add_argument("topic"); a.add_argument("--json")
    a = sp.add_parser("validate-topic"); a.add_argument("topic")
    a = sp.add_parser("hooks"); a.add_argument("topic"); a.add_argument("mistake"); a.add_argument("--out", default=""); a.add_argument("--custom", default="", help="JSON file: 5 [{formula,text}] topic variants")
    a = sp.add_parser("covers"); a.add_argument("--out", required=True); a.add_argument("--title", required=True); a.add_argument("--topic", required=True); a.add_argument("--alt", action="append", default=[])
    a = sp.add_parser("retention"); a.add_argument("video"); a.add_argument("--hook", default="")
    a = sp.add_parser("comment"); a.add_argument("--out", required=True); a.add_argument("--topic", required=True); a.add_argument("--options", default="")
    a = sp.add_parser("captions"); a.add_argument("--platform", required=True, choices=["ig", "fb", "instagram", "facebook"]); a.add_argument("--line1", required=True); a.add_argument("--cta", default=""); a.add_argument("--topic", default=""); a.add_argument("--out", default=""); a.add_argument("--tags", nargs="*", default=[])
    a = sp.add_parser("variety"); a.add_argument("script"); a.add_argument("--exclude", default="")
    a = sp.add_parser("yt-link"); a.add_argument("topic"); a.add_argument("--platform", default=""); a.add_argument("--slug", default=""); a.add_argument("--no-record", action="store_true")
    x = ap.parse_args()
    if x.cmd == "keywords":
        r = keywords(x.topic); s = json.dumps(r, indent=2); print(s)
        if x.json: Path(x.json).write_text(s)
    elif x.cmd == "validate-topic":
        r = keywords(x.topic); print(r["verdict"], r["demand_score"], r["best_search_phrase"]); sys.exit(r["verdict"] == "LOW")
    elif x.cmd == "hooks":
        r = hooks_scored(x.topic, x.mistake, out=x.out or None,
                         custom=json.loads(Path(x.custom).read_text()) if x.custom else None)
        print(json.dumps({"picked": r["picked"], "variants": [{"formula": v["formula"], "score": v["score"], "text": v["text"]} for v in r["variants"]]}, indent=2))
    elif x.cmd == "covers": print(json.dumps(covers(x.out, x.title, x.topic, x.alt)["picked"]))
    elif x.cmd == "variety":
        r = script_variety(Path(x.script).read_text(), x.exclude); print(json.dumps(r, indent=1)); sys.exit(0 if r["ok"] else 1)
    elif x.cmd == "retention":
        r = retention(x.video, x.hook); print(json.dumps(r)); sys.exit(0 if r["retention_ok"] else 1)
    elif x.cmd == "comment": print(comment(x.out, x.topic, x.options))
    elif x.cmd == "captions":
        pc = platform_captions(x.line1, x.cta, x.platform, topic=x.topic or x.line1)
        if x.out:
            tags = x.tags or ["#coding", "#programming", "#developer", "#softwareengineer", "#tech"]
            # Use real viral tags if available
            try:
                from seo_tags import pick_hashtags
                tags = pick_hashtags(x.topic or x.line1)
            except Exception:
                try:
                    from seo_tags import VIRAL_HASHTAG_POOL
                    tags = list(VIRAL_HASHTAG_POOL)[:5]
                except Exception:
                    pass
            text = write_platform_caption(x.out, x.line1, x.cta, tags, x.platform, topic=x.topic or x.line1)
            print(text)
        else:
            print(json.dumps(pc, indent=2))
    elif x.cmd == "yt-link":
        r = pick_yt_longform(x.topic, platform=x.platform, slug=x.slug, record=not x.no_record)
        print(json.dumps(r, indent=2)); sys.exit(0 if r else 1)
