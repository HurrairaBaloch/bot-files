"""Script + infographic/PR-card spec for '5 Bugs AI Coding Agents Ship'. Writes script_scenes.json.
All terminal text on screen is read from verify/outputs.txt (produced by verify/run_all.sh)."""
import json, re

OUT = open("verify/outputs.txt").read().splitlines()
def out(prefix):
    m = [l for l in OUT if l.startswith(prefix)]
    assert m, prefix
    return m[0]
PASS_BAD, PASS_FIX = [l for l in OUT if re.match(r"\d+ passed in", l)][:2]

def N(id, icon, x, y, label, sub="", col="blue", cue=None, lab="below"):
    return {"id": id, "icon": icon, "x": x, "y": y, "label": label, "sub": sub, "col": col, "cue": cue, "lab": lab}
def E(a, b, cue=None, flow=3, col="cyan", **kw):
    return dict(a=a, b=b, cue=cue, flow=flow, col=col, **kw)
def TERM(cmd, outs, cue, x=70, y=560, w=930, **kw):
    return dict(cmd=cmd, out=outs, cue=cue, x=x, y=y, w=w, **kw)
ACC = {1: "amber", 2: "violet", 3: "blue", 4: "pink", 5: "teal"}

S = []
LOGIN = [[" ", '@app.post("/login")'], [" ", "def login():"], [" ", "    body = request.get_json()"],
         ["+", '    log.info("login request: %s", body)'],
         [" ", '    user = authenticate(body["email"], body["password"])']]
# 0 HOOK
S.append({"chapter": "The AI pull request that leaked passwords", "ig": {
    "kind": "pr", "state": "bad", "tag": "PR #482 · ALL CHECKS PASSED", "head": "Every test green. Then prod.",
    "pr": {"title": "Add debug logging to login", "num": 482, "file": "auth.py", "accent": "teal", "lines": LOGIN,
           "ci": {"text": PASS_BAD}, "flag": {"line": 3, "cue": 0.0}},
    "term": TERM("$ python demo.py auth_bad", [[out("INFO login request"), "red"]], 0.0, y=500),
    "nodes": [N("u", "users", 1150, 300, "Users", "logging in", "cyan"), N("a", "server", 1440, 300, "Login API", "", "blue"),
              N("l", "doc", 1730, 300, "Log files", "", "teal"), N("v", "users", 1730, 590, "Log readers", "see every password", "red")],
    "edges": [E("u", "a", None, 3), E("a", "l", None, 3), E("l", "v", 0.0, 4, col="red")],
    "events": [{"type": "fail", "node": "l", "style": "down", "cue": 0.0},
               {"type": "stamp", "x": 1420, "y": 735, "text": "PASSWORDS IN LOGS", "cue": "leaked"}]},
  "narration": "This pull request passed every test. Your AI agent wrote it. It leaked every user's password in prod."})
# 1 TURN
S.append({"ig": {"kind": "title", "kicker": "AI CODE REVIEW", "head": "5 bugs. 5 fixes.", "sub": "Real code. Real output. The review comment a senior leaves.",
    "items": [{"n": 1, "t": "Fake package", "icon": "package", "col": ACC[1]},
              {"n": 2, "t": "Missing auth check", "icon": "lock", "col": ACC[2]},
              {"n": 3, "t": "N+1 queries", "icon": "db", "col": ACC[3]},
              {"n": 4, "t": "Swallowed errors", "icon": "void", "col": ACC[4]},
              {"n": 5, "t": "Passwords in logs", "icon": "doc", "col": ACC[5], "cue": "five"}],
    "hot": {"n": 5, "cue": "five is", "text": "that pull request"}},
  "narration": "Here are five bugs AI coding agents ship to production: the real code, how each one fails, and the review comment a senior leaves to catch it. Bug five is the one from that pull request."})

def card(n, title, sub, icon, narr, chapter):
    return {"chapter": chapter, "ig": {"kind": "card", "n": n, "head": title, "sub": sub, "icon": icon, "col": ACC[n]}, "narration": narr}

# BUG 1 ----------------------------------------------------------------
S.append(card(1, "A package that doesn't exist", "hallucinated names, and the attackers who claim them", "package",
              "Bug one. A package that doesn't exist.", "Bug 1: Hallucinated packages (slopsquatting)"))
