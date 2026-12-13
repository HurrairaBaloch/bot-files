import json
V = "verify/"
def code(f): return open(V + f).read().rstrip("\n").split("\n")
RM = lambda n, mood, badge=None: {"mascot": [1450, 250, 2.2], "mood": mood, **({"badge": badge} if badge else {})}
S = []
# 0 HOOK
S.append({"type": "code", "heading": "AI wrote this. Spot the bug?", "filename": "ai_draft.py", "code": code("hook.py"),
  "output": ["page 1 starts at id: 11"], "output_bad": True, "output_cue": "silently", "type_end": 0.25,
  "check": {"run": True}, "mood": "suspicious", "badge": "!",
  "marks": [{"line": 2, "cue": "skips", "kind": "bad", "tag": "BUG"}],
  "narration": "You use AI to write code, but senior developers follow seven rules most people break. This function came straight from an AI. It looks clean, it runs, and it silently skips your first ten users. By rule three, you'll catch bugs like this with one line."})
# 1 TURN
S.append({"type": "title", "headline": "7 RULES. REAL CODE.", "highlight": "REAL CODE.", "sub": "How senior developers use AI in 2026",
  "mood": "happy",
  "narration": "So here are the seven rules senior developers use with AI in twenty twenty-six, each one with real code. No hype. Just the habits that make AI faster without making you sloppy."})
# RULE 1
S.append({"type": "rule", "n": 1, "title": "AI drafts. You own the review.", "highlight": "REVIEW.", **RM(1, "suspicious", "?"),
  "narration": "Rule one. AI writes the first draft, but you own the review."})
S.append({"type": "code", "heading": "Review it like a pull request", "filename": "pager.py", "code": code("reviewed.py"),
  "output": ["page 1: 1 to 10", "page 3: [21, 22, 23, 24, 25]"], "output_cue": "Now", "check": {"run": True},
  "marks": [{"line": 1, "cue": "guard", "kind": "good", "tag": "GUARD", "span": 2},
            {"line": 3, "cue": "subtracts", "kind": "good", "tag": "FIX"},
            {"line": 8, "cue": "Now page", "kind": "info", "span": 2}],
  "narration": "Read AI code like a pull request from a confident new hire. The draft assumed pages start at zero, but your product starts at one. So the review adds a guard for page zero, and subtracts one before slicing. Now page one starts at id one, and the last page is short, like it should be. If you can't explain every line, you can't merge it."})
S.append({"type": "bullets", "heading": "Your 4-point review pass", "mood": "neutral",
  "items": [{"text": "Edge cases: zero, empty, huge", "cue": "edge"}, {"text": "What happens on errors", "cue": "errors"},
            {"text": "Names that match your domain", "cue": "names"}, {"text": "Security: never trust input", "cue": "security"}],
  "narration": "A quick review pass checks four things. Edge cases, like page zero or an empty list. What happens on errors. Whether the names match your domain. And security, because AI will happily write code that trusts user input."})
# RULE 2
S.append({"type": "rule", "n": 2, "title": "Context, not wishes.", "highlight": "CONTEXT,", **RM(2, "happy"),
  "narration": "Rule two. Give AI context, not wishes."})
S.append({"type": "prompts", "heading": "Same task, two prompts", "mood": "neutral",
  "left": {"file": "", "lines": ["make this endpoint faster"], "cue": "junior",
           "result": "Generic advice", "result_cue": "confident"},
  "right": {"file": "", "cue": "senior",
            "lines": ["Stack: FastAPI + Postgres 16", "Problem: GET /orders slow under load",
                      "Attached: handler + EXPLAIN ANALYZE", "Rule: no schema changes",
                      "Output: 2 options + trade-offs", "Note: no code yet, plan first"],
            "cues": ["FastAPI", "slow", "handler", "constraint", "two", "no code"],
            "result": "A plan you can check", "result_cue": "plan"},
  "narration": "A junior types: make this endpoint faster. A senior gives the stack, FastAPI and Postgres sixteen. The symptom: the orders endpoint is slow under load. The evidence: the handler and the explain analyze output. One constraint: no schema changes. And the output: two options with trade-offs, and no code yet. One prompt gets confident, generic advice. The other gets a plan you can check."})
