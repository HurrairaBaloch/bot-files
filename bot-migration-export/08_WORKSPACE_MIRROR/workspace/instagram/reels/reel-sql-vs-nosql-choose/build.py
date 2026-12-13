#!/usr/bin/env python3
"""Reel 2026-10-04 11:00 PKT (IG+FB): SQL vs NoSQL — how to actually choose.
Builder: pipeline/build_reel_v4.py (format meme). Voice FIXED en-US-AndrewNeural.
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    # Hook: calendar spoken + giant payoff full size on frame 0 (text_at=None).
    R.Segment(
        "hook",
        "SQL or NoSQL? It's not about speed.",
        R.Big(
            "NOT ABOUT\nSPEED",
            kicker="SQL OR NOSQL?",
            text_at=None,
            stamp="MYTH",
            stamp_at="speed",
            tone="alert",
        ),
    ),
    R.Segment(
        "rule",
        "The real choice is data shape and access pattern.",
        R.Steps(
            ["DATA SHAPE", "ACCESS PATTERN"],
            at=["shape", "access"],
            title="HOW TO CHOOSE",
        ),
    ),
    R.Segment(
        "sql",
        "Choose SQL for relational data, joins, and strong transactions. Use Postgres or MySQL.",
        R.Steps(
            ["RELATIONAL DATA", "JOINS", "STRONG TXNS", "POSTGRES / MYSQL"],
            at=["relational", "joins", "transactions", "Postgres"],
            title="PICK SQL WHEN",
        ),
    ),
    R.Segment(
        "nosql",
        "Choose NoSQL for flexible documents as one unit, huge horizontal scale, or key access. Use MongoDB or DynamoDB.",
        R.Steps(
            ["FLEXIBLE DOCS", "HORIZONTAL SCALE", "KEY ACCESS", "MONGO / DYNAMO"],
            at=["flexible", "horizontal", "key", "MongoDB"],
            title="PICK NOSQL WHEN",
        ),
    ),
    R.Segment(
        "myth1",
        "Both can be fast. MongoDB ships multi-document ACID since four point zero.",
        R.Steps(
            ["BOTH CAN BE FAST", "MONGODB", "ACID TXNS", "SINCE 4.0"],
            at=["fast", "MongoDB", "ACID", "zero"],
            title="MYTH CHECK",
        ),
    ),
    R.Segment(
        "myth2",
        "Remember this claim: NoSQL equals no transactions is false.",
        R.Steps(
            ["OLD CLAIM", "NOSQL ≠ NO TXNS", "THAT IS FALSE"],
            at=["claim", "equals", "false"],
            title="MYTH BUST",
        ),
    ),
    R.Segment(
        "cta",
        "So pick by shape, not speed. Save this for your next backend interview.",
        R.Cta(
            "PICK BY SHAPE",
            sub="Save this for your next interview",
            at="shape",
            sub_at="Save",
        ),
    ),
]

SPEC = R.ReelSpec(
    folder=str(HERE),
    segments=SEGMENTS,
    title="SQL vs NoSQL: how to actually choose",
    seo_topic="sql vs nosql choose database mongodb postgres interview",
    caption_line1="SQL vs NoSQL: how to actually choose — data shape and access pattern, not speed",
    caption_cta="Save this for your next backend interview. Send it to a teammate. Follow @bytecodemedia for daily dev tips.",
    alt_text=(
        "SQL vs NoSQL how to choose: pick by data shape and access pattern, not speed. "
        "Relational data, joins, and strong transactions → SQL (Postgres/MySQL). "
        "Flexible documents as one unit, huge horizontal scale, or key access → NoSQL (MongoDB/DynamoDB). "
        "Both can be fast; MongoDB has multi-document ACID transactions since 4.0 — NoSQL does not mean no transactions."
    ),
    hook={
        "options": [
            {
                "formula": "myth bust / calendar",
                "spoken": "SQL or NoSQL? It's not about speed.",
                "screen": "NOT ABOUT SPEED",
                "score": 20,
            },
            {
                "formula": "interview trap",
                "spoken": "Interview trap: SQL or NoSQL is not a speed question.",
                "screen": "NOT A SPEED QUESTION",
                "score": 17,
            },
            {
                "formula": "direct rule",
                "spoken": "Stop picking databases by speed. Pick by data shape.",
                "screen": "PICK BY DATA SHAPE",
                "score": 16,
            },
        ],
        "chosen": 0,
        "reason": "calendar hook; frame-0 NOT ABOUT SPEED matches first spoken payoff; myth bust = retention",
        "open_loop": "then what decides? -> shape + access; SQL joins/txns vs NoSQL docs/scale; Mongo ACID since 4.0",
    },
    topic_score={"B": 5, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=[
        "PostgreSQL docs: ACID transactions and relational model. https://www.postgresql.org/docs/current/",
        "MySQL docs: InnoDB transactions and joins. https://dev.mysql.com/doc/",
        "MongoDB 4.0 multi-document ACID transactions. "
        "https://www.mongodb.com/blog/post/mongodb-multi-document-acid-transactions-general-availability",
        "AWS DynamoDB: key-value / document access patterns and horizontal scale. "
        "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html",
    ],
    topic_type="vs",
    format="meme",
    allowed_formats=["meme"],
    voice="en-US-AndrewNeural",
    hashtags=["#sql", "#nosql", "#database", "#mongodb", "#backend"],
    cover_title="SQL/NOSQL",
    cover_kicker="not about speed",
    slot_note="2026-10-04 11:00 PKT Instagram + Facebook (user override 2026-10-03 22:58)",
)

if __name__ == "__main__":
    R.main(SPEC)
