#!/usr/bin/env python3
"""2026-10-19 10:30 PKT (FACEBOOK ONLY): Interview Question #16 — PRIMARY KEY vs UNIQUE: what's the real difference.
Style CODE (v4 full-screen IDE): previous FB Reel was whiteboard (2026-10-18 fb_14:00 PUT vs PATCH) and the previous
Reel overall is today's IG quiz, so neither whiteboard nor quiz. Opens on the real output (count = 2) within ~5s.
Topic pulled forward from 2026-10-20 fb_14:00: the calendar's fb_10:30 HTTP redirect topic moves to fb_14:00 so the
FB stack alternates (prev FB = HTTP) and the YT link differs from the previous FB post.
    /workspace/.venv-ig/bin/python reels/reel-sql-primary-key-vs-unique/build.py --style code --platform facebook [--plan]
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
LOOP = "Still trusting unique to block blanks?"
TITLE_CARD = "UNIQUE let in\n2 NULLs"
BROKEN = [l for l in (HERE / "assets" / "broken.sql").read_text().splitlines() if l.strip()]
FIXED = [l for l in (HERE / "assets" / "fixed.sql").read_text().splitlines() if l.strip()]

SEGMENTS = [
    # Spoken hook (auto-picked specific_problem, 12 words) fully inside segment 1; segment 2 opens on the proof.
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="Interview Question #16", tone="alert",
                    sub="no error raised", sub_at="stored", stamp="2 BLANKS", stamp_at="fail")),
    R.Segment("demo", "Run it in SQLite: the count says 2. Two users, no email, no error.",
              R.Code(BROKEN, file="schema.sql", lang="sql",
                     marks=[(6, "bad", "count"), (5, "bad", "email"), (3, "bad", "error")], output=["2"], output_at="says",
                     output_tone="bad", title="run it in SQLite")),
    R.Segment("analogy", "Like a parking lot where every plate must differ. Cars with no plate can't be compared, so they all get in.",
              R.Steps(["every plate must differ", "car with no plate", "can't compare blanks", "all of them get in"],
                      at=["differ", "Cars", "compared", "all"], title="like a parking lot", good=False)),
    R.Segment("how1", "Null means unknown. In Postgres, MySQL and SQLite, unique never treats two nulls as equal.",
              R.Flow(["NULL vs NULL", "equal?", "not equal", "both stored"], at=["unknown", "Postgres", "never", "equal"],
                     title="null means unknown", note="Postgres, MySQL, SQLite", note_at="SQLite", bad_node=3, bad_label="2 rows", bad_at="equal",
                     bad_strike=False)),
    R.Segment("how2", "A primary key is unique and never null, and a table gets only one. It names each row.",
              R.Steps(["unique", "never null", "only one per table", "names each row"],
                      at=["unique", "never", "only", "names"], title="what a primary key adds", good=True)),
    R.Segment("fix", "The fix: add not null to the email column. Now an empty email fails right away.",
              R.Code(FIXED, file="schema.sql", lang="sql",
                     marks=[(3, "good", "null"), (5, "good", "empty")],
                     output=["NOT NULL constraint failed: users.email"], output_at="fails",
                     title="the fix: UNIQUE NOT NULL")),
    R.Segment("summary", "Unique stops duplicates but lets nulls in. A primary key stops both.",
              R.Versus("UNIQUE", "PRIMARY KEY", a_sub="many nulls allowed", b_sub="never null, one per table",
                       a_label="email", b_label="id", question="which allows nulls?",
                       a_at="duplicates", b_at="primary", winner="b", winner_at="both")),
    R.Segment("cta", "Share this with whoever designs your tables. Which one allows nulls: primary, or unique?",
              R.Cta("primary or\nunique?", at="primary", sub="share it with your DB person", sub_at="tables")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #16", text_at="trusting",
                    sub="now you know", sub_at="blanks", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="PRIMARY KEY vs UNIQUE: what's the real difference (Interview Question #16)",
    seo_topic="primary key vs unique key sql unique constraint allows multiple nulls not null interview question",
    search_phrase="primary key vs unique",
    caption_line1="primary key vs unique: why a unique column still accepts two nulls (Interview Question 16)\n"
                  "Unique blocks equal values, and null never equals null. Add not null, or use a primary key.",
    caption_cta="Share this with whoever designs your tables: which one allows nulls, primary or unique?",
    caption_question="",
    alt_text="Full-screen code editor explainer for Interview Question 16, PRIMARY KEY vs UNIQUE. schema.sql creates a "
             "users table with id INTEGER PRIMARY KEY and email TEXT UNIQUE, inserts two rows with a NULL email, and "
             "SQLite's count of NULL emails is 2 with no error. Like a parking lot where every plate must differ: cars "
             "with no plate can't be compared, so they all get in. NULL means unknown; in Postgres, MySQL and SQLite a "
             "unique constraint only blocks equal values and NULLs never count as equal. A primary key is unique and "
             "never null, and a table has only one. The fix: email TEXT UNIQUE NOT NULL, and an empty email fails "
             "with 'NOT NULL constraint failed: users.email'.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "UNIQUE let in 2 NULLs" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "unique column stored two nulls? -> real SQLite count 2 by ~5s -> parking lot plates -> null is "
                     "unknown, never equal -> primary key = unique + not null, one per table -> add NOT NULL",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["PostgreSQL docs 5.5.3 Unique Constraints: 'In general, a unique constraint is violated if there is more "
             "than one row in the table where the values of all of the columns included in the constraint are equal. "
             "By default, two null values are not considered equal in this comparison.' 5.5.4: a primary key 'requires "
             "that the values be both unique and not null'; a table can have at most one primary key. "
             "https://www.postgresql.org/docs/current/ddl-constraints.html",
             "SQLite CREATE TABLE docs, UNIQUE constraints: 'For the purposes of UNIQUE constraints, NULL values are "
             "considered distinct from all other values, including other NULLs.' https://www.sqlite.org/lang_createtable.html",
             "MySQL 8.0 CREATE INDEX docs: 'A UNIQUE index permits multiple NULL values for columns that can contain "
             "NULL.' https://dev.mysql.com/doc/refman/8.0/en/create-index.html",
             "(Not claimed in the Reel: SQL Server allows only one NULL in a unique constraint, hence 'In Postgres, "
             "MySQL and SQLite'.)",
             "assets/run_demo.py (Python sqlite3, SQLite 3.46.1, in-memory DB): UNIQUE -> 2 NULL emails stored, duplicate "
             "'ana@x.io' -> UNIQUE constraint failed; UNIQUE NOT NULL -> NOT NULL constraint failed: users.email; "
             "two PRIMARY KEYs -> 'table \"t\" has more than one primary key'."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["python3", "assets/run_demo.py"],
                             expect=["-- email TEXT UNIQUE (broken):\n2\nduplicate email: UNIQUE constraint failed: users.email\n"
                                     "-- email TEXT UNIQUE NOT NULL (fixed):\nNOT NULL constraint failed: users.email\n"
                                     "-- two primary keys in one table:\ntable \"t\" has more than one primary key\n"],
                             source="assets/schema_shown.sql")],
    hashtags=["#programmer", "#coder", "#computerscience", "#softwaredeveloper", "#100daysofcode"],
    cover_title="PRIMARY KEY VS UNIQUE",
    cover_kicker="",
    cover_topic_key="sql",
    slot_note="2026-10-19 10:30 PKT fb_10:30 — FACEBOOK ONLY (prebuilt, not published)",
    platform="facebook",
    style="code",
)

import v4.formats.ide as _IDE
_IDE.SHOW_GIT_JOKE = False          # CD REVISE 2026-10-18 (setTimeout Reel): no stock git joke line on the CTA terminal

if __name__ == "__main__":
    R.main(SPEC)
