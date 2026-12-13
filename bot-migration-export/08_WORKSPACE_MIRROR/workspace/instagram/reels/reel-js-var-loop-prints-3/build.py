#!/usr/bin/env python3
"""2026-10-20 14:00 PKT (FACEBOOK ONLY): Interview Question #20 — Why your for-loop with var prints the wrong value.
Style WHITEBOARD (v4 doodle/grid): differs from same-day fb_10:30 quiz (previous FB Reel) and the previous Reel overall
is quiz, so no whiteboard twice in a row; the day's 3 Reels are code / quiz / whiteboard. Topic pulled from calendar
2026-10-21 fb_14:00 (10-20 fb_14:00 PRIMARY KEY vs UNIQUE already used 10-19). Real output 3 3 3 on screen by ~6s.
    /workspace/.venv-ig/bin/python reels/reel-js-var-loop-prints-3/build.py --style whiteboard --platform facebook [--plan]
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
LOOP = "Still writing var in your loops?"
TITLE_CARD = "JS var loop\nprints 3,3,3"
BROKEN = [l for l in (HERE / "assets" / "demo.js").read_text().splitlines() if l.strip()]
FIXED = [l for l in (HERE / "assets" / "fix.js").read_text().splitlines() if l.strip()]

SEGMENTS = [
    # Spoken hook (auto-picked negative_contrast) fully inside segment 1; segment 2 opens on the proof.
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="Interview Question #20", tone="alert",
                    sub="not 0, 1, 2", sub_at="yet", stamp="WRONG i", stamp_at="Why")),
    R.Segment("demo", "Run it in Node: 3, 3, 3. All three timers read the same i.",
              R.Code(BROKEN, file="loop.js", lang="js", marks=[(2, "bad", "3."), (3, "bad", "same")],
                     output=["3", "3", "3"], output_at="Node", output_tone="bad",
                     label="NOT 0, 1, 2", label_at="All", title="real Node output")),
    R.Segment("analogy", "Like one whiteboard everyone reads later. You write 0, then 1, then 2. They look at the end and see 3.",
              R.Steps(["one shared whiteboard", "write 0, 1, 2", "loop ends at 3", "everyone reads 3"],
                      at=["whiteboard", "write", "look", "see"], title="like one shared whiteboard", good=False)),
    R.Segment("how1", "Var makes one i for the whole function. The loop keeps changing that same i.",
              R.Flow(["var i", "one shared i", "0, 1, 2, 3"], at=[None, "whole", "changing"],
                     title="var: one i for everything", note="not one per pass", note_at="same")),
    R.Segment("how2", "The timers only run after the loop ends. By then, i is 3, so every timer prints 3.",
              R.Flow(["loop ends", "i is 3", "timers run", "3, 3, 3"], at=["ends", "then", "timer", "prints"],
                     title="timers run after the loop", bad_node=4, bad_label="3, 3, 3", bad_at="prints",
                     bad_strike=False)),
    R.Segment("fix", "The fix: use let. Let makes a fresh i for each pass, so you get 0, 1, 2.",
              R.Code(FIXED, file="loop.js", lang="js", marks=[(2, "good", "fresh")],
                     output=["0", "1", "2"], output_at="get", output_tone="good",
                     label="0, 1, 2", label_at="pass", label_tone="good", title="the fix: let")),
    R.Segment("summary", "Var shares one i. Let gives every pass its own.",
              R.Versus("var", "let", a_sub="one i for the loop", b_sub="a new i each pass",
                       a_label="3, 3, 3", b_label="0, 1, 2", question="which keeps each value?",
                       a_at="shares", b_at="Let", winner="b", winner_at="own")),
    R.Segment("cta", "Share this with the dev still writing var. One word: var, or let?",
              R.Cta("var: 3 3 3\nlet: 0 1 2", at="with", sub="var or let?", sub_at="word:")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #20", text_at="writing",
                    sub="now you know", sub_at="loops", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why your for-loop with var prints the wrong value (Interview Question #20)",
    seo_topic="let vs var javascript for loop var prints 3 3 3 settimeout closure block scope interview question",
    search_phrase="let vs var javascript",
    caption_line1="let vs var JavaScript: why your for loop prints 3, 3, 3 instead of 0, 1, 2 (Interview Question 20)\n"
                  "var gives the whole loop one shared i, and the timers read it after the loop ends. let makes a new i every pass.",
    caption_cta="Comment below: which one prints 0, 1, 2, var or let?",
    caption_question="",
    alt_text="Whiteboard doodle explainer for Interview Question 20, why a JavaScript for loop with var prints the wrong "
             "value. loop.js runs for (var i = 0; i < 3; i++) with setTimeout(() => log(i)), where log is console.log; Node prints 3, "
             "3, 3. Like one shared whiteboard that everyone reads later: you write 0, 1, 2, but they look at the end "
             "and see 3. var makes one i for the whole function and the loop keeps changing it; the timers only run "
             "after the loop ends, when i is 3. The fix: use let, which makes a fresh i for each pass, so Node prints "
             "0, 1, 2.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "JS var loop prints 3,3,3" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "loop prints 3, 3, 3? -> real Node output by ~6s -> one shared whiteboard -> var = one i -> timers "
                     "run after the loop (i is 3) -> let makes a fresh i per pass",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["MDN var: 'var declarations ... are scoped to the function body' (not the block). "
             "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var",
             "MDN for statement, 'Lexical declarations in the initialization block': with let, each iteration gets a "
             "new copy of the variable, so closures created in the loop capture different values; with var they all "
             "share one binding and see its final value. https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for",
             "MDN setTimeout: the callback runs after the currently executing code (the loop) has finished, even with "
             "a 0 ms delay. https://developer.mozilla.org/en-US/docs/Web/API/Window/setTimeout",
             "assets/run_demo.js (Node v20.19.2): demo.js (var) -> 3 3 3; fix.js (let) -> 0 1 2."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["node", "assets/run_demo.js"],
                             expect=["-- var (broken):\n3\n3\n3\n-- let (fixed):\n0\n1\n2\n"], source="assets/shown.js")],
    hashtags=["#webdeveloper", "#coder", "#100daysofcode", "#technology", "#softwareengineer"],
    cover_title="JS VAR LOOP BUG",
    cover_kicker="",
    cover_topic_key="loop",
    slot_note="2026-10-20 14:00 PKT fb_14:00 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
