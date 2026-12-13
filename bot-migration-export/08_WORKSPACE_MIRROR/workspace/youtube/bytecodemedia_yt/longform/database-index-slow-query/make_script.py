import json
S = []
def add(narr, wb, sfx=()):
    S.append({"type": "title", "narration": narr, "wb": wb, "sfx": [{"cue": c, "kind": k} for c, k in sfx]})
Q = ["box=# EXPLAIN ANALYZE", "SELECT * FROM users WHERE email = 'user7654321@mail.com';"]
SEQ = [[Q[0], "b"], [Q[1], "w"],
       ["Gather (actual time=173.410..227.609 rows=1)", "d"],
       ["->  Parallel Seq Scan on users", "r", False, True],
       ["      Rows Removed by Filter: 3333333  (per process, x3)", "d"],
       ["Execution Time: 227.915 ms", "r", False, True]]
IDX = [["box=# CREATE INDEX idx_users_email ON users (email);", "y", True], ["CREATE INDEX   (built in 4.2 s)", "d"]]
AFT = [["->  Index Scan using idx_users_email on users", "g", False, True], ["Execution Time: 0.077 ms", "g", False, True]]
# 0 HOOK (demo open, A/B variant A)
add("Your database is wasting 228 milliseconds to find one email in 10 million rows. Why? And how does one line make it zero point zero eight milliseconds? Watch. This is a real run on Postgres. Seq Scan, a sequential scan, means it read every single row. Now I add one index. Same query. Index Scan. Zero point zero eight milliseconds. Almost three thousand times faster.",
    {"kind": "term", "robot": False, "head": "228 ms to find ONE email in 10 million rows",
     "blocks": [{"t": 0.0, "lines": SEQ, "timer": 227.9, "timer_dur": 2.2, "timer_delay": 0.6, "tlabel": "query time (real run)"},
                {"cue": "Now I add", "lines": SEQ[:2] + [SEQ[3], SEQ[5]] + IDX, "timer": None},
                {"cue": "Index Scan", "lines": SEQ[:2] + [SEQ[3], SEQ[5]] + IDX + AFT, "timer": 0.077, "timer_fmt": "{:.3f} ms", "timer_col": "g", "timer_dur": 0.5, "timer_delay": 0.1, "tlabel": "same query, with index"}],
     "notes": [{"text": "why so slow?", "cue": "Why", "x": 140, "y": 640, "color": "red", "size": 80},
               {"text": "read all 10,000,000 rows", "cue": "every single", "x": 140, "y": 740, "color": "red", "size": 70},
               {"text": "~3,000x faster", "cue": "Almost", "x": 1240, "y": 570, "color": "yel", "size": 80}]},
    [("Seq", "bad"), ("Index Scan", "good")])
# 1 cost
add("Without an index, Postgres has no idea where that email lives, so it checks all 10 million rows, one by one. That's a full table scan. And it gets slower every time your table grows.",
    {"kind": "bigtext", "kicker": "no index = check every row", "big": "10,000,000 ROWS", "big_cue": "checks", "color": "red",
     "sub": "slower every time the table grows", "sub_cue": "slower", "mood": "sad"}, [("slower", "bad")])
# 2 analogy
add("Think of a 1,000 page book. To find one topic, you could read every page. Or you flip to the index at the back. It's sorted, so you jump straight to page 742. A database index is exactly that.",
    {"kind": "list", "title": "A DATABASE INDEX = A BOOK INDEX", "robot": [1730, 560, 0.9], "items": [
        {"text": "no index: read all 1,000 pages", "cue": "read", "mark": "cross"},
        {"text": "index: sorted list at the back", "cue": "index", "mark": "check"},
        {"text": "jump straight to page 742", "cue": "jump", "mark": "check", "hi": True}]})
# 3 btree
add("Under the hood, Postgres builds a B-tree. It's a sorted tree of keys. The root splits the range, like A to M, and N to Z. Each level narrows it down, until a leaf points to the exact row.",
    {"kind": "flow", "title": "HOW A B-TREE FINDS ONE ROW", "robot": False, "nodes": [
        {"label": "root: A-M | N-Z", "cue": "root", "glyph": "1"}, {"label": "branch: u-v", "cue": "level", "glyph": "2"},
        {"label": "leaf: user7654321", "cue": "leaf", "glyph": "3"}, {"label": "the exact row", "cue": "exact", "glyph": "4"}],
     "circle_last": True, "circle_cue": "exact"})
# 4 why fast
add("Here's why it's so fast. With 10 million rows, the tree is only about four levels deep. So instead of 10 million checks, Postgres reads a handful of pages. That's the jump from 228 milliseconds to zero point zero eight.",
    {"kind": "bigtext", "kicker": "10 million rows, about 4 levels deep", "big": "A FEW PAGES", "big_cue": "handful", "color": "green",
     "sub": "228 ms  ->  0.08 ms", "sub_cue": "jump", "mood": "happy"}, [("jump", "good")])
# 5 the line
add("The fix is one line. Create index, give it a name, on the table, and the column you search by. Index the columns in your WHERE clauses, your joins, and your order by.",
    {"kind": "snippet", "title": "THE ONE-LINE FIX", "robot": False, "code": [
        "CREATE INDEX idx_users_email", "    ON users (email);", "", "-- index what you search by:", "-- WHERE, JOIN, ORDER BY"],
     "marks": [{"line": 1, "sub": "(email)", "cue": "column", "color": "green", "label": "the column you search", "label_x": 1000, "label_y": 520}]})
