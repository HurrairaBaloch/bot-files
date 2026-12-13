"""Brand/tech spelling for kinetic captions + on-screen text (2026-10-21, after 'SOLITE' at ~3s in PK vs UNIQUE).
correct_words(): auto-fix whisper word tokens [s,e,w] before render (multi-word fixes merge tokens).
find_misses(): list remaining misspellings -> hard gate in growth.tech_spelling_check."""
from __future__ import annotations
import re

CANON = ["SQLite", "PostgreSQL", "Postgres", "MySQL", "JavaScript", "TypeScript", "Node.js", "GitHub", "Python",
         "Java", "HashMap", "Redis", "MongoDB", "Docker", "Kubernetes", "GraphQL", "REST", "HTTP", "HTTPS", "JSON",
         "API", "SQL", "NoSQL", "HTML", "CSS", "npm", "React", "Next.js", "Golang", "C++", "C#", "Linux", "AWS",
         "OAuth", "JWT", "YAML", "Git", "WebSocket", "PATCH", "PUT", "GET", "POST", "LEFT JOIN", "COUNT"]
# words that are ordinary English when lowercase -> only checked when written ALL-CAPS/Title wrongly, never lowercase
_COMMON = {"rest", "java", "python", "react", "docker", "git", "put", "get", "post", "patch", "count", "left join"}
# known mis-transcriptions / misspellings (regex, case-insensitive) -> canonical
MISS = {
    r"so\s?lite|sequel\s?lite|sql\s?light|sequel\s?light|s\s?q\s?lite|sq\s?lite": "SQLite",
    r"post\s+gres+(?:\s?q\s?l)?|postgress(?:ql)?|postgre\s?sequel|postgres\s+sequel|postgre": "PostgreSQL",
    r"my\s?sequel|my\s?s\s?q\s?l": "MySQL",
    r"java\s+script": "JavaScript", r"type\s+script": "TypeScript",
    r"node\s?js|node\s?dot\s?js|node\s+jay\s?ess": "Node.js", r"next\s?dot\s?js": "Next.js",
    r"git\s+hub": "GitHub", r"hash\s+map": "HashMap", r"mongo\s?d\s?b|mongo\s+db": "MongoDB",
    r"graph\s+q\s?l|graph\s?ql": "GraphQL", r"kubernetties|kubernets|kubernates|cooper\s?netties": "Kubernetes",
    r"red\s?is(?=\s+(?:cache|key|server|stores?))": "Redis", r"jason(?=\s+(?:body|file|response|payload|object))": "JSON",
    r"a\s?p\s?i\b(?<!api)": "API", r"no\s+sql": "NoSQL", r"web\s+socket": "WebSocket",
}
_CANON_LC = {c.lower(): c for c in CANON}

def _fix_text(t: str) -> str:
    for pat, rep in MISS.items():
        t = re.sub(rf"\b(?:{pat})\b", rep, t, flags=re.I)
    def case(m):
        w = m.group(0); lc = w.lower(); c = _CANON_LC.get(lc)
        if not c or w == c: return w
        if lc in _COMMON and (w.islower() or w == w.capitalize() and c != w.capitalize()) and c.isupper(): return w
        if lc in _COMMON and w.islower(): return w
        return c
    return re.sub(r"[A-Za-z][A-Za-z0-9+#.]*[A-Za-z0-9+#]|[A-Za-z]", case, t)

def find_misses(text: str) -> list[str]:
    """Each hit = 'found -> canonical'."""
    out = []
    for pat, rep in MISS.items():
        for m in re.finditer(rf"\b(?:{pat})\b", text, flags=re.I):
            if m.group(0) != rep and m.group(0).upper() != rep.upper(): out.append(f"{m.group(0)!r} -> {rep}")
    for m in re.finditer(r"[A-Za-z][A-Za-z0-9+#.]*[A-Za-z0-9+#]", text):
        w = m.group(0).rstrip("."); c = _CANON_LC.get(w.lower())
        if c and w != c and not (w.lower() in _COMMON and (w.islower() or w == w.capitalize())) \
                and not (w.isupper() and c.lower() not in ("sqlite",) and len(w) > 3 and False):
            if w.isupper() and not any(ch.isupper() for ch in c[1:]) and c.lower() in _COMMON:
                continue   # ALL-CAPS emphasis of a common word (e.g. PYTHON on a title card) is fine
            if w.isupper() and w.lower() in ("sqlite", "postgresql", "mysql", "javascript", "typescript", "github",
                                              "hashmap", "mongodb", "graphql", "redis", "kubernetes", "docker"):
                continue   # ALL-CAPS title styling is allowed; only true misspellings/mixed-case fail
            out.append(f"{w!r} -> {c}")
    return out

def correct_words(words: list) -> list:
    """words: [[s, e, w], ...] (or dicts with s/e/w). Merges tokens when a multi-word fix spans them."""
    dict_mode = bool(words) and isinstance(words[0], dict)
    ws = [[w["s"], w["e"], w["w"]] if dict_mode else list(w) for w in words]
    out, i = [], 0
    while i < len(ws):
        done = False
        for span in (3, 2):
            if i + span <= len(ws):
                grp = ws[i:i + span]
                raw = " ".join(g[2] for g in grp)
                core = re.sub(r"[^\w\s.+#]", "", raw).strip(" .")
                for pat, rep in MISS.items():
                    if re.fullmatch(rf"(?:{pat})", core, flags=re.I) and " " in core:
                        tail = re.findall(r"[.,!?;:]+$", grp[-1][2])
                        out.append([grp[0][0], grp[-1][1], rep + (tail[0] if tail else "")]); i += span; done = True
                        break
            if done: break
        if not done:
            s, e, w = ws[i]; out.append([s, e, _fix_text(w)]); i += 1
    return [{"s": a, "e": b, "w": c} for a, b, c in out] if dict_mode else out
