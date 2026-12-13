import json
from pathlib import Path
R = Path("/workspace/instagram/reels")

def dump(slug, d):
    (R / slug / "script.json").write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")

# ---------------- IG 10:00: read replica lag ----------------
hook = "Your user edits their profile, hits refresh, and the old name is back. The save worked. So what happened?"
dump("reel-read-replica-lag", {
 "title": "Read replica lag: user saves, refreshes, sees old data",
 "topic": "Read replica lag and read-your-writes consistency",
 "style": "infographic", "platform": "instagram", "slot": "2026-10-11 ig_10:00",
 "hook_spoken": hook,
 "hook_options": [hook,
  "You add read replicas to scale your database, and users start seeing their own changes disappear. Why?",
  "Your write goes to the primary, your read goes to a replica that is still behind. What does the user see?",
  "Your interviewer asks how users can always see their own writes with read replicas. What's your answer?",
  "You scaled reads with replicas, and now support tickets say saving is broken. Is it?"],
 "onscreen_hook": "STALE READ Primary: new. Replica: behind.",
 "search_phrase": "read replica lag",
 "cover_title": "Where's my edit?", "cover_kicker": "",
 "cover": {"nodes": [{"icon": "phone", "col": "cyan"}, {"icon": "db", "col": "teal"},
                     {"icon": "db", "col": "amber", "fail": "down"}], "fix_icon": "db"},
 "caption": {"line1": "Read replica lag: why users see stale data right after saving (read-your-writes consistency)",
             "cta": "Save this for your next system design interview.",
             "hashtags": ["#systemdesign", "#databases", "#postgresql", "#scalability", "#backenddevelopment"]},
 "alt_text": "Animated diagram: a user saves a profile edit to the primary database, then the refresh reads from a read replica that has not replayed the change yet and shows the old name (red); the fix in green routes that user's reads to the primary right after a write, or waits for the replica to catch up.",
 "loop_line": "So next time the old name comes back after a refresh, check which database answered.",
 "sources": [
  "PostgreSQL 18 docs, 26.2.5 Streaming Replication: 'Streaming replication is asynchronous by default ... there is a small delay between committing a transaction in the primary and the changes becoming visible in the standby.' https://www.postgresql.org/docs/current/warm-standby.html (verified 2026-10-11)",
  "Same page 26.2.5.2 Monitoring: lag measured by comparing WAL positions (pg_current_wal_lsn on the primary vs pg_last_wal_receive_lsn / pg_last_wal_replay_lsn on the standby).",
  "Same page 26.2.8: synchronous_commit = remote_apply makes commits wait until standbys have replayed them (causal consistency, at a latency cost).",
  "Read-your-writes consistency (a session guarantee): route a user's reads after their own write to the primary, or to a replica that has replayed past the write's position."],
 "palette": "database",
 "scenes": [
  {"narration": hook,
   "ig": {"kind": "diagram", "state": "bad", "tag": "STALE READ", "head": "Primary: new. Replica: behind.", "head_size": 64,
    "nodes": [
     {"id": "u", "icon": "phone", "x": 200, "y": 620, "label": "Your user", "sub": "edits name", "col": "cyan"},
     {"id": "p", "icon": "db", "x": 880, "y": 620, "label": "Primary", "sub": "new name", "col": "teal"},
     {"id": "r", "icon": "db", "x": 540, "y": 1000, "label": "Replica", "sub": "old name", "col": "amber", "lab": "right"}],
    "edges": [
     {"a": "u", "b": "p", "flow": 0, "col": "cyan", "packet": "doc", "cue": "edits", "seq": [["edits", 0.8, "cyan"]]},
     {"a": "p", "b": "r", "flow_type": "conveyor", "flow": 1, "col": "amber", "cue": "refresh"},
     {"a": "r", "b": "u", "flow": 0, "col": "red", "packet": "doc", "cue": "refresh", "seq": [["refresh", 0.8, "red"]]}],
    "events": [
     {"type": "chip", "x": 540, "y": 545, "text": "save: 200 OK", "col": "green", "cue": "save worked", "mono": True},
     {"type": "callout", "node": "u", "text": "old name again", "col": "red", "cue": "old name", "dx": 40, "dy": 170},
     {"type": "xmark", "node": "u", "cue": "old name"},
     {"type": "stamp", "x": 560, "y": 1230, "text": "STALE", "cue": "what happened"}]}},
  {"narration": "The mistake: you write to the primary, then read from a replica that's behind.",
   "ig": {"kind": "card", "n": 1, "of": 2, "kicker": "THE WRONG WAY", "head": "Write to primary, read from replica",
          "sub": "right after the write", "icon": "warning", "col": "red", "grad": "fire"}},
  {"narration": "Postgres replication is asynchronous by default. The primary commits, then streams the change. For a moment the replica still has the old row, and your refresh lands right there.",
   "ig": {"kind": "diagram", "state": "bad", "tag": "01 · THE WRONG WAY", "head": "Read lands before replay",
    "nodes": [
     {"id": "app", "icon": "server", "x": 200, "y": 620, "label": "Your app", "col": "violet"},
     {"id": "p", "icon": "db", "x": 880, "y": 620, "label": "Primary", "sub": "committed", "col": "teal", "cue": "commits"},
     {"id": "r", "icon": "db", "x": 540, "y": 1000, "label": "Replica", "sub": "still replaying", "col": "amber", "lab": "right", "cue": "replica"}],
    "edges": [
     {"a": "app", "b": "p", "flow": 0, "col": "cyan", "packet": "doc", "cue": "commits", "seq": [["commits", 0.8, "cyan"]]},
     {"a": "p", "b": "r", "flow_type": "conveyor", "flow": 1, "col": "amber", "cue": "streams"},
     {"a": "app", "b": "r", "flow": 0, "col": "red", "packet": "doc", "cue": "refresh", "cut": "lands", "seq": [["refresh", 0.8, "red"]], "bend": 40}],
    "events": [
     {"type": "chip", "x": 540, "y": 470, "text": "async by default", "col": "amber", "cue": "asynchronous", "mono": True},
     {"type": "clock", "x": 250, "y": 1110, "label": "lag window", "cue": "moment"},
     {"type": "callout", "node": "r", "text": "old row", "col": "red", "cue": "old row", "dx": 0, "dy": -190},
     {"type": "fail", "node": "r", "style": "down", "cue": "refresh lands"},
     {"type": "stamp", "x": 640, "y": 1240, "text": "OLD DATA", "cue": "right there"}]},
   "sfx": [{"sound": "alarm", "cue": "refresh lands"}]},
  {"narration": "The fix: make every user read their own writes.",
   "ig": {"kind": "card", "n": 2, "of": 2, "kicker": "THE FIX", "head": "Read your own writes",
          "sub": "from the primary, or a caught-up replica", "icon": "db", "col": "green", "grad": "fresh"}},
  {"narration": "After a user writes, send their reads to the primary for a few seconds. Or read from a replica only once it has replayed past that write. Everyone else keeps using replicas.",
   "ig": {"kind": "diagram", "state": "good", "tag": "02 · THE FIX", "head": "Writer reads the primary",
    "nodes": [
     {"id": "u", "icon": "phone", "x": 200, "y": 620, "label": "Your user", "col": "cyan"},
     {"id": "p", "icon": "db", "x": 880, "y": 620, "label": "Primary", "sub": "new name", "col": "green", "cue": "primary"},
     {"id": "o", "icon": "users", "x": 200, "y": 1000, "label": "Everyone else", "col": "violet", "lab": "right", "cue": "Everyone"},
     {"id": "r", "icon": "db", "x": 880, "y": 1000, "label": "Replica", "col": "teal", "cue": "Everyone"}],
    "edges": [
     {"a": "u", "b": "p", "flow": 2, "col": "green", "packet": "doc", "cue": "send"},
     {"a": "p", "b": "u", "flow_type": "response", "flow": 1, "col": "green", "packet": "doc", "cue": "primary"},
     {"a": "o", "b": "r", "flow": 2, "col": "teal", "cue": "Everyone"}],
    "events": [
     {"type": "chip", "x": 540, "y": 470, "text": "read-your-writes", "col": "green", "cue": "writes", "mono": True},
     {"type": "callout", "node": "u", "text": "few seconds on primary", "col": "green", "cue": "few seconds", "dx": 60, "dy": 170},
     {"type": "check", "node": "u", "cue": "primary"},
     {"type": "chip", "x": 540, "y": 1210, "text": "or wait: replica past write LSN", "col": "green", "cue": "Or read", "mono": True},
     {"type": "check", "node": "r", "cue": "replayed"},
     {"type": "check", "node": "o", "cue": "using"}]}},
  {"narration": "Cheat sheet: replicas lag, the primary has the truth, and your reads follow your writes. Save this for your next system design interview. So next time the old name comes back after a refresh, check which database answered.",
   "ig": {"kind": "recap", "head": "Replica lag in one page", "sub": "read-your-writes",
    "items": [
     {"n": 1, "bad": "Assume replicas are instant", "fix": "Expect replication lag", "icon": "clock", "col": "amber", "cue": "replicas lag"},
     {"n": 2, "bad": "Read own write from replica", "fix": "Read it from the primary", "icon": "db", "col": "teal", "cue": "truth"},
     {"n": 3, "bad": "Send all reads to primary", "fix": "Only the writer's, briefly", "icon": "users", "col": "violet", "cue": "follow"},
     {"n": 4, "bad": "Ignore replica lag", "fix": "Monitor replay lag", "icon": "chart", "col": "cyan", "cue": "writes"}],
    "foot": {"text": "Old name back? Check the replica.", "col": "teal", "cue": "old name"}}}]})

