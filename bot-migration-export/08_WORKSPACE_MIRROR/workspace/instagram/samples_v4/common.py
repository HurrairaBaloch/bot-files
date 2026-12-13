"""Shared metadata for the v4 format samples (topic = tonight's calendar row: Day 4 slot 4, 21:30 PKT,
'Cache stampede (thundering herd)'). Samples live OUTSIDE reels/ so routines never treat the topic as posted."""
import sys
sys.path.insert(0, "/workspace/instagram/pipeline")

TITLE = "Cache stampede (thundering herd)"
COMMON = dict(
    title=TITLE,
    seo_topic="cache stampede thundering herd system design",
    caption_line1="Cache stampede explained: why one expired key can melt your database",
    caption_cta="Send this to the dev who owns your cache. Follow @bytecodemedia for daily dev tips.",
    alt_text="Cache stampede explained: ten thousand requests miss one expired cache key and hit the database at once; "
             "the fix lets one request rebuild the key while the rest wait.",
    hook={"options": [
        {"formula": "sourced number / result first", "spoken": "Ten thousand requests hit your database at once.",
         "screen": "10,000 AT ONCE", "score": 18},
        {"formula": "relatable pain", "spoken": "Your cache expired at midnight and the database died.",
         "screen": "CACHE EXPIRED. DB DIED.", "score": 16},
        {"formula": "curiosity gap", "spoken": "One expired key took down the whole database.",
         "screen": "1 KEY. DB DOWN.", "score": 15}],
        "chosen": 0, "reason": "giant number is the payoff, matches the first spoken words exactly",
        "open_loop": "why did they all miss at once? -> one key expired; fix = one request rebuilds"},
    topic_score={"B": 4, "T": 4, "E": 4, "S": 5, "F": 5},
    sources=["Calendar V2 Day 4 slot 4 (21:30 PKT 2026-09-29): common system-design interview topic (ByteByteGo, "
             "Hello Interview); distinct from posted 'Caching strategies' / 'Redis caching'.",
             "Request coalescing / single-flight demo: assets/stampede.js run with node on build day (see out/code_check.txt)."],
    topic_type="backend",
    cover_title="CACHE STAMPEDE",
    cover_kicker="10,000 at once",
    slot_note="v4 FORMAT SAMPLE (not for publishing as-is)",
)
