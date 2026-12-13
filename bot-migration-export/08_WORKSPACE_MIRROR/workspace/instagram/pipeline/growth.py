#!/usr/bin/env python3
"""Growth tooling for @bytecodemedia Reels / Shorts (added 2026-10-15). CPU only, free sources.
  keywords  : YouTube + Google autocomplete (suggestqueries) + Google Trends (pytrends 4.9.2) -> demand score, best search phrase
  covers    : 3 cover variants via thumbnail.make_cover, auto-pick by readability/contrast score (Pillow)
  retention : pattern-interrupt gate (max static gap <=3s; aim ~2s beats) + filler-free / curiosity hook checks + IG completion >25% target log + first_frame_check (0s topic+problem title) + early_payoff_check (6s)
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
    # 2026-10-18 48h review: FB drop moved to 0:04-0:05 (Java Reel: 73% at 3s, 46% at 4s, 31% at 5s), exactly where line 2
    # opened with a rhetorical "Why ...?". Line 2 must OPEN with the proof/broken output; any why-question comes after it.
    try:
        _sc = Path(video).resolve().parent.parent / "script.txt"
        _l2 = [l.strip() for l in _sc.read_text().splitlines() if l.strip()][1] if _sc.exists() else ""
        _first = re.split(r"(?<=[.?!])\s+", _l2)[0] if _l2 else ""
        if _first and (_first.endswith("?") or re.match(r"(?i)^(why|what|how|do you|did you|guess)\b", _first)):
            _msg = f"early_payoff: line 2 opens with a question ('{_first[:60]}'); open line 2 with the proof/output (e.g. 'Run it: only Ana comes back.'), ask why after"
            if Path(video).stat().st_mtime >= __import__("datetime").datetime(2026, 10, 18, 12, 0).timestamp():
                fails.append(_msg)
            else:
                warns.append(_msg + " [advisory: built before 2026-10-18 12:00 rule]")
    except Exception:
        pass
    # Already-built/approved Reels (rendered before this rule) are advisory only, never held.
    try:
        import datetime as _dt
        if Path(video).stat().st_mtime < _dt.datetime(2026, 10, 17, 12, 0).timestamp():
            warns += [f + " [advisory: built before 2026-10-17 12:00 rule]" for f in fails]
            fails = []
    except Exception:
        pass
    return {"fails": fails, "warns": warns}


# ---------- first-frame title card gate 2026-10-18 (tech expert CD hard rule) ----------
# First frame (0-1s) must show big phone-readable text naming TOPIC + PROBLEM
# (e.g. "JAVA == BUG", "= NULL FINDS 0 ROWS"). No dense terminal openers, no vague
# labels like "Sneaky Conversion". Keep early_payoff_check (6s) too.
VAGUE_FIRST_FRAME_RE = re.compile(
    r"^(sneaky(\s+conversion)?|secret(\s+tip)?|watch\s+this|must\s+know|pro\s+tip|"
    r"quick\s+tip|did\s+you\s+know|one\s+weird\s+trick|mind\s+blown|gotcha|tip|"
    r"hack|trick|conversion)$",
    re.I,
)
DENSE_TERMINAL_HINT = re.compile(r"(terminal|console|shell|\$\s|>>>|npm\s|pip\s|kubectl)", re.I)

def first_frame_title_ok(text: str) -> list[str]:
    """Validate the on-screen first-frame title: 2-8 words naming topic AND problem."""
    errs = []
    flat = " ".join((text or "").replace("\n", " ").split())
    if not flat:
        return ["first_frame: title text is empty"]
    words = flat.split()
    if not (2 <= len(words) <= 8):
        errs.append(f"first_frame: title must be 2-8 words naming topic+problem, got {len(words)}: {flat!r}")
    if VAGUE_FIRST_FRAME_RE.match(flat.strip()):
        errs.append(f"first_frame: vague label banned (name the topic AND the problem): {flat!r}")
    # Reject pure filler / soft abstract words with no concrete token
    concrete = bool(re.search(
        r"(==|!=|===|!==|=|NULL|BUG|ERROR|0\s*ROWS?|404|410|400|401|403|500|"
        r"CRASH|BREAK|FAIL|WRONG|LEAK|DEADLOCK|TIMEOUT|INJECT|OVERFLOW|RACE|"
        r"RESET|REVERT|EQUALS|MUTABLE|CACHE|SYNC|ASYNC|\d)",
        flat, re.I,
    )) or any(w.isupper() and len(w) >= 2 for w in words)
    if not concrete and len(words) <= 3:
        errs.append(f"first_frame: title doesn't name a concrete topic+problem: {flat!r}")
    return errs

def _ocr_frame(path: Path) -> str:
    """Best-effort OCR of a PNG. Returns '' if no OCR tool is available."""
    if not path or not Path(path).exists():
        return ""
    path = Path(path)
    # tesseract CLI
    try:
        r = subprocess.run(["tesseract", str(path), "stdout", "--psm", "6"],
                           capture_output=True, text=True, timeout=20)
        if r.returncode == 0 and r.stdout.strip():
            return " ".join(r.stdout.split())
    except Exception:
        pass
    try:
        import pytesseract
        from PIL import Image
        return " ".join(pytesseract.image_to_string(Image.open(path)).split())
    except Exception:
        return ""

TECH_TERM_RE = re.compile(r"\b(python|sql|mysql|postgres(ql)?|sqlite|js|javascript|typescript|ts|java|kotlin|go|golang|rust|"
    r"c\+\+|c#|php|ruby|swift|http|https|rest|api|git|github|docker|kubernetes|k8s|linux|bash|react|node(\.js)?|css|html|"
    r"dns|tcp|redis|json|llm|ai|regex|cors|jwt|oauth)\b", re.I)

def first_frame_tech_ok(text: str, kicker: str = "") -> list[str]:
    """HARD rule (tech expert 2026-10-20): frame-0 text must name the language/tech."""
    flat = " ".join(f"{text or ''} {kicker or ''}".split())
    if not TECH_TERM_RE.search(flat.replace("C++", "c++ ")):
        return [f"first_frame: frame 0 must name the language/tech (Python, SQL, JS, Java, HTTP, git...): {flat!r}"]
    return []

def code_ligature_check() -> list[str]:
    """HARD rule (tech expert 2026-10-20): code cards must render => != >= as separate glyphs (no liga/calt)."""
    try:
        import sys as _s
        _s.path.insert(0, str(Path(__file__).resolve().parent))
        import v4.formats.base  # noqa: F401  (installs the no-ligature patch)
        from PIL import Image as _I, ImageDraw as _D, ImageChops as _C
        from fonts import load_mono
        f = load_mono(80)
        def r(**k):
            im = _I.new("L", (420, 120)); _D.ImageDraw.text(_D.Draw(im), (10, 10), "=> != >= ===", 255, f, **k); return im
        if _C.difference(r(), r(features=["-liga", "-calt", "-dlig"])).getbbox():   # positional path too (TrackDraw)
            return ["code_ligatures: code font renders ligatures (=> etc.) — disable liga/calt"]
    except Exception as e:
        return [f"code_ligatures: check failed to run: {e}"]
    return []

_OUTPUT_TOKEN = re.compile(r"\d|\b(true|false|null|none|undefined|nan|error|exception|crash(ed)?|empty|zero)\b", re.I)


def first_frame_output_ok(text: str, sub: str = "", sub_at=None) -> list:
    """48h review 2026-10-20 (soft rule): frame 0 should show a CONCRETE wrong output
    (a number, true/false/null/undefined, an error) in the title or in a sub visible at 0s.
    FB Oct 18: LEFT JOIN with '3 users in, 1 row out' on frame 0 = 278 views; PUT vs PATCH
    ('PUT wiped other fields', sub only after 0s) = 27 views. Returns warnings, not fails."""
    shown = text or ""
    if sub and sub_at in (None, "", "null", 0, 0.0):
        shown += " " + sub
    # 48h review 2026-10-21: topic numbers are not output. HTTP status codes (301/302/404/429...)
    # in the title passed this check trivially; FB 302 POST->GET Reel had the lowest 3s hold (5.8%).
    probe = re.sub(r"\b[1-5]\d\d\b", " ", shown)
    if _OUTPUT_TOKEN.search(probe):
        return []
    return ["first_frame_output: frame 0 shows no concrete wrong output (number / true/false/null / error). "
            "Put the broken result on frame 0, e.g. '3 users in, 1 row out' as a sub with sub_at=None"]


def first_frame_check(video: str) -> dict:
    """Hard fail if the 0s frame lacks large topic+problem title text (CD rule 2026-10-18).
    Prefers OCR of frame0 / evidence t0.0s.png; falls back to build_summary.json first_frame metadata."""
    vid = Path(video)
    out = vid.parent
    fails, warns, meta_text, ocr_text, source = [], [], "", "", ""
    # 1) metadata from build
    bs = out / "build_summary.json"
    ff = {}
    try:
        summary = json.loads(bs.read_text()) if bs.exists() else {}
        ff = summary.get("first_frame") or {}
        meta_text = (ff.get("text") or "").strip()
        if ff.get("kind") == "code" or ff.get("dense_terminal"):
            fails.append("first_frame: dense terminal / code opener banned — use a Big topic+problem title card")
        if ff.get("text_at") not in (None, "", "null"):
            fails.append("first_frame: title must be visible on frame 0 (text_at=None, no fade-in)")
        if meta_text:
            source = "build_summary.first_frame.text"
            fails += first_frame_title_ok(meta_text)
            fails += first_frame_tech_ok(meta_text, ff.get("kicker", ""))
            warns += first_frame_output_ok(meta_text, ff.get("sub", ""), ff.get("sub_at"))
        elif not ff:
            warns.append("first_frame_check: no first_frame block in build_summary.json")
    except Exception as e:
        warns.append(f"first_frame_check: build_summary read failed: {e}")
    # 2) OCR if available
    candidates = [
        out / "qa" / "frame0.png",
        out.parent / "evidence" / "frames" / "t0.0s.png",
        out.parent / "evidence" / "frames" / "t0s.png",
        out / "qa" / "00_hook_a_start.png",
    ]
    for c in candidates:
        ocr_text = _ocr_frame(c)
        if ocr_text:
            source = source or f"ocr:{c.name}"
            # OCR is advisory confirmation: if metadata passed but OCR finds nothing letter-like, warn
            if len(re.findall(r"[A-Za-z0-9=]", ocr_text)) < 4:
                warns.append(f"first_frame: OCR of {c.name} found little text ({ocr_text[:60]!r})")
            elif not meta_text:
                fails += first_frame_title_ok(ocr_text)
                # OCR noise: demote hard fails from OCR-only to warns unless clearly empty
                if fails and not meta_text:
                    # keep concrete fails; if OCR garbled a real title, soften
                    pass
            break
    fails += code_ligature_check()
    if not meta_text and not ocr_text:
        fails.append("first_frame: no large title text found (no metadata, no OCR) — render a Big topic+problem card from frame 0")
    # Already-built Reels before this rule are advisory only
    try:
        import datetime as _dt
        cutoff = _dt.datetime(2026, 10, 18, 8, 12).timestamp()
        if vid.exists() and vid.stat().st_mtime < cutoff:
            warns += [f + " [advisory: built before 2026-10-18 08:12 rule]" for f in fails]
            fails = []
    except Exception:
        pass
    return {
        "fails": fails,
        "warns": warns,
        "meta_text": meta_text,
        "ocr_text": ocr_text[:200] if ocr_text else "",
        "source": source,
        "first_frame_ok": not fails,
    }

def tech_spelling_check(video: str) -> dict:
    """HARD gate (2026-10-21): kinetic caption words (audio/timeline.json, whisper-derived), caption_track.json if any,
    and on-screen text (build_summary first_frame text/kicker/sub, hook.txt) must use canonical brand/tech spelling.
    The v4 builder auto-corrects via tech_spelling.correct_words before render; any remaining miss fails."""
    import tech_spelling as TS
    out = Path(video).parent
    fails, warns, sources = [], [], []
    for tl in (out.parent / "audio" / "timeline.json", out / "caption_track.json"):
        try:
            if tl.exists():
                j = json.loads(tl.read_text())
                segs = j.get("segments", j if isinstance(j, list) else [])
                for sg in segs:
                    ws = sg.get("words", []) if isinstance(sg, dict) else []
                    toks = [(w[0], w[2]) if isinstance(w, list) else (w.get("s"), w.get("w")) for w in ws]
                    txt = " ".join(str(t) for _, t in toks)
                    for m in TS.find_misses(txt):
                        t0 = next((s for s, t in toks if m.split("'")[1].split()[0].lower() in str(t).lower()), None)
                        fails.append(f"tech_spelling: caption {m} (seg {sg.get('id')}, ~{t0}s)")
                sources.append(tl.name)
        except Exception as e:
            warns.append(f"tech_spelling: {tl.name} read failed: {e}")
    try:
        bs = out / "build_summary.json"
        ff = (json.loads(bs.read_text()).get("first_frame") or {}) if bs.exists() else {}
        for k in ("text", "kicker", "sub"):
            for m in TS.find_misses(str(ff.get(k) or "")):
                fails.append(f"tech_spelling: on-screen first_frame.{k} {m}")
        if (out / "hook.txt").exists():
            for m in TS.find_misses((out / "hook.txt").read_text()):
                fails.append(f"tech_spelling: hook.txt {m}")
        sources.append("build_summary/hook")
    except Exception as e:
        warns.append(f"tech_spelling: on-screen read failed: {e}")
    if not sources:
        warns.append("tech_spelling: no caption track found")
    return {"fails": fails, "warns": warns, "tech_spelling_ok": not fails}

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
    _ff = first_frame_check(video)
    fails += _ff["fails"]
    _ts = tech_spelling_check(video)   # hard gate, same run as first_frame_check (2026-10-21)
    fails += _ts["fails"]
    # HARD gate 2026-10-21 (tech expert): no near-empty frames (sampled every 0.5s). Reels rendered before
    # 2026-10-21 14:00 PKT are advisory only (never held).
    _ef_warn = []
    try:
        import empty_frame_check as _EF
        _ef = _EF.check(video)
        import datetime as _dt
        if Path(video).stat().st_mtime < _dt.datetime(2026, 10, 21, 14, 0).timestamp():
            _ef_warn = [f + " [advisory: built before 2026-10-21 14:00 rule]" for f in _ef["fails"]]
        else:
            fails += _ef["fails"]
    except Exception as e:
        _ef_warn = [f"empty_frame_check failed to run: {e}"]
    # Advisory pacing: aim ~2s beats (hard fail stays at 3s in pacing_check)
    pacing_warn = list(_ep["warns"]) + list(_ff["warns"]) + list(_ts["warns"]) + _ef_warn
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
    try:
        from viral_checks import fix_caption_line  # 2026-10-19 casing rule
        base = fix_caption_line(base)
    except Exception:
        pass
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


def _last_yt_url(exclude_slug: str = "") -> str:
    # 2026-10-20 prebuild fix: ignore this Reel's own earlier picks (plan/rebuild runs) so a rebuild compares against
    # the PREVIOUS Reel's link instead of flip-flopping against itself.
    picks = [p for p in (_load_yt_log().get("picks") or []) if not (exclude_slug and p.get("reel_slug") == exclude_slug)]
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
    last = _last_yt_url(exclude_slug=slug)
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
        # 2026-10-20 prebuild fix: one final pick per Reel (a rebuild replaces its own earlier pick)
        if slug:
            log["picks"] = [p for p in (log.get("picks") or []) if p.get("reel_slug") != slug]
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
