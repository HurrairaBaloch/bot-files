#!/usr/bin/env python3
"""v4 Reel template (copy this folder to reels/reel-<slug>/ and edit). Builder: pipeline/build_reel_v4.py.

The FORMAT is chosen by the rotation (pipeline/v4/rotation.py) so it differs from the previous Reel; the same
segments render in every format (meme / ide / whiteboard / versus / news). Do NOT hard-code the previous Reel's format.
    python build.py --plan      # voice timing + beat plan + rotation pick
    python build.py --preview 0,3,7
    python build.py             # full build: commits rotation (v4-rotation.json + rotation-log.md) on PASS
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

NAIVE = ["async function getNaive(key) {",
         "  const hit = cache.get(key);",
         "  if (hit) return hit;",
         "  const v = await db.query(key);",
         "  cache.set(key, v);",
         "  return v;",
         "}"]
SHARED = ["async function getShared(key) {",
          "  const hit = cache.get(key);",
          "  if (hit) return hit;",
          "  if (!inflight.has(key))",
          "    inflight.set(key, db.query(key));",
          "  const v = await inflight.get(key);",
          "  inflight.delete(key);",
          "}"]

SEGMENTS = [
    # HOOK: payoff visible at full size on frame 0 (text_at=None); first spoken words = the on-screen payoff.
    R.Segment("hook", "Ten thousand requests just made ten thousand database calls.",
              R.Big("10,000", kicker="db.query() calls", sub="FOR ONE KEY", sub_at="database")),
    R.Segment("why", "One key expires. Every request misses the cache and hits the database.",
              R.Flow(["10,000 requests", "cache MISS", "database"], at=[None, "misses", "hits"],
                     bad_node=2, bad_label="OVERLOAD", bad_at="database", burst_at="every")),
    R.Segment("bug", "The bug is this line. When the key expires, every request runs the query itself.",
              R.Code(NAIVE, file="cache.js", focus=4, focus_at="line",
                     marks=[(4, "bad", "expires")], label="x10,000 QUERIES", label_at="every")),
    R.Segment("fix", "The fix: share one promise per key. Now ten thousand requests make one database call.",
              R.Code(SHARED, file="cache.js", focus=5, focus_at="share", marks=[(5, "good", "promise")],
                     label="1 SHARED PROMISE", label_at="now", label_tone="good",
                     output=["naive db calls: 10000", "shared db calls: 1"], output_at=("one", 1))),
    R.Segment("cta", "So: one query, not ten thousand. Send this to the dev who owns your cache.",
              R.Cta("1 QUERY, NOT 10,000", sub="Send this to your team", at="query", sub_at="send")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Cache stampede (thundering herd)",
    seo_topic="cache stampede thundering herd system design",
    caption_line1="Cache stampede explained: why one expired key can melt your database",
    caption_cta="Send this to the dev who owns your cache. Follow @bytecodemedia for daily dev tips.",
    alt_text="Ten thousand requests miss one expired cache key and hit the database; the fix shares one promise.",
    hook={"options": [
        {"formula": "number first", "spoken": "Ten thousand requests just made ten thousand database calls.",
         "screen": "10,000", "score": 18},
        {"formula": "relatable pain", "spoken": "Your cache expired and the database died.",
         "screen": "CACHE EXPIRED. DB DIED.", "score": 16},
        {"formula": "curiosity gap", "spoken": "One expired key took down the whole database.",
         "screen": "1 KEY. DB DOWN.", "score": 15}],
        "chosen": 0, "reason": "giant number = payoff = first spoken words", "open_loop": "why all at once?"},
    topic_score={"B": 4, "T": 4, "E": 4, "S": 5, "F": 5},
    sources=["assets/stampede.js run with node on build day (out/code_check.txt)"],
    topic_type="backend",            # code | ai_news | vs | backend | mistakes | general (drives format fit + fonts)
    cover_title="CACHE STAMPEDE",    # 1-4 words, drawn huge (>= 50% of frame width)
    cover_kicker="10,000 at once",
    # format=None -> rotation picks (never the previous Reel's). allowed_formats=[...] to restrict.
    code_checks=[R.CodeCheck(["node", "assets/stampede.js"], ["naive db calls: 10000", "shared db calls: 1"],
                             source="assets/stampede.js")],
    slot_note="TEMPLATE",
)

if __name__ == "__main__":
    R.main(SPEC)
