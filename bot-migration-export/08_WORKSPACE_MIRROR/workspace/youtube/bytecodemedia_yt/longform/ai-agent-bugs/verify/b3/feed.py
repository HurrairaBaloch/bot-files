import sqlite3, sys
db = sqlite3.connect(":memory:")
db.executescript("CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT);"
                 "CREATE TABLE posts(id INTEGER PRIMARY KEY, title TEXT, author_id INT);")
db.executemany("INSERT INTO users VALUES (?, ?)", [(i, f"user{i}") for i in range(1, 21)])
db.executemany("INSERT INTO posts VALUES (?, ?, ?)", [(i, f"post {i}", i % 20 + 1) for i in range(1, 101)])
POSTS_SQL = "SELECT id, title, author_id FROM posts"
queries = []
db.set_trace_callback(lambda sql: queries.append(sql))

if sys.argv[1] == "bad":
    posts = db.execute(POSTS_SQL).fetchall()
    feed = []
    for pid, title, author_id in posts:
        row = db.execute(
            "SELECT name FROM users WHERE id=?",
            (author_id,)).fetchone()
        feed.append((title, row[0]))
else:
    feed = db.execute(
        "SELECT p.title, u.name FROM posts p"
        " JOIN users u ON u.id = p.author_id"
    ).fetchall()
print(f"posts: {len(feed)}  queries: {len(queries)}")
