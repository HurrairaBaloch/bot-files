import json
p = "script_scenes.json"
S = json.load(open(p))
sc = S["scenes"]
RB_BIG = [1680, 470, 1.55]
WB = [
 # 0 hook
 {"kind": "snippet", "title": "AI WROTE THIS. SPOT THE BUG?", "instant_title": True, "mood": "suspicious", "code_t0": 0.2,
  "code": ["def paginate(items, page, size=10):", "    start = page * size", "    return items[start:start + size]"],
  "marks": [{"line": 1, "style": "circle", "color": "red", "cue": "skips", "label": "BUG!", "label_x": 900, "label_y": 330}],
  "stickies": [{"lines": ["page 1 starts", "at id 11 ?!"], "color": "red", "cue": "silently", "x": 980, "y": 560, "w": 520, "h": 220, "x_mark": True}],
  "notes": [{"text": "your first 10 users: gone", "cue": "first ten", "x": 150, "y": 640, "size": 54}]},
 # 1 title
 {"kind": "bigtext", "kicker": "how senior devs use AI in 2026", "big": "7 RULES", "big_cue": "seven", "color": "blue",
  "sub": "real code. no hype.", "sub_cue": "No hype", "mood": "happy"},
 # 2 rule 1
 {"kind": "rule", "n": 1, "title": "AI drafts. You review.", "highlight": "REVIEW.", "robot": RB_BIG, "mood": "suspicious"},
 # 3 review
 {"kind": "snippet", "title": "REVIEW IT LIKE A PULL REQUEST", "mood": "neutral",
  "code": ["if page < 1:", "    raise ValueError(\"page starts at 1\")", "start = (page - 1) * size"],
  "marks": [{"line": 0, "style": "underline", "color": "green", "cue": "guard", "span": 2},
            {"line": 2, "style": "circle", "color": "green", "cue": "subtracts", "sub": "(page - 1)", "label": "the fix", "label_x": 1060, "label_y": 640}],
  "stickies": [{"lines": ["page 1 -> ids 1 to 10", "page 3 -> 21..25"], "color": "green", "cue": "Now page", "x": 980, "y": 250, "w": 560, "h": 200, "check_mark": True}],
  "notes": [{"text": "can't explain it? don't merge it.", "cue": "explain", "x": 150, "y": 740, "size": 56, "underline": True}]},
 # 4 review pass
 {"kind": "list", "title": "YOUR 4-POINT REVIEW PASS", "mood": "neutral",
  "items": [{"text": "Edge cases: page 0, empty list", "cue": "Edge"}, {"text": "What happens on errors", "cue": "errors"},
            {"text": "Names match your domain", "cue": "names"}, {"text": "Security: never trust user input", "cue": "security", "hi": True}]},
 # 5 rule 2
 {"kind": "rule", "n": 2, "title": "Context, not wishes.", "highlight": "CONTEXT,", "robot": RB_BIG, "mood": "happy"},
 # 6 prompts
 {"kind": "versus", "title": "SAME TASK, TWO PROMPTS", "robot": False,
  "left": {"head": "JUNIOR", "cue": "junior", "quote": "make this endpoint faster", "quote_cue": "make",
           "result": "generic advice", "result_cue": "generic", "result_y": 700},
  "right": {"head": "SENIOR", "cue": "senior", "size": 48, "rowh": 92,
            "items": [{"text": "Stack: FastAPI + Postgres 16", "cue": "FastAPI"}, {"text": "Symptom: /orders slow under load", "cue": "symptom"},
                      {"text": "Evidence: handler + EXPLAIN", "cue": "evidence"}, {"text": "Rule: no schema changes", "cue": "constraint"},
                      {"text": "Output: 2 options, no code yet", "cue": "output"}],
            "result": "a plan you can check", "result_cue": "plan", "result_y": 760}},
 # 7 4-part prompt
 {"kind": "list", "title": "THE 4-PART SENIOR PROMPT", "mood": "happy",
  "items": [{"text": "CONTEXT: stack, versions, real files", "cue": "Context", "mark": "num"},
            {"text": "CONSTRAINTS: what must not change", "cue": "Constraints", "mark": "num"},
            {"text": "OUTPUT: options, a diff, or tests", "cue": "Output", "mark": "num"},
            {"text": "DONE WHEN: how you'll check it", "cue": "done", "mark": "num", "hi": True}]},
 # 8 rule 3
 {"kind": "rule", "n": 3, "title": "Tests first. Code second.", "highlight": "TESTS", "robot": RB_BIG, "mood": "happy"},
 # 9 tests
 {"kind": "snippet", "title": "TESTS FROM THE SPEC", "mood": "neutral", "size": 54,
  "code": ["assert paginate(USERS, 1)[0] == 1", "assert paginate(USERS, 3) == [21, 22, 23, 24, 25]",
           "with pytest.raises(ValueError): paginate(USERS, 0)"],
  "marks": [{"line": 0, "style": "highlight", "cue": "first page"}, {"line": 1, "style": "highlight", "cue": "last page"},
            {"line": 2, "style": "highlight", "cue": "zero"}],
  "notes": [{"text": "short = you can actually check them", "cue": "short", "x": 150, "y": 640, "size": 56, "color": "green", "underline": True}]},
 # 10 pytest results
 {"kind": "snippet", "title": "$ pytest -q", "mood": "shock", "code": [], "robot": [1730, 560, 1.0],
  "stickies": [{"lines": ["AI DRAFT", "3 failed", "assert 11 == 1"], "color": "red", "cue": "fail", "x": 160, "y": 280, "w": 600, "h": 330, "x_mark": True, "size": 60},
               {"lines": ["REVIEWED", "3 passed"], "color": "green", "cue": "pass", "x": 900, "y": 300, "w": 560, "h": 300, "check_mark": True, "size": 64}],
  "notes": [{"text": "the bug from the start, caught in one line", "cue": "caught", "x": 150, "y": 720, "size": 50}]},
 # 11 rule 4
 {"kind": "rule", "n": 4, "title": "No secrets. No prod data.", "highlight": "SECRETS.", "robot": RB_BIG, "mood": "shock"},
 # 12 never paste
 {"kind": "versus", "title": "WHAT GOES IN THE CHAT BOX", "robot": False,
  "left": {"head": "NEVER PASTE", "cue": "Keys",
           "items": [{"text": "API keys and tokens", "cue": "Keys"}, {"text": ".env files", "cue": "env"},
                     {"text": "customer emails, PII", "cue": "customer"}, {"text": "production DB dumps", "cue": "dump"}]},
  "right": {"head": "PASTE INSTEAD", "cue": "Paste",
            "items": [{"text": "redacted logs", "cue": "redacted"}, {"text": "fake sample rows", "cue": "fake"},
                      {"text": "the schema, not the data", "cue": "schema"}, {"text": "error + stack trace", "cue": "stack"}]},
  "footnote": {"text": "OWASP Top 10 for LLM apps: sensitive information disclosure", "cue": "OWASP", "y": 760}},
 # 13 redact
 {"kind": "snippet", "title": "REDACT BEFORE YOU PASTE", "mood": "suspicious", "size": 52,
  "code": ["def redact(text):", "    text = re.sub(r\"sk_live_\\w+\", \"[API_KEY]\", text)", "    return re.sub(r\"\\S+@\\S+\", \"[EMAIL]\", text)"],
  "marks": [{"line": 1, "style": "circle", "color": "red", "cue": "live", "sub": "sk_live_"},
            {"line": 2, "style": "circle", "color": "red", "cue": "email", "sub": "@"}],
  "stickies": [{"lines": ["before:", "...sk_live_9f2Kx ana@shop.io"], "color": "yellow", "cue": "leaves", "x": 150, "y": 600, "w": 640, "h": 190, "size": 40},
               {"lines": ["AI sees:", "[API_KEY] [EMAIL]"], "color": "green", "cue": "still", "x": 900, "y": 600, "w": 560, "h": 190, "check_mark": True, "size": 44}]},
 # 14 rule 5
 {"kind": "rule", "n": 5, "title": "Let it read code.", "highlight": "READ", "robot": RB_BIG, "mood": "wink"},
 # 15 reading prompt
 {"kind": "list", "title": "THE CODE-READING PROMPT", "mood": "happy",
  "items": [{"text": "Explain it line by line", "cue": "Explain", "mark": "num"}, {"text": "List the side effects", "cue": "side", "mark": "num"},
            {"text": "Name inputs that break it", "cue": "inputs", "mark": "num"}, {"text": "Prove it with one run", "cue": "prove", "mark": "num", "hi": True}]},
 # 16 legacy
 {"kind": "snippet", "title": "A CRYPTIC LEGACY ONE-LINER", "mood": "suspicious", "size": 54,
  "code": ["def bucket(xs):", "    return {k: [x for x in xs if x[0] == k]", "            for k in {x[0] for x in xs}}"],
  "marks": [{"line": 1, "style": "circle", "color": "red", "cue": "first letter", "sub": "x[0]"}],
  "bubble": {"cue": "AI says", "x0": 980, "y0": 470, "x1": 1560, "y1": 610, "tail_x": 1500, "tail_to": [1640, 640],
             "lines": ["groups by first letter,", "crashes on '' "], "size": 42},
  "stickies": [{"lines": ["bucket(['api', ''])", "IndexError!"], "color": "red", "cue": "index error", "x": 150, "y": 610, "w": 600, "h": 200, "x_mark": True}]},
 # 17 rule 6
 {"kind": "rule", "n": 6, "title": "Verify with tools, not vibes.", "highlight": "VERIFY", "robot": RB_BIG, "mood": "suspicious"},
 # 18 invented arg
 {"kind": "snippet", "title": "AI INVENTED AN ARGUMENT", "mood": "shock", "size": 66, "y": 320,
  "code": ["r = requests.get(url, retries=3)"],
  "marks": [{"line": 0, "style": "circle", "color": "red", "cue": "retries", "sub": "retries=3", "label": "doesn't exist!", "label_x": 900, "label_y": 470, "arrow": False}],
  "stickies": [{"lines": ["TypeError: unexpected", "keyword argument 'retries'"], "color": "red", "cue": "unexpected", "x": 150, "y": 560, "w": 700, "h": 200, "x_mark": True, "size": 42}],
  "notes": [{"text": "one run beats a confident paragraph", "cue": "beats", "x": 150, "y": 790, "size": 46, "color": "green"}]},
 # 19 real fix
 {"kind": "snippet", "title": "THE REAL FIX (FROM THE DOCS)", "mood": "happy", "size": 50,
  "code": ["s = requests.Session()", "retry = Retry(total=3, backoff_factor=0.5,", "              status_forcelist=[502, 503, 504])",
           "s.mount(\"https://\", HTTPAdapter(max_retries=retry))"],
  "marks": [{"line": 1, "style": "underline", "color": "green", "cue": "build", "span": 2},
            {"line": 3, "style": "circle", "color": "green", "cue": "Mount", "sub": "s.mount"}],
  "stickies": [{"lines": ["max_retries.total", "-> 3"], "color": "green", "cue": "prints", "x": 1000, "y": 610, "w": 480, "h": 190, "check_mark": True}]},
 # 20 gates
 {"kind": "flow", "title": "BEFORE YOU TRUST AN ANSWER", "robot": False,
  "nodes": [{"label": "AI answer", "glyph": "?", "cue": "answer"}, {"label": "Type check", "glyph": "T", "cue": "type"},
            {"label": "Your tests", "glyph": "OK", "cue": "tests"}, {"label": "Official docs", "glyph": "DOC", "cue": "docs"},
            {"label": "Package is real?", "glyph": "PKG", "cue": "Packages"}],
  "circle_last": True, "circle_cue": "Packages",
  "notes": [{"text": "~1 in 5 suggested packages didn't exist", "cue": "nearly", "y": 650, "size": 58},
            {"text": "(USENIX Security 2025 study)", "cue": "USENIX", "y": 740, "size": 40, "marker": False, "color": "ink"}]},
 # 21 rule 7
 {"kind": "rule", "n": 7, "title": "Know when to skip AI.", "highlight": "SKIP", "robot": RB_BIG, "mood": "neutral"},
 # 22 keep vs hand off
 {"kind": "versus", "title": "KEEP IT vs HAND IT OFF", "robot": False,
  "left": {"head": "KEEP IT", "cue": "Keep",
           "items": [{"text": "auth and crypto choices", "cue": "authentication"}, {"text": "incident root cause", "cue": "root"},
                     {"text": "code you can't verify", "cue": "verify"}, {"text": "basics you're learning", "cue": "basics"}]},
  "right": {"head": "GIVE TO AI", "cue": "Hand",
            "items": [{"text": "boilerplate, test scaffolds", "cue": "boilerplate"}, {"text": "explaining legacy code", "cue": "explaining"},
                      {"text": "regex and SQL drafts", "cue": "regex"}, {"text": "docs and commit messages", "cue": "docs"}]}},
 # 23 recap
 {"kind": "list", "title": "THE 7 RULES", "mood": "happy", "robot": False, "y": 260,
  "items": [{"text": "AI drafts, you review", "cue": "drafts", "mark": "num"}, {"text": "Context, not wishes", "cue": "Context", "mark": "num"},
            {"text": "Tests first", "cue": "Tests", "mark": "num"}, {"text": "No secrets, no prod data", "cue": "secrets", "mark": "num"},
            {"text": "Let it read code", "cue": "read", "mark": "num"}, {"text": "Verify with tools", "cue": "Verify", "mark": "num"},
            {"text": "Know when to skip it", "cue": "skip", "mark": "num", "hi": True}]},
 # 24 end
 {"kind": "end", "lines": ["Which rule do you", "break the most?"], "sub": "comment the number", "robot": [870, 610, 1.0], "mood": "happy", "wave": True},
]
assert len(WB) == len(sc)
for s, w in zip(sc, WB):
    s["wb"] = w
json.dump(S, open(p, "w"), indent=1, ensure_ascii=False)
# cue sanity: every cue word must appear in its narration
import re
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
bad = []
def cues(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("cue", "big_cue", "sub_cue", "quote_cue", "result_cue", "circle_cue") and v:
                yield v
            else:
                yield from cues(v)
    elif isinstance(o, list):
        for v in o:
            yield from cues(v)
for i, s in enumerate(sc):
    toks = [norm(t) for t in s["narration"].split()]
    for cw in cues(s["wb"]):
        ct = [norm(t) for t in cw.split()]
        if not any(all(j + n < len(toks) and toks[j + n].startswith(ct[n]) for n in range(len(ct))) for j in range(len(toks))):
            bad.append((i, cw))
print("missing cues:", bad)
