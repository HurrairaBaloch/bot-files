import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE authors(id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE posts(id INTEGER PRIMARY KEY, title TEXT, author_id INTEGER REFERENCES authors(id));
""")
db.executemany("INSERT INTO authors VALUES (?, ?)", [(i, f"author{i}") for i in range(1, 101)])
db.executemany("INSERT INTO posts VALUES (?, ?, ?)", [(i, f"post{i}", i) for i in range(1, 101)])
db.commit()
n = 0
def _count(sql):
    global n
    n += 1
db.set_trace_callback(_count)

posts = db.execute(
  "SELECT * FROM posts").fetchall()
for p in posts:
  author = db.execute(
    "SELECT name FROM authors "
    "WHERE id = ?", (p[2],)
  ).fetchone()
print("queries:", n)
