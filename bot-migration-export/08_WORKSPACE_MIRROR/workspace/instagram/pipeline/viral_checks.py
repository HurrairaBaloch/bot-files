#!/usr/bin/env python3
"""Viral playbook checks (rebuilt 2026-10-12 after the box wipe).
Rules: hook 9-24 words with 'you' in the first 6 · cover 3-5 words naming the topic · no hype words ·
<= 2 ALL-CAPS words (caption) · exactly 5 hashtags from VIRAL_HASHTAG_POOL · ONE CTA."""
from __future__ import annotations
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from seo_tags import VIRAL_HASHTAG_SET  # noqa: E402

HYPE = {"amazing", "incredible", "insane", "crazy", "huge", "massive", "ultimate", "best", "powerful",
        "secret", "revolutionary", "epic", "perfect", "complete", "everything", "unlock", "game-changer",
        "mind-blowing", "shocking", "unbelievable", "dive"}
CTA_RE = re.compile(r"\b(save|share|send|comment|follow|tag)\b", re.I)


def words(s): return re.findall(r"[A-Za-z0-9'’\-]+", s)


def check_hook(h):
    w = words(h); errs = []
    if not 9 <= len(w) <= 24: errs.append(f"hook {len(w)} words (need 9-24)")
    if not any(x.lower() in ("you", "your", "you're", "you’re") for x in w[:6]): errs.append("no 'you' in first 6 words")
    # 2026-10-16 16:15: first spoken words cannot be filler; payoff in first 1s
    if re.search(r"^\s*(hey\s+(guys|everyone|folks)|hi\b|hello\b|welcome\b|today\s+we|in\s+this\s+video|let'?s\s+(talk|learn|dive)|subscribe)\b", h or "", re.I):
        errs.append("hook starts with filler (greeting/intro) — problem/payoff must be first 1s")
    return errs


def check_cover(c):
    n = len(words(c)); return [] if 3 <= n <= 5 else [f"cover {n} words (need 3-5 naming the topic)"]


def check_text(t, where):
    errs = []
    hy = [x for x in words(t) if x.lower().strip("'") in HYPE]
    if hy: errs.append(f"{where}: hype words {hy}")
    # 2026-10-20 prebuild fix: tech acronyms and the SQL/HTTP keywords that fix_caption_line MUST uppercase (CD rule
    # 2026-10-19) are exempt, otherwise every SQL caption fails (e.g. COUNT(*) vs COUNT(column), PRIMARY KEY vs UNIQUE).
    _exempt = _ACRO | _SQL_KW | _HTTP_KW | {"count", "sum", "avg", "min", "max"}
    caps = [x for x in words(t) if len(x) > 1 and x.isupper() and not x.isdigit() and x.lower() not in _exempt]
    if len(caps) > 2: errs.append(f"{where}: {len(caps)} ALL-CAPS words {caps}")
    return errs


def check_caption(cap):
    errs = []
    tags = re.findall(r"#\w+", cap)
    if len(tags) != 5: errs.append(f"{len(tags)} hashtags (need 5)")
    bad = [t for t in tags if t.lower() not in VIRAL_HASHTAG_SET]
    if bad: errs.append(f"hashtags not in VIRAL_HASHTAG_POOL: {bad}")
    body = re.sub(r"#\w+|@\w+", "", cap)
    # 2026-10-17: the user-mandated caption line 'Full deep dive on YouTube: <URL>' (rule 2026-10-16 12:55) is a fixed
    # line, not copy: exclude it from the CTA / hype ('dive') / ALL-CAPS scans so it can't fail every caption.
    body = "\n".join(l for l in body.splitlines() if not l.strip().startswith("Full deep dive on YouTube:"))
    # 2026-10-25 (tech expert review): the mandatory 'Send this to a friend ...' line is a fixed policy line too;
    # exclude it from the CTA count so the ONE CTA stays the one-word comment question.
    body = "\n".join(l for l in body.splitlines() if not l.strip().lower().startswith("send this to a friend"))
    lines = [l for l in body.splitlines() if l.strip()]
    ctas = [l for l in lines if CTA_RE.search(l)]
    if len(ctas) != 1: errs.append(f"{len(ctas)} CTA lines (need exactly 1)")
    errs += check_text(body, "caption")
    return errs


