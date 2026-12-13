import json, re
RB = [1680, 470, 1.55]
S = []
def add(narr, wb, sfx=()):
    S.append({"type": "title", "narration": narr, "wb": wb, "sfx": [{"cue": c, "kind": k} for c, k in sfx]})

# 0 HOOK
add("Claude Code versus Cursor. Same twenty dollar starting price, but completely different tools. Pick the wrong one, and you either hit a usage wall in the middle of a task, or you watch your bill keep growing. So which one fits the way you actually code? Five rounds, three minutes, and a clear answer at the end.",
 {"kind": "duel", "title": "CLAUDE CODE vs CURSOR", "instant_title": True, "robot": False, "vs_cue": "versus",
  "left": {"icon": "terminal", "head": "CLAUDE CODE", "cue": "Claude", "draw": 0.8, "items": [{"text": "from $20 / month", "cue": "twenty"}]},
  "right": {"icon": "editor", "head": "CURSOR", "cue": "Cursor", "draw": 0.8, "items": [{"text": "from $20 / month", "cue": "price"}]},
  "notes": [{"text": "usage wall?", "cue": "wall", "x": 520, "y": 760, "color": "red"}, {"text": "growing bill?", "cue": "bill", "x": 1400, "y": 760, "color": "red"}]},
 [("wall", "bad"), ("bill", "bad")])
# 1 title
add("Here's the short version first. Claude Code is an agent you hand a task to. Cursor is an editor you work inside. Keep that in mind, because it explains every round.",
 {"kind": "bigtext", "kicker": "claude code vs cursor", "big": "5 ROUNDS", "big_cue": "short", "color": "blue",
  "sub": "an agent you hand work to vs an editor you work in", "sub_cue": "agent", "mood": "happy"})
# 2 round 1
add("Round one. Where do you actually work?",
 {"kind": "rule", "label": "ROUND", "total": 5, "n": 1, "title": "Where you work.", "highlight": "WORK.", "robot": RB, "mood": "neutral"})
# 3
add("Claude Code, made by Anthropic, lives in your terminal. It also has IDE extensions, a desktop app and a web version, but the terminal is home. Cursor is a full code editor, built as a fork of VS Code, so your extensions and shortcuts mostly carry over.",
 {"kind": "duel", "title": "TERMINAL vs EDITOR", "robot": False, "vs_cue": "Cursor",
  "left": {"icon": "terminal", "head": "CLAUDE CODE", "cue": "terminal", "items": [{"text": "terminal first", "cue": "terminal"}, {"text": "+ IDE, desktop, web", "cue": "extensions"}]},
  "right": {"icon": "editor", "head": "CURSOR", "cue": "full", "items": [{"text": "a full code editor", "cue": "editor"}, {"text": "fork of VS Code", "cue": "fork"}]}})
# 4
add("Give Claude Code a job, and it runs a loop. It reads your repo, makes a plan, edits files across the project, runs your tests, and fixes what fails. You mostly review the result.",
 {"kind": "iconflow", "robot": False, "title": "THE AGENT LOOP", "y": 560, "loop": True, "loop_cue": "fixes", "loop_label": "until tests pass",
  "nodes": [{"icon": "folder", "label": "read the repo", "cue": "reads"}, {"icon": "clipboard", "label": "make a plan", "cue": "plan"},
            {"icon": "pencil", "label": "edit many files", "cue": "edits"}, {"icon": "flask", "label": "run the tests", "cue": "tests"},
            {"icon": "person", "label": "you review", "cue": "review", "col": "blue"}]},
 [("fixes", "good")])
# 5 round 2
add("Round two. Hands on editing, when you're the one typing.",
 {"kind": "rule", "label": "ROUND", "total": 5, "n": 2, "title": "Hands-on editing.", "highlight": "EDITING.", "robot": RB, "mood": "happy"})