# 5b how to know
add("So how do you know a query needs an index? Put EXPLAIN ANALYZE in front of it. If you see Seq Scan on a big table, with millions of rows removed by filter, that's your red flag. If you see Index Scan, you're good.",
    {"kind": "term", "robot": False, "head": "How to spot a missing index", "tab": "psql  -  EXPLAIN ANALYZE",
     "blocks": [{"t": 0.0, "lines": [["box=# EXPLAIN ANALYZE SELECT ... WHERE email = ...;", "b", True]]},
                {"cue": "Seq", "lines": [["box=# EXPLAIN ANALYZE SELECT ... WHERE email = ...;", "b"], ["->  Parallel Seq Scan on users", "r", False, True], ["      Rows Removed by Filter: 3333333", "r", False, True]]},
                {"cue": "Index Scan", "lines": [["box=# EXPLAIN ANALYZE SELECT ... WHERE email = ...;", "b"], ["->  Parallel Seq Scan on users", "r", False, True], ["      Rows Removed by Filter: 3333333", "r", False, True], ["", "d"], ["->  Index Scan using idx_users_email", "g", False, True]]}],
     "notes": [{"text": "red flag", "cue": "red", "x": 1350, "y": 420, "color": "red", "size": 90}, {"text": "good", "cue": "good", "x": 1350, "y": 640, "color": "green", "size": 90}]},
    [("red", "bad"), ("good", "good")])
# 5c primary key
add("One more thing beginners miss. Your primary key already has an index, Postgres creates it for you. That's why looking up a user by I D is fast, but looking them up by email is slow, until you add one yourself.",
    {"kind": "list", "title": "INDEXED FOR YOU?", "robot": [1730, 560, 0.9], "items": [
        {"text": "PRIMARY KEY (id): index created for you", "cue": "creates", "mark": "check"},
        {"text": "WHERE id = 42  ->  fast", "cue": "fast", "mark": "check"},
        {"text": "WHERE email = ...  ->  full scan", "cue": "slow", "mark": "cross"},
        {"text": "add the email index yourself", "cue": "yourself", "mark": "check", "hi": True}]},
    [("slow", "bad")])
# 6 when hurts
add("But indexes are not free. Every insert, update, and delete now has to update the index too, so writes get slower. On our table, the index alone took 387 megabytes. And on a column with only a few values, like true or false, Postgres often skips the index anyway.",
    {"kind": "list", "title": "WHEN INDEXES HURT", "robot": [1730, 560, 0.9], "items": [
        {"text": "slower inserts, updates, deletes", "cue": "insert", "mark": "cross"},
        {"text": "disk: this index = 387 MB", "cue": "megabytes", "mark": "cross"},
        {"text": "few values (true/false)? often skipped", "cue": "few", "mark": "cross", "hi": True}]}, [("slower", "bad")])
# 7 composite
add("Now, composite indexes. An index on country, then city, works like a phone book sorted by last name, then first name. It helps queries on country, or country and city. But a query on city alone can't use it well, because the index isn't sorted by city first. Put the column you filter on most, and most precisely, first. Column order matters.",
    {"kind": "list", "title": "INDEX ON (country, city)", "robot": [1730, 560, 0.9], "items": [
        {"text": "WHERE country = 'PK'  ->  uses it", "cue": "helps", "mark": "check"},
        {"text": "country AND city  ->  uses it", "cue": "city", "mark": "check"},
        {"text": "WHERE city = 'Lahore' alone  ->  not well", "cue": "alone", "mark": "cross"},
        {"text": "most-filtered column first", "cue": "Put", "mark": "num", "hi": True}]},
    [("order", "bad")])
# 8 interview
add("In an interview, say this. An index is a sorted data structure, usually a B-tree, that lets the database find rows without scanning the whole table. It makes reads much faster, but costs disk space and slows down writes. Then show EXPLAIN ANALYZE as proof.",
    {"kind": "list", "title": "THE INTERVIEW ANSWER", "robot": [1730, 560, 0.9], "items": [
        {"text": "sorted structure, usually a B-tree", "cue": "sorted", "mark": "num"},
        {"text": "find rows without a full scan", "cue": "without", "mark": "num"},
        {"text": "trade-off: disk + slower writes", "cue": "costs", "mark": "num"},
        {"text": "prove it with EXPLAIN ANALYZE", "cue": "EXPLAIN", "mark": "num", "hi": True}]})
# 9 recap
add("Quick recap. No index means a full scan. An index is a sorted B-tree, like a book index. Index what you filter and join on, mind the column order, and don't index everything.",
    {"kind": "list", "title": "RECAP", "robot": [1730, 560, 0.9], "items": [
        {"text": "no index = full table scan", "cue": "No", "mark": "cross"},
        {"text": "index = sorted B-tree", "cue": "sorted", "mark": "check"},
        {"text": "index WHERE + JOIN columns", "cue": "filter", "mark": "check"},
        {"text": "column order matters", "cue": "order", "mark": "check"},
        {"text": "don't index everything", "cue": "everything", "mark": "cross"}]})
# 10 end
add("Which query in your app is doing a full scan right now? Comment it below. Then watch what happens when you type a URL, and subscribe for more.",
    {"kind": "end", "lines": ["FULL SCAN", "IN YOUR APP?"], "sub": "comment the query below", "dots": 4, "dot_gap": 110, "robot": False})
d = {"title": "SQL Index Explained: Same Query, 228ms to 0.08ms", "topic": "Database indexing explained", "category": "system", "scenes": S}
open("script_scenes.json", "w").write(json.dumps(d, indent=1, ensure_ascii=False))
print(len(S), "scenes", sum(len(s["narration"].split()) for s in S), "words")