# --- Advisory hook score (idea adapted from github.com/Jakeschincariol/youtube-agent-skill
# yt-script/hookscore.py, MIT; own simplified re-implementation). Never blocks a build.
_CONCRETE = re.compile(r"\b(\d[\d,.]*\s?(%|k|m|x|s|ms|h)?|\$\d)", re.I)
_STAKE = re.compile(r"\b(lose|lost|waste|fail|broke|cost|bill|charged|crash|wrong|leak|down|stale|risk|never|stop)\w*", re.I)
_CURIO = re.compile(r"\b(why|how|what|which|until|but|nobody|almost|except)\b", re.I)


def hook_score(h):
    w = words(h); n = len(w)
    spec = min(100, 34 + 22 * len(_CONCRETE.findall(h)) + 6 * sum(1 for x in h.split()[1:] if x[:1].isupper()))
    addr = min(100, 26 + 20 * len(re.findall(r"\byour?\b", h, re.I)) + (30 if not check_hook(h) else 0))
    stak = min(100, 22 + 26 * len(_STAKE.findall(h)))
    cur = min(100, 24 + 17 * len(_CURIO.findall(h)) + (18 if h.strip().endswith("?") else 0)
              - (18 if re.search(r"\b(because|so that|which means)\b", h, re.I) else 0))
    brev = 100 if 9 <= n <= 24 else max(10, 100 - abs(n - 16) * 7)
    vals = [spec, addr, stak, cur, brev]
    v = round(.6 * sum(vals) / 5 + .4 * min(vals))
    return {"score": v, "band": "STRONG" if v >= 72 else "WORKABLE" if v >= 55 else "WEAK",
            "parts": dict(zip(["specificity", "address", "stakes", "curiosity", "brevity"], vals))}


def query_test(caption, search_phrase):
    """SEO query test (yt-seo): caption line 1 must contain the search phrase people type."""
    if not search_phrase: return []
    l1 = caption.strip().splitlines()[0].lower()
    return [] if search_phrase.lower() in l1 else [f"caption line 1 lacks search phrase {search_phrase!r}"]


def run(hook, cover, caption, onscreen="", search_phrase=""):
    errs = check_hook(hook) + check_cover(cover) + check_caption(caption) + check_text(hook, "hook")
    errs += query_test(caption, search_phrase)
    if onscreen and set(x.lower() for x in words(onscreen)) >= set(x.lower() for x in words(hook)):
        errs.append("on-screen hook repeats spoken hook (use different words)")
    return {"viral_ok": not errs, "errors": errs, "hook_score": hook_score(hook)}


if __name__ == "__main__":
    s = json.load(open(sys.argv[1]))
    cap = Path(sys.argv[2]).read_text() if len(sys.argv) > 2 else f"{s['caption_line1']}\n{s['cta']}\n\n#a #b"
    r = run(s["hook_spoken"], s["cover_text"], cap); print(json.dumps(r, indent=1)); sys.exit(0 if r["viral_ok"] else 1)


# ---------------------------------------------------------------- compat API used by build_reel_v4/v5/infographic
def compose_caption(line1: str, cta: str, tags: list[str], topic: str = "",
                    platform: str = "", slug: str = "", record_yt: bool = True) -> str:
    """line 1 = search phrase · line 2 = ONE CTA · YT deep-dive · blank · 5 viral tags · @bytecodemedia.
    Rule 2026-10-16 12:55: caption-only 'Full deep dive on YouTube: <URL>' (never inside the video).
    Rule 2026-10-16 16:15: pass platform-native line1/cta (IG conversational, FB direct+question) from growth.platform_captions; hashtags + YT line stay unchanged."""
    line1 = fix_caption_line(line1)  # 2026-10-19 permanent casing rule
    text = f"{line1.strip()}\n{cta.strip()}\n\n{' '.join(tags)}\n@bytecodemedia\n"
    try:
        import growth
        text = growth.append_yt_deep_dive(
            text, topic or line1, platform=platform, slug=slug, record=record_yt
        )
    except Exception:
        pass
    return text


