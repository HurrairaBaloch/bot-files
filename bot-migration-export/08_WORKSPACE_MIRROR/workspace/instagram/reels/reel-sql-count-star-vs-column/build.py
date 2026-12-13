#!/usr/bin/env python3
"""2026-10-20 10:30 PKT (FACEBOOK ONLY): Interview Question #19 — Why COUNT(*) and COUNT(column) don't match.
Style QUIZ (v4 versus/redteal): previous FB Reel was whiteboard (2026-10-19 fb_14:00 302 redirect) and the previous Reel
overall is today's IG code (ide/dark), so neither whiteboard nor code. Topic pulled from calendar 2026-10-21 fb_10:30
(10-20 fb_10:30 'LLM forgets the start of the chat' skipped: overlaps published reels/reel-context-window).
Real result (5 then 3) on screen by ~6s.
    /workspace/.venv-ig/bin/python reels/reel-sql-count-star-vs-column/build.py --style quiz --platform facebook [--plan]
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
LOOP = "Still counting a column for users?"
TITLE_CARD = "SQL COUNT: 3,\ntable has 5"
BROKEN = [l for l in (HERE / "assets" / "broken.sql").read_text().splitlines() if l.strip()]
FIXED = [l for l in (HERE / "assets" / "fixed.sql").read_text().splitlines() if l.strip()]

SEGMENTS = [
    # Spoken hook (auto-picked stakes_address) fully inside segment 1; segment 2 opens on the proof.
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="SQL · Interview Question #19", tone="alert",
                    sub="2 users missing", sub_at="lost", stamp="WHERE'D 2 GO?", stamp_at="query")),
    R.Segment("demo", "Run it: count star says 5. Count of email says 3.",
              R.Code(BROKEN, file="report.sql", lang="sql",
                     marks=[(1, "good", "says"), (2, "bad", "email")], output=["5", "3"], output_at="star",
                     output_tone="bad", label="2 USERS GONE", label_at="3.", title="run it in SQLite")),
    R.Segment("analogy", "Like a class register. Count the students: 5. Count the phone numbers written down: only 3.",
              R.Steps(["5 students", "3 phone numbers", "2 left blank", "two different counts"],
                      at=["students", "phone", "written", "only"], title="like a class register", good=False)),
    R.Segment("how1", "Count star counts rows. Every row, even when a column is empty.",
              R.Flow(["5 rows", "COUNT(*)", "5"], at=[None, "rows.", "empty"],
                     title="COUNT(*): every row", good=True, note="nulls included", note_at="even")),
    R.Segment("how2", "Count of a column counts values that are not null. Two emails are null, so they're skipped.",
              R.Flow(["5 emails", "2 are NULL", "skipped", "3"], at=["column", "Two", "skipped", "skipped"],
                     title="COUNT(email): skips NULLs", bad_node=3, bad_label="3", bad_at="skipped",
                     bad_strike=False)),
    R.Segment("fix", "The fix: count users with count star. Need the missing emails? Star minus email gives 2.",
              R.Code(FIXED, file="report.sql", lang="sql",
                     marks=[(1, "good", "users"), (2, "good", "minus")], output=["5", "2"], output_at="star.",
                     output_tone="good", label="RIGHT NUMBERS", label_at="missing", label_tone="good",
                     title="the fix: say what you count")),
    R.Segment("summary", "Star counts every row. A column skips the nulls.",
              R.Versus("COUNT(*)", "COUNT(email)", a_sub="every row", b_sub="non-NULL values only",
                       a_label="5 users", b_label="3 emails", question="which counts users?",
                       a_at="every", b_at="column", winner="a", winner_at="skips")),
    R.Segment("cta", "Send this to whoever builds your dashboards. One word: star, or column?",
              R.Cta("star or\ncolumn?", at="star,", sub="send it to your data team", sub_at="dashboards")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #19", text_at="counting",
                    sub="now you know", sub_at="users", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why COUNT(*) and COUNT(column) don't match (Interview Question #19)",
    seo_topic="count(*) vs count(column) sql count skips null values count star interview question",
    search_phrase="count(*) vs count(column)",
    caption_line1="count(*) vs count(column): why your count says 3 when the table has 5 rows (Interview Question 19)\n"
                  "count(*) counts every row. count(email) skips every row that has no email.",
    caption_cta="Comment below: which one counts every user, count star or count column?",
    caption_question="",
    alt_text="Split-screen quiz explainer for Interview Question 19: why COUNT(*) and COUNT(column) give different "
             "numbers. report.sql runs SELECT COUNT(*) FROM users and SELECT COUNT(email) FROM users on a users table "
             "with 5 rows where 2 emails are NULL; SQLite returns 5 and 3. Like a class register: 5 students, but "
             "only 3 phone numbers written down. COUNT(*) counts every row, even when a column is empty; COUNT(email) "
             "counts only non-NULL values, so the 2 NULL emails are skipped. The fix: count users with COUNT(*); "
             "COUNT(*) - COUNT(email) gives the 2 missing emails.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "SQL COUNT: 3, table has 5" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "signup report lost 2 users? -> real SQLite 5 vs 3 by ~6s -> class register -> COUNT(*) counts rows "
                     "-> COUNT(column) skips NULLs -> COUNT(*) for users, COUNT(*) - COUNT(email) for missing",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["SQLite docs, Built-in Aggregate Functions: 'The count(X) function returns a count of the number of times "
             "that X is not NULL in a group. The count(*) function (with no arguments) returns the total number of rows "
             "in the group.' https://www.sqlite.org/lang_aggfunc.html",
             "PostgreSQL docs 9.21 Aggregate Functions: count(*) 'Computes the number of input rows'; count(\"any\") "
             "'Computes the number of input rows in which the input value is not null'. "
             "https://www.postgresql.org/docs/current/functions-aggregate.html",
             "MySQL 8.0 docs, COUNT(expr): 'Returns a count of the number of non-NULL values of expr'; COUNT(*) 'returns a "
             "count of the number of rows retrieved, whether or not they contain NULL values'. "
             "https://dev.mysql.com/doc/refman/8.0/en/aggregate-functions.html#function_count",
             "assets/run_demo.py (Python sqlite3, SQLite 3.46.1, in-memory DB from assets/setup.sql: 5 users, 2 NULL "
             "emails): broken.sql -> 5 / 3; fixed.sql -> users 5 / missing 2."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["python3", "assets/run_demo.py"],
                             expect=["-- broken.sql:\n5\n3\n-- fixed.sql:\n5\n2\n-- rows in table: 5\n"],
                             source="assets/shown.sql")],
    hashtags=["#developer", "#softwaredeveloper", "#tech", "#codinglife", "#programming"],
    cover_title="SQL COUNT SKIPS NULLS",
    cover_kicker="",
    cover_topic_key="sql",
    slot_note="2026-10-20 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
