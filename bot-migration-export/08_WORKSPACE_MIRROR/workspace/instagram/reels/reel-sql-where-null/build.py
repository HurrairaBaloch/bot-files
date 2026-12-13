#!/usr/bin/env python3
"""2026-10-16 10:00 PKT (INSTAGRAM ONLY): Interview Question #7 — SQL WHERE x = NULL.
Clarity-first whiteboard (35-55s): question, analogy, step-by-step, fix, recap.
    /workspace/.venv-ig/bin/python reels/reel-sql-where-null/build.py --style whiteboard --platform instagram [--plan]
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

HOOK = ("Your SQL filter uses equals NULL and returns zero rows. "
        "Why did every matching row vanish?")
LOOP = "Now try that equals NULL filter again."
CODE = [
    "SELECT * FROM users",
    "WHERE email = NULL;   -- 0 rows",
    "WHERE email IS NULL;  -- finds them",
]

SEGMENTS = [
    R.Segment("hook", "Your SQL filter uses equals NULL and returns zero rows.",
              R.Big("= NULL finds\nzero rows", kicker="Interview Question #7", tone="info",
                    stamp="0 ROWS", stamp_at="equals", sub="matching rows gone", sub_at="returns")),
    R.Segment("hook2", "Why did every matching row vanish?",
              R.Big("WHERE DID\nTHEY GO?", kicker="The question", text_at="matching", tone="alert",
                    sub="the filter ate them", sub_at="vanish")),
    R.Segment("kw", "This is the classic SQL where null interview trap.",
              R.Versus("= NULL", "IS NULL", a_label="wrong", b_label="right", question="WHICH FILTER?",
                       a_at="SQL", b_at="null")),
    R.Segment("analogy", "Picture unlabeled boxes. You match a label that does not exist, so nothing comes back.",
              R.Steps(["unlabeled boxes", "match a missing label", "nothing comes back"],
                      at=["unlabeled", "match", "nothing"], title="LIKE UNLABELED BOXES", good=True)),
    R.Segment("step1", "Step one: NULL means unknown, not a value you can compare with equals.",
              R.Big("NULL =\nUNKNOWN", kicker="Step 1", text_at="NULL",
                    stamp="NOT A VALUE", stamp_at="unknown", sub="equals cannot match it",
                    sub_at="compare", tone="alert")),
    R.Segment("step2", "Step two: equals NULL is never true, so every row is skipped.",
              R.Flow(["ROW", "= NULL?", "SKIP"], at=[None, "equals", "skipped"],
                     bad_node=1, bad_label="NEVER TRUE", bad_at="never", title="Step 2: filter")),
    R.Segment("demo", "Run it. Equals NULL returns zero. IS NULL finds the missing emails.",
              R.Code(CODE, file="demo.sql", lang="sql", focus=2, focus_at="Equals",
                     marks=[(2, "bad", "zero"), (3, "good", "IS"), (3, "good", "finds")],
                     output=["= NULL -> 0", "IS NULL -> 2"], output_at="missing",
                     label="2 FOUND", label_at="emails", label_tone="good",
                     title="Run the query")),
    R.Segment("fix", "The fix: write IS NULL when you mean missing, not equals NULL.",
              R.Big("USE\nIS NULL", kicker="The fix", text_at="IS", stamp="SAFE", stamp_at="missing",
                    sub="finds the missing rows", sub_at="mean", tone="good")),
    R.Segment("recap", "Recap: equals NULL finds nothing. IS NULL finds the missing rows.",
              R.Versus("= NULL", "IS NULL", a_sub="finds nothing", b_sub="finds missing",
                       a_label="EMPTY", b_label="WORKS", question="RECAP",
                       a_at="equals", b_at="IS", winner="b", winner_at="missing")),
    R.Segment("cta", "Send this to a friend learning SQL. One word: equals or is?",
              R.Cta("EQUALS OR\nIS?", at="word", sub="send it to a friend", sub_at="friend")),
    R.Segment("loop", LOOP,
              R.Big("= NULL finds\nzero rows", kicker="Interview Question #7", text_at="equals",
                    sub="now you know why", sub_at="filter", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="SQL WHERE = NULL returns nothing (Interview Question #7)",
    seo_topic="sql where null equals vs is null interview question three valued logic",
    search_phrase="sql where null",
    caption_line1="sql where null: why equals NULL returns zero rows (Interview Question 7)",
    caption_cta="Send this to a friend learning SQL.",
    caption_question="",
    alt_text="Whiteboard doodle of the SQL WHERE equals NULL trap. Interview Question 7. Equals NULL returns "
             "zero rows because NULL means unknown, so the comparison is never true and every row is skipped. "
             "Analogy: unlabeled boxes matched by a label that does not exist. The fix is IS NULL, which finds "
             "the missing values. A sqlite demo shows equals NULL -> 0 and IS NULL -> 2.",
    hook={"options": [
        {"formula": "surprise result", "spoken": HOOK, "screen": "= NULL finds zero rows", "score": 22},
        {"formula": "interview question", "spoken": "Your interviewer asks why WHERE email equals NULL returns "
         "nothing. What do you say?", "screen": "ZERO ROWS?", "score": 19},
        {"formula": "mistake", "spoken": "You filter missing emails with equals NULL. Here's why the query "
         "comes back empty.", "screen": "EMPTY RESULT", "score": 18},
        {"formula": "open loop", "spoken": "Your SQL says equals NULL and every matching row vanishes. What "
         "should you write instead?", "screen": "WHAT INSTEAD?", "score": 17},
        {"formula": "stakes", "spoken": "Your report drops every user with a missing email. Which WHERE clause "
         "caused it?", "screen": "WHO GOT DROPPED?", "score": 18}],
        "chosen": 0, "reason": "calendar first_frame '= NULL finds zero rows'; concrete empty-result bug; "
                               "keyword 'SQL where null' spoken in seg 3",
        "open_loop": "why zero rows? -> unlabeled-box analogy -> NULL=unknown -> = NULL never true -> IS NULL",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=["SQL:2003 / ISO three-valued logic: any comparison with NULL using = yields UNKNOWN (not TRUE), "
             "so WHERE filters the row out. Use IS NULL / IS NOT NULL for null tests.",
             "PostgreSQL docs: 'Do not write expression = NULL because NULL is not equal to NULL.' "
             "https://www.postgresql.org/docs/current/functions-comparison.html",
             "assets/demo.py (sqlite3) on build day: '= NULL -> 0' and 'IS NULL -> 2'."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["python3", "assets/demo.py"],
                             expect=["= NULL -> 0", "IS NULL -> 2"],
                             source="assets/demo.py")],
    hashtags=["#softwareengineer", "#programming", "#computerscience", "#coder", "#codinglife"],
    cover_title="EMPTY RESULT",
    cover_kicker="",
    cover_topic_key="postgres",
    slot_note="2026-10-16 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="whiteboard",
)

if __name__ == "__main__":
    R.main(SPEC)
