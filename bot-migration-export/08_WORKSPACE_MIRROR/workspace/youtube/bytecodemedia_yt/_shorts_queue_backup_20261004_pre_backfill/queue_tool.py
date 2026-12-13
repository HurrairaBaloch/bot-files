#!/usr/bin/env python3
"""ByteCode Media: Instagram Reels -> YouTube Shorts repost queue (stdlib only).

Commands:
  python3 queue_tool.py next                     JSON of the next unuploaded item (stages a new one from
                                                 /workspace/instagram/reels if the queue is exhausted)
  python3 queue_tool.py mark <slug> <youtube_url> append an upload record to uploaded_log.json
  python3 queue_tool.py status                   counts (queued / uploaded / pending / blocked / today)

Options (for testing): --queue-dir DIR  --reels-root DIR
This tool NEVER uploads anything and never writes under the reels root (read/copy only).
"""
import datetime as _dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
QUEUE_DIR = HERE
REELS_ROOT = "/workspace/instagram/reels"
DAILY_LIMIT = 2

FOLLOW_LINE = "Follow @bytecodemedia for daily backend & AI explainers"
PLAYLISTS = [
    "ByteCode Shorts: Coding Tips & Gotchas",
    "System Design & Backend, Explained",
    "AI for Developers: LLMs, RAG & Agents",
    "Coding Interview Prep",
    "Hands-On Tutorials",
]
GENERIC_TAGS = ["programming", "coding", "software engineering", "backend development",
                "programming shorts", "coding tips", "bytecode media"]
SKIP_NAME_RE = re.compile(r"(^_|^OLD|DO-NOT-UPLOAD)", re.I)


# ---------------------------------------------------------------- helpers
def log_path():
    return os.path.join(QUEUE_DIR, "uploaded_log.json")


def load_log():
    p = log_path()
    if not os.path.exists(p):
        save_log({"uploaded": []})
    with open(p) as f:
        return json.load(f)


