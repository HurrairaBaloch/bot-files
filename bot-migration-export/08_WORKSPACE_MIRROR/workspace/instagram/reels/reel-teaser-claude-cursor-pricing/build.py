#!/usr/bin/env python3
"""2026-10-15 13:00 PKT EXTRA teaser (IG + FB, same video, user-approved) for the long video
'Claude Code vs Cursor Pricing: Stop Overpaying for AI Coding' https://youtu.be/EqL0rSYmgjo. Style WHITEBOARD
(10:00/10:30 that day are quiz, so no repeat). Prices verified on official pages 2026-10-14.
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent
HOOK = "You pay for Cursor, but Claude models in it cost extra, at API prices."
LOOP = "Comment one word: money or time? Full breakdown on our YouTube: ByteCode Media."

SEGMENTS = [
    R.Segment("hook", HOOK,
              R.Big("Plan won't\ncover Claude", kicker="AI coding pricing", tone="alert",
                    sub="extra bill", sub_at="Claude", stamp="EXTRA", stamp_at="API")),
    R.Segment("cursor", "Cursor Premium: thirty dollars a month. Outside models cost extra.",
              R.Big("$30 / month", kicker="Cursor Premium", text_at="thirty",
                    sub="+ outside models", sub_at="Outside", stamp="API PRICE", stamp_at="extra", tone="alert")),
    R.Segment("claude", "Claude Pro: twenty dollars, Claude Code included.",
              R.Big("$20 / month", kicker="Claude Pro", text_at="twenty",
                    sub="Claude Code included", sub_at="included", tone="good")),
    R.Segment("limits", "Catch: limits reset every five hours, plus weekly.",
              R.Big("5-hour reset", kicker="Catch", text_at="five",
                    sub="+ weekly limit", sub_at="weekly", tone="info")),
    R.Segment("gotcha", "One meters your money. The other, your time.",
              R.Versus("MONEY", "TIME", a_label="Cursor", b_label="Claude", question="WHICH WALL?",
                       a_at="money", b_at="time")),
    R.Segment("ask", "Comment one word: money or time?",
              R.Cta("Money or\ntime?", sub="one word below", sub_at="money")),
    R.Segment("loop", "Full breakdown on our YouTube: ByteCode Media.",
              R.Big("Full video", kicker="On YouTube", text_at="breakdown", sub="ByteCode Media", sub_at="ByteCode", tone="good")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Teaser: Claude Code vs Cursor pricing",
    seo_topic="claude code vs cursor pricing ai coding tools cost limits",
    search_phrase="claude code vs cursor pricing",
    caption_line1="Claude code vs cursor pricing: which one actually costs you less?",
    caption_cta="Comment one word: money or time?",
    caption_question="",
    alt_text="Whiteboard doodle teaser comparing AI coding tool pricing. Cursor Premium costs 30 dollars a month and "
             "third-party models like Claude are billed separately at API list price. Claude Pro costs 20 dollars a "
             "month with Claude Code included, with usage limits that reset every five hours plus a weekly cap. "
             "One meters money, the other meters time. Full breakdown on the ByteCode Media YouTube channel.",
    hook={"options": [
        {"formula": "mistake", "spoken": HOOK, "screen": "Plan won't cover Claude", "score": 22},
        {"formula": "result-first", "spoken": "You can pay thirty dollars for Cursor and still get a second bill for Claude.",
         "screen": "SECOND BILL", "score": 20},
        {"formula": "open loop", "spoken": "You think twenty dollars buys unlimited AI coding? One tool runs out of money, one runs out of time.",
         "screen": "WHICH WALL?", "score": 19},
        {"formula": "stat", "spoken": "Your Claude Pro plan resets every five hours, and that changes which tool is cheaper.",
         "screen": "5-HOUR WALL", "score": 17},
        {"formula": "question", "spoken": "Are you overpaying for AI coding because you picked the wrong pricing model?",
         "screen": "OVERPAYING?", "score": 16}],
        "chosen": 0, "reason": "concrete cost mistake + stakes (extra bill) in the first line",
        "open_loop": "extra bill -> $30 vs $20 -> 5-hour + weekly limits -> money vs time -> full video",
        "loop_line": LOOP},
    topic_score={"B": 4, "T": 5, "E": 4, "S": 5, "F": 4},
    sources=["https://cursor.com/pricing (fetched 2026-10-14): Premium $30/month; third-party models available in Cursor at "
             "API list price, billed separately by usage, not included in the monthly price; allowance refreshes weekly.",
             "https://claude.com/pricing (fetched 2026-10-14): Pro $20 billed monthly ($17/mo annual); Claude Code included "
             "in all paid plans; limits reset on a rolling five-hour window, paid plans add weekly limits; usage credits "
             "at API rates after the limit."],
    topic_type="ai_news",
    code_checks=[],
    hashtags=["#coding", "#programming", "#developer", "#softwareengineer", "#100daysofcode"],
    cover_title="SECOND BILL",
    cover_kicker="",
    slot_note="2026-10-15 13:00 PKT ig_13:00 + fb_13:00 (same teaser, approved)",
    platform="instagram",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