S.append({"ig": {"kind": "pr", "state": "bad", "tag": "BUG 1 · THE AI'S PULL REQUEST", "head": "The package that doesn't exist",
    "pr": {"title": "Add JWT auth", "num": 311, "file": "requirements.txt", "accent": ACC[1],
           "lines": [[" ", "flask==3.1.3"], ["+", "flask-jwt-guard==1.2.0"]], "t0": "requirements",
           "flag": {"line": 1, "cue": "flask jwt guard"},
           "comment": {"cue": "invent", "text": "This package isn't on PyPI. Where did this name come from?"}},
    "term": TERM("$ pip install flask-jwt-guard==1.2.0", [[out("ERROR: No matching"), "red"]], "disagrees", y=560),
    "nodes": [N("b", "bot", 1150, 290, "AI agent", "", "cyan"), N("r", "doc", 1430, 290, "requirements.txt", "", "amber", cue="requirements"),
              N("p", "package", 1710, 290, "PyPI", "name not found", "gray", cue="disagrees"),
              N("x", "user", 1710, 570, "Attacker", "registers the name", "red", cue="attackers register"),
              N("s", "server", 1430, 570, "Your server", "", "blue", cue="next install")],
    "edges": [E("b", "r", "requirements", 3, col="amber"), E("r", "p", "disagrees", 2, col="amber"),
              E("x", "p", "attackers register", 3, col="red"), E("p", "s", "next install", 4, col="red")],
    "events": [{"type": "fail", "node": "s", "style": "melt", "cue": "runs their"},
               {"type": "math", "x": 1450, "y": 790, "text": "16 models: 5.2%+ / 21.7% made-up packages", "cue": "sixteen"},
               {"type": "stamp", "x": 1450, "y": 466, "text": "SLOPSQUATTING", "cue": "slopsquatting"}]},
  "narration": "You ask the agent for token auth. It adds a package to your requirements: flask jwt guard. It looks real. Pip disagrees: no matching distribution. Models invent package names like this. A study of sixteen code models found that at least five point two percent of the packages commercial models suggested didn't exist, and twenty one point seven percent for open source models. Attackers register those names, so the next install runs their code. That's called slopsquatting."})
S.append({"ig": {"kind": "pr", "state": "good", "tag": "BUG 1 · THE SENIOR'S FIX", "head": "Verify it exists. Pin it.",
    "pr": {"title": "Suggested change", "num": 311, "file": "requirements.txt", "accent": ACC[1], "author": "senior-dev",
           "lines": [["-", "flask-jwt-guard==1.2.0"], ["+", "flask-jwt-extended==4.7.4"]],
           "flag": {"line": 1, "cue": "flask jwt extended"},
           "comment": {"cue": "review comment", "text": "Does this package exist, and who publishes it? Use the maintained one and pin it with hashes."}},
    "term": TERM("$ pip index versions flask-jwt-extended", [[out("flask-jwt-extended ("), "green"]], "look it up", y=560),
    "nodes": [N("r", "doc", 1150, 290, "requirements", "", "amber"), N("c", "shield", 1430, 290, "Check it", "PyPI, repo, maintainers", "violet", cue="look it up"),
              N("p", "package", 1710, 290, "flask-jwt-extended", "maintained", "green", cue="maintained"),
              N("k", "key", 1710, 570, "Lock file", "hashes pinned", "amber", cue="lock file"),
              N("s", "server", 1430, 570, "Your server", "", "blue", cue="lock file")],
    "edges": [E("r", "c", "look it up", 3), E("c", "p", "maintained", 3, col="green"), E("p", "s", "lock file", 3, col="green"),
              E("k", "s", "hashes", 2, col="amber")],
    "events": [{"type": "check", "node": "s", "cue": "slip in"}]},
  "narration": "The fix: never install a name you haven't checked. Look it up on PyPI, then check the repo, the maintainers and the release history. Here, the real, maintained library is flask jwt extended. Pin it in a lock file with hashes, so a lookalike can't slip in. The senior's review comment: does this package exist, and who publishes it?"})
# BUG 2 ----------------------------------------------------------------
S.append(card(2, "An endpoint anyone can read", "logged in is not the same as allowed", "lock",
              "Bug two. An endpoint anyone can read.", "Bug 2: Missing authorization check (IDOR)"))
