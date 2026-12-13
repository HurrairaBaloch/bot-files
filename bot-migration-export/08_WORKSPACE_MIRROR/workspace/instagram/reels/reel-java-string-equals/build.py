#!/usr/bin/env python3
"""2026-10-16 10:30 PKT (FACEBOOK ONLY): Interview Question #8 — Java == vs .equals() on Strings.
Clarity-first whiteboard (35-55s): question, analogy, step-by-step, fix, recap.
    /workspace/.venv-ig/bin/python reels/reel-java-string-equals/build.py --style whiteboard --platform facebook [--plan]
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

HOOK = ("Your Java says two strings with the same text are not equal. "
        "Why does double equals lie?")
LOOP = "Look at those two equal strings again."
CODE = [
    'String a = new String("hi");',
    'String b = new String("hi");',
    "System.out.println(a == b);      // false",
    "System.out.println(a.equals(b)); // true",
]

SEGMENTS = [
    R.Segment("hook", "Your Java says two strings with the same text are not equal.",
              R.Big("== says equal\nstrings differ", kicker="Interview Question #8", tone="info",
                    stamp="FALSE?!", stamp_at="strings", sub="same letters, different answer", sub_at="same")),
    R.Segment("hook2", "Why does double equals lie?",
              R.Big("SAME TEXT.\nFALSE?", kicker="The question", text_at="double", tone="alert",
                    sub="what is it checking?", sub_at="lie")),
    R.Segment("kw", "This is the classic Java string comparison interview question.",
              R.Versus("==", ".equals()", a_label="identity", b_label="content", question="WHICH ONE?",
                       a_at="Java", b_at="comparison")),
    R.Segment("analogy", "Picture two books with the same story. Same words, different copies on the shelf.",
              R.Steps(["two books, same story", "== : same copy?", ".equals : same words?"],
                      at=["books", "copies", "words"], title="LIKE TWO BOOKS", good=True)),
    R.Segment("step1", "Step one: new String creates a brand new object in memory for each call.",
              R.Flow(["new String", "OBJECT A", "OBJECT B"], at=["new", "brand", "each"],
                     title="Step 1: two objects", note="two copies", note_at="memory")),
    R.Segment("step2", "Step two: double equals asks are these the same object, so it prints false.",
              R.Versus("OBJECT A", "OBJECT B", a_label="a", b_label="b", question="a == b ?",
                       a_at="double", b_at="object")),
    R.Segment("demo", "Run it. Double equals is false. Equals checks the text and prints true.",
              R.Code(CODE, file="EqDemo.java", lang="java", focus=3, focus_at="Double",
                     marks=[(3, "bad", "false"), (4, "good", "Equals"), (4, "good", "text")],
                     output=["false", "true"], output_at="prints",
                     label="TRUE", label_at="true", label_tone="good",
                     title="Run it in Java")),
    R.Segment("fix", "The fix: use equals to compare the text inside the string.",
              R.Big("USE\n.equals()", kicker="The fix", text_at="equals", stamp="SAFE", stamp_at="text",
                    sub="compare the letters", sub_at="inside", tone="good")),
    R.Segment("recap", "Recap: double equals is identity. Equals checks the content.",
              R.Versus("==", ".equals()", a_sub="same object?", b_sub="same text?",
                       a_label="IDENTITY", b_label="CONTENT", question="RECAP",
                       a_at="double", b_at="Equals", winner="b", winner_at="content")),
    R.Segment("cta", "Send this to a friend learning Java. One word: identity or content?",
              R.Cta("IDENTITY OR\nCONTENT?", at="identity", sub="send it to a friend", sub_at="learning")),
    R.Segment("loop", LOOP,
              R.Big("== says equal\nstrings differ", kicker="Interview Question #8", text_at="equal",
                    sub="now you know why", sub_at="strings", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Java == vs .equals() on Strings (Interview Question #8)",
    seo_topic="java == vs equals string comparison identity vs content interview question",
    search_phrase="java string comparison",
    caption_line1="java string comparison: == vs equals on Strings (Interview Question 8)",
    caption_cta="Send this to a friend learning Java.",
    caption_question="",
    alt_text="Whiteboard doodle of Java == versus .equals() on Strings. Interview Question 8. Double equals "
             "checks object identity, so two new String objects with the same text print false. Analogy: two "
             "books with the same story are different copies. The fix is .equals(), which compares the text "
             "inside. A Java demo prints false then true.",
    hook={"options": [
        {"formula": "surprise result", "spoken": HOOK, "screen": "== says equal strings differ", "score": 22},
        {"formula": "interview question", "spoken": "Your interviewer asks when Java double equals differs from "
         "equals on Strings. What do you say?", "screen": "== OR EQUALS?", "score": 19},
        {"formula": "mistake", "spoken": "You compare Strings with double equals in an if check. Here's the bug "
         "it hides.", "screen": "HIDDEN BUG", "score": 17},
        {"formula": "open loop", "spoken": "Your Java prints false for two strings that look identical. Which "
         "operator should you have used?", "screen": "WHICH OPERATOR?", "score": 18},
        {"formula": "stakes", "spoken": "Your login check fails even when the password text matches. Which "
         "comparison caused it?", "screen": "LOGIN FAILS?", "score": 18}],
        "chosen": 0, "reason": "calendar first_frame '== says equal strings differ'; concrete false-on-equal-text "
                               "bug; keyword spoken in seg 3",
        "open_loop": "why false? -> two-books analogy -> new String = new object -> == identity -> .equals content",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=["Java Language Spec: == on reference types compares object identity; String.equals compares "
             "character content. https://docs.oracle.com/javase/specs/jls/se17/html/jls-15.html#jls-15.21.3",
             "Oracle Java Tutorials, Comparing Strings: use equals, not ==. "
             "https://docs.oracle.com/javase/tutorial/java/data/comparingstrings.html",
             "assets/EqDemo.java run via assets/run_demo.sh (Temurin 17): false then true."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["bash", "assets/run_demo.sh"],
                             expect=["false\ntrue"],
                             source="assets/EqDemo.java")],
    hashtags=["#softwaredeveloper", "#developer", "#learntocode", "#codinglife", "#tech"],
    cover_title="SAME TEXT?",
    cover_kicker="",
    cover_topic_key="java",
    slot_note="2026-10-16 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
