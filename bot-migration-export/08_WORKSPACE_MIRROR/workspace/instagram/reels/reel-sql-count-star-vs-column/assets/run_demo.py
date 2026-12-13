"""Runs the SQL shown in the Reel on a throwaway in-memory SQLite DB built from setup.sql (Python sqlite3)."""
import sqlite3
from pathlib import Path
HERE = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.executescript((HERE / "setup.sql").read_text())
for name in ("broken.sql", "fixed.sql"):
    print(f"-- {name}:")
    for stmt in [s.strip() for s in (HERE / name).read_text().split(";") if s.strip()]:
        print(db.execute(stmt).fetchone()[0])
print("-- rows in table:", db.execute("SELECT COUNT(*) FROM users").fetchone()[0])