S.append({"ig": {"kind": "pr", "state": "bad", "tag": "BUG 2 · THE AI'S PULL REQUEST", "head": "Logged in, but not authorized",
    "pr": {"title": "Add invoice endpoint", "num": 327, "file": "app.py", "accent": ACC[2],
           "lines": [["+", '@app.get("/invoices/<int:inv_id>")'], ["+", "@login_required"], ["+", "def get_invoice(inv_id):"],
                     ["+", "    inv = INVOICES[inv_id]"], ["+", "    return jsonify(inv)"]], "t0": "invoice endpoint",
           "flag": {"line": 3, "cue": "never checks"},
           "comment": {"cue": "insecure", "text": "Logged in isn't authorized. Anyone can read any invoice by changing the ID."}},
    "term": TERM("$ python demo.py app_bad 2", [[out('alice GET /invoices/2 -> 200'), "red"]], "gets bobs", y=668),
    "nodes": [N("u", "user", 1150, 290, "Alice", "logged in", "cyan"), N("a", "server", 1430, 290, "Invoice API", "checks login only", "violet"),
              N("d", "db", 1710, 290, "Invoices", "", "amber"), N("i", "doc", 1430, 570, "Bob's invoice", "total: 420", "red", cue="gets bobs")],
    "edges": [E("u", "a", "changes the id", 3), E("a", "d", "changes the id", 3), E("d", "i", "gets bobs", 3, col="red"),
              E("i", "u", "gets bobs", 3, col="red")],
    "events": [{"type": "chip", "x": 1290, "y": 200, "text": "GET /invoices/2", "col": "violet", "cue": "changes the id"},
               {"type": "stamp", "x": 1640, "y": 520, "text": "IDOR", "cue": "insecure direct"},
               {"type": "chip", "x": 1450, "y": 790, "text": "OWASP Top 10:2025 · A01 Broken Access Control", "col": "red", "cue": "number one"}]},
  "narration": "Next, the agent adds an invoice endpoint. It checks that you're logged in, but never checks that the invoice is yours. So Alice, logged in, changes the ID in the URL from one to two, and gets Bob's invoice. That's an insecure direct object reference. It falls under broken access control, which is number one on the twenty twenty-five OWASP Top Ten."})
S.append({"ig": {"kind": "pr", "state": "good", "tag": "BUG 2 · THE SENIOR'S FIX", "head": "Check who owns the data",
    "pr": {"title": "Suggested change", "num": 327, "file": "app.py", "accent": ACC[2], "author": "senior-dev",
           "lines": [["-", "    inv = INVOICES[inv_id]"], ["+", "    inv = INVOICES.get(inv_id)"],
                     ["+", '    if not inv or inv["owner"] != g.user:'], ["+", "        abort(404)"], [" ", "    return jsonify(inv)"]],
           "flag": {"line": 2, "span": 2, "cue": "owned"},
           "comment": {"cue": "review comment", "text": "Who is allowed to read this, and where is that checked? Add a test: Alice asks for Bob's invoice."}},
    "term": TERM("$ python demo.py app_fixed 2 1", [[out("alice GET /invoices/2 -> 404"), "green"],
                                                     [out("alice GET /invoices/1 -> 200"), "green"]], "four oh four", y=668),
    "nodes": [N("u", "user", 1150, 290, "Alice", "logged in", "cyan"), N("a", "shield", 1430, 290, "Invoice API", "owner check", "violet", cue="authorization"),
              N("d", "db", 1710, 290, "Invoices", "", "amber"), N("i", "doc", 1430, 570, "Bob's invoice", "stays private", "green", cue="four oh four")],
    "edges": [E("u", "a", None, 3), E("a", "d", "load the invoice", 3)],
    "events": [{"type": "callout", "node": "u", "text": "404 Not Found", "col": "green", "cue": "four oh four", "dx": 0, "dy": 280},
               {"type": "check", "node": "i", "cue": "four oh four"}]},
  "narration": "The fix: authorization, not just authentication. Load the invoice, and if it isn't owned by the current user, return four oh four, so you don't even confirm it exists. Then add a test that logs in as Alice and asks for Bob's invoice. The review comment: who is allowed to read this, and where is that checked?"})
# BUG 3 ----------------------------------------------------------------
LOOP = [["+", "posts = db.execute(POSTS_SQL).fetchall()"], ["+", "feed = []"], ["+", "for pid, title, author_id in posts:"],
        ["+", "    row = db.execute("], ["+", '        "SELECT name FROM users WHERE id=?",'], ["+", "        (author_id,)).fetchone()"],
        ["+", "    feed.append((title, row[0]))"]]