# 6
add("This is where Cursor wins. Its Tab completion predicts your next edit, not just the next word. You get inline edits and visual diffs right in the editor. Claude Code has no Tab completion at all. It shows changes as diffs for you to approve.",
 {"kind": "duel", "title": "WHO WINS AT THE KEYBOARD?", "robot": False, "vs": False,
  "left": {"icon": "tabkey", "s": 120, "head": "CURSOR", "cue": "Cursor", "hcol": "green", "verdict": "check", "verdict_cue": "wins",
           "items": [{"text": "Tab predicts your next edit", "cue": "predicts"}, {"text": "inline edits + visual diffs", "cue": "inline"}]},
  "right": {"icon": "terminal", "head": "CLAUDE CODE", "cue": "Claude", "hcol": "red", "verdict": "x", "verdict_cue": "no Tab",
            "items": [{"text": "no Tab completion", "cue": "no Tab"}, {"text": "approve diffs as it goes", "cue": "approve"}]}},
 [("wins", "good"), ("no Tab", "bad")])
# 7 round 3
add("Round three. Which AI models can you use?",
 {"kind": "rule", "label": "ROUND", "total": 5, "n": 3, "title": "Model choice.", "highlight": "MODEL", "robot": RB, "mood": "suspicious"})
# 8
add("Claude Code only runs Anthropic's Claude models. You choose the model tier and effort, not the company. Cursor lets you switch between models from several providers, including Claude, or let it pick automatically. If you like testing different models, that flexibility matters.",
 {"kind": "duel", "title": "ONE FAMILY vs MANY", "robot": False, "vs_cue": "Cursor",
  "left": {"icon": "chip", "col": "blue", "s": 110, "head": "CLAUDE CODE", "cue": "only", "items": [{"text": "Claude models only", "cue": "Claude models"}, {"text": "pick tier + effort", "cue": "tier"}]},
  "right": {"icon": "chips3", "s": 150, "head": "CURSOR", "cue": "Cursor", "items": [{"text": "many providers", "cue": "several"}, {"text": "or let it pick (Auto)", "cue": "automatically"}]}})
# 9 round 4
add("Round four, the one that surprises people. Limits and price.",
 {"kind": "rule", "label": "ROUND", "total": 5, "n": 4, "title": "Limits and price.", "highlight": "LIMITS", "robot": RB, "mood": "shock"})
# 10
add("Both start at twenty dollars a month on the Pro plan. But Cursor meters you in dollars. Your plan includes a usage budget, and after that, on demand billing keeps you working at API rates. Claude Code meters you in time windows: a rolling five hour limit and a weekly limit, shared with your Claude chat. Hit it, and you wait for the reset.",
 {"kind": "duel", "title": "SAME $20, DIFFERENT WALL", "robot": False, "vs": False,
  "left": {"icon": "coin", "s": 110, "head": "CURSOR", "cue": "Cursor", "items": [{"text": "usage budget in dollars", "cue": "dollars"}, {"text": "then on-demand billing", "cue": "demand"}]},
  "right": {"icon": "clock", "s": 110, "head": "CLAUDE CODE", "cue": "time", "items": [{"text": "5-hour + weekly limits", "cue": "rolling"}, {"text": "hit it? wait for reset", "cue": "wait"}]},
  "notes": [{"text": "runs out of money", "cue": "API", "x": 520, "y": 760, "color": "red"}, {"text": "runs out of time", "cue": "reset", "x": 1400, "y": 760, "color": "red"}]},
 [("API", "bad"), ("reset", "bad")])
# 11
add("So ask yourself one question. Would you rather pay more, or wait? Prices and limits change often, so check the current plans before you buy.",
 {"kind": "bigtext", "kicker": "the real question", "big": "PAY OR WAIT?", "big_cue": "pay", "color": "red",
  "sub": "check current plans before you buy", "sub_cue": "check", "mood": "suspicious"})
# 12 round 5
add("Round five. Automation, when nobody is watching.",
 {"kind": "rule", "label": "ROUND", "total": 5, "n": 5, "title": "Automation.", "highlight": "AUTOMATION.", "robot": RB, "mood": "wink"})
# 13
add("Claude Code can run headless. The dash p flag takes a prompt, prints the answer and exits, so you can drop it into scripts, git hooks or CI. A CLAUDE dot md file in your repo gives it your project rules every session. Cursor has project rules and a command line tool too, but it's built around the editor.",
 {"kind": "snippet", "title": "CLAUDE CODE IN A SCRIPT", "mood": "happy", "size": 56, "robot": [1730, 560, 1.0],
  "code": ["$ claude -p \"explain why this test fails\"", "# CLAUDE.md = project rules, read every session"],
  "marks": [{"line": 0, "style": "circle", "color": "green", "cue": "dash", "sub": "-p", "label": "headless", "label_x": 560, "label_y": 470}],
  "stickies": [{"lines": ["scripts", "git hooks", "CI"], "color": "green", "cue": "scripts", "x": 150, "y": 560, "w": 380, "h": 230, "check_mark": True},
               {"lines": ["Cursor: rules + CLI,", "editor-first"], "color": "blue", "cue": "editor", "x": 900, "y": 590, "w": 560, "h": 190}]},
 [("scripts", "good")])
