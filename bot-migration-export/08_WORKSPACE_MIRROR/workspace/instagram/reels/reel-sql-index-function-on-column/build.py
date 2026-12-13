#!/usr/bin/env python3
"""2026-10-21 14:00 PKT (FACEBOOK ONLY): Interview Question #23 — Why your SQL index isn't used (function on the column).
Style WHITEBOARD (v4 doodle/grid): differs from same-day fb_10:30 code (previous FB Reel); previous Reel overall is code,
so no whiteboard twice in a row; the day's 3 Reels are quiz / code / whiteboard. Topic pulled from calendar 2026-10-23
fb_10:30 (10-22 fb_14:00 'cookies vs localStorage' skipped: a 'which one to use' comparison with no concrete wrong
output, per the 2026-10-20 48h fix). Real SQLite plan 'SCAN users' on screen by ~6s.
    /workspace/.venv-ig/bin/python reels/reel-sql-index-function-on-column/build.py --style whiteboard --platform facebook [--plan]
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
LOOP = "Still wrapping your indexed column in a function?"
TITLE_CARD = "SQL index skipped:\n100,000 rows read"
BROKEN = [l for l in (HERE / "assets" / "broken.sql").read_text().splitlines() if l.strip()]
FIXED = [l for l in (HERE / "assets" / "fixed.sql").read_text().splitlines() if l.strip()][:2] + ["..."] + \
        [l for l in (HERE / "assets" / "fixed.sql").read_text().splitlines() if l.strip()][-1:]

SEGMENTS = [
    # Spoken hook (auto-picked) fully inside segment 1; title names SQL + the concrete wrong plan on frame 0.
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="Interview Question #23", tone="alert",
                    sub="plan: SCAN users", sub_at="lower,", stamp="INDEX SKIPPED", stamp_at="stops")),
    R.Segment("demo", "Run it in SQLite: the plan says scan users. Every row, even with an email index.",
              R.Code(BROKEN, file="login.sql", lang="sql", marks=[(3, "bad", "plan"), (2, "bad", "Every")],
                     output=["SCAN users"], output_at="SQLite:", output_tone="bad",
                     label="NO INDEX USED", label_at="index.", title="real SQLite plan")),
    R.Segment("analogy", "Like a phone book sorted by name. Search it in lowercase? The order can't help. You read every page.",
              R.Steps(["book sorted by name", "you ask: lowercase name", "sort order doesn't match", "read every page"],
                      at=["sorted", "lowercase?", "order", "every"], title="like a phone book", good=False)),
    R.Segment("how1", "The index stores email exactly as written, in sorted order.",
              R.Flow(["email values", "sorted index", "fast lookup"], at=[None, "exactly", "sorted"],
                     title="the index: plain email", good=True, note="only for plain email", note_at="written,")),
    R.Segment("how2", "But lower of email is a new value the index never stored. So SQL checks every row.",
              R.Flow(["lower(email)", "not in the index", "check every row", "slow"], at=["new", "never", "checks", "row."],
                     title="a function hides the column", bad_node=4, bad_label="SCAN", bad_at="row.",
                     bad_strike=False)),
    R.Segment("fix", "The fix: index the same expression, lower of email. Now the plan says search using the index.",
              R.Code(FIXED, file="login.sql", lang="sql", marks=[(1, "good", "same"), (2, "good", "lower")],
                     output=["SEARCH users USING INDEX", "idx_lower (<expr>=?)"], output_at="Now", output_tone="good",
                     label="INDEX USED", label_at="search", label_tone="good", title="the fix: expression index")),
    R.Segment("summary", "Function on the column: scan. Same function indexed: search.",
              R.Versus("lower(email)", "index on lower(email)", a_sub="no matching index", b_sub="index matches",
                       a_label="SCAN", b_label="SEARCH", question="which one uses the index?",
                       a_at="column:", b_at="indexed:", winner="b", winner_at="search.")),
    R.Segment("cta", "Send this to the dev who owns your login query. One word: scan, or search?",
              R.Cta("lower(email): SCAN\nindex lower(email): SEARCH", at="dev", sub="scan or search?", sub_at="word:")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #23", text_at="wrapping",
                    sub="now you know", sub_at="function?", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why your SQL index isn't used (function on the column) (Interview Question #23)",
    seo_topic="sql index not used function on column lower(email) expression index full table scan sql indexing interview question",
    search_phrase="sql index",
    caption_line1="SQL index not used? Why lower(email) makes your query scan every row (Interview Question 23)\n"
                  "The index stores email as written. lower(email) is a new value it never stored, so SQL reads every row. "
                  "Index the same expression instead.",
    caption_cta="Send this to whoever owns your login query: does it scan or search?",
    caption_question="",
    alt_text="Whiteboard doodle explainer for Interview Question 23, why a SQL index is not used when the column is "
             "wrapped in a function. login.sql runs EXPLAIN QUERY PLAN SELECT * FROM users WHERE lower(email) = "
             "'ana@x.io' on a users table with an index on email; SQLite answers SCAN users, a full scan of all 100,000 "
             "rows. Like a phone book sorted by name: ask for lowercase names and the sorting can't help, so you read "
             "every page. The index stores email exactly as written; lower(email) is a new value it never stored. "
             "The fix: CREATE INDEX idx_lower ON users(lower(email)); now the plan says SEARCH users USING INDEX idx_lower.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "SQL index skipped: 100,000 rows read" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "lower(email) and the index stops working? -> real SQLite plan SCAN users by ~6s -> phone book -> "
                     "index stores plain email -> lower(email) is a new value -> expression index -> SEARCH",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 4, "S": 5, "F": 5},
    sources=["SQLite docs, Indexes On Expressions: an index on an expression is used only when the same expression "
             "appears in the WHERE clause. https://www.sqlite.org/expridx.html",
             "SQLite docs, EXPLAIN QUERY PLAN: 'SCAN' = full table scan, 'SEARCH ... USING INDEX' = index lookup. "
             "https://www.sqlite.org/eqp.html",
             "PostgreSQL docs 11.7 Indexes on Expressions: lower(col1) = 'value' can use an index on (lower(col1)); "
             "a plain index on col1 is not used for it. https://www.postgresql.org/docs/current/indexes-expressional.html",
             "MySQL 8.0 docs, Functional Key Parts (8.0.13+). https://dev.mysql.com/doc/refman/8.0/en/create-index.html#create-index-functional-key-parts",
             "assets/run_demo.py (Python sqlite3, SQLite 3.46.1, in-memory users table with 100,000 rows and "
             "idx_email): broken.sql -> SCAN users; plain email = ... -> SEARCH users USING COVERING INDEX idx_email; "
             "fixed.sql (index on lower(email)) -> SEARCH users USING INDEX idx_lower (<expr>=?)."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["python3", "assets/run_demo.py"],
                             expect=["-- function on the column (broken):\nSCAN users\n",
                                     "-- expression index (fixed):\nSEARCH users USING INDEX idx_lower (<expr>=?)\n",
                                     "-- rows in table: 100000\n"],
                             source="assets/shown.sql")],
    hashtags=["#codinglife", "#programmer", "#computerscience", "#tech", "#developer"],
    cover_title="SQL INDEX IGNORED",
    cover_kicker="",
    cover_topic_key="sql",
    slot_note="2026-10-21 14:00 PKT fb_14:00 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
