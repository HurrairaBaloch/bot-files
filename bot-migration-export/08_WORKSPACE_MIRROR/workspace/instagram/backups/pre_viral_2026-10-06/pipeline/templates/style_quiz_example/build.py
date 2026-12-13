#!/usr/bin/env python3
"""TEMPLATE (copied from reels/_style_tests, 2026-10-06). Copy to reels/<slug>/build.py and replace topic, segments, slot, platform, caption, hashtags. Originally a STYLE TEST: BOLD SPLIT-SCREEN QUIZ style + Kokoro af_heart. Topic: kill vs kill -9.
    /workspace/.venv-ig/bin/python reels/_style_tests/quiz-kill-9/build.py --style quiz --platform facebook --sample
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    R.Segment("hook", "Kill, or kill minus nine? Only one lets your app clean up.",
              R.Big("kill OR\nkill -9?", kicker="LINUX INTERVIEW QUESTION", sub="ONLY ONE CLEANS UP",
                    sub_at="one")),
    R.Segment("options", "Option A: plain kill. Option B: kill minus nine.",
              R.Versus("kill", "kill -9", a_sub="SIGTERM (15)", b_sub="SIGKILL (9)", a_label="OPTION",
                       b_label="OPTION", question="WHO CLEANS UP?", a_at="plain", b_at="B")),
    R.Segment("answer", "Answer: A. Sig term can be caught, so your handler runs and prints cleanup done. "
                        "Sig kill can't be caught at all.",
              R.Code(['def bye(sig, frame):', '    print("cleanup done")', '    sys.exit(0)',
                      'signal(SIGTERM, bye)'],
                     file="handler.py", lang="python", focus=4, focus_at="caught", marks=[(1, "good", "handler")],
                     output=["kill    -> cleanup done", "kill -9 -> no output (exit -9)"], output_at="prints",
                     label="SIGKILL: NO CLEANUP", label_at="can't", label_tone="bad")),
    R.Segment("rule", "So the rule. Send kill first, wait a few seconds, and only then use kill minus nine.",
              R.Steps(["kill PID", "wait a few seconds", "kill -9 PID"], at=["Send", "wait", "then"],
                      title="THE RULE")),
    R.Segment("docker", "Docker does the same. Docker stop sends sig term, then sig kill after ten seconds.",
              R.Big("docker stop", kicker="THE TELL", text_at=("Docker", 1), sub="SIGTERM, 10s, SIGKILL",
                    sub_at="sends", stamp="DEFAULT 10s", stamp_at="ten")),
    R.Segment("cta", "Kill asks, kill minus nine forces. Send this to your dev.",
              R.Cta("kill = ASK\nkill -9 = FORCE", sub="Send this to your dev", at=("kill", 1), sub_at="Send")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="kill vs kill -9: SIGTERM vs SIGKILL",
    seo_topic="kill vs kill -9 sigterm sigkill linux signals",
    caption_line1="kill vs kill -9 explained: SIGTERM lets your app clean up, SIGKILL doesn't",
    caption_cta="Send this to your dev and follow @bytecodemedia for daily dev tips.",
    caption_question="Be honest: do you reach for kill -9 first?",
    alt_text="Split-screen quiz: kill sends SIGTERM (15), which a process can catch to clean up; kill -9 sends SIGKILL "
             "(9), which can't be caught. A Python demo shows the SIGTERM handler printing 'cleanup done' while "
             "SIGKILL prints nothing. docker stop sends SIGTERM, then SIGKILL after 10 seconds.",
    hook={"options": [
        {"formula": "interview question / quiz", "spoken": "Kill, or kill minus nine? Only one lets your app clean up.",
         "screen": "kill OR kill -9?", "score": 19},
        {"formula": "you're doing it wrong", "spoken": "Stop using kill minus nine.", "screen": "STOP USING kill -9",
         "score": 18},
        {"formula": "relatable pain", "spoken": "You killed the process and lost the data. Here's why.",
         "screen": "KILLED. DATA LOST.", "score": 15}],
        "chosen": 0, "reason": "A/B quiz in the first second, both options on frame 0",
        "open_loop": "which one? -> A (SIGTERM is catchable, handler runs); docker stop tell"},
    topic_score={"B": 4, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["man 7 signal: SIGTERM (15) default action terminate, can be caught; SIGKILL (9) cannot be caught, "
             "blocked or ignored. https://man7.org/linux/man-pages/man7/signal.7.html",
             "kill(1): default signal is TERM. https://man7.org/linux/man-pages/man1/kill.1.html",
             "Docker docs, docker container stop: main process receives SIGTERM, then SIGKILL after a grace period "
             "(default 10 s for Linux containers). https://docs.docker.com/reference/cli/docker/container/stop/"],
    topic_type="vs",
    code_checks=[R.CodeCheck(cmd=[sys.executable, "assets/demo.py"],
                             expect=["kill    -> cleanup done", "kill -9 -> no output (exit -9)"],
                             source="assets/demo.py")],
    hashtags=["#linux", "#linuxcommands", "#bash", "#sysadmin", "#devops"],
    cover_title="kill VS kill -9",
    cover_kicker="SIGTERM vs SIGKILL",
    slot_note="STYLE TEST (throwaway) — not for publishing",
    platform="facebook",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