S.append(card(3, "The query inside a loop", "one page, a hundred and one queries", "db",
              "Bug three. The query inside a loop.", "Bug 3: N+1 queries"))
S.append({"ig": {"kind": "pr", "state": "bad", "tag": "BUG 3 · THE AI'S PULL REQUEST", "head": "101 queries for one page",
    "pr": {"title": "Add blog feed", "num": 344, "file": "feed.py", "accent": ACC[3], "lines": LOOP, "t0": "blog feed",
           "flag": {"line": 3, "span": 3, "cue": "inside the loop"},
           "comment": {"cue": "n plus", "text": "This runs one query per post. How many queries for 100 rows?"}},
    "term": TERM("$ python feed.py bad", [[out("posts: 100  queries: 101"), "red"]], "one hundred and one", x=1060, y=640, w=790),
    "nodes": [N("a", "server", 1180, 330, "Feed API", "", "blue"), N("d", "db", 1680, 330, "Database", "", "amber")],
    "edges": [E("a", "d", "inside the loop", 2, col="blue", ramp=["one more", "production"], to=12)],
    "events": [{"type": "counter", "node": "d", "prefix": "queries: ", "dy": -190, "steps": [["one more", 1], ["per post", 38], ["author", 77], ["one hundred and one", 101]]},
               {"type": "math", "x": 1430, "y": 530, "text": "1 + 100 posts = 101 queries", "cue": "one hundred and one"},
               {"type": "fail", "node": "d", "style": "overload", "cue": "production"}]},
  "narration": "The agent builds a blog feed. It loads a hundred posts, then, inside the loop, runs one more query per post to fetch the author. That's the N plus one problem: one hundred and one queries for a single page. On a tiny test database it feels instant. In production, every page load hammers the database."})
S.append({"ig": {"kind": "pr", "state": "good", "tag": "BUG 3 · THE SENIOR'S FIX", "head": "One query with a JOIN",
    "pr": {"title": "Suggested change", "num": 344, "file": "feed.py", "accent": ACC[3], "author": "senior-dev", "lh": 34, "fs": 22, "step": 0.1,
           "lines": [["-", l[1]] for l in LOOP] + [["+", "feed = db.execute("], ["+", '    "SELECT p.title, u.name FROM posts p"'],
                                                   ["+", '    " JOIN users u ON u.id = p.author_id"'], ["+", ").fetchall()"]],
           "flag": {"line": 7, "span": 4, "cue": "join"},
           "comment": {"cue": "review comment", "text": "How many queries for 100 rows? Now it's 1. Add a test that counts them."}},
    "term": TERM("$ python feed.py fixed", [[out("posts: 100  queries: 1"), "green"]], "same hundred", x=1060, y=640, w=790),
    "nodes": [N("a", "server", 1180, 330, "Feed API", "", "blue"), N("d", "db", 1680, 330, "Database", "calm", "green")],
    "edges": [E("a", "d", "join", 1, col="green")],
    "events": [{"type": "chip", "x": 1430, "y": 230, "text": "1 query · JOIN", "col": "green", "cue": "same hundred"},
               {"type": "math", "x": 1430, "y": 530, "text": "select_related · selectinload", "cue": "eager"},
               {"type": "check", "node": "d", "cue": "one query"}]},
  "narration": "The fix: one query with a join, or your ORM's eager loading, like select related in Django, or selectinload in SQLAlchemy. Same hundred posts, one query. The review comment: how many queries does this run for a hundred rows? Count them in a test, so it can't creep back."})
# BUG 4 ----------------------------------------------------------------
S.append(card(4, "The error that disappears", "try, except, pass", "void",
              "Bug four. The error that disappears.", "Bug 4: Swallowed errors (empty catch)"))
