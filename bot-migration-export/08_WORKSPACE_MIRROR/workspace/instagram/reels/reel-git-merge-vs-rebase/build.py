#!/usr/bin/env python3
"""2026-10-09 10:00 PKT (INSTAGRAM ONLY): Git merge vs rebase. Style WHITEBOARD.
Slot plan from calendar-v2-progress.json -> style_rotation.schedule['2026-10-09']['ig_10:00'].
    /workspace/.venv-ig/bin/python reels/reel-git-merge-vs-rebase/build.py --style whiteboard --platform instagram [--plan]
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

HOOK = ("You rebase a shared branch and force-push, and your teammate's next pull "
        "shows your commits twice. What did you break?")
LOOP = ("Rebase only your own commits, merge shared branches. "
        "So, before you force-push a shared branch again:")

CARD_REBASE = [
    "$ git rebase main",
    "$ git push --force",
    "# hashes changed",
]
CARD_PULL = [
    "$ git pull",
    "fatal: Need to specify how",
    "to reconcile divergent",
    "branches.",
]
CARD_DUP = [
    "$ git pull --no-rebase",
    "$ git log --oneline",
    "b692d8d feat 1   # new",
    "c6c8f40 feat 1   # old",
]

SEGMENTS = [
    # Spoken hook (20 words) spans first 3 segments.
    R.Segment("hook", "You rebase a shared branch and force-push,",
              R.Big("SAME CHANGE.\nNEW HASH.", kicker="GIT REBASE", tone="info",
                    stamp="force-push", stamp_at="shared")),
    R.Segment("cost", "and your teammate's next pull shows your commits twice.",
              R.Big("COMMITS\nTWICE?", kicker="AFTER PULL", text_at="pull",
                    sub="same message, new hash", sub_at="twice", tone="alert")),
    R.Segment("q", "What did you break?",
              R.Big("WHAT\nBROKE?", kicker="THE QUESTION", tone="alert")),
    R.Segment("rewrite", "Rebase replays your commits on top of main.",
              R.Flow(["old hash", "replay", "new hash"], at=[None, "replays", "main"],
                     note="same patch, new id", note_at="main", title="REBASE")),
    R.Segment("hashes", "Every commit gets a brand new hash.",
              R.Big("NEW HASH", kicker="REWRITTEN", text_at="hash",
                    sub="history changed", sub_at="brand", tone="alert")),
    R.Segment("demo_push", "You force-push the rewritten branch under your teammate.",
              R.Code(CARD_REBASE, file="shell", lang="bash", focus=2, focus_at="rewritten",
                     marks=[(2, "bad", "teammate")], title="YOU PUSH")),
    R.Segment("plain", "Their plain git pull stops. Divergent branches need a reconcile choice.",
              R.Code(CARD_PULL, file="shell", lang="bash", focus=2, focus_at="stops",
                     marks=[(2, "bad", "Divergent")],
                     output=["Need to reconcile"], output_at="reconcile", title="THEIR PULL")),
    R.Segment("dup", "A merge pull keeps both. The log shows feat one twice.",
              R.Code(CARD_DUP, file="shell", lang="bash", focus=3, focus_at="twice",
                     marks=[(3, "bad", "feat"), (4, "bad", "twice")],
                     output=["feat 1  (new)", "feat 1  (old)"], output_at="shows",
                     title="DUPLICATE")),
    R.Segment("rule", "Pro Git rule: never rebase a branch others already pulled.",
              R.Big("NEVER REBASE\nSHARED", kicker="PRO GIT 3.6", text_at="never",
                    sub="they already have it", sub_at="pulled", tone="alert")),
    R.Segment("when", "Rebase only your own local commits nobody else has pulled.",
              R.Steps(["your local only", "nobody pulled yet", "then rebase"],
                      at=["own", "nobody", "pulled"], title="SAFE REBASE")),
    R.Segment("merge", "Shared branches? Merge them. Merge keeps history intact.",
              R.Versus("REBASE", "MERGE", a_label="LOCAL", b_label="SHARED",
                       question="WHICH FITS?", a_at="branches", b_at=("Merge", 1))),
    R.Segment("cta", "Send this to the teammate who force-pushes.",
              R.Cta("REBASE LOCAL.\nMERGE SHARED.", sub="Send to your teammate", sub_at="teammate")),
    R.Segment("loop_a", "Rebase only your own commits, merge shared branches.",
              R.Big("REBASE LOCAL.\nMERGE SHARED.", kicker="THE RULE",
                    text_at="own", sub="merge shared branches", sub_at="merge", tone="good")),
    R.Segment("loop_b", "So, before you force-push a shared branch again:",
              R.Big("SAME CHANGE.\nNEW HASH.", kicker="ONE MORE TIME",
                    text_at="force-push", stamp="AGAIN", stamp_at="again", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Git merge vs rebase (and the one branch you never rebase)",
    seo_topic="git merge vs rebase force push divergent branches shared branch",
    search_phrase="Git merge vs rebase",
    caption_line1="Git merge vs rebase explained, plus the one branch you should never rebase",
    caption_cta="Send this to the teammate who force-pushes.",
    caption_question="",
    alt_text="Whiteboard explainer: rebasing a shared branch rewrites commit hashes. After a force-push, a "
             "teammate's plain git pull stops with 'Need to specify how to reconcile divergent branches'. A merge "
             "pull keeps both the old and new feat commits, so the log shows the same message twice. Pro Git 3.6: "
             "never rebase a branch others already pulled; rebase only your own local commits; merge shared branches.",
    hook={"options": [
        {"formula": "concrete mistake + question", "spoken": HOOK,
         "screen": "SAME CHANGE. NEW HASH.", "score": 22},
        {"formula": "divergent branches", "spoken": "Your teammate pulls after your force-push, and "
         "Git stops with 'divergent branches'. What did your rebase change?",
         "screen": "DIVERGENT BRANCHES", "score": 19},
        {"formula": "vanished commits", "spoken": "You force-push after a rebase, and your "
         "teammate's commits vanish from the branch. What went wrong?",
         "screen": "COMMITS VANISHED?", "score": 17},
        {"formula": "interview question", "spoken": "Interview question for you: your teammate "
         "already pulled this branch. Do you still rebase it?",
         "screen": "STILL REBASE IT?", "score": 18},
        {"formula": "messy PR", "spoken": "Your pull request has a pile of messy merge "
         "commits. Do you merge or rebase before the review?",
         "screen": "MERGE OR REBASE?", "score": 17}],
        "chosen": 0, "reason": "calendar hook_chosen=1: names the concrete failure (commits twice after force-push)",
        "open_loop": "what broke? -> rebase rewrote hashes; never rebase shared; merge shared; rebase local only",
        "loop_line": LOOP},
    topic_score={"B": 4, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=["Pro Git 3.6 'The Perils of Rebasing': never rebase commits that exist outside your repository "
             "and that people may have based work on. https://git-scm.com/book/en/v2/Git-Branching-Rebasing",
             "git pull: when branches have diverged, Git requires --rebase / --no-rebase / --ff-only "
             "(or pull.rebase config). Verified git 2.47.3.",
             "assets/demo.sh: temp repo on build day; plain pull -> reconcile fatal; merge pull -> feat 1 twice."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["bash", "assets/demo.sh"],
                             expect=["plain_pull: Need to specify how to reconcile divergent branches",
                                     "feat_1_count=2",
                                     "OK: rebase rewrote hash; merge pull kept both commits"],
                             source="assets/demo.sh")],
    hashtags=["#git", "#gitrebase", "#gitmerge", "#versioncontrol", "#github"],
    cover_title="DUPLICATE COMMITS?",
    cover_kicker="",
    slot_note="2026-10-09 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
