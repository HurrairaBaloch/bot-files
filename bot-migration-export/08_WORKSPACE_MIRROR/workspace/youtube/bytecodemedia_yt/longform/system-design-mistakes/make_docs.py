"""seo.json, script.md, upload_*.txt from timeline.json + words.json (real timestamps)."""
import json, math
D = json.load(open("script_scenes.json")); sc = D["scenes"]
tl = json.load(open("timeline.json")); st = [s["start"] for s in tl["scenes"]]; total = tl["total"]
WJ = json.load(open("audio/words.json"))["words"]
def ts(x): x = int(math.floor(x)); return f"{x // 60:02d}:{x % 60:02d}"
def said(i, word):
    for w in WJ[i]:
        if w["w"].lower().strip(",.") .startswith(word):
            return st[i] + tl["scenes"][i]["v0"] + w["s"]
    raise KeyError(word)
CH = [(0, "Why apps go down on launch day"), (2, "Mistake 1: One database for everything"), (5, "Mistake 2: Cache stampede"),
      (8, "Mistake 3: Synchronous calls everywhere"), (11, "Mistake 4: Retries without idempotency"),
      (14, "Mistake 5: Single point of failure"), (17, "Bonus: Don't scale too early"), (18, "System design cheat sheet"),
      (19, "Which mistake bit you?")]
chapters = []
for k, (i, t) in enumerate(CH):
    s0 = 0.0 if i == 0 else st[i]
    s1 = st[CH[k + 1][0]] if k + 1 < len(CH) else total
    assert s1 - s0 >= 10, (t, s1 - s0)
    chapters.append({"timestamp": ts(s0), "title": t, "seconds": round(s0, 2), "length_s": round(s1 - s0, 1)})
title = "5 System Design Mistakes That Fail Interviews"
assert len(title) <= 60
L1 = "5 system design mistakes that fail interviews and take real apps down, each shown as a broken architecture diagram, then fixed."
L2 = "System design interview prep: caching and read replicas, cache stampede, queues, idempotency keys, rate limiting, and single points of failure."
L3 = "Free reference (Google SRE book, the four golden signals): https://sre.google/sre-book/monitoring-distributed-systems/"
desc = "\n".join([L1, L2, L3, "", "Chapters:"] + [f"{c['timestamp']} {c['title']}" for c in chapters] + [
    "",
    "What's covered: why one database becomes the wall under launch-day traffic, cache-aside with Redis and read replicas (and replica lag), cache stampedes and how a rebuild lock, stale data and TTL jitter stop them, moving slow side work to a queue with retries and a dead-letter queue, idempotency keys so a retry can't charge a card twice, token-bucket rate limiting with 429 + Retry-After, and running two of everything with health checks, failover and the four golden signals.",
    "Who it's for: junior and mid-level backend developers preparing for a system design interview, or anyone whose app has to survive real traffic. All numbers in the scenarios are worked examples, not benchmarks.",
    "",
    "Sources:",
    "Cache-aside pattern: https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside",
    "Stripe idempotent requests: https://docs.stripe.com/api/idempotent_requests",
    "HTTP 429 Too Many Requests (RFC 6585): https://www.rfc-editor.org/rfc/rfc6585",
    "Exponential backoff and jitter (AWS): https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/",
    "",
    "Which of the 5 mistakes has bitten you in production? Comment the number (1-5).",
    "",
    "#systemdesign #softwareengineering #backend #programming #coding"])
tags = ["system design mistakes", "system design interview", "system design interview mistakes", "system design for beginners",
        "cache stampede", "read replicas", "cache aside", "message queue", "idempotency key", "rate limiting",
        "single point of failure", "four golden signals", "scalability", "backend engineering", "ByteCode Media"]
assert len(tags) <= 15 and len(",".join(tags)) <= 500
ans = said(6, "four")
pinned = (f"Quick check from mistake 2: a cache key is read 2,000 times a second and takes 0.2 s to rebuild. When it expires, "
          f"about how many identical queries hit the database? (Answer at {ts(ans)}.) And which of the 5 mistakes bit you in production? Reply with the number.")
