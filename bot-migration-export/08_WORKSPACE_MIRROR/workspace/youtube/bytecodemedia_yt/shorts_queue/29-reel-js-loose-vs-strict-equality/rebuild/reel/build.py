#!/usr/bin/env python3
"""2026-10-15 10:30 PKT (FACEBOOK ONLY): JS == vs === (Interview Question #6). Style QUIZ (v4 versus split-screen).
Clarity-first rewrite (LATEST OVERRIDE 2026-10-15 00:45): question, analogy, step by step, simple fix, recap; 35-55 s.
    /workspace/.venv-ig/bin/python reels/reel-js-loose-vs-strict-equality/build.py --style quiz --platform facebook [--plan]
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality/rebuild/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

HOOK = "Your JavaScript says the text zero equals the number zero. Why is that true, and is it safe?"
LOOP = "Now look at that text zero again."
CODE = ["console.log('0' == 0);", "console.log('' == 0);", "console.log('0' === 0);"]

SEGMENTS = [
    # Spoken hook (18 words) spans the first 2 segments.
    R.Segment("hook", "Your JavaScript says the text zero equals the number zero.",
              R.Big("'0' == 0\nTRUE?", kicker="Interview Question #6", tone="info",
                    sub="text vs number", sub_at="equals")),
    R.Segment("hook2", "Why is that true, and is it safe?",
              R.Big("SAFE OR\nBUG?", kicker="The question", text_at="true", tone="alert",
                    stamp="TRUE?!", stamp_at="safe")),
    R.Segment("q", "There are two ways to compare: double equals, and triple equals.",
              R.Versus("==", "===", a_sub="double equals", b_sub="triple equals", a_label="LOOSE",
                       b_label="STRICT", question="WHICH ONE?", a_at="double", b_at="triple")),
    R.Segment("analogy", "Picture two bouncers. One lets you in if you look close enough. The other checks your exact ID.",
              R.Steps(["two bouncers, one door", "== : close enough, come in", "=== : exact ID only"], at=["bouncers", "close", "exact"],
                      title="LIKE TWO BOUNCERS", good=True)),
    R.Segment("step1", "Double equals is the relaxed one. It turns the text zero into the number zero.",
              R.Flow(["'0' TEXT", "NUMBER 0"], at=["relaxed", "turns"], title="Step 1: convert", note="text becomes number", note_at="number")),
    R.Segment("step2", "Then it compares zero with zero, so it says true.",
              R.Flow(["0", "0", "TRUE"], at=[None, "zero", "true"], title="Step 2: compare")),
    R.Segment("bug", "That hidden change causes bugs. Even empty text equals zero.",
              R.Code(CODE, file="demo.js", lang="js", focus=2, focus_at="empty",
                     marks=[(2, "bad", "zero"), (3, "good", "even")],
                     output=["true", "true", "false"], output_at="bugs", title="Run it in Node")),
    R.Segment("fix", "The fix: use triple equals. It checks type and value, and never converts.",
              R.Big("USE ===", kicker="The fix", text_at="triple", stamp="SAFE", stamp_at="never",
                    sub="same type + same value", sub_at="type", tone="good")),
    R.Segment("recap", "Recap: double equals converts first. Triple equals compares exactly.",
              R.Versus("==", "===", a_sub="converts first", b_sub="compares exactly", a_label="RISKY",
                       b_label="SAFE", question="RECAP", a_at="double", b_at="triple",
                       winner="b", winner_at="exactly")),
    R.Segment("cta", "Send this to a friend learning JavaScript. One word: double or triple?",
              R.Cta("DOUBLE OR\nTRIPLE?", at="word", sub="send it to a friend", sub_at="friend")),
    R.Segment("loop", LOOP,
              R.Big("'0' == 0\nTRUE?", kicker="Interview Question #6", text_at="look",
                    sub="now you know", sub_at="zero", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="JavaScript == vs ===: why '0' == 0 is true",
    seo_topic="javascript == vs === loose vs strict equality type coercion interview question",
    search_phrase="javascript == vs ===",
    caption_line1="javascript == vs ===: why '0' == 0 is true (Interview Question 6)",
    caption_cta="Send this to a friend learning JavaScript.",
    caption_question="",
    alt_text="Split-screen quiz on JavaScript double equals versus triple equals. Like two bouncers: one lets you in if "
             "you look close enough, the other checks your exact ID. Double equals first turns the text '0' into "
             "the number 0, then compares, so '0' == 0 is true. A Node demo shows '' == 0 is also "
             "true, while '0' === 0 is false. The fix: use triple equals, which checks type and value without "
             "converting.",
    hook={"options": [
        {"formula": "surprise result", "spoken": HOOK, "screen": "'0' == 0 TRUE?", "score": 21},
        {"formula": "interview question", "spoken": "Your interviewer asks why '0' == 0 is true in JavaScript. "
         "What do you say?", "screen": "TEXT = NUMBER?", "score": 19},
        {"formula": "mistake", "spoken": "You use double equals in your if checks. Here's the bug it hides.",
         "screen": "HIDDEN BUG", "score": 17},
        {"formula": "contrast", "spoken": "You see two equals or three equals in JavaScript code. Does the third "
         "one really matter?", "screen": "2 OR 3?", "score": 16},
        {"formula": "stakes", "spoken": "Your form treats an empty box as zero, and the check passes. Which "
         "operator caused it?", "screen": "EMPTY = 0?", "score": 18}],
        "chosen": 0, "reason": "concrete surprising result a beginner can see on screen; keyword spoken in seg 2",
        "open_loop": "why true? -> bouncer analogy -> convert then compare -> more surprises -> use ===",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=["ECMAScript spec 7.2.14 IsLooselyEqual (string vs number -> ToNumber) and 7.2.15 IsStrictlyEqual "
             "(different types -> false). https://tc39.es/ecma262/",
             "MDN: Equality comparisons and sameness. "
             "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness",
             "assets/demo.js run on build day with Node.js v20.19.2: true, true, false."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["node", "assets/demo.js"], expect=["true\ntrue\nfalse"],
                             source="assets/demo.js")],
    hashtags=["#coding", "#webdeveloper", "#programming", "#learntocode", "#softwaredeveloper"],
    cover_title="SNEAKY CONVERSION",
    cover_kicker="",
    slot_note="2026-10-15 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
