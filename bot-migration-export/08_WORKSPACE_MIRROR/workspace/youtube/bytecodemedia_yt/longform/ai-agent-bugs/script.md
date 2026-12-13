# 5 Bugs AI Coding Agents Ship to Production

**Duration:** 278.00s (4:38) | **Voice:** Kokoro-82M af_heart @ 0.98 | **Format:** 1920x1080 30fps H.264/AAC | **Style:** infographic + GitHub-PR review cards

## Target searches
- AI generated code bugs
- AI code review checklist
- AI coding agent mistakes

## Hooks (5 written, 1 chosen)
- **H1 (chosen):** "This pull request passed every test. Your AI agent wrote it. It leaked every user's password in prod." (the user's hook, with 'Your' as word 7; concrete failure on screen from frame 0 (red X on the log file and the real leaked log line, next to a green '3 passed' CI chip); the question it leaves open: how did tests miss it?)
- **H2:** "Your AI agent's pull request just marked an unpaid order as paid, and every test is green." (strong, but that's bug 4, so the payoff comes late)
- **H3:** "This package doesn't exist. Your AI agent added it anyway, and an attacker can register it tonight." (very concrete, but security-only framing undersells the other four)
- **H4:** "Alice changed one number in a URL and read Bob's invoice. The AI wrote that endpoint." (great story, weaker 'you')
- **H5:** "AI coding agents ship the same five bugs. Here's each one, and the comment that catches it." (a summary, not a failure; leaks the hook)

On-screen text 0-2s: tag "PR #482 · ALL CHECKS PASSED" + headline "Every test green. Then prod." (differs from the spoken line).

## Chapters
- 00:00 AI pull request leaks passwords
- 00:19 Bug 1: Hallucinated packages (slopsquatting)
- 01:16 Bug 2: Missing authorization check (IDOR)
- 02:00 Bug 3: N+1 queries in a loop
- 02:41 Bug 4: Swallowed errors, empty except
- 03:20 Bug 5: Passwords and PII in logs
- 04:01 AI PR review checklist
- 04:21 Which bug did your AI ship?

## Scenes

### 1. [00:00-00:07] `pr` / bad: Every test green. Then prod.

[PR CARD] auth.py
```diff
 @app.post("/login")
 def login():
     body = request.get_json()
+    log.info("login request: %s", body)
     user = authenticate(body["email"], body["password"])
```
[TERMINAL, real output] `$ python demo.py auth_bad` → `INFO login request: {'email': 'ana@shop.io', 'password': '<PASSWORD>'}`

> This pull request passed every test. Your AI agent wrote it. It leaked every user's password in prod.

### 2. [00:07-00:19] `title`: 5 bugs. 5 fixes.

> Here are five bugs AI coding agents ship to production: the real code, how each one fails, and the review comment a senior leaves to catch it. Bug five is the one from that pull request.

### 3. [00:19-00:22] `card`: A package that doesn't exist

> Bug one. A package that doesn't exist.

### 4. [00:22-00:54] `pr` / bad: The package that doesn't exist

[PR CARD] requirements.txt
```diff
 flask==3.1.3
+flask-jwt-guard==1.2.0
```
[REVIEW COMMENT] This package isn't on PyPI. Where did this name come from?
[TERMINAL, real output] `$ pip install flask-jwt-guard==1.2.0` → `ERROR: No matching distribution found for flask-jwt-guard==1.2.0`

> You ask the agent for token auth. It adds a package to your requirements: flask jwt guard. It looks real. Pip disagrees: no matching distribution. Models invent package names like this. A study of sixteen code models found that at least five point two percent of the packages commercial models suggested didn't exist, and twenty one point seven percent for open source models. Attackers register those names, so the next install runs their code. That's called slopsquatting.

### 5. [00:54-01:16] `pr` / good: Verify it exists. Pin it.

[PR CARD] requirements.txt
```diff
-flask-jwt-guard==1.2.0
+flask-jwt-extended==4.7.4
```
[REVIEW COMMENT] Does this package exist, and who publishes it? Use the maintained one and pin it with hashes.
[TERMINAL, real output] `$ pip index versions flask-jwt-extended` → `flask-jwt-extended (4.7.4)`

> The fix: never install a name you haven't checked. Look it up on PyPI, then check the repo, the maintainers and the release history. Here, the real, maintained library is flask jwt extended. Pin it in a lock file with hashes, so a lookalike can't slip in. The senior's review comment: does this package exist, and who publishes it?

### 6. [01:16-01:18] `card`: An endpoint anyone can read

> Bug two. An endpoint anyone can read.

### 7. [01:18-01:41] `pr` / bad: Logged in, but not authorized

[PR CARD] app.py
```diff
+@app.get("/invoices/<int:inv_id>")
+@login_required
+def get_invoice(inv_id):
+    inv = INVOICES[inv_id]
+    return jsonify(inv)
```
[REVIEW COMMENT] Logged in isn't authorized. Anyone can read any invoice by changing the ID.
[TERMINAL, real output] `$ python demo.py app_bad 2` → `alice GET /invoices/2 -> 200 {"owner":"bob","total":420}`

> Next, the agent adds an invoice endpoint. It checks that you're logged in, but never checks that the invoice is yours. So Alice, logged in, changes the ID in the URL from one to two, and gets Bob's invoice. That's an insecure direct object reference. It falls under broken access control, which is number one on the twenty twenty-five OWASP Top Ten.

### 8. [01:41-02:00] `pr` / good: Check who owns the data

[PR CARD] app.py
```diff
-    inv = INVOICES[inv_id]
+    inv = INVOICES.get(inv_id)
+    if not inv or inv["owner"] != g.user:
+        abort(404)
     return jsonify(inv)
```
[REVIEW COMMENT] Who is allowed to read this, and where is that checked? Add a test: Alice asks for Bob's invoice.
[TERMINAL, real output] `$ python demo.py app_fixed 2 1` → `alice GET /invoices/2 -> 404` | `alice GET /invoices/1 -> 200 {"owner":"alice","total":120}`

> The fix: authorization, not just authentication. Load the invoice, and if it isn't owned by the current user, return four oh four, so you don't even confirm it exists. Then add a test that logs in as Alice and asks for Bob's invoice. The review comment: who is allowed to read this, and where is that checked?

### 9. [02:00-02:03] `card`: The query inside a loop

> Bug three. The query inside a loop.

### 10. [02:03-02:22] `pr` / bad: 101 queries for one page

[PR CARD] feed.py
```diff
+posts = db.execute(POSTS_SQL).fetchall()
+feed = []
+for pid, title, author_id in posts:
+    row = db.execute(
+        "SELECT name FROM users WHERE id=?",
+        (author_id,)).fetchone()
+    feed.append((title, row[0]))
```
[REVIEW COMMENT] This runs one query per post. How many queries for 100 rows?
[TERMINAL, real output] `$ python feed.py bad` → `posts: 100  queries: 101`

> The agent builds a blog feed. It loads a hundred posts, then, inside the loop, runs one more query per post to fetch the author. That's the N plus one problem: one hundred and one queries for a single page. On a tiny test database it feels instant. In production, every page load hammers the database.

### 11. [02:22-02:41] `pr` / good: One query with a JOIN

[PR CARD] feed.py
```diff
-posts = db.execute(POSTS_SQL).fetchall()
-feed = []
-for pid, title, author_id in posts:
-    row = db.execute(
-        "SELECT name FROM users WHERE id=?",
-        (author_id,)).fetchone()
-    feed.append((title, row[0]))
+feed = db.execute(
+    "SELECT p.title, u.name FROM posts p"
+    " JOIN users u ON u.id = p.author_id"
+).fetchall()
```
[REVIEW COMMENT] How many queries for 100 rows? Now it's 1. Add a test that counts them.
[TERMINAL, real output] `$ python feed.py fixed` → `posts: 100  queries: 101`

> The fix: one query with a join, or your ORM's eager loading, like select related in Django, or selectinload in SQLAlchemy. Same hundred posts, one query. The review comment: how many queries does this run for a hundred rows? Count them in a test, so it can't creep back.

### 12. [02:41-02:43] `card`: The error that disappears

> Bug four. The error that disappears.

### 13. [02:43-03:01] `pr` / bad: The error that vanished

[PR CARD] checkout.py
```diff
 def checkout(order):
+    try:
+        gateway.charge(order.card, order.total)
+    except Exception:
+        pass
     order.status = "paid"
```
[REVIEW COMMENT] A declined card falls through to status = "paid". Never swallow errors silently.
[TERMINAL, real output] `$ python checkout.py bad   # test card: declined` → `order 1042 status: paid`

> Asked to make checkout more robust, the agent wraps the payment call in try, except, pass. Now when the card is declined, the error just vanishes, and the very next line marks the order as paid. No crash, no log, no alert. You ship products nobody paid for.

### 14. [03:01-03:20] `pr` / good: Catch it. Handle it. Log it.

[PR CARD] checkout.py
```diff
-    except Exception:
-        pass
+    except CardDeclined:
+        log.warning("payment declined for order %s", order.id)
+        order.status = "payment_failed"
+        return order
     order.status = "paid"
```
[REVIEW COMMENT] What happens to the customer when this fails? Handle the decline, let everything else crash.
[TERMINAL, real output] `$ python checkout.py fixed` → `WARNING payment declined for order 1042` | `order 1042 status: payment_failed`

> The fix: catch only the error you expect, and handle it on purpose. A declined card marks the order as payment failed and logs a warning. Anything unexpected still crashes loudly, so you find out. The review comment: what happens to the customer when this fails? Never accept an empty except.

### 15. [03:20-03:22] `card`: Passwords in your logs

> Bug five. Passwords in your logs.

### 16. [03:22-03:43] `pr` / bad: Passwords in your logs

[PR CARD] auth.py
```diff
 @app.post("/login")
 def login():
     body = request.get_json()
+    log.info("login request: %s", body)
     user = authenticate(body["email"], body["password"])
```
[REVIEW COMMENT] This logs the raw body, password included. Log events, not payloads.
[TERMINAL, real output] `$ python demo.py auth_bad` → `INFO login request: {'email': 'ana@shop.io', 'password': '<PASSWORD>'}`

> And here's that pull request from the start. The agent adds debug logging to the login handler, and logs the whole request body. All three tests pass, because they check the login, not the logs. In production, every login writes an email and a plain text password into your logs, where every engineer and every log tool can read them.

### 17. [03:43-04:01] `pr` / good: Log events, not payloads

[PR CARD] auth.py
```diff
-    log.info("login request: %s", body)
     user = authenticate(body["email"], body["password"])
+    log.info("login ok=%s user_id=%s", bool(user),
+             user and user["id"])
```
[REVIEW COMMENT] What exactly ends up in this log line? Now: outcome and user ID. No password.
[TERMINAL, real output] `$ python demo.py auth_fixed` → `INFO login ok=True user_id=17`

> The fix: log events, not payloads. Log the user ID and the outcome, never the body. Add a redaction filter as a safety net. OWASP's logging cheat sheet lists passwords among the data that shouldn't be logged. The review comment: what exactly ends up in this log line?

### 18. [04:01-04:21] `recap`: AI PR review checklist

> Here's the AI PR review checklist. One: every new package exists, is trusted, and is pinned. Two: every endpoint checks who owns the data. Three: count the queries. Four: no empty catch blocks. Five: nothing sensitive in the logs. And remember, green tests only prove what they test.

### 19. [04:21-04:38] `end`: Which one did your AI ship?

> Which of these five has your AI agent shipped? Tell me the number in the comments. And for the full workflow, how senior developers use AI in twenty twenty-six is right here.