seo = {
  "title": title, "title_chars": len(title),
  "title_alternates_kept": ["System Design Interview: 5 Mistakes That Crash Apps", "5 System Design Mistakes That Take Your App Down"],
  "titles_considered": [title, "System Design Interview: 5 Mistakes That Crash Apps", "5 System Design Mistakes That Take Your App Down",
    "5 System Design Mistakes Juniors Make (and the Fixes)", "Why Your App Goes Down on Launch Day: 5 Design Mistakes",
    "System Design Mistakes: Cache Stampede, SPOF and More", "5 System Design Interview Mistakes (With Diagrams)",
    "Stop Making These 5 System Design Mistakes", "5 Backend Design Mistakes That Fail Under Traffic",
    "System Design Basics: 5 Mistakes and Their Fixes"],
  "title_check": "45 chars, subject in first 40, number + named topic, 0 ALL-CAPS words, no banned hype words; every query word appears in title + description lines 1-2",
  "target_queries": ["system design mistakes", "system design interview", "system design interview mistakes"],
  "description": desc,
  "tags": tags, "tags_char_count": len(",".join(tags)),
  "hashtags": ["#systemdesign", "#softwareengineering", "#backend", "#programming", "#coding"],
  "chapters": chapters,
  "cta": "Which of these five has bitten you in production? Tell me the number in the comments.",
  "pinned_comment": pinned,
  "thumbnails": {
    "A": {"file": "thumbnail_A.png", "text": "DON'T DO THIS", "visual": "shocked woman, hands on cheeks (Pexels 3762371, Andrea Piacquadio) + red broken architecture: users -> server on fire -> DB with red X, 503 badge, red circle", "note": "recommended first"},
    "B": {"file": "thumbnail_B.png", "text": "DOWN IN 4 MIN", "visual": "shocked man, hand on cheek (Pexels 3209639, Dima Valkov) + same broken diagram on a red background, red arrow to the burning server", "note": "A/B test alternate (echoes the hook)"},
    "note": "Neither repeats title words. A is 3 words; B is 4 short words (the user allowed 2-4)."},
  "end_screen": {"from": ts(st[19]), "to": ts(total), "length_s": round(total - st[19], 1),
                 "layout": "right-side 'WATCH NEXT' frame (x 1150-1830, y 230-612 on 1920x1080) for a video element -> 'How Senior Developers Use AI in 2026: 7 Rules' (the narration says 'the next video ... it's right here'); subscribe element fits bottom-left under the number chips (y 600-860)"},
  "playlist": "System Design & Backend", "category": "Science & Technology", "language": "English",
  "made_for_kids": False, "altered_synthetic_content": False,
  "shorts_to_cut": ["Hook + mistake 2 cache stampede (2,000/s x 0.2 s = 400 queries) + fix", "Mistake 4 double charge + idempotency key fix", "Mistake 3 sync checkout 2.5 s gantt vs queue"]
}
json.dump(seo, open("seo.json", "w"), indent=2, ensure_ascii=False)
open("upload_description.txt", "w").write(desc + "\n")
open("upload_tags.txt", "w").write(", ".join(tags) + "\n")
open("upload_pinned_comment.txt", "w").write(pinned + "\n")
hooks = [
 ("H1 (chosen)", sc[0]["narration"], "24 words; 'Your' is word 1; specific (front page, 4 minutes); stakes (app down); curiosity (which mistake?) left open; artifact = live diagram melting from frame 1"),
 ("H2 (kept)", "You add more servers, and your app still dies on launch day. The problem isn't the servers. It's one of five design mistakes.", "strong 'you' + stakes; slightly less specific (no number for time)"),
 ("H3", "Your checkout just charged a customer twice, and the code has no bug. Five system design mistakes cause failures like that.", "great stakes, but it's mistake 4, so the payoff comes late"),
 ("H4", "System design interviews fail on the same five mistakes. Here's each one, broken and then fixed.", "no 'you' in first 6 words; reads like a summary"),
 ("H5", "One expired cache key can send four hundred identical queries to your database at once. That's mistake two of five.", "specific, but opens mid-list and the number needs setup to be true"),
]
md = [f"# {title}", "", f"**Duration:** {total:.2f}s ({int(total // 60)}:{int(total % 60):02d}) | **Voice:** Kokoro-82M af_heart @ 0.98 | **Format:** 1920x1080 30fps H.264/AAC | **Style:** tech infographic / animated architecture diagrams",
      "", "## Target searches", *[f"- {q}" for q in seo["target_queries"]], "", "## Hooks (5 written, 2 kept)",
      *[f"- **{a}:** \"{b}\" ({c})" for a, b, c in hooks], "",
      "On-screen text 0-2s: tag \"LAUNCH DAY\" + headline \"Traffic spike. Then 503.\" (differs from the spoken line).", "",
      "Turn (0:08): \"In this video, we break five common designs on purpose, watch each one fail, then fix it the way a system design interviewer wants to hear.\"", "",
      f"CTA (one, at close): \"Tell me the number in the comments.\" End-screen-friendly last {total - st[19]:.0f}s.", "",
      "## Chapters", *[f"- {c['timestamp']} {c['title']}" for c in chapters], "", "## Scenes"]
for i, s in enumerate(sc):
    a, b = st[i], st[i] + tl["scenes"][i]["dur"]
    g = s["ig"]
    md += ["", f"### {i + 1}. [{ts(a)}-{ts(b)}] `{g['kind']}`{(' / ' + g['state']) if g.get('state') else ''}: {g.get('head', '')}"]
    if g["kind"] == "diagram":
        md += ["", "[ON SCREEN] nodes: " + ", ".join(f"{n['label']}" for n in g["nodes"]) +
               "; callouts: " + "; ".join(e.get("text", e["type"]) for e in g.get("events", []) if e["type"] in ("callout", "chip", "math", "stamp", "tip"))]
    md += ["", "> " + s["narration"]]
open("script.md", "w").write("\n".join(md) + "\n")
print("docs ok", [c["timestamp"] for c in chapters], "pinned answer", ts(ans))
