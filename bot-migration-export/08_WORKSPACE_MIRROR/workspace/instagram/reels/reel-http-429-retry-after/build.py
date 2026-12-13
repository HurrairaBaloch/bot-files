#!/usr/bin/env python3
"""2026-10-21 10:30 PKT (FACEBOOK ONLY): Interview Question #22 — What HTTP 429 and Retry-After mean for your API.
Style CODE (v4 full-screen IDE): previous FB Reel was whiteboard (2026-10-20 fb_14:00 var loop) and the previous Reel
overall is today's IG quiz, so neither whiteboard nor quiz. Topic pulled from calendar 2026-10-22 fb_10:30 (next unused).
Real output 200 / 429 / 429 / 429 on screen by ~6s (code-style rule: <= 6.0s).
    /workspace/.venv-ig/bin/python reels/reel-http-429-retry-after/build.py --style code --platform facebook [--plan]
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
LOOP = "Still retrying 429s instantly?"
TITLE_CARD = "HTTP 429:\n3 calls blocked"
BROKEN = ["for (let i = 0; i < 4; i++) {", "  const res = await fetch(url);", "  console.log(res.status);", "}"]
FIXED = ["// sleep: node:timers/promises", "if (res.status === 429) {", "  const sec = res.headers",
         "    .get(\"retry-after\");", "  await sleep(sec * 1000);", "  res = await fetch(url);", "}"]

SEGMENTS = [
    # Spoken hook (auto-picked) fully inside segment 1; title names HTTP + a concrete wrong result on frame 0.
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="HTTP · Interview Question #22", tone="alert",
                    sub="429, 429, 429", sub_at="instantly", stamp="TOO MANY", stamp_at="again")),
    R.Segment("demo", "Run it: four calls in a row. 200, then three 429s.",
              R.Code(BROKEN, file="calls.mjs", lang="js",
                     marks=[(2, "bad", "calls"), (3, "bad", "row."), (1, "bad", "three")], output=["200", "429", "429", "429"],
                     output_at="it", output_tone="bad", focus=3, focus_at="429s.",
                     title="real Node output")),
    R.Segment("analogy", "Like a ticket counter serving one person a second. Push in early? Come back in a second.",
              R.Steps(["one person per second", "you push in early", "\"come back in 1s\"", "push again: same answer"],
                      at=["counter", "Push", "Come", "second."], title="like a ticket counter", good=False)),
    R.Segment("how1", "429 means Too Many Requests. This API allows one call per second.",
              R.Flow(["4 calls at once", "limit: 1 per second", "429 Too Many"], at=["means", "allows", "second."],
                     title="429 = Too Many Requests", note="you sent 4 at once", note_at="Many")),
    R.Segment("how2", "The reply says Retry-After: one second. Retry sooner, and it's 429 again.",
              R.Flow(["429 reply", "Retry-After: 1", "retry now", "429 again"], at=["says", "one", "sooner,", "again."],
                     title="the server told you when", bad_node=4, bad_label="429", bad_at="again.",
                     bad_strike=False)),
    R.Segment("fix", "The fix: sleep for Retry-After, then retry. Now every call gets 200.",
              R.Code(FIXED, file="calls.mjs", lang="js",
                     marks=[(3, "good", "sleep"), (5, "good", "then"), (6, "good", "retry.")],
                     output=["200", "200", "200", "200"], output_at="Now", output_tone="good",
                     title="the fix: wait Retry-After")),
    R.Segment("summary", "Retry now, you get 429, but wait first, and you get 200.",
              R.Versus("retry now", "wait", a_sub="429, 429, 429", b_sub="Retry-After, then 200",
                       a_label="blocked", b_label="200", question="which one gets through?",
                       a_at="now,", b_at="wait", winner="b", winner_at="200.")),
    R.Segment("cta", "Save this for your next API interview. One word: retry, or wait?",
              R.Cta("retry now: 429\nwait Retry-After: 200", at="next", sub="retry or wait?", sub_at="word:")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="HTTP · Interview Question #22", text_at="retrying",
                    sub="now you know", sub_at="instantly?", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="What HTTP 429 and Retry-After mean for your API (Interview Question #22)",
    seo_topic="429 too many requests http 429 error retry-after header rate limit retry api interview question",
    search_phrase="429 too many requests",
    caption_line1="429 Too Many Requests: why retrying right away keeps failing (Interview Question 22)\n"
                  "The API allows 1 call per second. The 429 reply has a Retry-After header that says how long to wait. "
                  "Wait that long, then retry.",
    caption_cta="Comment one word: when your API gets a 429, retry or wait?",
    caption_question="",
    alt_text="Full-screen code editor explainer for Interview Question 22, what HTTP 429 and Retry-After mean. "
             "calls.mjs sends four fetch calls in a row to a local API that allows one call per second; Node prints "
             "200, 429, 429, 429. Like a ticket counter serving one person a second: push in early and you hear come "
             "back in a second. 429 means Too Many Requests, and the reply has a Retry-After header, here 1 second. "
             "Retrying right away just gets 429 again. The fix: read Retry-After, sleep that long, then retry; all "
             "four calls get 200.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "HTTP 429: 3 calls blocked" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "retried a 429 and failed again? -> real Node output 200/429/429/429 by ~6s -> ticket counter -> "
                     "429 = Too Many Requests -> Retry-After says when -> sleep Retry-After then retry -> all 200",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["RFC 6585 §4 (429 Too Many Requests): the user has sent too many requests in a given amount of time; the "
             "response MAY include a Retry-After header indicating how long to wait before making a new request. "
             "https://www.rfc-editor.org/rfc/rfc6585#section-4",
             "RFC 9110 §10.2.3 Retry-After: value is an HTTP-date or a number of seconds (delay-seconds). "
             "https://www.rfc-editor.org/rfc/rfc9110#section-10.2.3",
             "MDN 429 Too Many Requests and Retry-After. https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429",
             "Scope note: the Reel's API is a local demo server limited to 1 request per second that sends "
             "Retry-After: 1 (seconds form); real APIs set their own limits and may send an HTTP-date instead.",
             "assets/run_demo.mjs (Node v20.19.2, real http server on 127.0.0.1 + fetch): demo.mjs -> 200 429 429 429; "
             "fix.mjs (sleep Retry-After seconds, then retry) -> 200 200 200 200."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["node", "assets/run_demo.mjs"],
                             expect=["-- retry right away (broken):\n200\n429\n429\n429\n-- wait Retry-After (fixed):\n200\n200\n200\n200\n"],
                             source="assets/all_shown.mjs"),
                 R.CodeCheck(cmd=["node", "assets/fix.mjs"], expect=["200\n200\n200\n200\n"])],
    hashtags=["#coding", "#developer", "#webdeveloper", "#softwareengineer", "#technology"],
    cover_title="HTTP 429: WAIT, DON'T RETRY",
    cover_kicker="",
    cover_topic_key="api",
    slot_note="2026-10-21 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="code",
)

import v4.formats.ide as _IDE
_IDE.SHOW_GIT_JOKE = False          # CD REVISE 2026-10-18: no stock git joke line on the CTA terminal

if __name__ == "__main__":
    R.main(SPEC)
