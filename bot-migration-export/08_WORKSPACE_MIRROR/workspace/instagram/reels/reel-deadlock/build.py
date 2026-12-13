#!/usr/bin/env python3
"""2026-10-14 10:30 PKT (FACEBOOK ONLY): Deadlock interview question. Style WHITEBOARD (doodle lock 2026-10-13 15:24).
Slot plan from calendar-v2-progress.json -> style_rotation.schedule['2026-10-14']['fb_10:30'] (interview-question format).
    /workspace/.venv-ig/bin/python reels/reel-deadlock/build.py --style whiteboard --platform facebook [--plan]
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

HOOK = ("Your interviewer asks: two threads, two locks, and the app freezes forever. "
        "How do you prevent deadlock?")
LOOP = "Same lock order every time. How would you answer?"

CARD_X = [
    "# crossed order",
    "t1 = Thread(target=worker, args=(X, Y))",
    "t2 = Thread(target=worker, args=(Y, X))",
]
CARD_S = [
    "# same order",
    "t1 = Thread(target=worker, args=(X, Y))",
    "t2 = Thread(target=worker, args=(X, Y))",
]

SEGMENTS = [
    # Spoken hook (18 words) spans the first 2 segments; on-screen hook uses different words.
    R.Segment("hook", "Your interviewer asks: two threads, two locks, and the app freezes forever.",
              R.Big("DEADLOCK?", kicker="Interview question", tone="info",
                    stamp="0 progress", stamp_at="freezes", sub="2 threads, 2 locks", sub_at="locks")),
    R.Segment("q", "How do you prevent deadlock?",
              R.Big("PREVENT\nIT?", kicker="The question", text_at="prevent",
                    sub="the deadlock interview question", sub_at="deadlock", tone="alert")),
    R.Segment("t1", "Thread one holds lock X, and waits for lock Y.",
              R.Flow(["THREAD 1", "HOLDS X", "WANTS Y"], at=[None, "holds", "waits"],
                     title="Thread 1")),
    R.Segment("t2", "Thread two holds lock Y, and waits for lock X.",
              R.Flow(["THREAD 2", "HOLDS Y", "WANTS X"], at=[None, "holds", "waits"],
                     title="Thread 2")),
    R.Segment("cycle", "Neither one lets go. That wait cycle is a deadlock.",
              R.Big("STUCK\nFOREVER", kicker="Wait cycle", text_at="lets",
                    stamp="DEADLOCK", stamp_at="deadlock", sub="zero CPU, zero progress", sub_at="cycle",
                    tone="alert")),
    R.Segment("wrong", "The common wrong answer: just wait longer, or add another lock.",
              R.Big("WAIT\nLONGER", kicker="Wrong answer", text_at="wrong",
                    stamp="WRONG", stamp_at="longer", sub="or add one more lock", sub_at="add", tone="alert")),
    R.Segment("why", "Waiting longer changes nothing. The cycle never breaks.",
              R.Flow(["X", "Y", "X"], at=[None, "changes", "cycle"], bad_node=1, bad_label="NO EXIT",
                     bad_at="never", title="Still a cycle")),
    R.Segment("right", "The right answer: one global lock order. Always X, then Y.",
              R.Big("SAME\nORDER", kicker="Right answer", text_at="global",
                    stamp="RIGHT", stamp_at="order", sub="always X, then Y", sub_at="Always", tone="good")),
    R.Segment("demo", "Run it in Python. Crossed order: still stuck after two seconds.",
              R.Code(CARD_X, file="demo.py", lang="python", focus=3, focus_at="Crossed",
                     marks=[(3, "bad", "stuck")],
                     output=["crossed: both stuck after 2s"], output_at="still",
                     label="STUCK", label_at="seconds", label_tone="bad", title="Crossed order")),
    R.Segment("demo2", "Give both threads the same order, and both finish.",
              R.Code(CARD_S, file="demo.py", lang="python", focus=3, focus_at="same",
                     marks=[(3, "good", "order")],
                     output=["same order: both done"], output_at="finish", title="Same order")),
    R.Segment("backup", "Can't fix the order? Acquire with a timeout, then back off and retry.",
              R.Steps(["acquire(timeout=1)", "fail: release, back off", "then retry"],
                      at=["timeout", "back", "retry"], title="Plan B", good=True)),
    R.Segment("recap", "Recap: crossed order freezes. One global order finishes.",
              R.Versus("CROSSED", "ONE ORDER", a_label="freezes", b_label="finishes", question="RECAP",
                       a_at="crossed", b_at="global")),
    R.Segment("cta", "Comment how you would answer it.",
              R.Cta("ONE ORDER.\nNO CYCLE.", sub="Your answer below", sub_at="answer")),
    R.Segment("loop", LOOP,
              R.Big("DEADLOCK?", kicker="Next interview", text_at="lock",
                    sub="2 threads, 2 locks", sub_at="every", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Deadlock interview question: two threads, two locks, forever",
    seo_topic="deadlock interview question threads locks lock ordering concurrency",
    search_phrase="deadlock interview question",
    caption_line1="deadlock interview question: two threads, two locks, forever",
    caption_cta="Comment below: how would you answer?",
    caption_question="",
    alt_text="Whiteboard doodle explainer of the deadlock interview question. Thread one holds lock X and waits "
             "for lock Y while thread two holds Y and waits for X, so both wait forever. Wrong answer in red: wait "
             "longer or add another lock. Right answer in green: always take locks in one global order, X then Y. "
             "A Python demo shows crossed order still stuck after 2 seconds and the same order finishing. Plan B: "
             "acquire with a timeout, release, back off and retry.",
    hook={"options": [
        {"formula": "interview question + cost", "spoken": HOOK, "screen": "DEADLOCK?", "score": 22},
        {"formula": "four conditions", "spoken": "Interview question for you: what four conditions cause a "
         "deadlock, and which one is easiest to break?", "screen": "4 CONDITIONS", "score": 18},
        {"formula": "spot the bug", "spoken": "Your interviewer asks why taking lock A then B in one place and B "
         "then A in another hangs the app. Spot the bug?", "screen": "SPOT THE BUG", "score": 19},
        {"formula": "how-to", "spoken": "Your interviewer asks how lock ordering stops a deadlock. "
         "What's your answer?", "screen": "WHY ORDER MATTERS", "score": 17},
        {"formula": "symptom", "spoken": "Interview question: your app shows zero CPU and zero progress. "
         "What is it waiting for?", "screen": "ZERO PROGRESS", "score": 18}],
        "chosen": 0, "reason": "calendar hook_chosen=1: concrete failure (app freezes forever) + open question; "
                               "keyword 'deadlock' spoken in segment 2 (~5 s)",
        "open_loop": "how to prevent? -> wait cycle -> wrong: wait longer -> right: one global lock order "
                     "(demo) -> plan B try-lock timeout",
        "loop_line": LOOP},
    topic_score={"B": 4, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["OSTEP (Arpaci-Dusseau), ch. 32 'Common Concurrency Problems': deadlock needs mutual exclusion, "
             "hold-and-wait, no preemption and circular wait; prevent circular wait with a total/partial lock "
             "ordering; trylock + release + retry breaks hold-and-wait/no-preemption (livelock caveat, add back-off). "
             "https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf",
             "Python docs threading.Lock.acquire(blocking=True, timeout=-1): returns False if the timeout expires. "
             "https://docs.python.org/3/library/threading.html#threading.Lock.acquire",
             "assets/demo.py run on build day (CPython 3.13.5): crossed order -> both threads alive after 2 s; "
             "same order -> both done; acquire(timeout=1) -> one gives up, no hang."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=[sys.executable, "assets/demo.py"],
                             expect=["crossed: both stuck after 2s", "same order: both done",
                                     "timeout: one gives up, no hang"],
                             source="assets/demo.py")],
    hashtags=["#coding", "#softwareengineer", "#computerscience", "#learntocode", "#programmer"],
    cover_title="BOTH WAITING",
    cover_kicker="",
    slot_note="2026-10-14 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