S.append({"ig": {"kind": "pr", "state": "bad", "tag": "BUG 4 · THE AI'S PULL REQUEST", "head": "The error that vanished",
    "pr": {"title": "Make checkout more robust", "num": 358, "file": "checkout.py", "accent": ACC[4],
           "lines": [[" ", "def checkout(order):"], ["+", "    try:"], ["+", "        gateway.charge(order.card, order.total)"],
                     ["+", "    except Exception:"], ["+", "        pass"], [" ", '    order.status = "paid"']], "t0": "robust",
           "flag": {"line": 3, "span": 2, "cue": "except pass"},
           "comment": {"cue": "vanishes", "text": 'A declined card falls through to status = "paid". Never swallow errors silently.'}},
    "term": TERM("$ python checkout.py bad   # test card: declined", [[out("order 1042 status: paid"), "red"]], "marks the order", y=706),
    "nodes": [N("c", "server", 1150, 290, "Checkout", "", "blue"), N("g", "card", 1450, 290, "Payment gateway", "", "violet"),
              N("v", "void", 1450, 570, "except: pass", "", "pink", cue="vanishes"),
              N("o", "doc", 1750, 570, "Order 1042", "status: paid", "red", cue="marks the order")],
    "edges": [E("c", "g", "payment call", 3), E("g", "v", "vanishes", 3, col="red"), E("c", "o", "marks the order", 2, col="red")],
    "events": [{"type": "fail", "node": "g", "style": "down", "cue": "declined"},
               {"type": "stamp", "x": 1600, "y": 745, "text": "NOBODY PAID", "cue": "nobody paid"}]},
  "narration": "Asked to make checkout more robust, the agent wraps the payment call in try, except, pass. Now when the card is declined, the error just vanishes, and the very next line marks the order as paid. No crash, no log, no alert. You ship products nobody paid for."})
S.append({"ig": {"kind": "pr", "state": "good", "tag": "BUG 4 · THE SENIOR'S FIX", "head": "Catch it. Handle it. Log it.",
    "pr": {"title": "Suggested change", "num": 358, "file": "checkout.py", "accent": ACC[4], "author": "senior-dev", "fs": 22, "lh": 38,
           "lines": [["-", "    except Exception:"], ["-", "        pass"], ["+", "    except CardDeclined:"],
                     ["+", '        log.warning("payment declined for order %s", order.id)'],
                     ["+", '        order.status = "payment_failed"'], ["+", "        return order"], [" ", '    order.status = "paid"']],
           "flag": {"line": 2, "span": 4, "cue": "catch only"},
           "comment": {"cue": "review comment", "text": "What happens to the customer when this fails? Handle the decline, let everything else crash."}},
    "term": TERM("$ python checkout.py fixed", [[out("WARNING payment declined"), "amber"], [out("order 1042 status: payment_failed"), "green"]],
                 "logs a warning", x=1060, y=650, w=790),
    "nodes": [N("g", "card", 1150, 290, "Payment gateway", "declined", "violet"), N("h", "shield", 1450, 290, "except CardDeclined", "", "green", cue="catch only"),
              N("l", "monitor", 1750, 290, "Logs", "warning", "amber", cue="logs a warning"),
              N("o", "doc", 1450, 500, "Order 1042", "payment_failed", "green", cue="payment failed", lab="right")],
    "edges": [E("g", "h", "catch only", 3), E("h", "l", "logs a warning", 3, col="amber"), E("h", "o", "payment failed", 3, col="green")]},
  "narration": "The fix: catch only the error you expect, and handle it on purpose. A declined card marks the order as payment failed and logs a warning. Anything unexpected still crashes loudly, so you find out. The review comment: what happens to the customer when this fails? Never accept an empty except."})
# BUG 5 ----------------------------------------------------------------
S.append(card(5, "Passwords in your logs", "the bug from the opening pull request", "doc",
              "Bug five. Passwords in your logs.", "Bug 5: Secrets and PII in logs"))
S.append({"ig": {"kind": "pr", "state": "bad", "tag": "BUG 5 · THE AI'S PULL REQUEST", "head": "Passwords in your logs",
    "pr": {"title": "Add debug logging to login", "num": 482, "file": "auth.py", "accent": ACC[5], "lines": LOGIN, "t0": "debug logging",
           "ci": {"text": PASS_BAD, "cue": "three tests"}, "flag": {"line": 3, "cue": "whole request"},
           "comment": {"cue": "plain text", "text": "This logs the raw body, password included. Log events, not payloads."}},
    "term": TERM("$ python demo.py auth_bad", [[out("INFO login request"), "red"]], "every login", y=668),
    "nodes": [N("u", "users", 1150, 290, "Users", "", "cyan"), N("a", "server", 1430, 290, "Login API", "", "blue"),
              N("l", "doc", 1710, 290, "Log files", "email + password", "red", cue="every login"),
              N("v", "users", 1710, 570, "Engineers, log tools", "can read it all", "red", cue="every engineer")],
    "edges": [E("u", "a", "login handler", 3), E("a", "l", "every login", 4, col="red"), E("l", "v", "every engineer", 3, col="red")],
    "events": [{"type": "fail", "node": "l", "style": "down", "cue": "plain text"},
               {"type": "stamp", "x": 1400, "y": 735, "text": "PASSWORDS IN LOGS", "cue": "read them"}]},
  "narration": "And here's that pull request from the start. The agent adds debug logging to the login handler, and logs the whole request body. All three tests pass, because they check the login, not the logs. In production, every login writes an email and a plain text password into your logs, where every engineer and every log tool can read them."})
