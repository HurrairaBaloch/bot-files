#!/usr/bin/env python3
"""TEMPLATE (copied from reels/_style_tests, 2026-10-06; hook/caption/cover updated 2026-10-06 for the VIRAL PLAYBOOK
checks in pipeline/viral_checks.py: hook 9-24 words with "you" in the first 6, on-screen text != spoken words, cover <= 3
words not in the caption, ONE caption CTA, no hype words, <= 2 ALL-CAPS words). Copy to reels/<slug>/build.py and replace topic, segments, slot, platform, caption, hashtags. Originally a STYLE TEST: WHITEBOARD style + Kokoro af_heart. Topic: CORS error (week-plan FB row).
    /workspace/.venv-ig/bin/python reels/_style_tests/wb-cors/build.py --style whiteboard --platform facebook --sample
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    # Spoken hook: 9-24 words, "you" in the first 6, names the mistake, opens a question; on-screen text full size on
    # frame 0 (text_at=None) and in DIFFERENT words from the spoken line.
    # The hook (hook["options"][chosen]["spoken"]) may span the first 2 segments: a 9-24-word hook needs a visual
    # change every beat (<= 2.8 s).
    R.Segment("hook", "Your API works in Postman but fails in Chrome,",
              R.Big("THE BROWSER\nSAID NO", kicker="CORS, IN 4 STEPS",
                    sub="BUT WHY?", sub_at="Chrome", stamp="CORS", stamp_at="Postman", tone="info")),
    R.Segment("wrong", "so you start debugging the wrong thing.",
              R.Big("YOUR CODE?", kicker="DEBUGGING", sub="WRONG PLACE", sub_at="wrong", tone="alert")),
    R.Segment("who", "Who is actually blocking the request?",
              R.Versus("YOUR API", "BROWSER", a_label="SERVER", b_label="CLIENT", question="WHO BLOCKS IT?",
                       a_at="actually", b_at="request")),
    R.Segment("origin", "Step one: the browser checks the scheme, the host, and the port. All three must match.",
              R.Steps(["scheme: https", "host: app.com", "port: 443"], at=["scheme", "host", "port"],
                      title="SAME ORIGIN?")),
    R.Segment("preflight", "Step two: before a JSON POST, the browser sends an OPTIONS request first. That's the preflight.",
              R.Flow(["BROWSER", "OPTIONS", "YOUR API"], at=["JSON", "OPTIONS", "preflight"],
                     note="asks first", note_at="first")),
    R.Segment("header", "Step three: the server replies with one header. Access control allow origin, set to your site.",
              R.Big("Access-Control-\nAllow-Origin", kicker="STEP 3 · SERVER", text_at="header", sub="https://app.com",
                    sub_at="site", stamp="REQUIRED", stamp_at="allow", tone="good")),
    R.Segment("blocked", "Step four: no header? The browser blocks your JavaScript from reading the response.",
              R.Big("BLOCKED", kicker="STEP 4 · BROWSER", text_at="blocks", sub="JS CAN'T READ IT",
                    sub_at="reading", tone="alert")),
    R.Segment("postman", "And Postman? Postman and curl never check CORS. Only the browser enforces it.",
              R.Versus("NO CHECK", "ENFORCES", a_label="POSTMAN", b_label="BROWSER", question="WHO CHECKS?",
                       a_at="never", b_at="browser")),
    # (2026-10-06: the "wildcard + cookies" tip segment was cut to keep the Reel under 60 s with the longer hook)
    # ONE CTA, then the last line loops back into the hook.
    R.Segment("cta", "Four steps, one header. Save this for the next blocked request.",
              R.Cta("4 STEPS. 1 HEADER.", sub="Save for next time", sub_at="Save")),
    R.Segment("loop", "Because next time, your API will work in Postman and fail in Chrome again.",
              R.Big("POSTMAN: YES\nCHROME: NO", kicker="NEXT TIME", sub="NOW YOU KNOW WHY", sub_at="API",
                    stamp="AGAIN", stamp_at="fail")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="CORS error explained: works in Postman, fails in the browser",
    seo_topic="cors error explained access-control-allow-origin preflight browser",
    search_phrase="CORS error explained",
    caption_line1="CORS error explained: why your API works in Postman but not in Chrome",
    caption_cta="Save this for the next time a request gets blocked.",   # ONE CTA; @bytecodemedia appended as a mention
    alt_text="Whiteboard explainer: the browser compares origins (scheme, host, port), sends an OPTIONS preflight "
             "before a JSON POST, needs Access-Control-Allow-Origin from the server, otherwise blocks JavaScript from "
             "reading the response. Postman and curl don't enforce CORS. A wildcard origin can't be used with credentials.",
    hook={"options": [   # write 5, keep the best (9-24 words, "you" in first 6, specific, names a cost or mistake)
        {"formula": "relatable pain + question", "spoken": "Your API works in Postman but fails in Chrome, so you start "
         "debugging the wrong thing. Who is actually blocking the request?", "screen": "THE BROWSER SAID NO", "score": 22},
        {"formula": "interview question", "spoken": "Your interviewer asks why an API works in Postman but fails in "
         "Chrome. What do you answer?", "screen": "POSTMAN ✓  CHROME ✗", "score": 20},
        {"formula": "wasted time", "spoken": "You spent an hour changing your API code, and the CORS error is "
         "still there. What did you miss?", "screen": "ONE MISSING HEADER", "score": 19},
        {"formula": "X steps", "spoken": "You can fix almost any CORS error once you know these four steps. "
         "Which one is failing?", "screen": "4 STEPS", "score": 17},
        {"formula": "myth", "spoken": "You think the server blocked your request. It never even saw the real "
         "one. So who did?", "screen": "NOT THE SERVER", "score": 17}],
        "chosen": 0, "reason": "names the mistake (debugging the wrong thing), opens 'who blocks it?'; on-screen uses "
                               "other words",
        "open_loop": "who? -> 4 steps: origin, preflight, header, browser blocks",
        "loop_line": "Because next time, your API will work in Postman and fail in Chrome again."},
    topic_score={"B": 5, "T": 4, "E": 4, "S": 5, "F": 5},
    sources=["MDN: Cross-Origin Resource Sharing (CORS) — preflight for non-simple requests (e.g. Content-Type "
             "application/json), Access-Control-Allow-Origin, credentialed requests can't use '*'. "
             "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS",
             "MDN: Same-origin policy — origin = scheme + host + port. "
             "https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy"],
    topic_type="backend",
    hashtags=["#cors", "#api", "#webdevelopment", "#frontend", "#backend"],
    cover_title="BROWSER SAYS NO",   # <= 3 words, none of them in the caption
    cover_kicker="",                 # kicker words count toward the 3-word cover limit
    slot_note="STYLE TEST (throwaway) — not for publishing",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
