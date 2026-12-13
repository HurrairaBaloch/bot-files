#!/usr/bin/env python3
"""2026-10-09 12:00 PKT (FACEBOOK ONLY): kill vs kill -9 (SIGTERM vs SIGKILL). Style WHITEBOARD.
Slot plan from calendar-v2-progress.json -> style_rotation.schedule['2026-10-09']['fb_12:00'].
Demo adapted from reels/_style_tests/quiz-kill-9/assets/demo.py (whiteboard visuals, not quiz-first).
    /workspace/.venv-ig/bin/python reels/reel-kill-vs-kill-9/build.py --style whiteboard --platform facebook [--plan]
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

HOOK = ("You reach for kill minus nine, and your app never gets a chance "
        "to clean up. What should you send first?")
LOOP = "Because next time, you'll reach for kill minus nine again."

CARD = [
    "def bye(sig, frame):",
    '    print("cleanup done")',
    "    sys.exit(0)",
    "signal(SIGTERM, bye)",
]

SEGMENTS = [
    # Spoken hook (21 words) spans first 3 segments.
    R.Segment("hook", "You reach for kill minus nine,",
              R.Big("ASK, OR\nFORCE?", kicker="LINUX SIGNALS", tone="info",
                    stamp="kill -9", stamp_at="nine")),
    R.Segment("cost", "and your app never gets a chance to clean up.",
              R.Big("NO\nCLEANUP", kicker="THE COST", text_at="never",
                    sub="half-written files stay", sub_at="clean", tone="alert")),
    R.Segment("q", "What should you send first?",
              R.Big("SEND\nWHAT?", kicker="THE QUESTION", tone="alert")),
    R.Segment("versus", "Two signals. Plain kill is SIGTERM. Kill minus nine is SIGKILL.",
              R.Versus("SIGTERM", "SIGKILL", a_label="kill", b_label="kill -9",
                       question="WHICH SIGNAL?", a_at="SIGTERM", b_at="SIGKILL")),
    R.Segment("term", "SIGTERM can be caught. Your handler runs and exits cleanly.",
              R.Big("CATCHABLE", kicker="SIGTERM = 15", text_at="caught",
                    sub="handler runs", sub_at="handler", tone="good")),
    R.Segment("kill9", "SIGKILL cannot be caught. The kernel stops the process now.",
              R.Big("UNCATCHABLE", kicker="SIGKILL = 9", text_at="cannot",
                    sub="no handler, no flush", sub_at="stops", tone="alert")),
    R.Segment("demo", "Run it. A Python handler on SIGTERM prints cleanup done.",
              R.Code(CARD, file="handler.py", lang="python", focus=4, focus_at="handler",
                     marks=[(1, "good", "prints")],
                     output=["kill    -> cleanup done"], output_at="cleanup", title="SIGTERM")),
    R.Segment("demo9", "Send kill minus nine instead, and you get no output.",
              R.Code(CARD, file="handler.py", lang="python", focus=4, focus_at="nine",
                     marks=[(4, "bad", "output")],
                     output=["kill -9 -> no output (exit -9)"], output_at="output",
                     label="NO CLEANUP", label_at="no", label_tone="bad", title="SIGKILL")),
    R.Segment("rule", "Send plain kill first. Wait a few seconds. Only then use kill minus nine.",
              R.Steps(["kill PID", "wait a few seconds", "kill -9 PID"],
                      at=["plain", "Wait", "then"], title="THE RULE")),
    R.Segment("docker", "Docker stop sends SIGTERM, then SIGKILL after ten seconds.",
              R.Flow(["SIGTERM", "wait 10s", "SIGKILL"], at=["sends", "ten", "SIGKILL"],
                     note="docker stop", note_at="stop", title="docker stop")),
    R.Segment("cta", "Save this for your next on-call shift.",
              R.Cta("ASK FIRST.\nFORCE LAST.", sub="Save for on-call", sub_at="on-call")),
    R.Segment("loop", LOOP,
              R.Big("ASK, OR\nFORCE?", kicker="NEXT TIME",
                    text_at="reach", sub="send kill first", sub_at="nine", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="kill vs kill -9: SIGTERM vs SIGKILL",
    seo_topic="kill vs kill -9 sigterm sigkill linux signals docker stop",
    search_phrase="kill vs kill -9",
    caption_line1="kill vs kill -9 in Linux: SIGTERM vs SIGKILL explained",
    caption_cta="Save this for your next on-call shift.",
    caption_question="",
    alt_text="Whiteboard explainer: kill sends SIGTERM (15), which a process can catch so a cleanup handler runs; "
             "kill -9 sends SIGKILL (9), which cannot be caught, blocked, or ignored. A Python demo prints "
             "'cleanup done' on SIGTERM and nothing on SIGKILL (exit -9). Rule: send kill first, wait, then "
             "kill -9. docker stop sends SIGTERM, then SIGKILL after 10 seconds.",
    hook={"options": [
        {"formula": "concrete mistake + question", "spoken": HOOK,
         "screen": "ASK, OR FORCE?", "score": 22},
        {"formula": "hang choice", "spoken": "Your process hangs. Do you send kill or kill "
         "minus nine? Only one lets it save its work.",
         "screen": "SAVE ITS WORK?", "score": 19},
        {"formula": "broken file", "spoken": "You force-killed your server and the "
         "half-written file stayed broken. Which signal should you have sent?",
         "screen": "FILE STAYED BROKEN", "score": 17},
        {"formula": "docker wait", "spoken": "Your docker stop takes ten seconds every time. "
         "What is it waiting for before it kills your app?",
         "screen": "WHY 10 SECONDS?", "score": 18},
        {"formula": "habit cost", "spoken": "You type kill minus nine out of habit. Here is "
         "what your app loses each time you do it.",
         "screen": "WHAT YOU LOSE", "score": 17}],
        "chosen": 0, "reason": "calendar hook_chosen=1: opens on reaching for kill -9 (concrete mistake)",
        "open_loop": "send first? -> SIGTERM (catchable); SIGKILL uncatchable; kill, wait, then -9; docker stop",
        "loop_line": LOOP},
    topic_score={"B": 4, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["man 7 signal: SIGTERM (15) can be caught; SIGKILL (9) cannot be caught, blocked or ignored. "
             "https://man7.org/linux/man-pages/man7/signal.7.html",
             "kill(1): default signal is TERM. https://man7.org/linux/man-pages/man1/kill.1.html",
             "Docker docs, docker container stop: SIGTERM then SIGKILL after grace period (default 10 s). "
             "https://docs.docker.com/reference/cli/docker/container/stop/",
             "assets/demo.py run on build day; SIGTERM -> cleanup done; SIGKILL -> no output (exit -9)."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=[sys.executable, "assets/demo.py"],
                             expect=["kill    -> cleanup done",
                                     "kill -9 -> no output (exit -9)"],
                             source="assets/demo.py")],
    hashtags=["#linux", "#linuxcommands", "#bash", "#sysadmin", "#devops"],
    cover_title="ASK BEFORE FORCING",
    cover_kicker="",
    slot_note="2026-10-09 12:00 PKT fb_12:00 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
