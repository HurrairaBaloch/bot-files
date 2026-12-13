import sys
sys.path.insert(0, "/workspace/instagram/samples_v4")
from common import COMMON
import build_reel_v4 as R

SEGMENTS = [
    R.Segment("hook", "Ten thousand requests hit one expired cache key.",
              R.Big("10,000", kicker="requests at the same second", sub="1 expired key", sub_at="expired")),
    R.Segment("why", "Every one of them misses the cache and goes straight to the database. That is a cache stampede.",
              R.Flow(["10,000 users", "cache", "database"], at=[None, None, "database"], bad_node=1,
                     bad_label="MISS!", bad_at="misses", burst_at="straight", burst_label="x10,000",
                     note="= CACHE STAMPEDE", note_at="stampede")),
    R.Segment("fix", "Fix it with a lock. One request rebuilds the key while the rest wait.",
              R.Flow(["10,000 users", "cache", "database"], at=[None, None, None], good=True, gate="LOCK",
                     gate_at="lock", note="only 1 query", note_at="rebuilds")),
]
SPEC = R.ReelSpec(folder="/workspace/instagram/samples_v4/whiteboard", segments=SEGMENTS, format="whiteboard",
                  voice="en-US-AvaNeural", music="marimba_bounce_100bpm", **COMMON)
if __name__ == "__main__":
    R.main(SPEC)
