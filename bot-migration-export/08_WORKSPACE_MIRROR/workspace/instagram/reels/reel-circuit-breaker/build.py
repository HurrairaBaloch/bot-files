#!/usr/bin/env python3
"""2026-10-14 10:00 PKT (INSTAGRAM ONLY): Circuit breaker interview question. Style WHITEBOARD (doodle lock 2026-10-13 15:24).
Slot plan from calendar-v2-progress.json -> style_rotation.schedule['2026-10-14']['ig_10:00'] (interview-question format).
    /workspace/.venv-ig/bin/python reels/reel-circuit-breaker/build.py --style whiteboard --platform instagram [--plan]
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

HOOK = ("Your interviewer asks: one slow dependency freezes every caller. "
        "How do you stop the cascade?")
LOOP = "Timeout, trip, wait, probe, recover. How would you answer?"

SEGMENTS = [
    # Spoken hook (15 words) spans the first 2 segments; on-screen hook uses different words.
    R.Segment("hook", "Your interviewer asks: one slow dependency freezes every caller.",
              R.Big("CIRCUIT\nBREAKER?", kicker="Interview question", tone="info",
                    stamp="1 slow call", stamp_at="slow", sub="every caller stuck", sub_at="freezes")),
    R.Segment("q", "How do you stop the cascade?",
              R.Big("STOP THE\nSPREAD?", kicker="The question", text_at="stop",
                    sub="before it takes everything down", sub_at="cascade", tone="alert")),
    R.Segment("kw", "That's the classic circuit breaker interview question.",
              R.Versus("RETRY", "TRIP", a_label="wrong", b_label="right", question="WHICH ONE?",
                       a_at="classic", b_at="breaker")),
    R.Segment("wrong", "The common wrong answer: just keep retrying the slow service.",
              R.Big("KEEP\nRETRYING", kicker="Wrong answer", text_at="keep",
                    stamp="WRONG", stamp_at="retrying", sub="more load on a sick service", sub_at="slow",
                    tone="alert")),
    R.Segment("pile", "Each call holds a thread, waiting on a timeout.",
              R.Flow(["CALLER", "SLOW SERVICE", "THREAD STUCK"], at=[None, "holds", "waiting"],
                     bad_node=1, bad_label="TIMEOUT", bad_at="timeout", title="Threads pile up")),
    R.Segment("cascade", "The caller runs out of threads, and its own callers fail too.",
              R.Flow(["USERS", "YOUR API", "CALLER"], at=[None, "runs", "callers"],
                     bad_node=1, bad_label="OUT OF THREADS", bad_at="threads", burst_at="out",
                     title="The cascade")),
    R.Segment("right", "The right answer: wrap the call in a circuit breaker.",
              R.Big("CIRCUIT\nBREAKER", kicker="Right answer", text_at="wrap",
                    sub="fail fast, stay alive", sub_at="breaker", stamp="RIGHT", stamp_at="circuit",
                    tone="good")),
    R.Segment("closed", "In the closed state, calls flow through and the breaker counts failures.",
              R.Big("CLOSED", kicker="State 1 of 3", text_at="closed",
                    sub="counting failures", sub_at="counts", tone="good")),
    R.Segment("open", "Too many failures, and it trips open. Calls fail fast with a fallback.",
              R.Flow(["CALLER", "BREAKER", "FALLBACK"], at=[None, "trips", "fallback"], good=True,
                     gate="OPEN", gate_at="open", note="no waiting", note_at="fast", title="Open")),
    R.Segment("half", "After a cool-down, it goes half-open and lets one trial call through.",
              R.Flow(["BREAKER", "TRIAL CALL", "SERVICE"], at=[None, "half-open", "trial"], good=True,
                     note="just one probe", note_at="through", title="Half-open")),
    R.Segment("recover", "If the trial fails, it opens again. If it works, it closes.",
              R.Versus("OPEN", "CLOSED", a_label="fails", b_label="works", question="AFTER THE PROBE",
                       a_at="opens", b_at="closes")),
    R.Segment("recap", "Recap: retries pile up. A breaker fails fast, then probes.",
              R.Steps(["retry = pile-up", "breaker = fail fast", "probe, then recover"],
                      at=["pile", "fails", "probes"], title="Recap", good=True)),
    R.Segment("cta", "Comment how you would answer it.",
              R.Cta("FAIL FAST.\nRECOVER.", sub="Your answer below", sub_at="answer")),
    R.Segment("loop", LOOP,
              R.Big("CIRCUIT\nBREAKER?", kicker="Next interview", text_at="trip",
                    sub="one slow call, every caller", sub_at="probe", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Circuit breaker interview question: stop cascading failures",
    seo_topic="circuit breaker pattern interview question cascading failures system design",
    search_phrase="circuit breaker interview question",
    caption_line1="circuit breaker interview question: how do you stop cascading failures",
    caption_cta="Comment below: how would you answer?",
    caption_question="",
    alt_text="Whiteboard doodle explainer of the circuit breaker interview question. Wrong answer in red: keep "
             "retrying a slow service, so every call holds a thread while waiting for a timeout, the caller runs "
             "out of threads and the failure cascades to its callers. Right answer in green: wrap the call in a "
             "circuit breaker with three states. Closed counts failures, open fails fast with a fallback, and "
             "after a cool-down half-open lets one trial call through: success closes it, failure opens it again.",
    hook={"options": [
        {"formula": "interview question + cost", "spoken": HOOK, "screen": "CIRCUIT BREAKER?", "score": 22},
        {"formula": "definition question", "spoken": "Interview question for you: what is a circuit breaker, "
         "and when does it open?", "screen": "WHEN DOES IT OPEN?", "score": 18},
        {"formula": "myth / mistake", "spoken": "Your interviewer asks why retries on a failing service make the "
         "outage worse. What should you do instead?", "screen": "RETRIES MAKE IT WORSE", "score": 20},
        {"formula": "fail fast", "spoken": "Your interviewer asks how you fail fast when a dependency is down. "
         "What's your answer?", "screen": "FAIL FAST HOW?", "score": 18},
        {"formula": "three states", "spoken": "Interview question: name the three circuit-breaker states and "
         "what each one does.", "screen": "3 STATES", "score": 16}],
        "chosen": 0, "reason": "calendar hook_chosen=1: concrete failure (one slow dependency freezes every caller) "
                               "+ open question; keyword spoken in segment 3 (~5 s)",
        "open_loop": "how to stop the cascade? -> wrong: keep retrying (threads pile up) -> right: breaker "
                     "closed/open/half-open",
        "loop_line": LOOP},
    topic_score={"B": 4, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["Martin Fowler, 'CircuitBreaker' (2014): wrap a protected call; after failures reach a threshold "
             "the breaker trips and further calls return an error without making the call; after a suitable "
             "interval a trial call (half-open) resets it on success. Unresponsive suppliers can exhaust critical "
             "resources and cause cascading failures. https://martinfowler.com/bliki/CircuitBreaker.html",
             "Microsoft Azure Architecture Center, 'Circuit Breaker pattern': Closed (failure counter), Open "
             "(requests fail immediately, timeout timer), Half-Open (limited trial requests; success -> Closed, "
             "failure -> Open). https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker",
             "No code shown on screen."],
    topic_type="backend",
    hashtags=["#softwareengineer", "#computerscience", "#technology", "#100daysofcode", "#coding"],
    cover_title="TRIP THE SWITCH",
    cover_kicker="",
    slot_note="2026-10-14 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