S.append({"type": "layers", "heading": "The 4-part senior prompt", "mood": "happy",
  "layers": [{"label": "Context", "desc": "Stack, versions, the real files", "icon": "code", "cue": "context"},
             {"label": "Constraints", "desc": "What must not change", "icon": "lock", "cue": "constraints"},
             {"label": "Output format", "desc": "Options, a diff, or tests", "icon": "file", "cue": "output"},
             {"label": "Done when", "desc": "How you will check it", "icon": "check", "cue": "done"}],
  "narration": "That's the pattern. Context: the stack, the versions, and the real files. Constraints: what must not change. Output format: options, a diff, or tests. And done when: how you'll check the answer. Vague prompts get vague code."})
# RULE 3
S.append({"type": "rule", "n": 3, "title": "Tests first. Code second.", "highlight": "TESTS", **RM(3, "happy", "✓"),
  "narration": "Rule three. Make AI write the tests first."})
S.append({"type": "code", "heading": "Tests from the spec, not the code", "filename": "test_paginate.py", "code": code("test_paginate.py"),
  "illustrative": True, "type_end": 0.28,
  "marks": [{"line": 5, "cue": "first page", "kind": "info", "tag": "PAGE 1", "span": 2},
            {"line": 8, "cue": "last page", "kind": "info", "tag": "PARTIAL", "span": 2},
            {"line": 11, "cue": "zero", "kind": "info", "tag": "PAGE 0", "span": 3}],
  "narration": "Before any implementation, ask AI for tests from the spec, then read them. Three tests: the first page starts at id one, the last page holds only five users, and page zero raises a value error. Tests are short, so you can actually check them. That's where your judgment goes."})
S.append({"type": "terminal", "heading": "Draft fails. Review passes.", "title": "bash",
  "lines": [{"cmd": "pytest -q   # AI draft", "cue": "Run"},
            {"out": "FAILED test_paginate.py::test_first_page_starts_at_one - assert 11 == 1", "err": True},
            {"out": "FAILED test_paginate.py::test_last_page_is_partial - assert [] == [21, 22, 23...", "err": True},
            {"out": "FAILED test_paginate.py::test_page_zero_is_rejected - Failed: DID NOT RAISE V...", "err": True},
            {"out": "3 failed in 0.02s", "err": True},
            {"cmd": "pytest -q   # reviewed version", "cue": "reviewed"},
            {"out": "...                                                     [100%]"},
            {"out": "3 passed in 0.01s", "ok": True}],
  "mood": "shock",
  "narration": "Run them against the AI draft, and all three fail. Assert eleven equals one. That's the bug from the start of this video, caught in one line. Run them against the reviewed version, and all three pass."})
# RULE 4
S.append({"type": "rule", "n": 4, "title": "No secrets. No prod data.", "highlight": "SECRETS.", **RM(4, "shock", "!"),
  "narration": "Rule four. Never paste secrets or production data into a prompt."})
S.append({"type": "compare", "heading": "What goes in the chat box", "mood": "suspicious",
  "left": {"title": "Never paste", "points": [{"text": "API keys and tokens", "cue": "keys"}, {"text": ".env files", "cue": "env"},
                                               {"text": "Customer emails, PII", "cue": "customer"}, {"text": "Production DB dumps", "cue": "dump"}]},
  "right": {"title": "Paste instead", "points": [{"text": "Redacted logs", "cue": "redacted"}, {"text": "Fake sample rows", "cue": "fake"},
                                                  {"text": "The schema, not data", "cue": "schema"}, {"text": "Error + stack trace", "cue": "stack"}]},
  "narration": "Keys, tokens, and env files don't belong in a chat box. Neither do customer emails, or a dump of your production database. OWASP's top ten for LLM apps lists sensitive information disclosure as a core risk. Paste redacted logs, fake sample rows, the schema instead of the data, and the error with its stack trace."})
