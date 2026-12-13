#!/usr/bin/env python3
"""2026-10-18 10:30 PKT (FACEBOOK ONLY): Interview Question #13 — Why LEFT JOIN + WHERE becomes an INNER JOIN.
Style QUIZ (v4 versus/redteal): previous FB Reel was whiteboard (fb_14:00 git reset), so no whiteboard twice in a row;
the calendar's whiteboard pick is overridden by the CD 2026-10-18 rule. Broken output on screen by ~4s.
    /workspace/.venv-ig/bin/python reels/reel-sql-left-join-where-inner/build.py --style quiz --platform facebook [--plan]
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
LOOP = "Still filtering your left join in where?"
TITLE_CARD = "your LEFT JOIN\nlost rows"
BROKEN = [l for l in (HERE / "assets" / "broken.sql").read_text().splitlines() if l.strip()]
FIXED = [l for l in (HERE / "assets" / "fixed.sql").read_text().splitlines() if l.strip()]

SEGMENTS = [
    # Spoken hook (auto-picked specific_problem, 17 words) spans hook + demo.
    R.Segment("hook", "Your left join returns 1 row instead of 3.",
              R.Big(TITLE_CARD, kicker="Interview Question #13", tone="alert",
                    sub="3 users in, 1 row out", stamp="2 GONE", stamp_at="instead")),
    R.Segment("demo", "Why did the where clause delete your users? Run it, and only Ana comes back.",
              R.Code(BROKEN, file="report.sql", lang="sql",
                     marks=[(5, "bad", "where")], output=["Ana|50"], output_at="Run",
                     label="BILAL + ZOYA GONE", label_at="Ana", title="run it in SQLite")),
    R.Segment("analogy", "Think of a class roster matched to homework. Keep only done rows, and kids with no homework vanish.",
              R.Steps(["class roster", "+ homework", "keep only 'done'", "no homework = gone"],
                      at=["roster", "homework", "done", "vanish"], title="like a class roster", good=False)),
    R.Segment("how1", "The left join keeps everyone first. Users with no matching paid order get nulls.",
              R.Flow(["3 users", "left join", "3 rows, 2 with NULL"], at=["keeps", "everyone", "nulls"],
                     title="first: the join", note="nobody lost yet", note_at="matching")),
    R.Segment("how2", "Then where checks each row. Null equals paid is never true, so those rows drop, like an inner join.",
              R.Flow(["3 rows", "WHERE status = 'paid'", "1 row"], at=["checks", "Null", "true"],
                     title="then: the filter", note="= INNER JOIN", note_at="inner",
                     bad_strike=False)),
    R.Segment("fix", "The fix: move the filter into the on clause. Now all 3 users stay, with nulls where nothing matched.",
              R.Code(FIXED[2:], file="report.sql", lang="sql",
                     marks=[(3, "good", "filter"), (2, "good", "clause"), (1, "good", "matched")], output=["Ana|50", "Bilal|NULL", "Zoya|NULL"],
                     output_at="stay", title="the fix: filter in ON")),
    R.Segment("summary", "Filter in where, and unmatched rows disappear. Filter in on, and they stay.",
              R.Versus("WHERE", "ON", a_sub="drops unmatched rows", b_sub="keeps every user",
                       a_label="after the join", b_label="during the join", question="where does the filter go?",
                       a_at="disappear", b_at="on", winner="b", winner_at="stay")),
    R.Segment("cta", "Tag the teammate whose report is missing customers. Which clause gets the filter: where, or on?",
              R.Cta("where\nor on?", at="filter", sub="tag a teammate", sub_at="missing")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #13", text_at="filtering",
                    sub="now you know", sub_at="where", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why LEFT JOIN + WHERE becomes an INNER JOIN (Interview Question #13)",
    seo_topic="sql left join where clause turns into inner join on clause filter interview question",
    search_phrase="sql left join",
    caption_line1="sql left join: why a where filter turns it into an inner join (Interview Question 13)\n"
                  "Put a right-table filter in where and the unmatched rows are dropped. Put it in on and every row stays.",
    caption_cta="Comment below: which clause gets your filter, where or on?",
    caption_question="",
    alt_text="Quiz-style split-screen explainer for Interview Question 13: why a LEFT JOIN plus a WHERE filter acts "
             "like an INNER JOIN. report.sql joins 3 users to orders with LEFT JOIN, then WHERE o.status = 'paid'; "
             "SQLite returns only Ana|50. Like a class roster matched to homework: keep only 'done' rows and kids "
             "with no homework vanish. The left join first keeps all 3 users with NULLs; WHERE then drops rows where "
             "NULL = 'paid' is not true. The fix moves the filter into the ON clause: Ana|50, Bilal|NULL, Zoya|NULL.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "your LEFT JOIN lost rows" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "1 row instead of 3? -> real output Ana|50 by ~5s -> roster analogy -> join keeps all with NULL "
                     "-> WHERE drops NULL rows -> move filter into ON",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=["SQLite SELECT docs: the WHERE clause is applied to the result of the join (after LEFT JOIN pads "
             "unmatched rows with NULL). https://www.sqlite.org/lang_select.html",
             "PostgreSQL docs 7.2.1.1 Joined Tables: a restriction in the ON clause is processed before the join, "
             "while one in WHERE is processed after it; this matters a great deal for outer joins. "
             "https://www.postgresql.org/docs/current/queries-table-expressions.html",
             "SQLite NULL handling: NULL = 'paid' is NULL (not true), so WHERE rejects the row. https://www.sqlite.org/nulls.html",
             "assets/run_demo.sh (sqlite3 3.50.4, in-memory DB from assets/setup.sql, runs assets/queries.sql): WHERE -> Ana|50; "
             "ON -> Ana|50, Bilal|NULL, Zoya|NULL."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["bash", "assets/run_demo.sh"],
                             expect=["-- WHERE (broken):\nAna|50\n-- ON (fixed):\nAna|50\nBilal|NULL\nZoya|NULL\n"
                                     "-- users in table: 3"],
                             source="assets/queries.sql")],
    hashtags=["#developer", "#softwaredeveloper", "#tech", "#codinglife", "#programmer"],
    cover_title="LEFT JOIN LOST ROWS",
    cover_kicker="",
    cover_topic_key="sql",
    slot_note="2026-10-18 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
