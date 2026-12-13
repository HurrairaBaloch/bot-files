"""Runs every SQL snippet shown in the Reel on SQLite (Python sqlite3) and prints the real query plans."""
import sqlite3
from pathlib import Path
HERE = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.executescript((HERE / "setup.sql").read_text())
db.executemany("INSERT INTO users(email) VALUES (?)", [(f"user{i}@x.io",) for i in range(100000)])
def plan(sql):
    *ddl, q = [s.strip() for s in sql.split(";") if s.strip()]
    for d in ddl:
        db.execute(d)
    return [r[-1] for r in db.execute(q)]
for title, f in [("function on the column (broken)", "broken.sql"), ("plain column", "plain.sql"),
                 ("expression index (fixed)", "fixed.sql")]:
    print(f"-- {title}:")
    print("\n".join(plan((HERE / f).read_text())))
print("-- rows in table:", db.execute("SELECT COUNT(*) FROM users").fetchone()[0])
print("-- sqlite", sqlite3.sqlite_version)
