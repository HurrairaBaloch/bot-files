#!/usr/bin/env python3
"""2026-10-17 14:00 PKT (FACEBOOK ONLY): Interview Question #11 — Why git reset on a pushed commit destroys history
(reset vs revert). Style WHITEBOARD (fb_10:30 today is quiz, so the layout differs back to back). Clarity-first (35-55 s).
    /workspace/.venv-ig/bin/python reels/reel-git-reset-vs-revert-pushed/build.py --style whiteboard --platform facebook [--plan]
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent
_H = json.loads((HERE / "out" / "hooks.json").read_text())       # growth.py hooks (5 scored variants, auto-pick)
_V = [v["text"] for v in _H["variants"]]
HOOK = _H["picked"]["text"]
CHOSEN = _V.index(HOOK)
LOOP = "So, still want to reset that pushed commit?"
CODE = [
    "git reset --hard HEAD~1",
    "git push origin main",
    "git revert --no-edit HEAD",
    "git push origin main",
]

SEGMENTS = [
    # Spoken hook (auto-picked, 18 words) spans the first 2 segments.
    R.Segment("hook", "You should never run git reset on a pushed commit.",
              R.Big("reset erased\nshared history", kicker="Interview Question #11", tone="info",
                    stamp="GONE?!", stamp_at="pushed", sub="reset vs revert", sub_at="run")),
    R.Segment("hook2", "Why does it wreck your team's shared history?",
              R.Versus("reset", "revert", a_sub="rewrites", b_sub="adds an undo", a_label="erase", b_label="undo",
                       question="which one?", a_at="wreck", b_at="shared")),
    R.Segment("analogy", "It's like a shared notebook: tearing out a page confuses everyone. Writing a correction doesn't.",
              R.Steps(["one shared notebook", "tear out a page", "everyone is confused", "write a correction: clear"],
                      at=["notebook", "tearing", "confuses", "correction"], title="like a shared notebook", good=True)),
    R.Segment("how1", "A commit is a saved snapshot. Reset moves your branch back, so the bad one vanishes.",
              R.Flow(["good + bad", "reset --hard", "only good"], at=["snapshot", "Reset", "vanishes"],
                     title="what reset does", note="bad commit gone", note_at="bad")),
    R.Segment("how2", "But teammates already have it. Git rejects your push, and forcing it rewrites the shared history.",
              R.Flow(["your copy", "shared branch", "teammates"], at=[None, "rejects", "history"],
                     title="what goes wrong", bad_node=1, bad_label="rejected", bad_at="forcing")),
    R.Segment("demo", "In a sandbox: the reset push is rejected, the revert push is accepted.",
              R.Code(CODE, file="commands.sh", lang="bash", focus=2, focus_at="reset",
                     marks=[(2, "bad", "rejected"), (4, "good", "accepted")],
                     output=["reset: branch now ends at good", "push: rejected (non-fast-forward)",
                             'revert: new commit Revert "bad"', "push: accepted"],
                     output_at="sandbox", title="run it in a sandbox")),
    R.Segment("fix", "The fix: git revert adds a new commit that undoes the bad one. History stays.",
              R.Big("git revert", kicker="The fix", text_at="revert", stamp="SAFE", stamp_at="History",
                    sub="a new undo commit", sub_at="undoes", tone="good")),
    R.Segment("summary", "Reset rewrites the past. Revert adds an undo on top.",
              R.Versus("reset", "revert", a_sub="rewrites the past", b_sub="undo on top", a_label="local only",
                       b_label="pushed", question="remember", a_at="rewrites", b_at="Revert",
                       winner="b", winner_at="top")),
    R.Segment("cta", "Send this to a friend who pushed a mistake. One word: reset or revert?",
              R.Cta("reset or\nrevert?", at="word", sub="send it to a friend", sub_at="mistake")),
    R.Segment("loop", LOOP,
              R.Big("reset erased\nshared history", kicker="Interview Question #11", text_at="want",
                    sub="now you know why", sub_at="pushed", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why git reset on a pushed commit destroys history (Interview Question #11)",
    seo_topic="git reset vs revert pushed commit shared branch history interview question",
    search_phrase="git reset vs revert",
    caption_line1="git reset vs revert: why reset on a pushed commit breaks shared history (Interview Question 11)\n"
                  "On a shared branch, git revert adds an undo commit and keeps history. git reset rewrites it.",
    caption_cta="Send this to a teammate: which one do you use after a bad push?",
    caption_question="",
    alt_text="Whiteboard doodle on git reset versus git revert for a pushed commit, Interview Question 11. Like a "
             "shared notebook: tearing out a page confuses everyone, writing a correction does not. A commit is a "
             "saved snapshot; git reset --hard moves the branch back so the bad commit vanishes locally, Git "
             "rejects the push as non-fast-forward, and forcing it rewrites shared history. A sandbox run shows "
             "the reset push rejected and the revert push accepted. The fix: git revert adds a new commit that "
             "undoes the bad one.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "reset erased shared history" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "why does reset wreck shared history? -> notebook -> reset moves branch -> push rejected / "
                     "force rewrites -> sandbox -> git revert",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["git-reset docs, EXAMPLES 'Undo commits permanently': git reset --hard HEAD~3 ... 'Do not do this if "
             "you have already given these commits to somebody else.' https://git-scm.com/docs/git-reset",
             "git-revert docs: 'revert the changes that the related patches introduce, and record some new commits "
             "that record them.' https://git-scm.com/docs/git-revert",
             "git-push docs, NOTE ABOUT FAST-FORWARDS: a non-fast-forward update is rejected unless forced. "
             "https://git-scm.com/docs/git-push",
             "assets/run_demo.sh (git 2.47.3, throwaway bare repo) runs assets/commands.sh: reset push rejected "
             "(non-fast-forward), revert push accepted; shared history: Revert \"bad\", bad, good."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["bash", "assets/run_demo.sh"],
                             expect=["reset: branch now ends at good\npush: rejected (non-fast-forward)\n"
                                     "revert: new commit Revert \"bad\"\npush: accepted\n"
                                     "shared history: Revert \"bad\", bad, good"],
                             source="assets/commands.sh")],
    hashtags=["#coding", "#developer", "#softwaredeveloper", "#learntocode", "#codinglife"],
    cover_title="RESET OR REVERT?",
    cover_kicker="",
    cover_topic_key="__terminal",
    slot_note="2026-10-17 14:00 PKT fb_14:00 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
