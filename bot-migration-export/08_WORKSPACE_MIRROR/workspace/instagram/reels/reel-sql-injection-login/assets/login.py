import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, pw TEXT)")
db.execute("INSERT INTO users VALUES ('admin', 'S3cret!')")
run = lambda q, args=(): db.execute(q, args).fetchone()


def login_unsafe(name, pw):
  q = ("SELECT * FROM users"
    f" WHERE name='{name}'"
    f" AND pw='{pw}'")
  return run(q)


def login_safe(name, pw):
  q = ("SELECT * FROM users"
    " WHERE name=? AND pw=?")
  return run(q, (name, pw))


pw = "' OR '1'='1"
for fn in (login_unsafe, login_safe):
    user = fn("admin", pw)
    print(fn.__name__, "->", "logged in as " + user[0] if user else "denied")
