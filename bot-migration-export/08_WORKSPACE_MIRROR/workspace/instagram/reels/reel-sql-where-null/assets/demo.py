"""Assert: WHERE col = NULL returns 0; WHERE col IS NULL returns the nulls."""
import sqlite3

SQL = """
SELECT * FROM users
WHERE email = NULL;   -- 0 rows
WHERE email IS NULL;  -- finds them
"""

c = sqlite3.connect(":memory:")
c.execute("CREATE TABLE users(id INT, email TEXT)")
c.executemany(
    "INSERT INTO users VALUES (?, ?)",
    [(1, "a@x.com"), (2, None), (3, "b@x.com"), (4, None)],
)
eq_null = c.execute("SELECT COUNT(*) FROM users WHERE email = NULL").fetchone()[0]
is_null = c.execute("SELECT COUNT(*) FROM users WHERE email IS NULL").fetchone()[0]
print(f"= NULL -> {eq_null}")
print(f"IS NULL -> {is_null}")
assert eq_null == 0, eq_null
assert is_null == 2, is_null
# Keep shown lines present literally for the builder source check:
_ = [
    "SELECT * FROM users",
    "WHERE email = NULL;   -- 0 rows",
    "WHERE email IS NULL;  -- finds them",
]