S.append({"ig": {"kind": "pr", "state": "good", "tag": "BUG 5 · THE SENIOR'S FIX", "head": "Log events, not payloads",
    "pr": {"title": "Suggested change", "num": 482, "file": "auth.py", "accent": ACC[5], "author": "senior-dev",
           "lines": [["-", '    log.info("login request: %s", body)'], [" ", '    user = authenticate(body["email"], body["password"])'],
                     ["+", '    log.info("login ok=%s user_id=%s", bool(user),'], ["+", '             user and user["id"])']],
           "ci": {"text": PASS_FIX, "cue": "outcome"}, "flag": {"line": 2, "span": 2, "cue": "user id"},
           "comment": {"cue": "review comment", "text": "What exactly ends up in this log line? Now: outcome and user ID. No password."}},
    "term": TERM("$ python demo.py auth_fixed", [[out("INFO login ok=True"), "green"]], "never the body", y=628),
    "nodes": [N("a", "server", 1150, 290, "Login API", "", "blue"), N("f", "shield", 1430, 290, "Redaction filter", "safety net", "violet", cue="redaction"),
              N("l", "doc", 1710, 290, "Log files", "user_id + outcome", "green", cue="never the body")],
    "edges": [E("a", "f", "user id", 3, col="green"), E("f", "l", "never the body", 3, col="green")],
    "events": [{"type": "check", "node": "l", "cue": "never the body"},
               {"type": "chip", "x": 1430, "y": 560, "text": "OWASP Logging Cheat Sheet: don't log passwords", "col": "teal", "cue": "cheat sheet"}]},
  "narration": "The fix: log events, not payloads. Log the user ID and the outcome, never the body. Add a redaction filter as a safety net. OWASP's logging cheat sheet lists passwords among the data that shouldn't be logged. The review comment: what exactly ends up in this log line?"})
# RECAP
S.append({"chapter": "AI PR review checklist", "ig": {"kind": "recap", "head": "AI PR review checklist",
    "items": [{"n": 1, "bad": "Hallucinated package", "fix": "New package? Exists, trusted, pinned", "icon": "package", "col": ACC[1], "cue": "exists"},
              {"n": 2, "bad": "Missing auth check", "fix": "Every endpoint checks ownership", "icon": "lock", "col": ACC[2], "cue": "endpoint"},
              {"n": 3, "bad": "N+1 queries", "fix": "Count the queries in a test", "icon": "db", "col": ACC[3], "cue": "count"},
              {"n": 4, "bad": "Swallowed errors", "fix": "No empty except or catch", "icon": "void", "col": ACC[4], "cue": "empty"},
              {"n": 5, "bad": "Secrets in logs", "fix": "Nothing sensitive in log lines", "icon": "doc", "col": ACC[5], "cue": "sensitive"}]},
  "narration": "Here's the AI PR review checklist. One: every new package exists, is trusted, and is pinned. Two: every endpoint checks who owns the data. Three: count the queries. Four: no empty catch blocks. Five: nothing sensitive in the logs. And remember, green tests only prove what they test."})
# END
S.append({"chapter": "Which bug did your AI ship?", "tail": 5.5, "ig": {"kind": "end", "head": "Which one did your AI ship?", "sub": "Comment the number",
    "next": "How Senior Developers Use AI in 2026", "next_cue": "full workflow", "cols": [ACC[i] for i in range(1, 6)]},
  "narration": "Which of these five has your AI agent shipped? Tell me the number in the comments. And for the full workflow, how senior developers use AI in twenty twenty-six is right here."})

for s in S:
    s["type"] = "ig"
script = {"title": "5 Bugs AI Coding Agents Ship to Production", "topic": "AI code review", "scenes": S}
json.dump(script, open("script_scenes.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "scenes,", sum(len(s["narration"].split()) for s in S), "words")
