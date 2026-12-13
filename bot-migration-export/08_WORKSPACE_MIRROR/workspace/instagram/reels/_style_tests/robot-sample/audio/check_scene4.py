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

rows = db.execute(
  "SELECT p.title, a.name "
  "FROM posts p JOIN authors a "
  "ON a.id = p.author_id"
).fetchall()
print("rows:", len(rows))
print("queries:", n)
