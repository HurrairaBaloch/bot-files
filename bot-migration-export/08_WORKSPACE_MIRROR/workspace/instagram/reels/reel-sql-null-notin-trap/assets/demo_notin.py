"""Demo 2: NOT IN with a NULL in the subquery returns 0 rows."""
import sqlite3
conn = sqlite3.connect(":memory:")
c = conn.cursor()
c.execute("CREATE TABLE items(id INTEGER)")
c.executemany("INSERT INTO items VALUES (?)", [(1,), (2,), (3,), (4,), (5,)])
c.execute("CREATE TABLE refs(ref_id INTEGER)")
c.executemany("INSERT INTO refs VALUES (?)", [(2,), (None,), (4,)])
notin = c.execute(
    "SELECT COUNT(*) FROM items WHERE id NOT IN (SELECT ref_id FROM refs)"
).fetchone()[0]
notexists = c.execute(
    "SELECT COUNT(*) FROM items i WHERE NOT EXISTS "
    "(SELECT 1 FROM refs r WHERE r.ref_id = i.id)"
).fetchone()[0]
notin_safe = c.execute(
    "SELECT COUNT(*) FROM items WHERE id NOT IN "
    "(SELECT ref_id FROM refs WHERE ref_id IS NOT NULL)"
).fetchone()[0]
print(f"notin={notin}")
print(f"notexists={notexists}")
print(f"notin_safe={notin_safe}")
