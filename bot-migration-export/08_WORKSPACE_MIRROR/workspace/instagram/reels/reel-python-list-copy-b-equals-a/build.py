#!/usr/bin/env python3
"""2026-10-20 10:00 PKT (INSTAGRAM ONLY): Interview Question #18 — Why b = a doesn't copy your Python list.
Style CODE (v4 full-screen IDE): previous IG Reel was quiz (2026-10-19 HashMap key) and the previous Reel overall was
whiteboard (2026-10-19 fb_14:00 302 redirect), so neither quiz nor whiteboard. Topic pulled from calendar 2026-10-22
ig_10:00 (10-20 ig HashMap already used 10-19; 10-21 ig 'typeof null' rejected: growth.py keywords verdict LOW).
Real output on screen by ~5s (code-style rule: <= 6.0s).
    /workspace/.venv-ig/bin/python reels/reel-python-list-copy-b-equals-a/build.py --style code --platform instagram [--plan]
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent
_H = json.loads((HERE / "out" / "hooks.json").read_text())       # growth.py hooks --custom (5 scored variants, auto-pick)
_V = [v["text"] for v in _H["variants"]]
HOOK = _H["picked"]["text"]
CHOSEN = _V.index(HOOK)
LOOP = "Still writing b equals a?"
TITLE_CARD = "Python list:\nedit b, a changes"
BROKEN = [l for l in (HERE / "assets" / "demo.py").read_text().splitlines() if l.strip()]
FIXED = [l for l in (HERE / "assets" / "fix.py").read_text().splitlines() if l.strip()]

SEGMENTS = [
    # Spoken hook (auto-picked specific_problem) fully inside segment 1; segment 2 opens on the proof.
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="Interview Question #18", tone="alert",
                    sub="no copy made", sub_at="copied", stamp="BOTH CHANGED", stamp_at="change")),
    R.Segment("demo", "Run it: a prints 1, 2, 3, 4. You only appended to b.",
              R.Code(BROKEN, file="lists.py", lang="python",
                     marks=[(2, "bad", "prints"), (3, "bad", "appended"), (4, "bad", "4.")], output=["[1, 2, 3, 4]"],
                     output_at="prints", output_tone="bad", label="a CHANGED TOO", label_at="only",
                     title="run it in Python 3.13")),
    R.Segment("analogy", "Like two name tags stuck on one box. Drop something in through either tag, and it's the same box.",
              R.Steps(["one box", "tag a", "tag b", "same box, same stuff"],
                      at=["box", "tags", "either", "same"], title="like two name tags", good=False)),
    R.Segment("how1", "b equals a doesn't copy anything. It gives the same list a second name.",
              R.Flow(["name a", "one list", "name b"], at=[None, "copy", "second"],
                     title="b = a: one list, two names", note="nothing copied", note_at="anything")),
    R.Segment("how2", "So append through b changes that one list, and a shows the 4 as well.",
              R.Flow(["b.append(4)", "the one list", "a shows 4"], at=["through", "changes", "shows"],
                     title="change it once, both see it", bad_node=3, bad_label="surprise", bad_at="well",
                     bad_strike=False)),
    R.Segment("fix", "The fix: b equals a dot copy. Now b is a new list, and a stays 1, 2, 3.",
              R.Code(FIXED, file="lists.py", lang="python",
                     marks=[(2, "good", "copy."), (4, "good", "stays")], output=["[1, 2, 3]", "[1, 2, 3, 4]"],
                     output_at="Now", output_tone="good", label="a STAYS SAFE", label_at="stays", label_tone="good",
                     title="the fix: a.copy()")),
    R.Segment("deep", "Lists inside lists? Copy is shallow and still shares them. Use copy dot deep copy.",
              R.Big("copy.deepcopy()", kicker="nested lists?", text_at="Use", stamp="SHALLOW",
                    stamp_at="shallow", sub="inner lists too", sub_at="deep", tone="good")),
    R.Segment("summary", "Equals shares one list. Copy makes a new one.",
              R.Versus("b = a", "a.copy()", a_sub="same list, two names", b_sub="a new list",
                       a_label="shares", b_label="copies", question="which one copies?",
                       a_at="shares", b_at="Copy", winner="b", winner_at="new")),
    R.Segment("cta", "Save this for your next Python interview. One word: does b equals a copy?",
              R.Cta("b = a → same list\na.copy() → new list", at="Python", sub="yes/no?", sub_at="does")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #18", text_at="writing",
                    sub="now you know", sub_at="equals", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why b = a doesn't copy your Python list (Interview Question #18)",
    seo_topic="shallow copy vs deep copy python list b = a same list copy deepcopy aliasing interview question",
    search_phrase="shallow copy vs deep copy python",
    caption_line1="Shallow copy vs deep copy Python: why b = a changes your original list (Interview Question 18)\n"
                  "Honestly, this one gets everyone once. b = a just gives the same list a second name, so use a.copy(), "
                  "or copy.deepcopy() for nested lists.",
    caption_cta="Save this before your next Python interview. One word: does b = a copy the list, yes or no?",
    caption_question="",
    alt_text="Full-screen code editor explainer for Interview Question 18, why b = a does not copy a Python list. "
             "lists.py sets a = [1, 2, 3], b = a, appends 4 to b, and Python 3.13 prints [1, 2, 3, 4] for a. Like two "
             "name tags stuck on one box: either tag reaches the same box. b = a copies nothing; it gives the same list "
             "a second name, so a change through b shows up in a. The fix: b = a.copy() makes a new list, so a stays "
             "[1, 2, 3] while b is [1, 2, 3, 4]. For lists inside lists, copy() is shallow and still shares the inner "
             "lists; use copy.deepcopy().",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "Python list: edit b, a changes" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "b = a, edit b, why did a change? -> real output [1, 2, 3, 4] by ~5s -> two name tags on one box "
                     "-> one list, two names -> a.copy() -> deepcopy for nested lists",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["Python docs, Programming FAQ 'Why did changing list y also change list x?': assignment never copies; "
             "x = y makes both names refer to the same list object. https://docs.python.org/3/faq/programming.html#why-did-changing-list-y-also-change-list-x",
             "Python docs, copy module: 'Assignment statements in Python do not copy objects, they create bindings "
             "between a target and an object'; a shallow copy inserts references to the objects found in the "
             "original, deepcopy() inserts copies. https://docs.python.org/3/library/copy.html",
             "Python docs, list.copy(): 'Return a shallow copy of the list. Equivalent to a[:].' "
             "https://docs.python.org/3/tutorial/datastructures.html",
             "assets/demo.py, assets/fix.py, assets/deep.py run with CPython 3.13.5: demo -> [1, 2, 3, 4]; fix -> "
             "[1, 2, 3] / [1, 2, 3, 4]; deep -> shallow copy shares inner list [[1, 9], [2]], deepcopy leaves a "
             "[[1], [2]]."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["python3", "assets/demo.py"], expect=["[1, 2, 3, 4]\n"], source="assets/shown.py"),
                 R.CodeCheck(cmd=["python3", "assets/fix.py"], expect=["[1, 2, 3]\n[1, 2, 3, 4]\n"]),
                 R.CodeCheck(cmd=["python3", "assets/deep.py"], expect=["[[1, 9], [2]]\n[[1], [2]]\n"])],
    hashtags=["#coding", "#learntocode", "#programmer", "#softwareengineer", "#computerscience"],
    cover_title="PYTHON LIST COPY TRAP",
    cover_kicker="",
    cover_topic_key="copy",
    slot_note="2026-10-20 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="code",
)

import v4.formats.ide as _IDE
_IDE.SHOW_GIT_JOKE = False          # CD REVISE 2026-10-18: no stock git joke line on the CTA terminal

if __name__ == "__main__":
    R.main(SPEC)
