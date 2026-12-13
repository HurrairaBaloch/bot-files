"""Demo 1: WHERE status != 'banned' silently skips NULL rows."""
import sqlite3
conn = sqlite3.connect(":memory:")
c = conn.cursor()
c.execute("CREATE TABLE users(id INTEGER, name TEXT, status TEXT)")
c.executemany("INSERT INTO users VALUES (?,?,?)", [
    (1, "Alice", "active"),
    (2, "Bob", "banned"),
    (3, "Carol", None),
    (4, "Dave", "active"),
    (5, "Eve", None),
])
total = c.execute("SELECT COUNT(*) FROM users").fetchone()[0]
neq = c.execute("SELECT COUNT(*) FROM users WHERE status != 'banned'").fetchone()[0]
distinct = c.execute(
    "SELECT COUNT(*) FROM users WHERE status IS DISTINCT FROM 'banned'"
).fetchone()[0]
nulls = c.execute("SELECT COUNT(*) FROM users WHERE status IS NULL").fetchone()[0]
print(f"total={total}")
print(f"neq_banned={neq}")
print(f"is_distinct={distinct}")
print(f"nulls={nulls}")
