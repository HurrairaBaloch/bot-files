import sqlite3, os
if os.path.exists("notes.db"): os.remove("notes.db")
c = sqlite3.connect("notes.db")
c.execute("CREATE TABLE notes(id INTEGER PRIMARY KEY, title TEXT, body TEXT)")
c.executemany("INSERT INTO notes(title, body) VALUES (?, ?)", [
 ("Deploy checklist", "run migrations before restarting workers"),
 ("Redis eviction", "maxmemory-policy allkeys-lru on the cache box"),
 ("Idempotency", "use an Idempotency-Key header for POST retries")])
c.commit(); print("seeded 3 notes")
