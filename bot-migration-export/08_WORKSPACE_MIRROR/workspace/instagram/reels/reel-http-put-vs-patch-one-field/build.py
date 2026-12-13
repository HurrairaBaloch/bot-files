#!/usr/bin/env python3
"""2026-10-18 14:00 PKT (FACEBOOK ONLY): Interview Question #14 — When to use PUT vs PATCH for one field.
Style WHITEBOARD (v4 doodle/grid): fb_10:30 today is quiz, so the layout differs back to back, and the previous Reel
overall (fb_10:30) is not whiteboard (CD 2026-10-18 no-whiteboard-twice rule). Broken output on screen by ~5s.
    /workspace/.venv-ig/bin/python reels/reel-http-put-vs-patch-one-field/build.py --style whiteboard --platform facebook [--plan]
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
LOOP = "Still sending put for one field?"
TITLE_CARD = "HTTP PUT wiped\nother fields"
CODE = [
    'send("PUT", {"city": "Oslo"})',
    'send("PATCH", {"city": "Oslo"})',
]

SEGMENTS = [
    # Spoken hook (auto-picked negative_contrast, 19 words) spans hook + demo.
    R.Segment("hook", "You sent put to change one field, and your user lost their name.",
              R.Big(TITLE_CARD, kicker="Interview Question #14", tone="alert",
                    sub="sent only the city", sub_at="change", stamp="NAME GONE", stamp_at="lost")),
    R.Segment("demo", "Why did the server wipe it? On a real local server, put leaves only the city.",
              R.Code(CODE, file="client.py", lang="python", marks=[(1, "bad", "real")], label="NAME GONE", label_at="leaves",
                     output=['start: {"name":"Ana","city":"Rome"}', 'PUT: {"city":"Oslo"}'],
                     output_at="server", output_tone="bad", title="real server, real request")),
    R.Segment("analogy", "Put is like handing in a brand new form: every box you leave blank is erased. Patch is a sticky note on one box.",
              R.Steps(["put = a brand new form", "blank box = erased", "patch = a sticky note", "only that box changes"],
                      at=["brand", "blank", "Patch", "sticky"], title="like a paper form", good=False)),
    R.Segment("how1", "Put means replace. The server stores exactly what you send, so city alone becomes the whole user.",
              R.Flow(["name + city", "PUT {city}", "city only"], at=["replace", "stores", "city"],
                     title="what put does", note="name lost", note_at="whole")),
    R.Segment("how2", "Patch means change part of it. The server merges your field into what is already there.",
              R.Flow(["name + city", "PATCH {city}", "name + new city"], at=["part", "merges", "already"],
                     title="what patch does", good=True, note="name kept", note_at="there")),
    R.Segment("fix", "The fix: for one field, send patch. Use put only when you send the full object.",
              R.Code(CODE, file="client.py", lang="python", marks=[(2, "good", "patch"), (1, "bad", "full")],
                     output=['PATCH: {"name":"Ana","city":"Oslo"}'], output_at="one",
                     title="the fix: send patch")),
    R.Segment("summary", "Put swaps the whole thing. Patch edits just what you send.",
              R.Versus("PUT", "PATCH", a_sub="replaces it all", b_sub="changes what you send",
                       a_label="full object", b_label="one field", question="one field?", a_at="whole",
                       b_at="Patch", winner="b", winner_at="edits")),
    R.Segment("cta", "Send this to whoever builds your update endpoint. Which would you ship: put, or patch?",
              R.Cta("put or\npatch?", at="ship", sub="send it to your API dev", sub_at="endpoint")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #14", text_at="sending",
                    sub="now you know", sub_at="field", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="When to use PUT vs PATCH for one field (Interview Question #14)",
    seo_topic="put vs patch rest api http update one field replace vs partial update interview question",
    search_phrase="put vs patch",
    caption_line1="put vs patch: why a put with one field wipes the rest (Interview Question 14)\n"
                  "Put replaces the whole resource. Patch changes only the fields you include.",
    caption_cta="Send this to your API teammate: which do you use to update one field?",
    caption_question="",
    alt_text="Whiteboard doodle explainer for Interview Question 14, PUT vs PATCH for one field. A real local Python "
             "http.server stores the user name Ana, city Rome. Sending PUT with only city Oslo leaves just the "
             "city, because PUT replaces the whole resource; sending PATCH with city Oslo keeps the name and "
             "changes the city. Like a paper form: PUT is a brand new form where blank boxes are erased, PATCH is a "
             "sticky note on one box. The fix: send PATCH for one field; use PUT only with the full object.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "HTTP PUT wiped other fields" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "why did put wipe the name? -> real server output by ~5s -> paper form vs sticky note -> put "
                     "replaces -> patch merges -> send patch for one field",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["RFC 9110 section 9.3.4 PUT: the target resource's state is created or replaced with the state defined "
             "by the enclosed representation. https://www.rfc-editor.org/rfc/rfc9110#section-9.3.4",
             "RFC 5789 PATCH: applies partial modifications to a resource (contrast with PUT, which replaces it). "
             "https://www.rfc-editor.org/rfc/rfc5789",
             "RFC 7396 JSON Merge Patch: members in the patch replace or add to the target; others are left as they "
             "are. https://www.rfc-editor.org/rfc/rfc7396",
             "assets/run_demo.py (CPython 3.13, real http.server on 127.0.0.1 + urllib client): PUT {city} -> "
             "{\"city\":\"Oslo\"}; PATCH {city} -> {\"name\":\"Ana\",\"city\":\"Oslo\"}."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["/workspace/.venv-ig/bin/python", "assets/run_demo.py"],
                             expect=['start: {"name":"Ana","city":"Rome"}\nPUT: {"city":"Oslo"}\n'
                                     'PATCH: {"name":"Ana","city":"Oslo"}\n'],
                             source="assets/run_demo.py")],
    hashtags=["#coding", "#webdeveloper", "#softwareengineer", "#technology", "#learntocode"],
    cover_title="HTTP PUT VS PATCH",
    cover_kicker="",
    cover_topic_key="patch",
    slot_note="2026-10-18 14:00 PKT fb_14:00 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
