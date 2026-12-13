"""Runs the SQL shown in the Reel against throwaway in-memory SQLite databases (Python sqlite3 module)."""
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(sql):
    db = sqlite3.connect(":memory:")
    try:
        out = None
        for stmt in [s.strip() for s in sql.split(";") if s.strip()]:
            cur = db.execute(stmt)
            if stmt.upper().startswith("SELECT"):
                out = cur.fetchall()
        return db, out, None
    except sqlite3.Error as e:
        return db, None, str(e)


print("-- email TEXT UNIQUE (broken):")
db, rows, err = run((HERE / "broken.sql").read_text())
print(rows[0][0] if rows else err)
try:
    db.execute("INSERT INTO users (email) VALUES ('ana@x.io')")
    db.execute("INSERT INTO users (email) VALUES ('ana@x.io')")
    print("duplicate email: accepted")
except sqlite3.Error as e:
    print("duplicate email:", e)

print("-- email TEXT UNIQUE NOT NULL (fixed):")
db, rows, err = run((HERE / "fixed.sql").read_text())
print(err or "accepted")

print("-- two primary keys in one table:")
try:
    sqlite3.connect(":memory:").execute("CREATE TABLE t (a INTEGER PRIMARY KEY, b TEXT PRIMARY KEY)")
    print("accepted")
except sqlite3.Error as e:
    print(e)
