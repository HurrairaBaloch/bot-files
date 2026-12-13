#!/usr/bin/env python3
"""2026-10-21 10:00 PKT (INSTAGRAM ONLY): Interview Question #21 — Why 127 == 127 but 128 != 128 in Java.
Style QUIZ (v4 versus/redteal): previous IG Reel was code (2026-10-20 Python list copy) and the previous Reel overall was
whiteboard (2026-10-20 fb_14:00 var loop), so neither code nor whiteboard. Topic pulled from calendar 2026-10-23 ig_10:00
(10-21 ig 'typeof null' rejected again: keywords LOW). Real output true / false on screen by ~6s.
    /workspace/.venv-ig/bin/python reels/reel-java-integer-cache-128/build.py --style quiz --platform instagram [--plan]
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent
_H = json.loads((HERE / "out" / "hooks.json").read_text())       # growth.py hooks --custom (5 scored variants, auto-pick)
_V = [v["text"] for v in _H["variants"]]
HOOK = _H["picked"]["text"]
CHOSEN = _V.index(HOOK)
LOOP = "Still comparing Integers with double equals?"
TITLE_CARD = "Java: 128 == 128\nprints false"
BROKEN = ["Integer a = 127, b = 127;", "System.out.println(a == b);",
          "Integer c = 128, d = 128;", "System.out.println(c == d);"]
FIXED = ["Integer c = 128, d = 128;", "System.out.println(c.equals(d));"]

SEGMENTS = [
    # Spoken hook (auto-picked) fully inside segment 1; concrete wrong output visible on frame 0 (sub_at=None).
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="Interview Question #21", tone="alert",
                    sub="but 127 == 127 is true", sub_at="tests", stamp="WHY 128?", stamp_at="128")),
    R.Segment("demo", "Run it: 127 prints true. 128 prints false.",
              R.Code(BROKEN, file="CacheDemo.java", lang="java",
                     marks=[(2, "good", "true."), (4, "bad", "false.")], output=["true", "false"],
                     output_at="it", output_tone="bad",
                     title="run it in Java 17")),
    R.Segment("analogy", "Like a hotel that keeps small rooms ready. Ask twice, same room. Ask for 128, a new room each time.",
              R.Steps(["small rooms kept ready", "ask twice: same room", "128: a new room", "two different rooms"],
                      at=["small", "twice,", "128,", "each"], title="like a hotel", good=False)),
    R.Segment("how1", "Integer is an object. Double equals asks: same object? Not same value.",
              R.Flow(["Integer c", "==", "same object?"], at=[None, "Double", "same"],
                     title="== compares objects", note="not the value", note_at="Not")),
    R.Segment("how2", "Java caches Integers up to 127, so 128 makes two new objects: false.",
              R.Flow(["cache: -128 to 127", "128: not cached", "two new objects", "false"], at=["caches", "127,", "makes", "false."],
                     title="cache stops at 127", note="new object each time", note_at="two", bad_node=4, bad_label="false", bad_at="false.",
                     bad_strike=False)),
    R.Segment("fix", "The fix: dot equals compares values. Now 128 prints true.",
              R.Code(FIXED, file="CacheDemo.java", lang="java",
                     marks=[(2, "good", "compares")], output=["true"], output_at="Now", output_tone="good",
                     label="VALUES MATCH", label_at="prints", label_tone="good", title="the fix: .equals()")),
    R.Segment("summary", "Double equals checks the object. Dot equals checks the value.",
              R.Versus("==", ".equals()", a_sub="same object?", b_sub="same value?",
                       a_label="false at 128", b_label="true at 128", question="which compares values?",
                       a_at="checks", b_at="Dot", winner="b", winner_at="value.")),
    R.Segment("cta", "Send this to a Java dev. One word: equals, or double equals?",
              R.Cta("==: same object\n.equals(): same value", at="Java", sub="== or equals?", sub_at="word:")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #21", text_at="comparing",
                    sub="now you know", sub_at="equals?", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why 127 == 127 but 128 != 128 in Java (Interview Question #21)",
    seo_topic="java integer cache 127 128 == vs equals integer comparison autoboxing interview question",
    search_phrase="java integer",
    caption_line1="Java Integer cache: why 127 == 127 is true but 128 == 128 is false (Interview Question 21)\n"
                  "Okay, this one looks like a Java bug, but it isn't. == checks if two Integers are the same object, "
                  "and Java only reuses cached objects from -128 to 127. Compare values with .equals().",
    caption_cta="Send this to the Java dev who compares IDs with ==. One word: equals or ==?",
    caption_question="",
    alt_text="Split-screen quiz explainer for Interview Question 21, why 127 == 127 is true but 128 == 128 is false "
             "in Java. CacheDemo.java sets Integer a = 127, b = 127 and Integer c = 128, d = 128; Java 17 prints true "
             "for a == b and false for c == d. Like a hotel that keeps rooms -128 to 127 ready: ask for 127 twice and "
             "you get the same room, ask for 128 and a new room is built each time. == on Integer objects checks if "
             "they are the same object, not the same value, and Java caches Integer objects only from -128 to 127. "
             "The fix: c.equals(d) compares values and prints true.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "Java: 128 == 128 prints false" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "check passed for small IDs, failed at 128? -> real Java output true/false by ~6s -> hotel with "
                     "ready rooms -> == compares objects -> cache -128..127 -> .equals() compares values",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["JLS 17 §5.1.7 Boxing Conversion: if the value p being boxed is an int between -128 and 127 inclusive, "
             "and r1 and r2 are the results of any two boxing conversions of p, then r1 == r2 is always true. "
             "https://docs.oracle.com/javase/specs/jls/se17/html/jls-5.html#jls-5.1.7",
             "Java 17 API Integer.valueOf(int): 'This method will always cache values in the range -128 to 127, "
             "inclusive, and may cache other values outside of this range.' "
             "https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/Integer.html#valueOf(int)",
             "JLS 17 §15.21.3: == on reference types is true only if both refer to the same object (or both null). "
             "https://docs.oracle.com/javase/specs/jls/se17/html/jls-15.html#jls-15.21.3",
             "Note: the upper bound can be raised with -XX:AutoBoxCacheMax (HotSpot), so 128 == 128 is false with "
             "default JVM settings; the Reel says 'Java caches -128 to 127' (the guaranteed default).",
             "assets/run_demo.sh (Temurin 17.0.20.1, assets/CacheDemo.java): a == b -> true; c == d -> false; "
             "c.equals(d) -> true."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["bash", "assets/run_demo.sh"], expect=["true\nfalse\ntrue\n"],
                             source="assets/CacheDemo.java")],
    hashtags=["#programming", "#coder", "#softwaredeveloper", "#learntocode", "#100daysofcode"],
    cover_title="JAVA 128 == 128 FALSE",
    cover_kicker="",
    cover_topic_key="java",
    slot_note="2026-10-21 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
