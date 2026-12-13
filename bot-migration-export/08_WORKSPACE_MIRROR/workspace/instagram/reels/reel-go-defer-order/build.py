#!/usr/bin/env python3
"""2026-10-08 10:00 PKT (INSTAGRAM ONLY): Go `defer` order, guess the output. Style WHITEBOARD (pipeline/build_reel_v4.py --style whiteboard).
Slot plan copied from calendar-v2-progress.json -> style_rotation.schedule['2026-10-08']['ig_10:00'] (viral playbook 2026-10-06).
    /workspace/.venv-ig/bin/python reels/reel-go-defer-order/build.py --style whiteboard --platform instagram [--plan | --preview 0.5,1.0,12]
Code shown on screen lives in assets/main.go, which is run with /usr/bin/go on build day and its full output asserted (code_checks).
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

CARD1 = ["func main() {", "    defer fmt.Println(1)", "    defer fmt.Println(2)", "    defer fmt.Println(3)", "}"]
CARD2 = ["x := 1", "defer fmt.Println(\"x =\", x)", "x = 2", "fmt.Println(\"x is now\", x)"]

HOOK = ("You stack three defers in one Go function. Which prints first? "
        "Guess wrong, and your cleanup runs in an order you didn't plan.")
LOOP = "Last in, first out. Now picture those three defers again:"

SEGMENTS = [
    # Spoken hook (23 words) spans the first 3 segments so every beat changes the visual (<= 2.8 s).
    # On-screen hook (frame 0, text_at=None) uses DIFFERENT words: '1-2-3 OR 3-2-1?'
    R.Segment("hook", "You stack three defers in one Go function.",
              R.Big("1-2-3\nOR 3-2-1?", kicker="GO QUIZ", tone="info", stamp="defer x3", stamp_at="defers")),
    R.Segment("question", "Which prints first?",
              R.Code(CARD1, file="main.go", lang="go", title="GUESS THE OUTPUT", focus=2, focus_at="first")),
    R.Segment("cost", "Guess wrong, and your cleanup runs in an order you didn't plan.",
              R.Big("CLEANUP\nOUT OF ORDER", kicker="THE COST", text_at="cleanup", sub="wrong release order",
                    sub_at="order", tone="alert")),
    R.Segment("rule", "Here's the rule. Defer doesn't run the call right away.",
              R.Big("NOT NOW", kicker="DEFER", text_at="rule", sub="the call waits", sub_at="away", tone="info")),
    R.Segment("saved", "It saves the call, and runs it when the function returns.",
              R.Flow(["defer", "saved", "return"], at=[None, "call", "returns"], note="then it runs",
                     note_at="runs", title="WHEN?")),
    R.Segment("stack", "Each defer goes on a stack. One, then two, then three on top.",
              R.Steps(["push 1", "push 2", "push 3  (top)"], at=["One", "two", "three"], title="THE DEFER STACK")),
    R.Segment("answer", "So when main returns, Go pops from the top. Three, two, one.",
              R.Code(CARD1, file="main.go", lang="go", focus=4, focus_at="top", marks=[(4, "good", "pops")],
                     output=["3", "2", "1"], output_at="Three", title="RUN IT")),
    R.Segment("lifo", "Last in, first out, like a stack of plates.",
              R.Big("LIFO", kicker="LAST IN, FIRST OUT", text_at="first", sub="like plates", sub_at="plates",
                    tone="good")),
    R.Segment("why", "That's why you defer close right after open, and the release right after a lock.",
              R.Steps(["Open()  ->  defer Close()", "Lock()  ->  defer Unlock()"], at=["close", "release"],
                      title="PAIR THEM")),
    R.Segment("trap", "One more trap: arguments are evaluated at the defer line, not when it runs.",
              R.Big("ARGS: NOW\nCALL: LATER", kicker="TRAP 2", text_at="trap", sub="evaluated at defer",
                    sub_at="evaluated", stamp="NOT LATER", stamp_at="runs", tone="alert")),
    R.Segment("trapdemo", "X is one. You defer the print, then set x to two.",
              R.Code(CARD2, file="main.go", lang="go", focus=2, focus_at="defer", marks=[(3, "bad", "two")],
                     title="TRAP 2")),
    R.Segment("trapout", "The deferred print still shows x equals one.",
              R.Code(CARD2, file="main.go", lang="go", focus=2, focus_at="still",
                     output=["x is now 2", "x = 1"], output_at="shows", label="x = 1", label_at="equals",
                     label_tone="good")),
    # ONE spoken CTA, then the last line loops back into the hook.
    R.Segment("cta", "Save this for your next Go code review.",
              R.Cta("STACK. LIFO. ARGS NOW.", sub="Save for your review", sub_at="next")),
    R.Segment("loop", LOOP,
              R.Big("1-2-3\nOR 3-2-1?", kicker="ONE MORE TIME", sub="you know it now",
                    sub_at="picture", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Go defer order: guess the output",
    seo_topic="go defer order lifo golang deferred function arguments evaluated",
    search_phrase="Go defer order",
    caption_line1="Go defer order explained: guess the output of three deferred prints",
    caption_cta="Comment the order you guessed before the answer.",   # ONE CTA; @bytecodemedia appended as a mention
    caption_question="",
    alt_text="Whiteboard explainer: in Go, defer doesn't run a call right away; it saves it and runs it when the "
             "surrounding function returns. Deferred calls are stacked, so three defers printing 1, 2, 3 print 3, 2, 1 "
             "(last in, first out). That's why defer Close() after Open() and defer Unlock() after Lock() unwind in reverse. "
             "Trap: a deferred call's arguments are evaluated when the defer statement runs, so x := 1; "
             "defer fmt.Println(\"x =\", x); x = 2 prints x = 1.",
    hook={"options": [   # copied from calendar-v2-progress.json (hook_chosen = 1 -> index 0)
        {"formula": "guess the output + cost", "spoken": HOOK, "screen": "1-2-3 OR 3-2-1?", "score": 22},
        {"formula": "real code question", "spoken": "Your Go function opens a file and locks a mutex, then defers "
         "both. Which one runs first?", "screen": "CLOSE OR UNLOCK?", "score": 19},
        {"formula": "predict the output", "spoken": "You write defer in a loop three times. Can you predict the "
         "output before Go prints it?", "screen": "PREDICT IT", "score": 17},
        {"formula": "interview question", "spoken": "Interview question for you: three defers, one function. What "
         "order do they print, and why?", "screen": "3 DEFERS. WHAT ORDER?", "score": 18},
        {"formula": "variable trap", "spoken": "You defer a print with a variable, then change the variable. "
         "Which value does Go print?", "screen": "OLD OR NEW VALUE?", "score": 18}],
        "chosen": 0, "reason": "calendar hook_chosen=1: names the cost (cleanup in the wrong order), opens 'which "
                               "prints first?'; on-screen hook uses other words",
        "open_loop": "which first? -> deferred calls are stacked, LIFO: 3, 2, 1; args evaluated at defer time",
        "loop_line": LOOP},
    topic_score={"B": 4, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["The Go Programming Language Specification, Defer statements: deferred functions are invoked "
             "immediately before the surrounding function returns, in the reverse order they were deferred; the "
             "function value and parameters are evaluated as usual and saved anew when the defer statement executes. "
             "https://go.dev/ref/spec#Defer_statements",
             "Effective Go, Defer: 'The arguments to the deferred function ... are evaluated when the defer executes, "
             "not when the call executes' and 'Deferred functions are executed in LIFO order'. "
             "https://go.dev/doc/effective_go#defer",
             "assets/main.go run with /usr/bin/go (go1.24.4) on build day; full output asserted (out/code_check.txt)."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["/usr/bin/go", "run", "assets/main.go"],
                             expect=["x is now 2\nx = 1\n3\n2\n1\n"],
                             source="assets/main.go")],
    hashtags=["#golang", "#go", "#gopher", "#golangdeveloper", "#backend"],
    cover_title="WHO RUNS FIRST?",   # <= 3 words, none of them in the caption
    cover_kicker="",
    slot_note="2026-10-08 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
