#!/usr/bin/env python3
"""Reel A 2026-10-02 (ASAP slot, Facebook only): 401 vs 403. Builder: pipeline/build_reel_v4.py (format versus)."""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    R.Segment("hook", "Four oh one or four oh three? Most devs get this wrong.",
              R.Big("401 OR\n403?", kicker="HTTP INTERVIEW TRAP", sub="MOST DEVS GET IT WRONG", sub_at="devs", stamp="QUIZ", stamp_at="wrong")),
    R.Segment("meaning", "Four oh one means: who are you? Four oh three means: I know you, and the answer is no.",
              R.Versus("401", "403", a_sub="WHO ARE YOU?", b_sub="I KNOW YOU. NO.", a_label="UNAUTHORIZED",
                       b_label="FORBIDDEN", question="SAME ERROR?", a_at="who", b_at="know")),
    R.Segment("rule", "The rule: missing or expired token, send four oh one. Logged in but not allowed, send four oh three.",
              R.Steps(["NO TOKEN", "SEND 401", "NOT ALLOWED", "SEND 403"], at=["missing", "one", "logged", "three"],
                      title="THE RULE")),
    R.Segment("trap", "The tell: a fresh login can fix a four oh one. A four oh three needs more permission.",
              R.Big("NEW\nLOGIN?", kicker="THE TELL", text_at="fresh", sub="FIXES 401, NOT 403", sub_at="one",
                    stamp="NEEDS ACCESS", stamp_at="three", tone="info")),
    R.Segment("cta", "So, who are you, versus no. Send this to the dev who returns four oh three for everything.",
              R.Cta("401 = WHO? 403 = NO.", sub="Send this to your API dev", at=("who", 0), sub_at="dev")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="401 vs 403: Unauthorized vs Forbidden",
    seo_topic="401 vs 403 http status codes api authentication",
    caption_line1="401 vs 403 explained: Unauthorized means who are you, Forbidden means no",
    caption_cta="Save this for your next interview. Follow @bytecodemedia for daily dev tips.",
    alt_text="401 vs 403 explained: 401 Unauthorized means the server does not know who you are (missing or expired "
             "credentials); 403 Forbidden means it knows who you are but you are not allowed.",
    hook={"options": [
        {"formula": "interview trap / you're doing it wrong", "spoken": "Four oh one or four oh three? Most devs get this wrong.",
         "screen": "401 OR 403?", "score": 18},
        {"formula": "myth bust", "spoken": "Four oh one and four oh three are not the same error.",
         "screen": "401 ≠ 403", "score": 16},
        {"formula": "relatable pain", "spoken": "Your API returns four oh three for everything. That's a bug.",
         "screen": "403 FOR EVERYTHING?", "score": 15}],
        "chosen": 0, "reason": "two famous numbers on frame 0 + a quiz question = instant self-test, matches spoken words",
        "open_loop": "which one is right? -> 401 = who are you, 403 = I know you, no; paid off with the login tell"},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["RFC 9110 (HTTP Semantics) §15.5.2 401 Unauthorized: request lacks valid authentication credentials; "
             "server MUST send WWW-Authenticate. https://www.rfc-editor.org/rfc/rfc9110#name-401-unauthorized",
             "RFC 9110 §15.5.4 403 Forbidden: server understood the request but refuses to fulfill it; if credentials "
             "were provided they are insufficient; client SHOULD NOT repeat with the same credentials. "
             "https://www.rfc-editor.org/rfc/rfc9110#name-403-forbidden",
             "MDN: 401 Unauthorized / 403 Forbidden reference pages."],
    topic_type="vs",
    format="versus",
    voice="en-US-ChristopherNeural",
    music="quiz_pizzicato_96bpm",
    cover_title="401 VS 403",
    cover_kicker="who are you vs no",
    slot_note="2026-10-02 Reel A (ASAP, Facebook only)",
)

if __name__ == "__main__":
    R.main(SPEC)
