import sys
sys.path.insert(0, "/workspace/instagram/samples_v4")
from common import COMMON
import build_reel_v4 as R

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
    R.Segment("hook", "Ten thousand requests just made ten thousand database calls.",
              R.Big("10,000", kicker="db.query() calls", sub="FOR ONE KEY", sub_at="database")),
    R.Segment("bug", "The bug is this line. When the key expires, every request runs the query itself.",
              R.Code(NAIVE, file="cache.js", focus=4, focus_at="line",
                     marks=[(4, "bad", "expires")], label="x10,000 QUERIES", label_at="every")),
    R.Segment("fix", "The fix: share one promise per key. Now ten thousand requests make one database call.",
              R.Code(SHARED, file="cache.js", focus=5, focus_at="share", marks=[(5, "good", "key")],
                     label="1 SHARED PROMISE", label_at="now", label_tone="good",
                     output=["naive db calls: 10000", "shared db calls: 1"], output_at=("one", 1))),
]
SPEC = R.ReelSpec(folder="/workspace/instagram/samples_v4/ide", segments=SEGMENTS, format="ide",
                  voice="en-GB-RyanNeural", music="synth_pulse_118bpm",
                  code_checks=[R.CodeCheck(["node", "assets/stampede.js"],
                                           ["naive db calls: 10000", "shared db calls: 1"], source="assets/stampede.js")],
                  **COMMON)
if __name__ == "__main__":
    R.main(SPEC)