S.append({"type": "code", "heading": "Redact before you paste", "filename": "redact.py", "code": code("redact.py"),
  "output": ["charge failed [API_KEY] [EMAIL]"], "highlight_output": ["[API_KEY]"], "output_cue": "still", "check": {"run": True},
  "marks": [{"line": 2, "cue": "live", "kind": "bad", "tag": "KEYS"}, {"line": 3, "cue": "email", "kind": "bad", "tag": "EMAILS"},
            {"line": 9, "cue": "leaves", "kind": "info"}],
  "narration": "Better yet, automate it. A tiny redact function masks anything that looks like a live API key, then any email address, before the log leaves your machine. The AI still sees the error. It never sees the secret. And use the AI tool your company approved, because that's where the data policy lives."})
# RULE 5
S.append({"type": "rule", "n": 5, "title": "Let it read code for you.", "highlight": "READ", **RM(5, "wink"),
  "narration": "Rule five. Use AI to read unfamiliar code, not just to write it."})
S.append({"type": "steps", "heading": "The code-reading prompt", "mood": "happy",
  "steps": [{"label": "Explain it line by line", "desc": "Plain English, no summary", "cue": "explain"},
            {"label": "List the side effects", "desc": "Writes, network calls, global state", "cue": "side"},
            {"label": "Name inputs that break it", "desc": "Edge cases first", "cue": "inputs"},
            {"label": "Prove it with one run", "desc": "Trust output, not prose", "cue": "prove"}],
  "narration": "When you inherit a legacy file, ask for three things. Explain it line by line. List the side effects, like writes, network calls, or global state. And name the inputs that break it. Then prove the claim yourself with one quick run."})
S.append({"type": "code", "heading": "Legacy one-liner, explained", "filename": "legacy_utils.py", "code": code("bucket.py"),
  "output": ["IndexError: string index out of range"], "output_bad": True, "output_cue": "index error", "check": {"run": True},
  "marks": [{"line": 1, "cue": "first letter", "kind": "info", "tag": "x[0]", "span": 2},
            {"line": 7, "cue": "Call", "kind": "bad", "span": 1}],
  "narration": "Here's a cryptic one-liner from an old utils file. The AI says it groups strings by their first letter, and that it crashes on an empty string. Don't take its word for it. Call it with an empty string, and you get an index error. Now you understand the code, and you found a real bug."})
# RULE 6
S.append({"type": "rule", "n": 6, "title": "Verify with tools, not vibes.", "highlight": "VERIFY", **RM(6, "suspicious", "?"),
  "narration": "Rule six. Verify with the compiler, the tests, and the docs."})
S.append({"type": "terminal", "heading": "AI invented an argument", "title": "bash",
  "lines": [{"cmd": "cat fetch.py", "cue": "Here"},
            {"out": "import requests"}, {"out": "url = \"https://api.example.com/orders\""},
            {"out": "r = requests.get(url, retries=3)", "err": True},
            {"cmd": "python fetch.py", "cue": "Run"},
            {"out": "Traceback (most recent call last):"}, {"out": "  ..."},
            {"out": "TypeError: Session.request() got an unexpected keyword argument 'retries'", "err": True}],
  "mood": "shock",
  "narration": "AI often invents APIs that sound right. Here, it passes retries equals three to requests dot get. That argument doesn't exist. Run it, and Python tells you immediately: unexpected keyword argument, retries. One run beats a confident paragraph."})
