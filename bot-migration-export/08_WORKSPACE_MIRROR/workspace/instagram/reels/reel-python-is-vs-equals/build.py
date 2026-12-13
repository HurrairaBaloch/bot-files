#!/usr/bin/env python3
"""2026-10-07 12:00 PKT (FACEBOOK ONLY): Python `is` vs `==`. Style WHITEBOARD (pipeline/build_reel_v4.py --style whiteboard).
Slot plan copied from calendar-v2-progress.json -> style_rotation.schedule['2026-10-07']['fb_12:00'] (viral playbook 2026-10-06).
    /workspace/.venv-ig/bin/python reels/reel-python-is-vs-equals/build.py --style whiteboard --platform facebook [--plan | --preview 0.5,1.0,20]
Code shown on screen lives in assets/demo.py, which is run on build day and asserted (code_checks). No small-int caching examples.
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

CARD1 = ["a = []", "b = []", "print(a == b)", "print(a is b)"]
CARD2 = ["c = a", "print(a is c)"]
CARD3 = ["x = []", "print(x is [])", "print(x == [])"]
CARD4 = ["x = None", "if x is None:", "    print(\"no value\")"]

HOOK = ("You compare two empty lists in Python. Double equals says True, is says False. "
        "Which one is quietly breaking your if statements?")

SEGMENTS = [
    # Spoken hook (22 words) spans the first 3 segments so every beat changes the visual (<= 2.8 s).
    # On-screen hook (frame 0, text_at=None) uses DIFFERENT words: 'SAME VALUE. DIFFERENT OBJECT.'
    R.Segment("hook", "You compare two empty lists in Python.",
              R.Big("SAME VALUE.\nDIFFERENT OBJECT.", kicker="[ ] VS [ ]", tone="info",
                    stamp="a = [ ]  b = [ ]", stamp_at="lists")),
    R.Segment("verdict", "Double equals says True, is says False.",
              R.Versus("True", "False", a_label="==", b_label="is", question="[ ] ? [ ]",
                       a_at="True", b_at="False")),
    R.Segment("question", "Which one is quietly breaking your if statements?",
              R.Big("== OR is?", kicker="YOUR IF", sub="ONE OF THEM BITES", sub_at="breaking", tone="alert")),
    R.Segment("value", "Double equals asks: do they hold the same value?",
              R.Big("==", kicker="VALUE", text_at="equals", sub="same contents?", sub_at="value", tone="good")),
    R.Segment("identity", "Is asks: are they the very same object?",
              R.Big("is", kicker="IDENTITY", sub="same object?", sub_at="object", tone="info")),
    R.Segment("demo1", "Run it. Equal values, so double equals prints True.",
              R.Code(CARD1, file="demo.py", lang="py", focus=3, focus_at="values",
                     marks=[(3, "good", "True")], title="RUN IT")),
    R.Segment("demo1b", "But each pair of brackets builds a new list, so is prints False.",
              R.Code(CARD1, file="demo.py", lang="py", focus=4, focus_at="builds",
                     marks=[(4, "bad", "False")], output=["True", "False"], output_at="prints",
                     label="2 OBJECTS", label_at="new", label_tone="bad")),
    R.Segment("same", "Point a second name at the same list, and now is prints True.",
              R.Flow(["a", "one list", "c"], at=[None, "list", "name"], note="same object", note_at="True",
                     good=True, title="c = a")),
    R.Segment("bug", "Here is the bug. If x is empty brackets, written with is, is always False.",
              R.Code(CARD3, file="demo.py", lang="py", focus=2, focus_at="brackets", marks=[(2, "bad", "written")],
                     output=["False", "True"], output_at="always", label="ALWAYS FALSE", label_at="False")),
    R.Segment("fix", "Comparing contents? Use double equals.",
              R.Big("x == [ ]", kicker="THE FIX", sub="compare contents", sub_at="double", tone="good")),
    R.Segment("none", "So when is is right? Checking for None. There is only one None object.",
              R.Big("None", kicker="WHEN is FITS", text_at="Checking", sub="only one exists", sub_at="only", stamp="1 OBJECT",
                    stamp_at="object", tone="info")),
    R.Segment("idiom", "So write: if x is None.",
              R.Code(CARD4, file="demo.py", lang="py", focus=2, focus_at="write", marks=[(2, "good", "None")],
                     title="THE IDIOM")),
    # ONE spoken CTA, then the last line loops back into the hook.
    R.Segment("cta", "Save this for your next Python interview.",
              R.Cta("VALUE vs IDENTITY", sub="Save for your interview", sub_at="next")),
    R.Segment("loop", "Double equals for values, is for None. Now try those two empty lists again:",
              R.Big("[] == []\n[] is []", kicker="LOOK AGAIN", text_at="values", sub="TRUE OR FALSE?", sub_at="try",
                    tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Python is vs ==: value vs identity",
    seo_topic="python is vs == identity vs equality none",
    search_phrase="Python is vs ==",
    caption_line1="Python is vs == explained: value vs identity, and when to use each",
    caption_cta="Save this for your next Python interview.",   # ONE CTA; @bytecodemedia appended as a mention
    caption_question="",
    alt_text="Whiteboard explainer: in Python, == compares values and is compares identity (the same object). "
             "Two empty lists are equal (a == b is True) but are two different objects (a is b is False). "
             "After c = a, a is c is True. x is [] is always False because [] builds a new list; use == to compare "
             "contents. Use is for None: if x is None.",
    hook={"options": [   # copied from calendar-v2-progress.json (hook_chosen = 1 -> index 0)
        {"formula": "relatable mistake + question", "spoken": HOOK, "screen": "SAME VALUE. DIFFERENT OBJECT.", "score": 22},
        {"formula": "why question", "spoken": "You check if x is an empty list using is, and Python always says "
         "False. Why?", "screen": "ALWAYS FALSE?", "score": 19},
        {"formula": "ignored warning", "spoken": "Your linter flags is with a literal, and you ignore it. What bug "
         "is it warning you about?", "screen": "THE LINTER WAS RIGHT", "score": 17},
        {"formula": "half-right habit", "spoken": "You write if result is None correctly, then use is for lists too. "
         "Which comparison did you actually mean?", "screen": "NONE ONLY", "score": 17},
        {"formula": "interview question", "spoken": "Your interviewer asks: in Python, what is the difference between "
         "is and double equals? Can you answer in one line?", "screen": "ONE LINE ANSWER", "score": 18}],
        "chosen": 0, "reason": "calendar hook_chosen=1: names the mistake (broken if statements), opens 'which one?'; "
                               "on-screen hook uses other words",
        "open_loop": "which one breaks? -> == is value, is is identity; [] is [] False; use is only for None",
        "loop_line": "Double equals for values, is for None. Now try those two empty lists again:"},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["Python docs, Comparisons: 'The operators is and is not test for an object's identity: x is y is true "
             "if and only if x and y are the same object.' https://docs.python.org/3/reference/expressions.html#is-not",
             "PEP 8: comparisons to singletons like None should always be done with is or is not, never the equality "
             "operators. https://peps.python.org/pep-0008/#programming-recommendations",
             "assets/demo.py run with python3 on build day; output asserted (out/code_check.txt)."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["python3", "-W", "error", "assets/demo.py"],
                             expect=["a == b -> True | a is b -> False",
                                     "a is c -> True",
                                     "x is [] -> False | x == [] -> True",
                                     "no value",
                                     "x is None -> True",
                                     "[] == [] -> True | [] is [] -> False"],
                             source="assets/demo.py")],
    hashtags=["#python", "#pythontips", "#pythonprogramming", "#learnpython", "#pythondeveloper"],
    cover_title="EQUAL ≠ IDENTICAL",   # <= 3 words, none of them in the caption
    cover_kicker="",
    slot_note="2026-10-07 12:00 PKT fb_12:00 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)


# ---- cover glyph fix (local to this Reel; shared pipeline untouched) ----
# Permanent Marker has no "≠" glyph (it renders blank, so the cover read "EQUAL  IDENTICAL"). Render the cover with "="
# in its place, then draw a hand-drawn marker slash through that "=" so the cover shows EQUAL ≠ IDENTICAL.
# spec.cover_title stays "EQUAL ≠ IDENTICAL" for the viral/cover checks.
import copy as _copy
from PIL import Image as _Image, ImageDraw as _ImageDraw
from fonts import load_font as _load_font
from v4.formats import whiteboard as _WB

_orig_cover = _WB.Whiteboard.cover


def _cover_with_neq(self, spec, out_path, variant=None):
    if "≠" not in spec.cover_title:
        return _orig_cover(self, spec, out_path, variant)
    sp = _copy.copy(spec)
    sp.cover_title = spec.cover_title.replace("≠", "=")
    res = _orig_cover(self, sp, out_path, variant)
    im = _Image.open(out_path).convert("RGB")
    d = _ImageDraw.Draw(im)
    lines = _WB.split_title(sp.cover_title, 2)
    ft, _ws = _WB.fit_lines(d, lines, lambda s_: _load_font(self.pair, s_, 800), 880, 260)
    lh = [d.textbbox((0, 0), ln, font=ft)[3] - d.textbbox((0, 0), ln, font=ft)[1] for ln in lines]
    y = 1000 - (sum(lh) + 60 * (len(lines) - 1)) / 2
    for i, (ln, h_) in enumerate(zip(lines, lh)):
        if "=" in ln:
            bb0 = d.textbbox((0, 0), ln, font=ft)
            x = 540 - (bb0[2] - bb0[0]) / 2 - bb0[0]
            k = ln.index("=")
            eq = d.textbbox((x + ft.getlength(ln[:k]), y - bb0[1]), "=", font=ft)
            cx, cy = (eq[0] + eq[2]) / 2, (eq[1] + eq[3]) / 2
            hw, hh = (eq[2] - eq[0]) * 0.26, (eq[3] - eq[1]) * 0.55 + 12
            col = _WB.BLUE if (len(lines) > 1 and i % 2 == 0) or len(lines) == 1 else _WB.BLACK
            d.line([(cx + hw, cy - hh), (cx - hw, cy + hh)], fill=col, width=max(10, int(ft.size * 0.085)))
        y += h_ + 60
    im.save(out_path)
    return res


_WB.Whiteboard.cover = _cover_with_neq

if __name__ == "__main__":
    R.main(SPEC)