def save_log(data):
    tmp = log_path() + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    os.replace(tmp, log_path())


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(path):
    """ffprobe -> dict(duration_s, width, height, aspect_ratio, has_audio, problems[])."""
    info = {"duration_s": None, "width": None, "height": None, "aspect_ratio": None,
            "has_audio": None, "problems": []}
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_type,width,height:stream_side_data=rotation:stream_tags=rotate:format=duration",
             "-of", "json", path], capture_output=True, text=True, check=True).stdout
        d = json.loads(out)
    except Exception as e:  # ffprobe missing or broken file
        info["problems"].append("ffprobe failed: %s" % e)
        return info
    streams = d.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    info["has_audio"] = any(s.get("codec_type") == "audio" for s in streams)
    try:
        info["duration_s"] = round(float(d["format"]["duration"]), 2)
    except Exception:
        info["problems"].append("duration unknown")
    if v:
        w, h = int(v.get("width", 0)), int(v.get("height", 0))
        rot = str(v.get("tags", {}).get("rotate", "0"))
        for sd in v.get("side_data_list", []) or []:
            if "rotation" in sd:
                rot = str(sd["rotation"])
        if rot.strip("-") in ("90", "270"):
            w, h = h, w
        info["width"], info["height"] = w, h
        if w and h:
            from math import gcd
            g = gcd(w, h)
            info["aspect_ratio"] = "%d:%d" % (w // g, h // g)
            if w > h:
                info["problems"].append("horizontal video (%dx%d): not a Short" % (w, h))
    else:
        info["problems"].append("no video stream")
    if info["duration_s"] is not None and info["duration_s"] > 180:
        info["problems"].append("duration %.1fs > 180s Shorts limit" % info["duration_s"])
    if info["has_audio"] is False:
        info["problems"].append("no audio stream")
    return info


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return ""


def queue_items():
    items = []
    for name in sorted(os.listdir(QUEUE_DIR)):
        mp = os.path.join(QUEUE_DIR, name, "meta.json")
        if re.match(r"^\d{2,}-", name) and os.path.isfile(mp):
            with open(mp) as f:
                m = json.load(f)
            m["_folder"] = os.path.join(QUEUE_DIR, name)
            items.append(m)
    return items


def uploaded_keys(log):
    return ({e.get("slug") for e in log["uploaded"]},
            {e.get("sha256") for e in log["uploaded"]})


def is_uploaded(meta, log):
    slugs, shas = uploaded_keys(log)
    return meta.get("slug") in slugs or meta.get("sha256") in shas


def published_time(out_dir):
    """Datetime of PUBLISHED.json (published_at > logged > date+slot > file mtime)."""
    p = os.path.join(out_dir, "PUBLISHED.json")
    try:
        with open(p) as f:
            d = json.load(f)
    except Exception:
        d = {}
    for key in ("published_at", "logged"):
        if d.get(key):
            try:
                t = _dt.datetime.fromisoformat(str(d[key]))
                if t.tzinfo:
                    t = t.astimezone().replace(tzinfo=None)
                return t
            except ValueError:
                pass
    if d.get("date"):
        m = re.match(r"(\d{1,2}:\d{2})", str(d.get("slot", "")))
        try:
            return _dt.datetime.fromisoformat(d["date"] + "T" + (m.group(1) if m else "00:00"))
        except ValueError:
            pass
    return _dt.datetime.fromtimestamp(os.path.getmtime(p))


# ---------------------------------------------------------------- drafting
def parse_caption(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    hashtags, body = [], []
    for l in lines:
        tags = re.findall(r"#\w+", l)
        if tags and len(" ".join(tags)) >= len(l) * 0.8:
            hashtags += tags
        else:
            body.append(l)
    return body, hashtags


def clean_line(l):
    l = re.sub(r"\s*Follow @bytecodemedia[^.!?]*[.!?]?", "", l).strip()
    return l.replace("<", "").replace(">", "")  # YouTube rejects < > in descriptions


def topic_keyword(first_line, slug):
    m = re.split(r"\s+explained\b|:|\s+—\s+", first_line, maxsplit=1)
    kw = m[0].strip() if m and m[0].strip() else slug.replace("reel-", "").replace("-", " ")
    return kw


def make_title(first_line, keyword):
    suffix = " #shorts"
    base = first_line.replace("<", "").replace(">", "").strip().rstrip(".")
    if len(base) + len(suffix) > 100:
        # try "Keyword: rest" trimmed at a word boundary
        cut = base[:100 - len(suffix)]
        cut = cut[:cut.rfind(" ")] if " " in cut else cut
        base = cut.rstrip(" ,:;—-")
    if keyword.lower() not in base.lower():
        base = (keyword + ": " + base)[:100 - len(suffix)].rstrip()
    return base + suffix


def make_tags(keyword, hashtags):
    tags = [keyword.lower()]
    tags += [h.lstrip("#").lower() for h in hashtags]
    tags += GENERIC_TAGS
    out, seen = [], set()
    for t in tags:
        t = t.strip()
        if t and t not in seen and len(t) <= 100:
            seen.add(t)
            out.append(t)
    out = out[:15]
    while len(",".join(out)) >= 450 and len(out) > 8:
        out.pop()
    return out


def pick_playlist(text):
    t = text.lower()
    rules = [
        ("Coding Interview Prep", r"(hashmap|event loop|cap theorem|interview question)"),
        ("AI for Developers: LLMs, RAG & Agents",
         r"\b(llm|llms|rag|agent|agents|agentic|mcp|prompt|embeddings?|tokens?|gpt|claude|ai)\b"),
        ("System Design & Backend, Explained",
         r"\b(cache|caching|queues?|rate limit\w*|database|indexing|sql|nosql|api|apis|scaling|backend|webhooks?|redis|http|tcp|udp|dns|docker|pagination|idempotency)\b"),
        ("ByteCode Shorts: Coding Tips & Gotchas",
         r"\b(javascript|typescript|python|java|react|git|gotcha|trap|bug|output)\b"),
    ]
    for name, rx in rules:
        if re.search(rx, t):
            return name
    return "ByteCode Shorts: Coding Tips & Gotchas"


def draft_meta(slug, out_dir):
    caption = read(os.path.join(out_dir, "caption_seo.txt")) or read(os.path.join(out_dir, "caption.txt"))
    body, hashtags = parse_caption(caption)
    first = clean_line(body[0]) if body else slug.replace("reel-", "").replace("-", " ")
    keyword = topic_keyword(first, slug)
    extra = [clean_line(l) for l in body[1:]]
    extra = [l for l in extra if l][:1]
    desc_lines = [first] + extra + [FOLLOW_LINE]
    ht = ["#shorts", "#programming"] + [h for h in hashtags if h.lower() not in ("#shorts", "#programming")][:3]
    return {
        "title": make_title(first, keyword),
        "description": "\n".join(desc_lines) + "\n" + " ".join(ht),
        "tags": make_tags(keyword, hashtags),
        "playlist": pick_playlist(" ".join([first] + hashtags) + " " + slug.replace("-", " ")),
    }


def build_meta(slug, out_dir, dest, overrides=None, auto=True):
    """Copy reel.mp4 + cover.png into dest and write meta.json. Never writes to out_dir."""
    os.makedirs(dest, exist_ok=True)
    src_mp4 = os.path.join(out_dir, "reel.mp4")
    shutil.copy2(src_mp4, os.path.join(dest, "reel.mp4"))
    if os.path.exists(os.path.join(out_dir, "cover.png")):
        shutil.copy2(os.path.join(out_dir, "cover.png"), os.path.join(dest, "cover.png"))
    info = probe(os.path.join(dest, "reel.mp4"))
    meta = {"slug": slug, "source_path": out_dir}
    meta.update(draft_meta(slug, out_dir))
    if overrides:
        meta.update(overrides)
    warnings = []
    if not os.path.exists(os.path.join(out_dir, "PUBLISHED.json")):
        warnings.append("no PUBLISHED.json in source")
    if not os.path.exists(os.path.join(out_dir, "cover.png")):
        warnings.append("no cover.png in source")
    meta.update({
        "category": "Science & Technology",
        "made_for_kids": False,
        "language": "English",
        "duration_s": info["duration_s"],
        "resolution": "%sx%s" % (info["width"], info["height"]),
        "aspect_ratio": info["aspect_ratio"],
        "has_audio": info["has_audio"],
        "sha256": sha256(os.path.join(dest, "reel.mp4")),
        "thumbnail": "cover.png",
        "problems": info["problems"],
        "blocked": bool(info["problems"]),
        "warnings": warnings,
        "draft_source": "auto-template (review before upload)" if auto else "hand-written",
        "staged_at": _dt.datetime.now().isoformat(timespec="seconds"),
    })
    if len(meta["title"]) > 100:
        meta["problems"].append("title > 100 chars")
        meta["blocked"] = True
    with open(os.path.join(dest, "meta.json"), "w") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)
        f.write("\n")
    return meta


# ---------------------------------------------------------------- commands
def public(meta, log):
    m = {k: v for k, v in meta.items() if not k.startswith("_")}
    m["folder"] = meta["_folder"]
    m["video_file"] = os.path.join(meta["_folder"], "reel.mp4")
    m["cover_file"] = os.path.join(meta["_folder"], "cover.png")
    today = _dt.date.today().isoformat()
    n_today = sum(1 for e in log["uploaded"] if str(e.get("uploaded_at", "")).startswith(today))
    m["uploaded_today"] = n_today
    m["daily_quota_remaining"] = max(0, DAILY_LIMIT - n_today)
    return m


def scan_new(log, items):
    slugs, shas = uploaded_keys(log)
    slugs |= {i.get("slug") for i in items}
    shas |= {i.get("sha256") for i in items}
    cands = []
    if not os.path.isdir(REELS_ROOT):
        return None
    for name in os.listdir(REELS_ROOT):
        if SKIP_NAME_RE.search(name):
            continue
        out = os.path.join(REELS_ROOT, name, "out")
        mp4 = os.path.join(out, "reel.mp4")
        if not (os.path.isfile(os.path.join(out, "PUBLISHED.json")) and os.path.isfile(mp4)):
            continue
        if name in slugs:
            continue
        cands.append((published_time(out), name, out))
    for _, name, out in sorted(cands):
        if sha256(os.path.join(out, "reel.mp4")) in shas:
            continue
        nums = [int(i["_folder"].split(os.sep)[-1].split("-")[0]) for i in items] or [0]
        dest = os.path.join(QUEUE_DIR, "%02d-%s" % (max(nums) + 1, name))
        meta = build_meta(name, out, dest)
        meta["_folder"] = dest
        items.append(meta)
        if not meta["blocked"]:
            return meta
        print("[skip] staged %s but it is BLOCKED: %s" % (name, "; ".join(meta["problems"])),
              file=sys.stderr)
    return None


def cmd_next():
    log = load_log()
    items = queue_items()
    for m in items:
        if is_uploaded(m, log):
            continue
        if m.get("blocked"):
            print("[skip] %s is BLOCKED: %s" % (m["slug"], "; ".join(m.get("problems", []))),
                  file=sys.stderr)
            continue
        print(json.dumps(public(m, log), indent=2, ensure_ascii=False))
        return 0
    m = scan_new(log, items)
    if m:
        print(json.dumps(public(m, log), indent=2, ensure_ascii=False))
        return 0
    print(json.dumps({"next": None, "message": "nothing left to upload"}))
    return 0


def cmd_mark(slug, url):
    log = load_log()
    items = {m["slug"]: m for m in queue_items()}
    if slug not in items:
        print("error: slug %r not found in queue folders" % slug, file=sys.stderr)
        return 1
    m = items[slug]
    if is_uploaded(m, log):
        print("error: %s (or an identical mp4) is already in uploaded_log.json" % slug, file=sys.stderr)
        return 1
    if not re.match(r"^https://(www\.)?(youtube\.com/(shorts/|watch\?v=)|youtu\.be/)", url):
        print("error: %r does not look like a YouTube URL" % url, file=sys.stderr)
        return 1
    entry = {"slug": slug, "source_path": m["source_path"],
             "sha256": sha256(os.path.join(m["_folder"], "reel.mp4")),
             "youtube_url": url,
             "uploaded_at": _dt.datetime.now().astimezone().isoformat(timespec="seconds")}
    log["uploaded"].append(entry)
    save_log(log)
    print(json.dumps(entry, indent=2))
    return 0


def cmd_status():
    log = load_log()
    items = queue_items()
    up = [m for m in items if is_uploaded(m, log)]
    blocked = [m for m in items if not is_uploaded(m, log) and m.get("blocked")]
    pending = [m for m in items if not is_uploaded(m, log) and not m.get("blocked")]
    today = _dt.date.today().isoformat()
    n_today = sum(1 for e in log["uploaded"] if str(e.get("uploaded_at", "")).startswith(today))
    print(json.dumps({
        "queued_folders": len(items),
        "uploaded": len(up),
        "uploaded_log_entries": len(log["uploaded"]),
        "pending": len(pending),
        "blocked": [m["slug"] for m in blocked],
        "next_up": pending[0]["slug"] if pending else None,
        "uploaded_today": n_today,
        "daily_limit": DAILY_LIMIT,
        "daily_quota_remaining": max(0, DAILY_LIMIT - n_today),
        "days_of_queue_left": (len(pending) + 1) // 2,
    }, indent=2))
    return 0


def main(argv):
    global QUEUE_DIR, REELS_ROOT
    args = []
    it = iter(argv)
    for a in it:
        if a == "--queue-dir":
            QUEUE_DIR = os.path.abspath(next(it))
        elif a == "--reels-root":
            REELS_ROOT = os.path.abspath(next(it))
        else:
            args.append(a)
    if not args:
        print(__doc__)
        return 1
    if args[0] == "next":
        return cmd_next()
    if args[0] == "status":
        return cmd_status()
    if args[0] == "mark" and len(args) == 3:
        return cmd_mark(args[1], args[2])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