# ---------------- FB 10:30: consistent hashing ----------------
hook = "You add one cache server, and suddenly most of your keys miss at once. Why does one server cause that?"
nodes5 = [{"id": f"c{i}", "icon": "cache", "x": x, "y": 830, "label": f"Node {i}", "col": "blue"}
          for i, x in zip(range(1, 5), (200, 370, 540, 710))]
dump("reel-consistent-hashing", {
 "title": "Consistent hashing: add one server without a cache meltdown",
 "topic": "Consistent hashing vs hash mod N for cache servers",
 "style": "infographic", "platform": "facebook", "slot": "2026-10-11 fb_10:30",
 "hook_spoken": hook,
 "hook_options": [hook,
  "Your cache cluster grows from four servers to five, and the database gets flooded. What just happened?",
  "You scale your cache up to handle traffic, and response times get worse. Why?",
  "Interview question for you: how do you add a cache server without remapping almost every key?",
  "Your hash of key modulo N works fine until N changes. Then what breaks?"],
 "onscreen_hook": "4 → 5 NODES 80% of entries remapped",
 "search_phrase": "consistent hashing",
 "cover_title": "80% MISS?", "cover_kicker": "",
 "cover": {"nodes": [{"icon": "cache", "col": "blue"}, {"icon": "cache", "col": "cyan"},
                     {"icon": "db", "col": "amber", "fail": "overload"}], "fix_icon": "cache"},
 "caption": {"line1": "Consistent hashing explained: add a server without a cache meltdown",
             "cta": "Save this for your next system design interview.",
             "hashtags": ["#consistenthashing", "#systemdesign", "#distributedsystems", "#scalability", "#backend"]},
 "alt_text": "Animated diagram: an app picks a cache node with hash of key modulo N; adding a fifth node remaps about 80 percent of keys and the misses flood the database (red); the fix in green is a consistent hash ring where the new node takes keys only from its neighbor, and a Python check shows 80 percent moved versus 18 percent.",
 "loop_line": "On a ring, under one in five keys move. Add that server again.",
 "sources": [
  "Karger et al., 'Consistent Hashing and Random Trees', STOC 1997: adding or removing a node only remaps the keys in its range (about 1/N of keys) instead of nearly all of them.",
  "Arithmetic: a key stays put from mod 4 to mod 5 only when h mod 20 is 0-3, so 16 of 20 residues move = 80%. Run and asserted in assets/demo.py on 100,000 keys (MD5 hash): mod N 80% moved, ring (200 virtual nodes per server) 18% moved.",
  "Virtual nodes spread each server over many ring points so the load stays even (used by e.g. Amazon Dynamo paper, SOSP 2007)."],
 "palette": "networking",
 "scenes": [
  {"narration": hook,
   "ig": {"kind": "diagram", "state": "bad", "tag": "4 → 5 NODES", "head": "80% of entries remapped", "head_size": 64,
    "nodes": [{"id": "app", "icon": "server", "x": 540, "y": 590, "label": "Your app", "col": "violet", "lab": "right"}]
      + nodes5 + [{"id": "c5", "icon": "cache", "x": 880, "y": 830, "label": "Node 5", "sub": "new", "col": "cyan", "cue": "one cache"},
                  {"id": "db", "icon": "db", "x": 540, "y": 1110, "label": "Database", "col": "amber", "lab": "right"}],
    "edges": [
     {"a": "app", "b": ["c1", "c2", "c3", "c4"], "flow_type": "fanout", "flow": 1, "col": "blue"},
     {"a": "c3", "b": "db", "flow": 0, "col": "red", "burst": "miss"}],
    "events": [
     {"type": "chip", "x": 540, "y": 470, "text": "hash(key) % 4  ->  % 5", "col": "amber", "cue": "add", "mono": True},
     {"type": "fail", "node": "db", "style": "overload", "cue": "at once"},
     {"type": "stamp", "x": 620, "y": 1250, "text": "80% MISS", "cue": "why"}]}},
  {"narration": "The mistake: you pick a cache server with hash of key, mod N.",
   "ig": {"kind": "card", "n": 1, "of": 2, "kicker": "THE WRONG WAY", "head": "hash(key) % N",
          "sub": "N changes, almost every key moves", "icon": "warning", "col": "red", "grad": "fire"}},
  {"narration": "With four servers, a key lives on hash mod four. Add a fifth, and eighty percent of keys change server. They all miss, and every miss hits your database at once.",
   "ig": {"kind": "diagram", "state": "bad", "tag": "01 · THE WRONG WAY", "head": "Mod N: most keys move",
    "nodes": [{"id": "k", "icon": "token", "x": 200, "y": 620, "label": "key 42", "col": "violet", "cue": "a key"},
              {"id": "a", "icon": "cache", "x": 540, "y": 620, "label": "Node 2", "sub": "mod 4", "col": "blue", "cue": "four servers"},
              {"id": "b", "icon": "cache", "x": 880, "y": 620, "label": "Node 5", "sub": "mod 5", "col": "cyan", "cue": "fifth"},
              {"id": "db", "icon": "db", "x": 540, "y": 1010, "label": "Database", "col": "amber", "lab": "right", "cue": "database"}],
    "edges": [
     {"a": "k", "b": "a", "flow": 0, "col": "blue", "packet": "token", "cue": "lives", "seq": [["lives", 0.8, "blue"]]},
     {"a": "k", "b": "b", "flow": 0, "col": "red", "packet": "token", "cue": "change", "seq": [["change", 0.8, "red"]], "bend": 60},
     {"a": "b", "b": "db", "flow": 0, "col": "red", "burst": "every miss"}],
    "events": [
     {"type": "math", "x": 540, "y": 470, "text": "100,000 keys: 80% change node", "cue": "eighty percent"},
     {"type": "xmark", "node": "b", "cue": "all miss"},
     {"type": "fail", "node": "db", "style": "overload", "cue": "every miss"},
     {"type": "stamp", "x": 640, "y": 1240, "text": "DB FLOOD", "cue": "at once"}]},
   "sfx": [{"sound": "alarm", "cue": "every miss"}]},
  {"narration": "The fix: put servers and keys on a hash ring.",
   "ig": {"kind": "card", "n": 2, "of": 2, "kicker": "THE FIX", "head": "Consistent hashing ring",
          "sub": "a new node takes keys from one neighbor", "icon": "cache", "col": "green", "grad": "fresh"}},
  {"narration": "Each key walks clockwise to the next server on the ring. A new server only takes keys from its neighbor. In our test of one hundred thousand keys, fewer than one in five moved.",
   "ig": {"kind": "diagram", "state": "good", "tag": "02 · THE FIX", "head": "Only the neighbor's keys move",
    "nodes": [{"id": "n1", "icon": "cache", "x": 200, "y": 600, "label": "Node 1", "sub": "unchanged", "col": "blue"},
              {"id": "n5", "icon": "cache", "x": 540, "y": 600, "label": "Node 5", "sub": "new", "col": "green", "cue": "new server"},
              {"id": "n2", "icon": "cache", "x": 880, "y": 600, "label": "Node 2", "sub": "neighbor", "col": "blue", "cue": "neighbor"}],
    "edges": [
     {"a": "n2", "b": "n5", "flow": 0, "col": "green", "packet": "key", "cue": "neighbor", "seq": [["neighbor", 0.8, "green"], ["test", 0.8, "green"]]}],
    "events": [
     {"type": "code", "y": 860, "title": "remap.py",
      "lines": ["m = sum(h(k)%4 != h(k)%5 for k in K)", "print(f\"mod N: {m/1000:.0f}% moved\")", "print(f\"ring:  {rm()/1000:.0f}% moved\")"],
      "output": ["mod N: 80% moved", "ring:  18% moved"], "cue": "test", "out_cue": "fewer",
      "check": {"lang": "python", "setup": "assets/ring_setup.py"}},
     {"type": "check", "node": "n1", "cue": "clockwise"},
     {"type": "check", "node": "n5", "cue": "moved"}]}},
  {"narration": "Cheat sheet: modulo remaps most keys, a ring moves a neighbor's share, virtual nodes keep it even. Save this for your next system design interview. On a ring, under one in five keys move. Add that server again.",
   "ig": {"kind": "recap", "head": "Hashing in one page", "sub": "add a node, keep the cache",
    "items": [
     {"n": 1, "bad": "hash(key) % N", "fix": "Hash ring", "icon": "cache", "col": "blue", "cue": "modulo"},
     {"n": 2, "bad": "Most keys remap", "fix": "Only a neighbor's share", "icon": "token", "col": "cyan", "cue": "neighbor"},
     {"n": 3, "bad": "Uneven ring", "fix": "Virtual nodes", "icon": "gear", "col": "violet", "cue": "virtual"},
     {"n": 4, "bad": "Cache miss storm", "fix": "Small, local remap", "icon": "db", "col": "amber", "cue": "Save this"}],
    "foot": {"text": "+1 node: 80% vs 18% moved", "col": "cyan", "cue": "under"}}}]})

