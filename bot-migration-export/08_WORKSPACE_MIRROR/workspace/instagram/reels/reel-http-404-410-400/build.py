#!/usr/bin/env python3
"""2026-10-17 10:00 PKT (INSTAGRAM ONLY): Interview Question #9 — Why 404 vs 410 vs 400 breaks API clients.
Style QUIZ (v4 versus split-screen; previous IG Reel was whiteboard). Clarity-first (35-55 s): question, analogy,
step by step, fix, recap.
    /workspace/.venv-ig/bin/python reels/reel-http-404-410-400/build.py --style quiz --platform instagram [--plan]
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
LOOP = "What does your API send back for a broken request?"
CODE = [
    "if not uid.isdigit():  # e.g. abc",
    "    code = 400  # broken",
    "elif int(uid) in DELETED:",
    "    code = 410  # gone",
    "elif int(uid) not in USERS:",
    "    code = 404  # missing",
]

SEGMENTS = [
    # Spoken hook (auto-picked, 18 words) spans the first 2 segments; numbers spoken the way devs say them.
    R.Segment("hook", "Your API returns four oh four when the request itself is broken.",
              R.Big("wrong status\nbreaks clients", kicker="Interview Question #9", tone="info",
                    stamp="404?!", stamp_at="request", sub="404 · 410 · 400", sub_at="returns")),
    R.Segment("hook2", "Why does that confuse every client calling it?",
              R.Versus("404", "400", a_sub="missing?", b_sub="broken?", a_label="NOT FOUND", b_label="BAD",
                       question="WHICH ONE?", a_at="confuse", b_at="calling")),
    R.Segment("analogy", "Think of a mail carrier: smudged address, nobody home, or moved away for good.",
              R.Steps(["smudged address", "nobody home", "moved away for good"], at=["smudged", "nobody", "moved"],
                      title="LIKE A MAIL CARRIER", good=True)),
    R.Segment("m400", "Four hundred: your request is broken. Resending won't help.",
              R.Flow(["400", "BAD REQUEST", "FIX IT FIRST"], at=[None, "broken", "help"],
                     title="400 = smudged address", bad_node=1, bad_label="broken", bad_at="Resending", bad_strike=False)),
    R.Segment("m404", "Four oh four: nothing is there right now. It might come back.",
              R.Flow(["404", "NOT FOUND", "MAYBE LATER"], at=[None, "nothing", "back"],
                     title="404 = nobody home", note="not forever", note_at="might")),
    R.Segment("m410", "Four ten: it was here, now it is gone for good. Stop asking.",
              R.Flow(["410", "GONE", "STOP ASKING"], at=[None, "gone", "Stop"],
                     title="410 = moved away", note="permanent", note_at="good")),
    R.Segment("demo", "Run it: bad ID, four hundred. Missing user, four oh four. Deleted, four ten.",
              R.Code(CODE, file="demo.py", lang="python", focus=2, focus_at="bad",
                     marks=[(2, "bad", "ID"), (6, "good", "Missing"), (4, "good", "Deleted")],
                     output=["/users/abc 400", "/users/7 404", "/users/3 410"], output_at="user",
                     title="Run it in Python")),
    R.Segment("fix", "The fix: send the code that matches the cause, so clients know.",
              R.Big("MATCH THE\nCAUSE", kicker="The fix", text_at="send", stamp="CLEAR", stamp_at="clients",
                    sub="fix · wait · stop", sub_at="matches", tone="good")),
    R.Segment("summary", "Quick rule: broken, fix it. Missing, maybe later. Gone, stop asking.",
              R.Steps(["400 → fix the request", "404 → maybe later", "410 → stop asking"],
                      at=["broken", "Missing", "Gone"], title="REMEMBER THIS", good=True)),
    R.Segment("cta", "Send this to an API friend. One word: four ten or four oh four?",
              R.Cta("410 OR\n404?", at="friend.", sub="send it to a friend", sub_at="ten")),
    R.Segment("loop", LOOP,
              R.Big("wrong status\nbreaks clients", kicker="Interview Question #9", text_at="send",
                    sub="now you know why", sub_at="broken", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why 404 vs 410 vs 400 breaks API clients (Interview Question #9)",
    seo_topic="404 vs 410 vs 400 http status codes api clients interview question",
    search_phrase="404 vs 410",
    caption_line1="404 vs 410 vs 400: why the wrong status code breaks your API clients (Interview Question 9)\n"
                  "Ever had an app keep retrying something that was deleted? A wrong status code is often why.",
    caption_cta="Send this to a friend who builds APIs.",
    caption_question="",
    alt_text="Split-screen quiz on HTTP status codes 404 versus 410 versus 400. Interview Question 9. Like a mail "
             "carrier: 400 Bad Request is a smudged address, so fix the request before resending; 404 Not Found "
             "is nobody home right now and may come back; 410 Gone means it moved away for good, so stop asking. "
             "A small Python HTTP server returns 400 for a bad ID, 404 for a missing user and 410 for a deleted "
             "user. The fix: send the code that matches the cause.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "wrong status breaks clients" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "why does a 404 for a broken request confuse clients? -> mail carrier -> 400 / 404 / 410 -> "
                     "Python demo -> match the code to the cause",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["RFC 9110 HTTP Semantics 15.5.1 400 Bad Request: server cannot or will not process the request due to "
             "something perceived to be a client error. https://www.rfc-editor.org/rfc/rfc9110#section-15.5.1",
             "RFC 9110 15.5.5 404 Not Found: no current representation; does not indicate whether the lack is "
             "temporary or permanent; 410 preferred if the server knows it is likely permanent. "
             "https://www.rfc-editor.org/rfc/rfc9110#section-15.5.5",
             "RFC 9110 15.5.11 410 Gone: no longer available and likely permanent; server owners desire that remote "
             "links be removed. https://www.rfc-editor.org/rfc/rfc9110#section-15.5.11",
             "assets/demo.py run on build day (CPython 3.13.5, http.server + urllib): /users/abc 400, /users/7 404, "
             "/users/3 410."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["/workspace/.venv-ig/bin/python", "assets/demo.py"],
                             expect=["/users/abc 400\n/users/7 404\n/users/3 410"],
                             source="assets/demo.py")],
    hashtags=["#webdeveloper", "#coding", "#programmer", "#softwareengineer", "#technology"],
    cover_title="404 OR 410?",
    cover_kicker="",
    cover_topic_key="api",
    slot_note="2026-10-17 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
