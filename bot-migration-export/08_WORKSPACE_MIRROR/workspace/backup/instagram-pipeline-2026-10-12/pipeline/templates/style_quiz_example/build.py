#!/usr/bin/env python3
"""TEMPLATE (copied from reels/_style_tests, 2026-10-06; hook/caption/cover updated 2026-10-06 for the VIRAL PLAYBOOK
checks in pipeline/viral_checks.py: hook 9-24 words with "you" in the first 6, on-screen text != spoken words, cover <= 3
words not in the caption, ONE caption CTA, no hype words, <= 2 ALL-CAPS words). Copy to reels/<slug>/build.py and replace topic, segments, slot, platform, caption, hashtags. Originally a STYLE TEST: BOLD SPLIT-SCREEN QUIZ style + Kokoro af_heart. Topic: kill vs kill -9.
    /workspace/.venv-ig/bin/python reels/_style_tests/quiz-kill-9/build.py --style quiz --platform facebook --sample
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    # Spoken hook: 9-24 words, "you" in the first 6, names the cost, opens a question. On-screen: DIFFERENT words.
    # The hook (hook["options"][chosen]["spoken"]) may span the first 2 segments: a 9-24-word hook needs a visual
    # change every beat (<= 2.8 s).
    R.Segment("hook", "You reach for kill minus nine, and your app never gets a chance to clean up.",
              R.Big("ASK,\nOR FORCE?", kicker="LINUX QUIZ", sub="NO CLEANUP?", sub_at="app")),
    R.Segment("options", "What should you send first? Option A: plain kill. Option B: kill minus nine.",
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
    # ONE CTA, then the last line loops back into the hook.
    R.Segment("cta", "Kill asks, kill minus nine forces. Save this.",
              R.Cta("kill = ASK\nkill -9 = FORCE", sub="Save for on-call", at="nine", sub_at="Save")),
    R.Segment("loop", "Because next time, you'll reach for kill minus nine again.",
              R.Big("kill -9?", kicker="NEXT TIME", sub="ASK FIRST", sub_at="reach")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="kill vs kill -9: SIGTERM vs SIGKILL",
    seo_topic="kill vs kill -9 sigterm sigkill linux signals",
    search_phrase="kill vs kill -9",
    caption_line1="kill vs kill -9 in Linux: SIGTERM vs SIGKILL explained",
    caption_cta="Save this for your next on-call shift.",     # ONE CTA; @bytecodemedia is appended as a plain mention
    alt_text="Split-screen quiz: kill sends SIGTERM (15), which a process can catch to clean up; kill -9 sends SIGKILL "
             "(9), which can't be caught. A Python demo shows the SIGTERM handler printing 'cleanup done' while "
             "SIGKILL prints nothing. docker stop sends SIGTERM, then SIGKILL after 10 seconds.",
    hook={"options": [   # write 5, keep the best (9-24 words, "you" in first 6, specific, names a cost or mistake)
        {"formula": "mistake + question", "spoken": "You reach for kill minus nine, and your app never gets a chance "
         "to clean up. What should you send first?", "screen": "ASK, OR FORCE?", "score": 22},
        {"formula": "quiz", "spoken": "Your process hangs. Do you send kill or kill minus nine? Only one lets it "
         "save its work.", "screen": "A OR B?", "score": 20},
        {"formula": "stakes", "spoken": "You force-killed your server and the half-written file stayed broken. "
         "Which signal should you have sent?", "screen": "WRONG SIGNAL", "score": 19},
        {"formula": "docker tell", "spoken": "Your docker stop takes ten seconds every time. What is it waiting for "
         "before it kills your app?", "screen": "WHY 10 SECONDS?", "score": 18},
        {"formula": "habit", "spoken": "You type kill minus nine out of habit. Here is what your app loses each "
         "time you do it.", "screen": "THE HABIT", "score": 17}],
        "chosen": 0, "reason": "names the cost (no cleanup) and opens the A/B question; on-screen uses other words",
        "open_loop": "which one? -> A (SIGTERM is catchable, handler runs); docker stop tell",
        "loop_line": "Because next time, you'll reach for kill minus nine again."},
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
    cover_title="ASK BEFORE FORCING",     # <= 3 words, none of them in the caption
    cover_kicker="",                      # kicker words count toward the 3-word cover limit
    slot_note="STYLE TEST (throwaway) — not for publishing",
    platform="facebook",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
