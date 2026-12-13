import sys
sys.path.insert(0, "/workspace/instagram/samples_v4")
from common import COMMON
import build_reel_v4 as R

SEGMENTS = [
    R.Segment("hook", "Ten thousand requests hit your database at once. One cache key expired.",
              R.Big("10,000", kicker="requests hit your database", sub="ONE KEY EXPIRED", sub_at="key",
                    stamp="AT ONCE", stamp_at="once")),
    R.Segment("why", "The key expires, every request misses the cache, and the database goes down.",
              R.Flow(["Key expires", "10,000 cache misses", "Database down"], at=[None, "misses", "database"],
                     bad_node=2, bad_label="TIMEOUTS", bad_at="database", burst_at="every")),
    R.Segment("fix", "The fix: one request rebuilds the key, the rest wait, and the database stays up.",
              R.Steps(["One request rebuilds", "The rest wait", "Database stays up"], at=["one", "rest", "stays"],
                      title="THE FIX")),
]
SPEC = R.ReelSpec(folder="/workspace/instagram/samples_v4/news", segments=SEGMENTS, format="news",
                  voice="en-US-EmmaNeural", music="lofi_chill_86bpm", **COMMON)
if __name__ == "__main__":
    R.main(SPEC)
