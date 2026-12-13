#!/usr/bin/env python3
"""2026-10-19 14:00 PKT (FACEBOOK ONLY): Interview Question #17 — Why 301 vs 302 vs 307 breaks POST redirects.
Style WHITEBOARD (v4 doodle/grid): fb_10:30 today is code/ide and the previous Reel overall is that code Reel, so
whiteboard is allowed (no whiteboard twice) and differs from the previous FB layout. Calendar fb_14:00 'Docker image vs
container' was skipped (already published on IG 2026-09-19, reels/reel-docker-images-vs-containers); the calendar's
fb_10:30 redirect topic moved here. Real output on screen by ~5s.
    /workspace/.venv-ig/bin/python reels/reel-http-302-post-becomes-get/build.py --style whiteboard --platform facebook [--plan]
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
LOOP = "Still using 302 for posts?"
TITLE_CARD = "302 turned\nPOST into GET"
BROKEN = ['log(await post(302, "id=7"));']
FIXED = ['log(await post(307, "id=7"));', 'log(await post(308, "id=7"));']

SEGMENTS = [
    # Spoken hook (auto-picked negative_contrast, 11 words) fully inside segment 1; segment 2 opens on the proof.
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="Interview Question #17", tone="alert",
                    sub="the body never arrived", sub_at="received", stamp="BODY GONE", stamp_at="Why")),
    R.Segment("demo", "Real server, real fetch: after a 302, the server sees get, with an empty body.",
              R.Code(BROKEN, file="client.js", lang="js", marks=[(1, "bad", "after")],
                     output=["302 -> GET, body empty"], output_at="fetch", output_tone="bad",
                     label="BODY GONE", label_at="sees", title="real server, real fetch")),
    R.Segment("analogy", "Like a store that moved: you follow the sign next door, but leave your cart behind.",
              R.Steps(["the store moved", "sign: go next door", "you walk over", "your cart stays behind"],
                      at=["store", "sign", "door", "cart"], title="like a store that moved", good=False)),
    R.Segment("how1", "On a 301 or 302, browsers and fetch may switch post to get, and drop the body.",
              R.Flow(["post + body", "301 or 302", "get, no body"], at=[None, "or", "drop"], burst_at="browsers", burst_label="browsers + fetch",
                     title="what 301 and 302 do", note="method changed", note_at="switch")),
    R.Segment("how2", "A 307 or 308 must keep the method and the body.",
              R.Flow(["post + body", "307 or 308", "post + body"], at=[None, "or", "body"],
                     title="what 307 and 308 do", good=True, note="nothing dropped", note_at="keep")),
    R.Segment("fix", "The fix: moving an endpoint that takes posts? Answer 307 if temporary, 308 if permanent.",
              R.Code(FIXED, file="client.js", lang="js", marks=[(1, "good", "temporary"), (2, "good", "308")],
                     output=["307 -> POST, body kept", "308 -> POST, body kept"], output_at="Answer", output_tone="good",
                     label="BODY KEPT", label_at="posts", label_tone="good", title="the fix: 307 or 308")),
    R.Segment("summary", "The old codes may switch to get. The newer ones never do.",
              R.Versus("301 / 302", "307 / 308", a_sub="post becomes get", b_sub="post stays post",
                       a_label="may switch", b_label="keeps method", question="moving a post?",
                       a_at="switch", b_at="newer", winner="b", winner_at="never")),
    R.Segment("cta", "Share this with your API team. Which keeps the body: 302, or 307?",
              R.Cta("302 or\n307?", at="or", sub="share it with your team", sub_at="Which")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #17", text_at="using",
                    sub="now you know", sub_at="posts", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why 301 vs 302 vs 307 breaks POST redirects (Interview Question #17)",
    seo_topic="301 vs 302 redirect vs 307 308 post becomes get body lost http redirect interview question",
    search_phrase="301 vs 302 redirect",
    caption_line1="301 vs 302 redirect: why your post turns into a get (Interview Question 17)\n"
                  "On 301 and 302, browsers and fetch switch a post to get and drop the body. 307 and 308 keep both.",
    caption_cta="Share this with your team: which redirect keeps the body, 302 or 307?",
    caption_question="",
    alt_text="Whiteboard doodle explainer for Interview Question 17, why 301 and 302 redirects break POST requests. A "
             "real local Node.js server answers /old/302 with Location /new; Node's built-in fetch follows it and the "
             "server receives GET with an empty body. Like a store that moved: the sign says go next door, you walk "
             "over, but leave your cart behind. For historical reasons, browsers and fetch change POST to GET on 301 "
             "and 302 and drop the body; 307 and 308 must keep the method and body. The fix: answer 307 for temporary "
             "or 308 for permanent moves of POST endpoints; the demo prints POST, body kept for both.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "302 turned POST into GET" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "sent POST, got GET? -> real server output '302 -> GET, body empty' by ~5s -> store moved, cart "
                     "left behind -> 301/302 may switch to GET -> 307/308 keep method + body -> answer 307/308",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["RFC 9110 15.4.2 (301) and 15.4.3 (302): 'For historical reasons, a user agent MAY change the request "
             "method from POST to GET for the subsequent request.' 15.4.8 (307) and 15.4.9 (308): the user agent MUST "
             "NOT change the request method. https://www.rfc-editor.org/rfc/rfc9110#section-15.4",
             "WHATWG Fetch Standard, HTTP-redirect fetch step: if status is 301 or 302 and the method is POST (or 303 "
             "and not GET/HEAD), set method to GET and body to null. https://fetch.spec.whatwg.org/#http-redirect-fetch",
             "MDN 307 Temporary Redirect / 308 Permanent Redirect: method and body are not changed. "
             "https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/307",
             "assets/demo.js (Node v20.19.2 built-in fetch against a real http server on 127.0.0.1): 301 -> GET, body "
             "empty; 302 -> GET, body empty; 307 -> POST, body kept; 308 -> POST, body kept."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["node", "assets/demo.js"],
                             expect=["301 -> GET, body empty\n302 -> GET, body empty\n307 -> POST, body kept\n"
                                     "308 -> POST, body kept\n"],
                             source="assets/demo.js")],
    hashtags=["#webdeveloper", "#developer", "#codinglife", "#technology", "#programming"],
    cover_title="HTTP 302 BREAKS POST",
    cover_kicker="",
    cover_topic_key="redirect",
    slot_note="2026-10-19 14:00 PKT fb_14:00 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