S.append({"type": "code", "heading": "The real fix, from the docs", "filename": "fetch.py", "code": code("retry.py"),
  "output": ["3"], "output_cue": "prints", "check": {"interp": "/usr/bin/python3"},
  "marks": [{"line": 2, "cue": "urllib3", "kind": "info", "tag": "DOCS"},
            {"line": 5, "cue": "build", "kind": "good", "span": 2},
            {"line": 7, "cue": "mount", "kind": "good", "tag": "MOUNT"}],
  "narration": "The real fix is in the requests and urllib3 docs. Create a session, then build a Retry with a total of three, a back-off, and the status codes worth retrying. Mount it on an HTTP adapter. Now the session really retries, and the check prints three."})
S.append({"type": "flow", "heading": "Before you trust an answer", "mood": "neutral",
  "nodes": [{"label": "AI answer", "icon": "code", "cue": "answer"}, {"label": "Type check", "icon": "gear", "cue": "type"},
            {"label": "Tests", "icon": "check", "cue": "tests"}, {"label": "Docs", "icon": "file", "cue": "docs"},
            {"label": "Registry", "icon": "shield", "cue": "package"}],
  "narration": "So every answer goes through the same gates: the type checker, your tests, and the official docs. Packages too. A USENIX Security twenty twenty-five study found nearly one in five package names suggested by code models didn't exist, and attackers can register those names. Check that a package is real before you install it."})
# RULE 7
S.append({"type": "rule", "n": 7, "title": "Know when to skip AI.", "highlight": "SKIP", **RM(7, "neutral"),
  "narration": "Rule seven. Know when not to use AI at all."})
S.append({"type": "compare", "heading": "Keep it vs hand it off", "mood": "wink",
  "left": {"title": "Keep it yourself", "points": [{"text": "Auth and crypto choices", "cue": "authentication"}, {"text": "Incident root cause", "cue": "root"},
                                                    {"text": "Code you can't verify", "cue": "verify"}, {"text": "Basics you're learning", "cue": "basics"}]},
  "right": {"title": "Great AI jobs", "points": [{"text": "Boilerplate, test scaffolds", "cue": "boilerplate"}, {"text": "Explaining legacy code", "cue": "explaining"},
                                                  {"text": "Regex and SQL drafts", "cue": "regex"}, {"text": "Docs and commit messages", "cue": "docs"}]},
  "narration": "Keep the high-stakes calls: authentication and crypto choices, the root cause of an incident, and any code you can't verify. And if you're still learning the basics, write them yourself first. Hand AI the boring parts: boilerplate, test scaffolds, explaining legacy code, regex and SQL drafts, docs and commit messages."})
# RECAP
S.append({"type": "board", "heading": "The 7 rules", "mood": "happy",
  "items": [{"text": "AI drafts, you review", "cue": "drafts"}, {"text": "Context, not wishes", "cue": "context"},
            {"text": "Tests first", "cue": "tests"}, {"text": "No secrets, no prod data", "cue": "secrets"},
            {"text": "Let it read code", "cue": "read"}, {"text": "Verify with tools", "cue": "verify"},
            {"text": "Know when to skip it", "cue": "skip"}],
  "narration": "So, the seven rules. AI drafts, you review. Context, not wishes. Tests first. No secrets, no production data. Let it read code. Verify with tools. And know when to skip it."})
# END (CTA + end screen)
S.append({"type": "endcard", "lines": ["Which rule do you", "break the most?"], "sub": "Drop the number in the comments",
  "mascot": [880, 610, 1.15], "mood": "happy", "wave_arm": True, "tail": 6.0,
  "narration": "Which rule do you break the most? Tell me the number in the comments. And if you want to see AI used the right way on a real tool, the next video on screen walks through one, with real code."})

script = {"title": "How Senior Developers Use AI in 2026: 7 Rules", "topic": "How senior developers use AI", "category": "ai",
          "cover_title": "DON'T TRUST IT", "cover_kicker": "7 senior dev rules", "scenes": S}
json.dump(script, open("script_scenes.json", "w"), indent=1, ensure_ascii=False)
w = sum(len(s["narration"].split()) for s in S)
print(len(S), "scenes", w, "words ~", round(w / 155 * 60), "s")
