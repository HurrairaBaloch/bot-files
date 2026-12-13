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

HOOK = "You take two locks in crossed order, and your app freezes forever."
LOOP = "One word in the comments: order, or timeout? Because crossed locks freeze your app forever."

SEGMENTS = [
    R.Segment("hook", HOOK,
              R.Big("Crossed locks\nfrozen app", kicker="Interview Question #4", tone="alert", sub="2 threads, 2 locks", sub_at="crossed",
                    stamp="DEADLOCK", stamp_at="freezes")),
    R.Segment("cycle", "Thread one holds X, wants Y. Thread two holds Y, wants X.",
              R.Flow(["T1 HOLDS X", "WANTS Y", "T2 HOLDS Y", "WANTS X"], at=[None, "wants", "two", "holds"], title="Wait cycle")),
    R.Segment("cyc2", "Neither lets go.", R.Big("Stuck", kicker="Wait cycle", stamp="DEADLOCK", stamp_at="lets", tone="alert")),
    R.Segment("wrong", "Wrong answer: just wait longer. The cycle never breaks.",
              R.Big("Wait\nlonger", kicker="Wrong answer", text_at="wait",
                    stamp="WRONG", stamp_at="longer", tone="alert")),
    R.Segment("right", "Right answer: one global lock order. Always X, then Y.",
              R.Big("One lock\norder", kicker="Right answer", text_at="global",
                    stamp="FIXED", stamp_at="always", tone="good")),
    R.Segment("cta", "Send this to a friend with an interview this week.",
              R.Cta("Send to\na friend", sub="interview this week?", sub_at="interview")),
    R.Segment("loop", LOOP,
              R.Big("Order or\ntimeout?", kicker="One word below", text_at="order",
                    sub="crossed locks = frozen app", sub_at="crossed", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Interview Question #4: deadlock",
    seo_topic="deadlock interview question threads locks lock ordering concurrency",
    search_phrase="deadlock interview question",
    caption_line1="Deadlock interview question (Interview Question 4): crossed locks freeze your app.",
    caption_cta="Send this to a friend with an interview this week. One word below: order or timeout?",
    caption_question="",
    alt_text="Whiteboard doodle explainer of the deadlock interview question. Thread one holds lock X and waits "
             "for lock Y while thread two holds Y and waits for X, so both wait forever. Wrong answer in red: wait "
             "longer or add another lock. Right answer in green: always take locks in one global order, X then Y. "
             "Ends asking: order or timeout?",
    hook={"options": [
        {"formula": "bug-first", "spoken": HOOK, "screen": "Crossed locks, frozen app", "score": 22},
        {"formula": "four conditions", "spoken": "Interview question for you: what four conditions cause a "
         "deadlock, and which one is easiest to break?", "screen": "4 CONDITIONS", "score": 18},
        {"formula": "spot the bug", "spoken": "Your interviewer asks why taking lock A then B in one place and B "
         "then A in another hangs the app. Spot the bug?", "screen": "SPOT THE BUG", "score": 19},
        {"formula": "how-to", "spoken": "Your interviewer asks how lock ordering stops a deadlock. "
         "What's your answer?", "screen": "WHY ORDER MATTERS", "score": 17},
        {"formula": "symptom", "spoken": "Interview question: your app shows zero CPU and zero progress. "
         "What is it waiting for?", "screen": "ZERO PROGRESS", "score": 18}],
        "chosen": 0, "_short_ab": "30s A/B variant", "reason": "calendar hook_chosen=1: concrete failure (app freezes forever) + open question; "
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
    cover_title="FROZEN APP",
    cover_kicker="",
    slot_note="2026-10-14 10:30 PKT fb_10:30 — FACEBOOK ONLY (30s A/B variant, prebuilt)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
