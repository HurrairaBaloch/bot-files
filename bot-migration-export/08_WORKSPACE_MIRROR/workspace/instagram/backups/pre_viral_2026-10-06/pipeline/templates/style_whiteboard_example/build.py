#!/usr/bin/env python3
"""TEMPLATE (copied from reels/_style_tests, 2026-10-06). Copy to reels/<slug>/build.py and replace topic, segments, slot, platform, caption, hashtags. Originally a STYLE TEST: WHITEBOARD style + Kokoro af_heart. Topic: CORS error (week-plan FB row).
    /workspace/.venv-ig/bin/python reels/_style_tests/wb-cors/build.py --style whiteboard --platform facebook --sample
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    # Hook = interview question, payoff text full size on frame 0 (text_at=None).
    R.Segment("hook", "Interview question: why does your API work in Postman, but fail in Chrome?",
              R.Big("POSTMAN OK.\nCHROME BLOCKED.", kicker="INTERVIEW QUESTION",
                    sub="WHY?", sub_at="why", stamp="CORS", stamp_at="Postman", tone="info")),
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
    R.Segment("tip", "Interview tip: a wildcard origin doesn't work with cookies or credentials.",
              R.Big("* + COOKIES", kicker="INTERVIEW TIP", text_at="wildcard", sub="NOT ALLOWED",
                    sub_at="cookies", stamp="CREDENTIALS", stamp_at="credentials", tone="alert")),
    R.Segment("cta", "Four steps, one header. Save this for your next frontend interview.",
              R.Cta("4 STEPS. 1 HEADER.", sub="Save for your next interview", sub_at="Save")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="CORS error explained: works in Postman, fails in the browser",
    seo_topic="cors error explained access-control-allow-origin preflight browser",
    caption_line1="CORS error explained: why your API works in Postman but fails in the browser",
    caption_cta="Save this for your next interview and follow @bytecodemedia for daily dev tips.",
    caption_question="Which CORS error cost you the most time?",
    alt_text="Whiteboard explainer: the browser compares origins (scheme, host, port), sends an OPTIONS preflight "
             "before a JSON POST, needs Access-Control-Allow-Origin from the server, otherwise blocks JavaScript from "
             "reading the response. Postman and curl don't enforce CORS. A wildcard origin can't be used with credentials.",
    hook={"options": [
        {"formula": "interview question", "spoken": "Interview question: why does your API work in Postman, but fail in Chrome?",
         "screen": "POSTMAN OK. CHROME BLOCKED.", "score": 19},
        {"formula": "relatable pain", "spoken": "Your API works in Postman but fails in the browser.",
         "screen": "WORKS IN POSTMAN. FAILS IN CHROME.", "score": 18},
        {"formula": "X steps promise", "spoken": "Four steps explain every CORS error.",
         "screen": "4 STEPS. 1 ERROR.", "score": 16}],
        "chosen": 0, "reason": "interview framing in the first second + the pain on frame 0",
        "open_loop": "why? -> 4 steps: origin, preflight, header, browser blocks"},
    topic_score={"B": 5, "T": 4, "E": 4, "S": 5, "F": 5},
    sources=["MDN: Cross-Origin Resource Sharing (CORS) — preflight for non-simple requests (e.g. Content-Type "
             "application/json), Access-Control-Allow-Origin, credentialed requests can't use '*'. "
             "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS",
             "MDN: Same-origin policy — origin = scheme + host + port. "
             "https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy"],
    topic_type="backend",
    hashtags=["#cors", "#api", "#webdevelopment", "#frontend", "#backend"],
    cover_title="CORS ERROR",
    cover_kicker="4 steps, 1 header",
    slot_note="STYLE TEST (throwaway) — not for publishing",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
