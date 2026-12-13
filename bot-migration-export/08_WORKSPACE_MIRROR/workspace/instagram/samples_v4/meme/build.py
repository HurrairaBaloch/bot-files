import sys
sys.path.insert(0, "/workspace/instagram/samples_v4")
from common import COMMON
import build_reel_v4 as R

SEGMENTS = [
    R.Segment("hook", "Ten thousand requests hit your database at once.",
              R.Big("10,000", kicker="REQUESTS", sub="AT ONCE", sub_at="once", stamp="DB ON FIRE", stamp_at="database")),
    R.Segment("why", "One cache key expired, so every request skipped the cache and went straight to the database.",
              R.Flow(["10,000 USERS", "CACHE", "DATABASE"], at=[None, None, "database"], bad_node=1,
                     bad_label="EXPIRED", bad_at="expired", burst_at="skipped", burst_label="MISS")),
    R.Segment("fix", "The fix: let one request rebuild it, and make everyone else wait.",
              R.Big("LET ONE\nREBUILD", kicker="THE FIX", text_at=None, sub="REST WAIT", sub_at="wait", tone="good",
                    stamp="1 QUERY", stamp_at="rebuild")),
]
SPEC = R.ReelSpec(folder="/workspace/instagram/samples_v4/meme", segments=SEGMENTS, format="meme",
                  voice="en-US-BrianNeural", music="electro_drive_124bpm", **COMMON)
if __name__ == "__main__":
    R.main(SPEC)