# 14 mistake -> fix
add("Now the mistake most people make. They pick the tool with the most hype. Instead, pick by the task in front of you.",
 {"kind": "duel", "title": "THE BIG MISTAKE", "robot": False, "vs": False,
  "left": {"icon": "fire", "s": 110, "head": "PICK BY HYPE", "hcol": "red", "cue": "hype", "verdict": "x", "verdict_cue": "hype"},
  "right": {"icon": "clipboard", "s": 110, "head": "PICK BY TASK", "hcol": "green", "cue": "Instead", "verdict": "check", "verdict_cue": "task"}},
 [("hype", "bad"), ("task", "good")])
# 15
add("If you type most of the code yourself, choose Cursor. If you hand off big multi file changes, choose Claude Code. Need runs in CI? Claude Code. Want to switch models? Cursor.",
 {"kind": "list", "title": "WHICH ONE FOR YOU?", "mood": "happy",
  "items": [{"text": "You type most code -> Cursor", "cue": "type"}, {"text": "Big multi-file hand-offs -> Claude Code", "cue": "hand"},
            {"text": "Runs in CI / scripts -> Claude Code", "cue": "CI"}, {"text": "Switch models often -> Cursor", "cue": "switch", "hi": True}]})
# 16 combo
add("And plenty of developers use both. Write and tweak code in Cursor, hand the big refactor to Claude Code, then review the diff and run the tests before you merge.",
 {"kind": "iconflow", "robot": False, "title": "OR USE BOTH", "y": 470,
  "nodes": [{"icon": "editor", "label": "edit in Cursor", "cue": "Write"}, {"icon": "terminal", "label": "big refactor: Claude Code", "cue": "refactor"},
            {"icon": "person", "label": "review the diff", "cue": "review", "col": "blue"}, {"icon": "flask", "label": "run tests, then merge", "cue": "tests"}]},
 [("merge", "good")])
# 17 recap
add("Quick scoreboard. Workflow, it depends on you. Editing goes to Cursor. Models, Cursor. Limits, pay or wait. Automation goes to Claude Code.",
 {"kind": "list", "title": "THE SCOREBOARD", "mood": "happy",
  "items": [{"mark": "num", "text": "Where you work: your call", "cue": "Workflow"}, {"mark": "num", "text": "Hands-on editing: Cursor", "cue": "Editing"},
            {"mark": "num", "text": "Model choice: Cursor", "cue": "Models"}, {"mark": "num", "text": "Limits: pay vs wait", "cue": "Limits"},
            {"mark": "num", "text": "Automation: Claude Code", "cue": "Automation", "hi": True}]})
# 18 end + CTA
add("Which one are you using right now, and why? Tell me in the comments. If this helped, subscribe, and watch the five bugs AI coding agents ship next.",
 {"kind": "end", "dots": 0, "lines": ["Which one do", "you use?"], "sub": "tell me in the comments", "robot": [870, 610, 1.0], "mood": "happy", "wave": True})

script = {"title": "Claude Code vs Cursor: Which AI Coding Tool Wins?", "topic": "Claude Code vs Cursor", "category": "ai", "scenes": S}
json.dump(script, open("script_scenes.json", "w"), indent=1, ensure_ascii=False)
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
def cues(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k.endswith("cue") and isinstance(v, str) and v: yield v
            else: yield from cues(v)
    elif isinstance(o, list):
        for v in o: yield from cues(v)
bad = []
for i, s in enumerate(S):
    toks = [norm(t) for t in s["narration"].split()]
    for cw in list(cues(s["wb"])) + [x["cue"] for x in s["sfx"]]:
        ct = [norm(t) for t in cw.split()]
        if not any(all(j + n < len(toks) and toks[j + n].startswith(ct[n]) for n in range(len(ct))) for j in range(len(toks))):
            bad.append((i, cw))
print("missing cues:", bad, "words:", sum(len(s["narration"].split()) for s in S))