# ---------------- FB 14:00: connection pool exhaustion ----------------
hook = "You scale your API from two to twenty instances, and the database starts refusing connections. What did you just do?"
dump("reel-connection-pool-exhaustion", {
 "title": "Connection pool exhaustion: too many connections after scaling up",
 "topic": "DB connection pool exhaustion after scaling app instances",
 "style": "infographic", "platform": "facebook", "slot": "2026-10-11 fb_14:00",
 "hook_spoken": hook,
 "hook_options": [hook,
  "Your app works fine until traffic spikes, then every request waits on a database connection. Why?",
  "You add more servers to fix slow requests, and your database falls over instead. What happened?",
  "Your serverless functions each open their own database connection. What happens at a thousand requests?",
  "Your interviewer asks why adding app servers can take down the database. What's your answer?"],
 "onscreen_hook": "CONNECTION LIMIT More servers. Less uptime.",
 "search_phrase": "connection pool exhaustion",
 "cover_title": "Too many clients", "cover_kicker": "",
 "cover": {"nodes": [{"icon": "server", "col": "violet"}, {"icon": "server", "col": "violet"},
                     {"icon": "db", "col": "teal", "fail": "melt"}], "fix_icon": "gear"},
 "caption": {"line1": "Connection pool exhaustion: why scaling your API can take down your database",
             "cta": "Send this to the dev who just scaled to 20 instances.",
             "hashtags": ["#postgresql", "#systemdesign", "#backenddevelopment", "#databases", "#scalability"]},
 "alt_text": "Animated diagram: twenty API instances each open a pool of ten connections, two hundred in total, against a Postgres limit of one hundred, and new connections fail with 'sorry, too many clients already' (red); the fix in green sizes pools from the database limit and puts PgBouncer in transaction mode in front so many app connections share a few real ones.",
 "loop_line": "So before you scale to twenty instances again, count the connections.",
 "sources": [
  "PostgreSQL 18 docs, 19.3.1 max_connections: 'The default is typically 100 connections'; superuser_reserved_connections default 3. https://www.postgresql.org/docs/current/runtime-config-connection.html (verified 2026-10-11)",
  "PostgreSQL error when the limit is reached: FATAL 53300 'sorry, too many clients already' (src/backend/storage/lmgr/proc.c).",
  "PgBouncer features: transaction pooling assigns a server connection to a client only during a transaction, then returns it to the pool. https://www.pgbouncer.org/features.html (verified 2026-10-11)",
  "Arithmetic 20 instances x pool 10 = 200 > 100 run and asserted in assets/demo.py (same lines as the code card)."],
 "palette": "database",
 "scenes": [
  {"narration": hook,
   "ig": {"kind": "diagram", "state": "bad", "tag": "CONNECTION LIMIT", "head": "More servers. Less uptime.", "head_size": 64,
    "nodes": [
     {"id": "a1", "icon": "server", "x": 200, "y": 600, "label": "API 1", "col": "violet"},
     {"id": "a2", "icon": "server", "x": 200, "y": 820, "label": "API 2", "col": "violet"},
     {"id": "a3", "icon": "server", "x": 200, "y": 1060, "label": "API 20", "col": "violet", "cue": "twenty"},
     {"id": "db", "icon": "db", "x": 760, "y": 820, "label": "Postgres", "col": "teal"}],
    "edges": [
     {"a": "a1", "b": "db", "flow": 1, "col": "violet"},
     {"a": "a2", "b": "db", "flow": 1, "col": "violet"},
     {"a": "a3", "b": "db", "flow": 0, "col": "red", "burst": "refusing", "cue": "twenty"}],
    "events": [
     {"type": "chip", "x": 540, "y": 470, "text": "2 -> 20 instances", "col": "amber", "cue": "scale", "mono": True},
     {"type": "fail", "node": "db", "style": "overload", "cue": "refusing"},
     {"type": "callout", "node": "db", "text": "refusing connections", "col": "red", "cue": "connections", "dx": -40, "dy": 180},
     {"type": "stamp", "x": 600, "y": 1250, "text": "TOO MANY", "cue": "what did"}]}},
  {"narration": "The mistake: every instance opens its own pool to the database.",
   "ig": {"kind": "card", "n": 1, "of": 2, "kicker": "THE WRONG WAY", "head": "Every instance, its own pool",
          "sub": "pools multiply when you scale out", "icon": "warning", "col": "red", "grad": "fire"}},
  {"narration": "Twenty instances times a pool of ten is two hundred connections. Postgres defaults to one hundred. Past the limit, new connections get: sorry, too many clients already.",
   "ig": {"kind": "diagram", "state": "bad", "tag": "01 · THE WRONG WAY", "head": "Pools add up past the limit",
    "nodes": [
     {"id": "a", "icon": "server", "x": 200, "y": 600, "label": "20 instances", "sub": "pool of 10 each", "col": "violet", "cue": "Twenty"},
     {"id": "db", "icon": "db", "x": 880, "y": 600, "label": "Postgres", "sub": "max 100", "col": "teal", "cue": "Postgres"}],
    "edges": [
     {"a": "a", "b": "db", "flow": 0, "col": "red", "burst": "Past", "cue": "Twenty"}],
    "events": [
     {"type": "code", "y": 830, "title": "pool_math.py",
      "lines": ["instances, pool = 20, 10", "need = instances * pool", "max_conn = 100  # Postgres default", "print(need, \"needed >\", max_conn)"],
      "output": ["200 needed > 100"], "cue": "times", "out_cue": "hundred connections",
      "check": {"lang": "python"}},
     {"type": "fail", "node": "db", "style": "melt", "cue": "Past"},
     {"type": "chip", "x": 540, "y": 1180, "text": "FATAL: too many clients already", "col": "red", "cue": "sorry", "mono": True}]},
   "sfx": [{"sound": "alarm", "cue": "sorry"}]},
  {"narration": "The fix: fewer real connections, shared well.",
   "ig": {"kind": "card", "n": 2, "of": 2, "kicker": "THE FIX", "head": "Right-size pools + a pooler",
          "sub": "count connections before you scale", "icon": "gear", "col": "green", "grad": "fresh"}},
  {"narration": "Size pools from the database limit, not the instance count. Put PgBouncer in front, in transaction mode, so many app connections share a few real ones.",
   "ig": {"kind": "diagram", "state": "good", "tag": "02 · THE FIX", "head": "Pooler in front",
    "nodes": [
     {"id": "a", "icon": "server", "x": 200, "y": 620, "label": "20 instances", "col": "violet"},
     {"id": "pb", "icon": "gear", "x": 540, "y": 620, "label": "PgBouncer", "sub": "transaction mode", "col": "green", "cue": "PgBouncer"},
     {"id": "db", "icon": "db", "x": 880, "y": 620, "label": "Postgres", "sub": "under limit", "col": "green", "cue": "real ones"}],
    "edges": [
     {"a": "a", "b": "pb", "flow": 3, "col": "cyan", "cue": "PgBouncer"},
     {"a": "pb", "b": "db", "flow": 1, "col": "green", "cue": "share"}],
    "events": [
     {"type": "math", "x": 540, "y": 470, "text": "pool size x instances < max_connections", "cue": "limit", "size": 30},
     {"type": "steps", "x": 140, "y": 900, "col": "green", "title": "checklist",
      "lines": ["1. Pool size from the DB limit", "2. Pooler in transaction mode", "3. Few real DB connections"],
      "cues": ["database limit", "transaction", "real ones"], "cue": "Size"},
     {"type": "check", "node": "pb", "cue": "transaction"},
     {"type": "check", "node": "db", "cue": "real ones"}]}},
  {"narration": "Cheat sheet: instances times pool stays under the limit, add a pooler, and watch the count. Send this to the dev who just scaled to twenty instances. So before you scale to twenty instances again, count the connections.",
   "ig": {"kind": "recap", "head": "Pools in one page", "sub": "scale the app, not the connections",
    "items": [
     {"n": 1, "bad": "Pool size per instance only", "fix": "Instances x pool < limit", "icon": "server", "col": "violet", "cue": "instances"},
     {"n": 2, "bad": "Raise max_connections", "fix": "Add a pooler", "icon": "gear", "col": "green", "cue": "pooler"},
     {"n": 3, "bad": "Open one per request", "fix": "Reuse pooled connections", "icon": "db", "col": "cyan", "cue": "limit"},
     {"n": 4, "bad": "Find out in production", "fix": "Watch connection count", "icon": "chart", "col": "teal", "cue": "watch"}],
    "foot": {"text": "20 x 10 = 200 > 100", "col": "teal", "cue": "before you"}}}]})
print("ok")