def run_checks(hook_spoken="", onscreen=None, spoken_all="", caption="", cover_title="", cover_kicker="", search_phrase=""):
    ons = onscreen if isinstance(onscreen, list) else ([onscreen] if onscreen else [])
    cover = f"{cover_title} {cover_kicker}".strip()
    r = run(hook_spoken, cover, caption, " ".join(ons), search_phrase)
    fails = list(r["errors"])
    capw = {w.lower() for w in words(re.sub(r"#\w+|@\w+", "", caption))}
    shared = [w for w in words(cover) if w.lower() in capw and len(w) > 2]
    warns = [f"cover shares caption words {shared}"] if shared else []
    for o in ons: fails += check_text(o, "on-screen")
    return {"ok": not fails, "fails": fails, "warns": warns, "hook_score": r["hook_score"],
            "hook_words": len(words(hook_spoken)), "cover_words": len(words(cover))}


def summary_line(vr: dict) -> str:
    hs = vr.get("hook_score", {})
    return (f"hook {vr.get('hook_words', '?')}w score {hs.get('score', '?')} {hs.get('band', '')} · cover {vr.get('cover_words', '?')}w · "
            f"{len(vr.get('fails', []))} fail(s) · {len(vr.get('warns', []))} warn(s)")


# 2026-10-15 retention gate (+ 2026-10-16 16:15 filler fail + ~2s pacing target + IG completion >25% log)
def retention_gate(video_path: str, hook: str = "") -> dict:
    import growth
    return growth.retention(video_path, hook)


# ---------- caption first-line casing (tech expert condition 2026-10-19, permanent) ----------
_PROPER = {"java": "Java", "javascript": "JavaScript", "typescript": "TypeScript", "hashmap": "HashMap",
           "python": "Python", "node": "Node", "react": "React", "postgres": "Postgres", "mysql": "MySQL",
           "redis": "Redis", "docker": "Docker", "kubernetes": "Kubernetes", "git": "Git", "linux": "Linux"}
_ACRO = {"nginx", "sql", "http", "https", "api", "apis", "json", "js", "css", "html", "url", "urls", "jwt", "cors", "dns",
         "tcp", "udp", "ip", "id", "ui", "cpu", "ram", "jvm", "oop", "orm", "rest", "crud", "llm", "ai", "csv", "xml",
         "ci", "cd", "aws", "ec2", "s3", "az-900", "gcp", "vm", "vms"}  # 2026-10-27 prebuild: cloud/CI acronyms
_SQL_KW = {"primary", "key", "unique", "null", "nulls", "not", "join", "left", "right", "inner", "outer", "where",
           "select", "foreign", "index", "group", "by", "having", "distinct", "union", "check", "default"}
_HTTP_KW = {"get", "post", "put", "patch", "delete", "head", "options"}


def fix_caption_line(line: str) -> str:
    """Sentence-case the caption hook line; acronyms always UPPER; SQL keywords UPPER in SQL context
    (sql / primary key / unique / join...); HTTP methods UPPER in HTTP context (http / redirect / 3xx-5xx)."""
    low = line.lower()
    sql_ctx = bool(re.search(r"\b(sql|primary key|foreign key|unique|left join|inner join|where clause|nulls?)\b|\bcount\s*\(\*\)", low)) \
        and not re.search(r"\b(java|hashmap|javascript|python)\b", low)
    http_ctx = bool(re.search(r"\b(https?|redirect|rest|endpoint|[1-5]\d\d)\b", low))
    def sub(m):
        w = m.group(0); lw = w.lower()
        if lw in _PROPER: return _PROPER[lw]
        if lw in _ACRO: return lw.upper().replace("APIS", "APIs").replace("URLS", "URLs")
        # 2026-10-20 prebuild: SQL aggregates written as calls (COUNT(*), COUNT(email), SUM(x)...) are keywords too
        if sql_ctx and lw in {"count", "sum", "avg", "min", "max"} and m.string[m.end():m.end() + 1] == "(":
            return lw.upper()
        if sql_ctx and lw in _SQL_KW and not (lw in {"key", "not", "by", "check", "default", "index", "group", "left", "right"}
                                               and not re.search(r"\b(primary|foreign|not null|group by|left join|right join)\b", low)):
            if lw in {"null", "nulls", "unique", "primary", "key", "join", "where", "select", "foreign"} or \
               re.search(rf"\b{lw}\s+(null|key|join|by)\b|\b(primary|foreign|not|left|right|group)\s+{lw}\b", low):
                return "NULLs" if lw == "nulls" else lw.upper()
        if http_ctx and lw in _HTTP_KW: return lw.upper()
        return w
    out = re.sub(r"[A-Za-z]+", sub, line.strip())
    return out[:1].upper() + out[1:] if out else out
