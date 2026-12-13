#!/usr/bin/env python3
"""2026-10-18 10:00 PKT (INSTAGRAM ONLY): Interview Question #12 — Why setTimeout(0) doesn't run first (JS event loop).
Style CODE (v4 full-screen IDE): previous IG Reel was quiz (reel-http-404-410-400) and the previous Reel overall was
whiteboard (fb_14:00 git reset), so neither quiz nor whiteboard. Frame 0 = big title card that already shows the real
output (A D C B) -> today's "open on the output in the first second" Reel (CD C4 note).
    /workspace/.venv-ig/bin/python reels/reel-js-settimeout-zero-runs-last/build.py --style code --platform instagram [--plan]
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent
_H = json.loads((HERE / "out" / "hooks.json").read_text())       # growth.py hooks (5 scored variants, auto-pick)
_V = [v["text"] for v in _H["variants"]]
CHOSEN = _V.index(_H["picked"]["text"])
# CD REVISE 2026-10-18: spoken hook states the payoff (padded to the old 3.51 s clip, timing unchanged)
NEW_HOOK = "You think setTimeout zero runs first? It runs last."
HOOK = NEW_HOOK
LOOP = "Still think zero means first?"
TITLE_CARD = "setTimeout 0\nruns LAST"
CODE = [
    "const log = console.log;",
    "const p = Promise.resolve();",
    'log("A");',
    'setTimeout(() => log("B"), 0);',
    'p.then(() => log("C"));',
    'log("D");',
]

SEGMENTS = [
    # Spoken hook (auto-picked stakes_address, 17 words) spans hook + demo; output is on screen from frame 0 (sub).
    R.Segment("hook", NEW_HOOK,
              R.Big(TITLE_CARD, kicker="Interview Question #12", tone="alert",
                    sub="prints A D C B", stamp="LAST?!", stamp_at="first")),
    R.Segment("demo", "Most people say the timer. Do you know? It prints A, D, C, and B comes last.",
              R.Code(CODE, file="order.js", lang="js", marks=[(4, "bad", "timer"), (5, "good", "know"), (3, "good", "prints"), (6, "good", "comes")], output=["A", "D", "C", "B"], output_at="say",
                     label="B PRINTS LAST", label_at="comes", title="run it in Node")),
    R.Segment("analogy", "Think of one cashier. Promises get the express lane. Timers join the back of the line, even at zero.",
              R.Steps(["one cashier", "express lane: promises", "back of the line: timers", "0 ms = get in line"],
                      at=["cashier", "express", "Timers", "zero"], title="like one cashier", good=True)),
    R.Segment("how1", "JavaScript runs one task at a time. It finishes the current code first: A, then D.",
              R.Flow(["current code", "prints A", "prints D"], at=["task", "finishes", "D"],
                     title="first: finish this code", note="the timer just waits", note_at="current")),
    R.Segment("how2", "Next it empties the promise queue: C. Only then does the timer run: B.",
              R.Flow(["promise queue", "prints C", "timer queue", "prints B"], at=["empties", "C", "timer", "B"],
                     title="then promises, then timers", bad_node=3, bad_label="last", bad_at="run",
                     bad_strike=False)),
    R.Segment("fix", "The fix: zero means at least zero, not first. Need it sooner? Use queue Microtask.",
              R.Big("queueMicrotask()", kicker="The fix", text_at="least", stamp="BEFORE TIMERS",
                    stamp_at="Use", sub="at least 0 ms", sub_at="first", tone="good")),
    R.Segment("summary", "Timers wait their turn. Promises cut ahead, right after the current code.",
              R.Versus("setTimeout 0", "promise", a_sub="waits its turn", b_sub="runs right after",
                       a_label="later", b_label="sooner", question="who runs first?", a_at="wait",
                       b_at="Promises", winner="b", winner_at="current")),
    R.Segment("cta", "Save this before your next JavaScript interview. Quick test: what prints last, B or C?",
              R.Cta("B or C?", at="prints", sub="save it for your interview", sub_at="interview")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #12", text_at="zero",
                    sub="now you know", sub_at="first", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why setTimeout(0) doesn't run first (Interview Question #12)",
    seo_topic="javascript event loop settimeout 0 runs last promise microtask interview question",
    search_phrase="javascript event loop",
    caption_line1="JavaScript event loop: why setTimeout(0) doesn't run first (Interview Question 12)\n"
                  "You'd think a zero delay means right now, right? Your promise still beats it, every time.",
    caption_cta="Save this for your next JavaScript interview.",
    caption_question="",
    alt_text="Full-screen code editor explainer for Interview Question 12, why setTimeout with 0 ms does not run "
             "first. order.js logs A, schedules setTimeout B with 0 ms, queues a promise that logs C, then logs D. "
             "Node prints A, D, C, B. Like one cashier: promises get the express lane, timers join the back of the "
             "line even at zero. JavaScript finishes the current code, then empties the promise (microtask) queue, "
             "and only then runs the timer. The fix: 0 ms means at least 0 ms; use queueMicrotask if it must run "
             "before timers.",
    hook={"options": [
        {"formula": v["formula"], "spoken": (NEW_HOOK if i == CHOSEN else v["text"]), "score": v["score"],
         "screen": "setTimeout 0 runs LAST" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "what prints first with setTimeout 0? -> real output A D C B by ~5s -> cashier -> current code "
                     "-> promise queue -> timer queue -> queueMicrotask",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=["HTML Standard, timers: setTimeout queues a task after at least the timeout; a 0 ms timeout still waits "
             "for the current task and the microtask checkpoint. https://html.spec.whatwg.org/multipage/timers-and-user-prompts.html#timers",
             "MDN setTimeout, 'Delay restrictions' / zero delay: the callback runs after the current code and queued "
             "microtasks, not immediately. https://developer.mozilla.org/en-US/docs/Web/API/Window/setTimeout",
             "MDN 'Using microtasks in JavaScript with queueMicrotask()': microtasks (promise reactions, queueMicrotask) "
             "run before the next task such as a timer. https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/Microtask_guide",
             "assets/demo.js run with Node v20.19.2 prints A D C B; assets/fix.js prints sync, microtask, timer."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["node", "assets/demo.js"], expect=["A\nD\nC\nB\n"], source="assets/demo.js"),
                 R.CodeCheck(cmd=["node", "assets/fix.js"], expect=["sync\nmicrotask\ntimer\n"])],
    hashtags=["#programming", "#coder", "#learntocode", "#100daysofcode", "#computerscience"],
    cover_title="SETTIMEOUT 0 RUNS LAST",
    cover_kicker="",
    cover_topic_key="settimeout",
    slot_note="2026-10-18 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="code",
)

import v4.formats.ide as _IDE
_IDE.SHOW_GIT_JOKE = False          # CD REVISE: drop the stock git joke line on the CTA terminal
_orig_chunks = R.caption_chunks
def _chunks(words, n=3):            # CD REVISE: CTA subtitle reads "B or C?" (not "PRINTS LAST B")
    out = []
    for ch in _orig_chunks(words, n):
        txt = [w[2] for w in ch]
        if len(ch) == 3 and txt[1].endswith(",") and txt[2] == "B" and out is not None:
            out.append(ch[:2]); out.append([ch[2]])
        else:
            out.append(ch)
    merged = []
    for ch in out:
        if merged and len(merged[-1]) == 1 and merged[-1][0][2] == "B" and [w[2] for w in ch] == ["or", "C?"]:
            merged[-1] = merged[-1] + ch
        else:
            merged.append(ch)
    return merged
R.caption_chunks = _chunks

if __name__ == "__main__":
    R.main(SPEC)
