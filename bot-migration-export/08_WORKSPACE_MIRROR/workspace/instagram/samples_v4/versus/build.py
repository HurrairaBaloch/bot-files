import sys
sys.path.insert(0, "/workspace/instagram/samples_v4")
from common import COMMON
import build_reel_v4 as R

SEGMENTS = [
    R.Segment("hook", "Ten thousand requests hit your cache the second a key expires.",
              R.Big("10,000", kicker="REQUESTS / SECOND", sub="KEY EXPIRES", sub_at="cache", stamp="EXPIRED", stamp_at="expires")),
    R.Segment("choice", "You let every request rebuild the key. A senior dev lets only one request rebuild it.",
              R.Versus("Every request rebuilds", "Only one rebuilds", a_sub="10,000 DB queries",
                       b_sub="the rest wait", question="KEY EXPIRED. WHO WINS?", a_at="rebuild", b_at="senior", winner="b", winner_at="only")),
    R.Segment("win", "One query instead of ten thousand. That's how you stop a cache stampede.",
              R.Big("1 QUERY", kicker="INSTEAD OF 10,000", tone="good", stamp="NO STAMPEDE", stamp_at="stop")),
]
SPEC = R.ReelSpec(folder="/workspace/instagram/samples_v4/versus", segments=SEGMENTS, format="versus",
                  voice="en-US-ChristopherNeural", music="quiz_pizzicato_96bpm", **COMMON)
if __name__ == "__main__":
    R.main(SPEC)
