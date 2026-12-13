#!/usr/bin/env python3
"""SEO helper for @bytecodemedia Reels — SHORT caption + exactly 5 hashtags.

Default caption format (rule since 2026-09-26, used from Sun 2026-09-27):
  line 1: keyword-first hook (one short sentence)
  line 2: one short share/save/follow CTA (varied)
  (blank)
  exactly 5 hashtags from the VIRAL high-reach pool (rule 2026-10-11: #coding #programming #developer … — NOT topic-specific)
  @bytecodemedia        (only if the handle is not already in line 2)
No long body paragraph and no "Keywords:" line by default (--long restores the old format).

Usage:
  python3 seo_tags.py "Idempotency in APIs — why it matters"
  python3 seo_tags.py --full "CAP theorem in plain terms"          # short caption (default)
  python3 seo_tags.py --full --long "CAP theorem in plain terms"   # old long caption
  python3 seo_tags.py --full "Topic" --line1 "Hook line." --cta "Send this to a dev friend."
  python3 seo_tags.py --write-folder reel-name [--out /tmp/caption_seo.txt] [--long]
  python3 seo_tags.py --write-recent   # write caption_seo.txt for reels/ mtime<5d
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

BANK_PATH = Path(__file__).resolve().parent / "hashtag_bank.json"
REELS_ROOT = Path(__file__).resolve().parent.parent / "reels"
HASHTAG_LIMIT = 5

# Folder / short-title aliases → calendar (or bank) topic keys
FOLDER_ALIASES: dict[str, str] = {
    "reel-jev-vs-llm": "Jev vs LLM — decision model vs language model",
    "reel-idempotency-apis": "Idempotency in APIs — why it matters",
    "reel-cap-theorem": "CAP theorem in plain terms",
    "reel-agent-failure-modes": "Common agent failure modes (agentic set ends)",
    "reel-prompt-caching": "Prompt caching — how it saves money (tokens set ends)",
    "reel-message-queues": "Message queues (Kafka/RabbitMQ) — why you need one",
    "reel-api-auth-keys-oauth-jwt": "API authentication: keys vs OAuth vs JWT (API set ends)",
    "reel-rag-part5-hallucinating": "RAG series Part 5 — Why your RAG app is hallucinating (series ends)",
    "reel-agentic-part4-multi-agent": "Agentic series Part 4 — Multi-agent systems (series ends)",
    "reel-llm-api-bill": "Why your LLM API bill is high",
    "reel-agentic-part1": "Agentic series Part 1 — What is an AI agent, really",
    "reel-agentic-part2-mcp": "Agentic series Part 2 — How MCP works",
    "reel-agentic-part3-tool-calling": "Agentic series Part 3 — Building a simple agent with tool-calling",
    "reel-ai-agent": "Agentic series Part 1 — What is an AI agent, really",
    "reel-what-is-llm": "What is an LLM & how it works (foundation before tokens)",
    "reel-llm-tokens": "What is an LLM & how it works (foundation before tokens)",
    "reel-context-window": "Context window explained",
    "reel-token-costs-providers": "Token costs compared across providers",
    "reel-rest-vs-graphql": "REST vs GraphQL — real tradeoffs",
    "reel-api-versioning": "API versioning strategies",
    "reel-pagination-cursor-vs-offset": "Pagination done right (cursor vs offset)",
    "reel-webhooks-explained": "Webhooks explained simply",
    "reel-caching-strategies": "Caching strategies (cache-aside, write-through, write-back)",
    "reel-database-indexing": "Database indexing — why queries get slow",
    "reel-horizontal-vs-vertical-scaling": "Horizontal vs vertical scaling",
    "reel-rag-part2-chunking": "RAG series Part 2 — Chunking strategies",
    "reel-01-rag-chunking": "RAG series Part 2 — Chunking strategies",
    "reel-rag-part3-embeddings": "RAG series Part 3 — Embeddings explained",
    "reel-rag-part4-vector-databases": "RAG series Part 4 — Vector databases",
    "reel-rate-limit-part2-token-bucket": "Rate limiting series Part 2 — Token bucket algorithm",
    "reel-token-bucket": "Rate limiting series Part 2 — Token bucket algorithm",
    "reel-rate-limit-part3-sliding-window": "Rate limiting series Part 3 — Sliding vs fixed window",
    "reel-rate-limit-part4-distributed": "Rate limiting series Part 4 — Distributed rate limiting (series ends)",
    "reel-mcp-voiced": "Agentic series Part 2 — How MCP works",
    "reel-mcp-vs-tools": "Agentic series Part 2 — How MCP works",
    "reel-jwt-access-refresh": "JWT access vs refresh tokens explained",
    "reel-redis-cache": "Redis caching explained",
    "reel-what-is-docker": "What is Docker explained",
    "reel-dockerfile": "Dockerfile explained",
    "reel-docker-images-vs-containers": "Docker images vs containers",
    "reel-docker-volumes": "Docker volumes explained",
    "reel-docker-networks": "Docker networks explained",
    "reel-docker-compose": "Docker Compose explained",
}

# Checked BEFORE CATEGORY_KEYWORDS: clear AI/LLM/agent topics and open-source repo spotlights.
PRIORITY_CATEGORY_KEYWORDS: list[tuple[str, str]] = [
    (r"\brag\b|retrieval.?augmented", "rag"),
    (r"\bai agents?\b|\bagentic\b|\bagents?\b.*\b(ai|llm|tool|memory|loop)\b|\bmcp\b|agents md|claude md", "ai_agents"),
    (r"\bllms?\b|large language model|prompt injection|system prompt|temperature|structured output|json mode|hallucinat|chain.?of.?thought|kv.?cache", "llm"),
]

CATEGORY_KEYWORDS: list[tuple[str, str]] = [
    # language signals first (more specific than generic words like "cache"/"loop")
    (r"\brust\b|golang|goroutine|kotlin|c\+\+", "coding_general"),
    (r"\bphp\b|laravel", "languages_php"),
    (r"\bjava\b|\bjdk\b|\bjvm\b|spring", "languages_java"),
    (r"\bpython\b|\bgil\b|asyncio|\bpep\b", "languages_python"),
    (r"\bjavascript\b|\bjs\b|typescript|\bts\b|\bnode\b|nodejs|\breact\b|angular|nestjs|nest js|\bexpress\b|expressjs|promise|foreach|parseint|structuredclone|hoisting|debounce|throttle", "languages_nodejs"),
    (r"\brag\b|embedding|vector.?db|chunking|hallucinat", "rag"),
    (r"\bagentic?\b|\bagents?\b|\bmcp\b|tool.?call|multi.?agent", "ai_agents"),
    (r"\bllm\b|prompt|token|context.?window|few.?shot|zero.?shot|chain.?of.?thought|fine.?tun", "llm"),
    (r"\bdocker\b|kubernetes|\bk8s\b|container|cicd|devops", "devops_docker"),
    (r"\bredis\b|cach", "system_design"),
    (r"cap.?theorem|load.?balanc|scal|message.?queue|kafka|circuit.?breaker|bottleneck", "system_design"),
    (r"\bapi\b|rest|graphql|webhook|oauth|\bjwt\b|idempoten|rate.?limit|pagination|versioning", "apis"),
    (r"\bsql\b|database|index|shard|acid|n\+1|replica|nosql", "databases"),
    (r"\bjava\b|spring|jvm|garbage.?collection", "languages_java"),
    (r"\bpython\b|\bgil\b|asyncio|decorator", "languages_python"),
    (r"\bnode\b|javascript|promise|event.?loop", "languages_nodejs"),
    (r"\bphp\b", "languages_php"),
    (r"\bai\b|machine.?learning|openai", "ai_general"),
]


def _load_bank() -> dict:
    with BANK_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def _norm(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"[—–−]", "-", s)
    s = re.sub(r"[^a-z0-9+\s\-]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    # drop series suffixes that hurt matching
    s = re.sub(r"\b(series ends|part \d+|day\d+ slot\d+)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _ratio(a: str, b: str) -> float:
    return SequenceMatcher(None, _norm(a), _norm(b)).ratio()


def _pick_five_from_category(bank: dict, category: str, exact: list[str] | None = None) -> list[str]:
    cat = bank["categories"].get(category) or bank["categories"]["coding_general"]
    exact = exact or []
    chosen: list[str] = []
    broad = cat["broad"][0]["tag"]
    chosen.append(broad)
    for t in exact:
        t = t if t.startswith("#") else f"#{t}"
        if t not in chosen and len(chosen) < HASHTAG_LIMIT:
            chosen.append(t)
    for tier in ("mid", "niche"):
        for item in cat.get(tier, []):
            t = item["tag"]
            if t not in chosen and len(chosen) < HASHTAG_LIMIT:
                chosen.append(t)
    # pad from coding_general if somehow short
    if len(chosen) < HASHTAG_LIMIT:
        for item in bank["categories"]["coding_general"]["mid"]:
            t = item["tag"]
            if t not in chosen and len(chosen) < HASHTAG_LIMIT:
                chosen.append(t)
    return chosen[:HASHTAG_LIMIT]


def _infer_category(topic: str, bank: dict) -> str:
    n = _norm(topic)
    for pat, cat in PRIORITY_CATEGORY_KEYWORDS:
        if re.search(pat, n) and cat in bank["categories"]:
            return cat
    for pat, cat in CATEGORY_KEYWORDS:
        if re.search(pat, n):
            if cat in bank["categories"]:
                return cat
    return "coding_general"


def _best_topic_match(topic: str, bank: dict) -> tuple[str | None, float]:
    topics = bank.get("topics", {})
    # exact / alias-normalized
    if topic in topics:
        return topic, 1.0
    # substring / fuzzy
    best_key, best = None, 0.0
    nt = _norm(topic)
    for key in topics:
        nk = _norm(key)
        if nt == nk:
            return key, 1.0
        if nt in nk or nk in nt:
            score = 0.92
        else:
            score = _ratio(topic, key)
            # token overlap boost
            ta, tb = set(nt.split()), set(nk.split())
            if ta and tb:
                overlap = len(ta & tb) / max(len(ta), len(tb))
                score = max(score, overlap)
            # a fuzzy match must share at least one meaningful (non-generic) word,
            # otherwise "LLM temperature explained" would match "Dockerfile explained"
            generic = _GENERIC_WORDS | {"a", "an", "in", "of", "to", "is", "it", "on", "vs", "explained", "trap"}
            if not ((ta - generic) & (tb - generic)):
                score = min(score, 0.5)
        if score > best:
            best, best_key = score, key
    return best_key, best


# ---------------------------------------------------------------------------
# Short-caption hashtag mix: 2 high-reach tags + 3 topic-matched tags.
# High-reach = broad tags with verified volume in hashtag_bank.json (HashtagsForLikes Aug 2026).
# Generic reach-bait (#viral #fyp #explore #reels ...) stays excluded per bank meta.avoided_tags.
# ---------------------------------------------------------------------------
_AI_CATS = {"llm", "rag", "ai_agents", "ai_general"}
_REACH_ANCHOR: dict[str, str] = {
    "llm": "#ai", "rag": "#ai", "ai_agents": "#ai", "ai_general": "#ai",
    "languages_python": "#python", "languages_nodejs": "#javascript",
}
_REACH_SECOND_AI = ["#tech", "#technology", "#machinelearning"]
_REACH_SECOND_DEV = ["#programming", "#coding", "#tech", "#developer"]
_TAG_RE = re.compile(r"#[a-z0-9]{2,40}")
# words that must never become invented hashtags
_GENERIC_WORDS = {
    "explained", "simple", "simply", "guide", "tips", "trick", "tricks", "new", "news", "launch", "launched",
    "vs", "versus", "best", "top", "why", "how", "what", "when", "which", "who", "your", "you", "this", "that",
    "just", "really", "actually", "free", "cheaper", "faster", "better", "real", "week", "today", "update",
    "the", "and", "for", "with", "from", "into", "about", "part", "series", "ends", "set", "devs", "dev",
}


def _stable_index(seed: str, n: int) -> int:
    if n <= 0:
        return 0
    h = 0
    for ch in _norm(seed):
        h = (h * 131 + ord(ch)) % 1_000_003
    return h % n


def _clean_tag(t: str) -> str | None:
    t = (t or "").strip()
    if not t:
        return None
    t = "#" + re.sub(r"[^a-z0-9]", "", t.lstrip("#").lower())
    return t if _TAG_RE.fullmatch(t) else None


def _avoided(bank: dict) -> set[str]:
    av = bank.get("meta", {}).get("avoided_tags", {})
    out: set[str] = {"#bytecodemedia"}
    for lst in av.values():
        if isinstance(lst, list):
            out.update(x.lower() for x in lst)
    return out


def _reach_tags(category: str, seed: str) -> list[str]:
    anchor = _REACH_ANCHOR.get(category, "#coding")
    pool = _REACH_SECOND_AI if category in _AI_CATS else _REACH_SECOND_DEV
    pool = [t for t in pool if t != anchor]
    return [anchor, pool[_stable_index(seed, len(pool))]]


# Curated, correctly-spelled topic tags matched from the title (regex on normalized title -> tags).
# Only these (plus hashtag_bank.json tags) can become topic tags, so no misspelled/invented tags.
TECH_TAGS: list[tuple[str, list[str]]] = [
    (r"guess the output|guess what|puzzle|gotcha|trap", ["#codingchallenge"]),
    (r"\brust\b", ["#rust", "#rustlang"]),
    (r"\btypescript\b|\bts\b", ["#typescript"]),
    (r"\bjavascript\b|\bjs\b|foreach|parseint|hoisting|structuredclone|typeof|\bnan\b", ["#javascript"]),
    (r"c#|\.net\b|dotnet|csharp|asp net", ["#csharp", "#dotnet"]),
    (r"golang|goroutine", ["#golang"]),
    (r"c\+\+|\bcpp\b", ["#cpp"]),
    (r"kotlin|coroutine", ["#kotlin"]),
    (r"\bphp\b|laravel", ["#php", "#laravel"]),
    (r"next ?js|next\.js", ["#nextjs", "#reactjs"]),
    (r"\breact\b|usestate|useeffect|usememo", ["#reactjs", "#frontend"]),
    (r"kubernetes|\bk8s\b|\bpods?\b", ["#kubernetes", "#devops"]),
    (r"\bdocker\b|container", ["#docker", "#devops"]),
    (r"hashmap|hash map|hashtable", ["#datastructures"]),
    (r"angular", ["#angular", "#typescript", "#frontend"]),
    (r"nestjs|nest js", ["#nestjs", "#nodejs"]),
    (r"\bexpress\b|expressjs", ["#expressjs", "#nodejs"]),
    (r"spring", ["#springboot", "#java"]),
    (r"github|open.?source|\brepos?\b", ["#opensource", "#github"]),
    (r"\bnode\b|nodejs", ["#nodejs"]),
    (r"\bpython\b|asyncio|\bgil\b", ["#python"]),
    (r"\bjava\b|\bjdk\b|\bjvm\b", ["#java"]),
    (r"\bgit\b|reflog|rebase|bisect|squash", ["#git", "#versioncontrol"]),
    (r"\bsql\b|postgres|mysql|query|queries|n\+1|row number|window function", ["#sql", "#database"]),
    (r"race condition|deadlock|mutex|semaphore|concurren|thread|locking|\block\b", ["#concurrency", "#multithreading"]),
    (r"async|await|promise|event loop", ["#asyncprogramming"]),
    (r"big-? ?o\b|o n|complexity|hash map|lru|recursion|bloom|linked list", ["#datastructures", "#algorithms"]),
    (r"memory leak|garbage|heap", ["#memoryleak", "#performance"]),
    (r"stampede|thundering|caching|redis", ["#caching", "#systemdesign"]),
    (r"retr(y|ies)|backoff|jitter|connection pool|outage|incident", ["#systemdesign", "#backend"]),
    (r"regex|redos|backtracking", ["#regex"]),
    (r"clean code|refactor|guard clause|nested if|else-?if|lookup map", ["#cleancode", "#refactoring"]),
    (r"float|0 1 0 2|decimal", ["#floatingpoint"]),
    (r"unicode|emoji|utf", ["#unicode"]),
    (r"debounce|throttle", ["#frontend", "#webdev"]),
    (r"\bhttp\b|status code|\bapi\b", ["#api", "#webdev"]),
    (r"\burl\b|\bdns\b|\btcp\b|\btls\b", ["#webdev", "#networking"]),
    (r"sql injection|injection", ["#sqlinjection", "#cybersecurity", "#websecurity"]),
    (r"hash(ing)? vs encrypt|encryption|password hash|bcrypt", ["#cybersecurity", "#encryption", "#hashing", "#passwordsecurity", "#infosec"]),
    (r"\b401\b|\b403\b|unauthori[sz]ed|forbidden", ["#http", "#restapi", "#api", "#backend"]),
    (r"\btcp\b|\budp\b", ["#networking", "#tcp", "#udp", "#computernetworking"]),
    (r"type a url|type google|what happens when", ["#networking", "#dns", "#howtheinternetworks", "#webdev", "#internet"]),
    (r"nosql|mongodb", ["#nosql", "#mongodb", "#database", "#sql"]),
    (r"n\+1|n 1 query|\borm\b", ["#orm", "#database", "#backend", "#performance"]),
    (r"temperature|top.?p|sampling", ["#llm", "#chatgpt", "#promptengineering", "#generativeai"]),
    (r"process vs thread|processes|threads", ["#operatingsystem", "#multithreading", "#concurrency", "#computerscience", "#threads"]),
    (r"consistent hashing", ["#consistenthashing", "#systemdesign", "#distributedsystems", "#scalability", "#backend"]),
    (r"circuit breaker", ["#circuitbreaker", "#microservices", "#systemdesign", "#distributedsystems", "#resilience"]),
    (r"merge vs rebase|rebase", ["#git", "#gitrebase", "#gitmerge", "#versioncontrol", "#github"]),
    (r"optimistic|pessimistic", ["#database", "#concurrency", "#transactions", "#backend"]),
    (r"deadlock", ["#deadlock", "#concurrency", "#multithreading", "#operatingsystem", "#threads"]),
    (r"===|loose equality|strict equality|type coercion", ["#javascript", "#typecoercion", "#frontend", "#webdev"]),
    (r"\bis vs\b|identity vs equality", ["#python", "#pythontips", "#pythonprogramming", "#learnpython"]),
    (r"interview", ["#codinginterview"]),
    (r"closure|lambda", ["#closures"]),
    (r"decorator|functools", ["#pythontips"]),
]


def _title_tags(topic_title: str) -> list[str]:
    """Correctly-spelled tags from the curated TECH_TAGS map (no free-form invented tags)."""
    n = _norm(topic_title or "")
    raw = (topic_title or "").lower()
    out: list[str] = []
    for pat, tags in TECH_TAGS:
        if re.search(pat, n) or re.search(pat, raw):
            for t in tags:
                if t not in out:
                    out.append(t)
    return out


# 2026-10-11 user rule: ALL 5 hashtags are popular high-reach VIRAL dev tags (NOT topic-specific).
# Supersedes 2026-10-02 "topic-matched only / no generic fillers". #programmingmemes and reach-bait
# (#viral #fyp #explore #reels) stay out of the pool.
VIRAL_HASHTAG_POOL: list[str] = [
    "#coding", "#programming", "#developer", "#programmer", "#softwareengineer",
    "#coder", "#tech", "#webdeveloper", "#codinglife", "#learntocode",
    "#computerscience", "#100daysofcode", "#softwaredeveloper", "#technology",
]
VIRAL_HASHTAG_SET = set(VIRAL_HASHTAG_POOL)
# Kept for any legacy callers; no longer used to block captions.
HARD_GENERIC: set[str] = set()  # emptied 2026-10-11; viral pool tags are REQUIRED (see VIRAL_HASHTAG_SET)
SEMI_GENERIC: set[str] = set()


def pick_hashtags(topic_title: str, category: str = "", topic_tags: list[str] | None = None,
                  bank: dict | None = None) -> list[str]:
    """Exactly 5 viral high-reach dev hashtags from VIRAL_HASHTAG_POOL (rule 2026-10-11).
    Deterministic Fisher-Yates shuffle per topic seed so consecutive Reels vary. Ignores
    topic_tags/category/bank (kept in the signature for call-site compatibility)."""
    del category, topic_tags, bank  # unused under the viral-pool rule
    seed = topic_title or "bytecodemedia"
    state = 0
    for ch in _norm(seed):
        state = (state * 131 + ord(ch)) % 1_000_003
    state = state or 1
    arr = list(VIRAL_HASHTAG_POOL)
    for i in range(len(arr) - 1, 0, -1):
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        j = state % (i + 1)
        arr[i], arr[j] = arr[j], arr[i]
    return arr[:HASHTAG_LIMIT]


def validate_hashtags(tags: list[str]) -> list[str]:
    """Explicit hashtag list (e.g. from the calendar): exactly 5, all from VIRAL_HASHTAG_POOL (rule 2026-10-11)."""
    out = []
    for t in tags:
        c = _clean_tag(t)
        if not c:
            raise SystemExit(f"bad hashtag {t!r}")
        if c not in VIRAL_HASHTAG_SET:
            raise SystemExit(
                f"hashtag {c} not in viral pool (rule 2026-10-11: use VIRAL_HASHTAG_POOL, not topic tags)"
            )
        if c not in out:
            out.append(c)
    if len(out) != HASHTAG_LIMIT:
        raise SystemExit(f"need exactly {HASHTAG_LIMIT} distinct viral hashtags, got {out}")
    return out


_CTA_POOLS: dict[str, list[str]] = {
    "ai": [
        "Send this to a dev friend. Follow @bytecodemedia for daily AI + dev tips.",
        "Save this before your next AI build. Follow @bytecodemedia for more.",
        "Tag a friend who uses AI every day. Follow @bytecodemedia for daily AI news.",
        "Share this with your team. Follow @bytecodemedia for daily AI + dev tips.",
        "Save it, share it. Follow @bytecodemedia so you never miss an AI update.",
    ],
    "dev": [
        "Send this to a dev friend. Follow @bytecodemedia for daily AI + dev tips.",
        "Save this for your next project. Follow @bytecodemedia for more.",
        "Share this with a coder who needs it. Follow @bytecodemedia for daily dev tips.",
        "Tag a teammate. Follow @bytecodemedia for daily AI + dev tips.",
        "Save it for your next interview. Follow @bytecodemedia for more.",
    ],
}
_MAX_LINE1 = 100
_MAX_CTA = 120


def short_hook_line(text: str, max_len: int = _MAX_LINE1) -> str:
    """One short keyword-first sentence."""
    s = re.sub(r"\s+", " ", (text or "").strip())
    if not s:
        return s
    # first sentence only (keep version numbers like 5.5 intact)
    m = re.match(r"(.+?[.!?])(\s|$)", s)
    if m and len(m.group(1)) >= 12:
        s = m.group(1)
    if len(s) > max_len:
        cut = s[:max_len].rsplit(" ", 1)[0].rstrip(",;:—–- ")
        s = cut
    return s


def pick_cta(topic_title: str, category: str, cta: str | None = None) -> str:
    """Caller-supplied CTA if short, else a varied CTA from the pool (stable per topic)."""
    if cta:
        c = re.sub(r"\s+", " ", cta.strip())
        if c and len(c) <= _MAX_CTA:
            return c
    pool = _CTA_POOLS["ai" if category in _AI_CATS else "dev"]
    return pool[_stable_index(topic_title, len(pool))]


def build_short_caption(topic_title: str, line1: str | None = None, cta: str | None = None,
                        seo: dict | None = None, platform: str = "", slug: str = "",
                        record_yt: bool = True) -> str:
    """Default @bytecodemedia caption: hook, CTA, YT deep-dive link, blank, exactly 5 hashtags, handle.
    Rule 2026-10-16 12:55: every caption ends with 'Full deep dive on YouTube: <URL>' (caption only)."""
    seo = seo or seo_for(topic_title)
    hook = short_hook_line(line1 or seo["line1"] or topic_title)
    cta_line = pick_cta(topic_title, seo.get("category") or "", cta)
    tags = list(seo["hashtags"])[:HASHTAG_LIMIT]
    lines = [hook, cta_line, "", " ".join(tags)]
    if "@bytecodemedia" not in cta_line.lower():
        lines.append("@bytecodemedia")
    text = "\n".join(lines).rstrip() + "\n"
    try:
        import growth
        text = growth.append_yt_deep_dive(text, topic_title, platform=platform, slug=slug, record=record_yt)
    except Exception:
        pass
    return text


def seo_for(topic_title: str, hashtags: list[str] | None = None) -> dict:
    """Return {line1, keywords_line, hashtags, matched_topic, category, match_score}.
    hashtags = exactly 5 from VIRAL_HASHTAG_POOL (explicit `hashtags` wins after validation). keywords_line is kept for
    backward compatibility / --long only; it is NOT part of the default short caption."""
    bank = _load_bank()
    # folder alias if caller passed a folder name
    if topic_title in FOLDER_ALIASES:
        topic_title = FOLDER_ALIASES[topic_title]

    key, score = _best_topic_match(topic_title, bank)
    if key and score >= 0.55:
        entry = bank["topics"][key]
        cat = entry.get("category") or _infer_category(topic_title, bank)
        tags = validate_hashtags(hashtags) if hashtags else \
            pick_hashtags(topic_title if score < 1.0 else key, cat, list(entry["hashtags"]), bank)
        return {
            "line1": entry["line1"],
            "keywords_line": entry["keywords_line"],
            "hashtags": tags,
            "matched_topic": key,
            "category": cat,
            "match_score": round(score, 3),
        }

    # category fallback
    cat = _infer_category(topic_title, bank)
    # derive line1 / keywords from title
    clean = re.sub(r"\s*\(.*?\)\s*", " ", topic_title).strip()
    clean = re.sub(r"\s+", " ", clean)
    line1 = clean if clean.lower().endswith(("explained", "matters", "works", "difference", "tradeoffs")) else f"{clean}"
    if not line1.endswith((".", "?", "!")):
        pass  # keep without period for search-style line1
    # keyword crumbs from title words
    words = re.findall(r"[A-Za-z][A-Za-z0-9+#]*", topic_title)
    stop = {"a", "an", "the", "and", "or", "vs", "in", "of", "for", "to", "is", "why", "how", "what", "series", "part", "ends", "set", "really", "simply", "actually"}
    crumbs = [w for w in words if w.lower() not in stop][:8]
    keywords_line = "Keywords: " + ", ".join(crumbs) if crumbs else f"Keywords: {clean}"
    # invent 1-2 exact tags from significant tokens
    exact = []
    for w in crumbs:
        tag = "#" + re.sub(r"[^a-z0-9]", "", w.lower())
        if len(tag) > 3 and tag not in exact:
            exact.append(tag)
        if len(exact) >= 2:
            break
    tags = validate_hashtags(hashtags) if hashtags else pick_hashtags(topic_title, cat, None, bank)
    return {
        "line1": line1[:120],
        "keywords_line": keywords_line,
        "hashtags": tags,
        "matched_topic": None,
        "category": cat,
        "match_score": round(score, 3),
    }


def extract_body(caption_text: str) -> str:
    """Keep WHAT/HOW/Takeaway (and any mid body) from an existing caption; drop old tags/CTA/line1."""
    if not caption_text or not caption_text.strip():
        return ""
    lines = caption_text.replace("\r\n", "\n").split("\n")
    # drop leading title-ish lines until WHAT or substantial body
    start = 0
    for i, ln in enumerate(lines):
        if re.match(r"^\s*WHAT\s*:", ln, re.I) or re.match(r"^\s*HOW\s*:", ln, re.I):
            start = i
            break
        # if first non-empty looks like a title, skip it
        if i == 0 and ln.strip():
            start = 1
    body_lines = lines[start:]
    out: list[str] = []
    for ln in body_lines:
        s = ln.strip()
        if not s:
            if out and out[-1] != "":
                out.append("")
            continue
        # stop at old hashtag blocks / bare handle / Keywords / Follow CTA
        if s.startswith("#") and " " not in s.split("#")[0]:
            # whole line of hashtags
            if re.match(r"^(#\w+\s*)+$", s):
                break
        if re.match(r"^keywords\s*:", s, re.I):
            break
        if re.match(r"^follow\s+@bytecodemedia", s, re.I):
            break
        if s in ("@bytecodemedia",):
            break
        # strip trailing hashtag-only tails on a normal line? keep body clean
        out.append(ln.rstrip())
    # trim trailing empties
    while out and out[-1] == "":
        out.pop()
    return "\n".join(out).strip()


def default_body_from_script(script: str, topic: str) -> str:
    """Minimal WHAT/HOW/Takeaway when no caption.txt exists."""
    snippet = (script or "").strip()
    if snippet:
        # first 1-2 sentences
        parts = re.split(r"(?<=[.!?])\s+", snippet)
        what = " ".join(parts[:2])[:280]
    else:
        what = f"A clear 60-second breakdown of {topic}."
    return (
        f"WHAT: {what}\n\n"
        f"HOW:\n"
        f"• Watch the breakdown on screen\n"
        f"• Focus on the core tradeoff or mechanism\n"
        f"• Apply it on your next design or PR\n\n"
        f"Takeaway: save this so you can reuse the pattern when it shows up in production or interviews."
    )


def build_full_caption(topic_title: str, existing_caption: str | None = None, script: str | None = None,
                       long: bool = False, line1: str | None = None, cta: str | None = None) -> str:
    """Short caption by default. long=True restores the old line1/body/Keywords/CTA format."""
    seo = seo_for(topic_title)
    if not long:
        return build_short_caption(topic_title, line1=line1, cta=cta, seo=seo)
    body = extract_body(existing_caption or "")
    if not body:
        body = default_body_from_script(script or "", seo.get("matched_topic") or topic_title)
    tags = " ".join(seo["hashtags"][:HASHTAG_LIMIT])
    # soft CTA topic-aware
    cat = seo.get("category") or ""
    if cat in ("rag", "llm", "ai_agents", "ai_general"):
        cta = "Save this for your next AI build. Follow @bytecodemedia for more."
    elif cat in ("system_design", "interview_prep"):
        cta = "Save this for your next system design interview. Follow @bytecodemedia for more."
    else:
        cta = "Save this for your next backend project. Follow @bytecodemedia for more."
    parts = [
        seo["line1"],
        "",
        body,
        "",
        seo["keywords_line"],
        "",
        cta,
        "",
        tags,
        "@bytecodemedia",
    ]
    return "\n".join(parts).rstrip() + "\n"


def resolve_topic_for_folder(folder: Path) -> str:
    name = folder.name
    if name in FOLDER_ALIASES:
        return FOLDER_ALIASES[name]
    # PUBLISH.md Topic line
    for pub in (folder / "out" / "PUBLISH.md", folder / "PUBLISH.md"):
        if pub.is_file():
            text = pub.read_text(encoding="utf-8", errors="replace")
            m = re.search(r"^\s*[-*]?\s*Topic:\s*(.+)$", text, re.M | re.I)
            if m:
                return m.group(1).strip()
            m = re.search(r"^##\s*Topic\s*\n+(.+)$", text, re.M | re.I)
            if m:
                return m.group(1).strip()
    # caption first line
    cap = folder / "out" / "caption.txt"
    if cap.is_file():
        first = cap.read_text(encoding="utf-8", errors="replace").strip().splitlines()
        if first:
            return first[0].rstrip(".")
    # script hint
    for sp in (folder / "script.txt", folder / "out" / "script.txt"):
        if sp.is_file():
            return sp.read_text(encoding="utf-8", errors="replace").strip().splitlines()[0][:120]
    # humanize folder
    return name.replace("reel-", "").replace("-", " ")


def write_caption_seo_for_folder(folder: Path, dest: Path | None = None, long: bool = False) -> Path | None:
    out_dir = folder / "out"
    if dest is None:
        out_dir.mkdir(parents=True, exist_ok=True)
    topic = resolve_topic_for_folder(folder)
    existing = ""
    cap = out_dir / "caption.txt"
    if cap.is_file():
        existing = cap.read_text(encoding="utf-8", errors="replace")
    script = ""
    for sp in (folder / "script.txt", out_dir / "script.txt"):
        if sp.is_file():
            script = sp.read_text(encoding="utf-8", errors="replace")
            break
    text = build_full_caption(topic, existing_caption=existing, script=script, long=long)
    dest = Path(dest) if dest is not None else out_dir / "caption_seo.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    return dest


def write_recent(days: int = 5) -> list[str]:
    import time

    cutoff = time.time() - days * 86400
    written: list[str] = []
    if not REELS_ROOT.is_dir():
        return written
    for folder in sorted(REELS_ROOT.iterdir()):
        if not folder.is_dir() or folder.name.startswith("_"):
            continue
        try:
            mtime = folder.stat().st_mtime
        except OSError:
            continue
        if mtime < cutoff:
            continue
        path = write_caption_seo_for_folder(folder)
        if path:
            written.append(str(path))
    return written


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="SEO tags for @bytecodemedia Reels")
    p.add_argument("topic", nargs="?", help="Topic title (or reel folder name)")
    p.add_argument("--full", action="store_true", help="Print a ready-to-paste caption (SHORT by default)")
    p.add_argument("--long", action="store_true", help="Use the old long caption (body + Keywords line)")
    p.add_argument("--line1", help="Override hook line 1 (short caption)")
    p.add_argument("--cta", help="Override CTA line 2 (short caption)")
    p.add_argument("--out", help="With --write-folder: write to this path instead of <folder>/out/caption_seo.txt")
    p.add_argument("--json", action="store_true", help="Print seo_for() as JSON")
    p.add_argument("--write-recent", action="store_true", help="Write caption_seo.txt for reels modified in last 5 days")
    p.add_argument("--write-folder", help="Write caption_seo.txt for one reel folder path or name")
    args = p.parse_args(argv)

    if args.write_recent:
        paths = write_recent(5)
        for path in paths:
            print(path)
        print(f"# wrote {len(paths)} caption_seo.txt files", file=sys.stderr)
        return 0

    if args.write_folder:
        folder = Path(args.write_folder)
        if not folder.is_dir():
            folder = REELS_ROOT / args.write_folder
        path = write_caption_seo_for_folder(folder, dest=Path(args.out) if args.out else None, long=args.long)
        print(path)
        return 0

    if not args.topic:
        p.print_help()
        return 2

    seo = seo_for(args.topic)
    if args.json:
        print(json.dumps(seo, indent=2, ensure_ascii=False))
    elif args.full:
        print(build_full_caption(args.topic, long=args.long, line1=args.line1, cta=args.cta), end="")
    else:
        print(f"line1: {short_hook_line(args.line1 or seo['line1'])}")
        print(f"cta: {pick_cta(args.topic, seo['category'], args.cta)}")
        print(f"keywords_line (long mode only): {seo['keywords_line']}")
        print(f"hashtags: {' '.join(seo['hashtags'])}")
        print(f"matched_topic: {seo['matched_topic']} (score={seo['match_score']})")
        print(f"category: {seo['category']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


# --- 2026-10-12: practices adapted from github.com/Jakeschincariol/youtube-agent-skill (yt-seo, MIT) ---
# Hashtags stay the 5 VIRAL_HASHTAG_POOL tags (locked rule 2026-10-11); these helpers only shape caption text.
def caption_query_ok(caption_line1: str, search_phrase: str) -> bool:
    """Query test: line 1 (the only line shown above '...more') must contain the phrase people actually type."""
    return bool(search_phrase) and search_phrase.lower() in caption_line1.lower()


def caption_first_line_tips() -> list[str]:
    return [
        "Line 1 = search phrase first, then what the viewer gets, in the words they would type.",
        "Write the 3 queries this Reel should win; line 1 must contain their words.",
        "Cover text must not repeat the caption or spoken hook: different words, same promise.",
    ]
