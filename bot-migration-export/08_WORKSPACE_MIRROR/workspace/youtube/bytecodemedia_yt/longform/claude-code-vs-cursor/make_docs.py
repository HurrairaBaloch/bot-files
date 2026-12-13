import json, math
tl = json.load(open("timeline.json")); st = [s["start"] for s in tl["scenes"]]; total = tl["total"]
def ts(x): x = int(math.floor(x)); return f"{x // 60:02d}:{x % 60:02d}"
CH = [(0, "Claude Code vs Cursor in one line"), (2, "Round 1: Terminal agent vs AI editor"), (5, "Round 2: Hands-on editing and Tab"),
      (7, "Round 3: Model choice"), (9, "Round 4: Limits and pricing"), (12, "Round 5: Automation, headless and CI"),
      (14, "Which one should you pick?"), (17, "Scoreboard + which one do you use?")]
chapters = []
for k, (i, t) in enumerate(CH):
    s0 = 0.0 if i == 0 else st[i]; s1 = st[CH[k + 1][0]] if k + 1 < len(CH) else total
    assert s1 - s0 >= 10, (t, s1 - s0)
    chapters.append({"timestamp": ts(s0), "title": t, "length_s": round(s1 - s0, 1)})
title = "Claude Code vs Cursor: Which AI Coding Tool Wins?"
alts = ["Claude Code vs Cursor (2026): Agent vs AI Editor", "Claude Code vs Cursor: Pricing, Limits and Workflow"]
for t in [title] + alts: assert len(t) < 60, t
L1 = "Claude Code vs Cursor: which AI coding tool should you use in 2026? A 5-round comparison for developers, explained with whiteboard diagrams."
L2 = "Claude Code vs Cursor compared on workflow, hands-on editing, model choice, usage limits and pricing, and automation in CI."
body = [L1, L2, "", "Chapters:"] + [f"{c['timestamp']} {c['title']}" for c in chapters] + ["",
 "Claude Code (by Anthropic) is a terminal-first coding agent. You hand it a task and it reads your repo, plans, edits many files, runs your tests and fixes what fails. Cursor is an AI code editor built as a fork of VS Code, with Tab completion that predicts your next edit, inline edits and visual diffs, and models from several providers.",
 "The biggest surprise is limits. Both start at $20 a month on Pro, but Cursor meters usage in dollars and then bills on demand, while Claude Code uses a rolling 5-hour window plus a weekly limit. One runs out of money, the other runs out of time. Plans change often, so check the current pricing pages before you buy.",
 "Quick pick: if you type most of the code yourself or switch models often, Cursor fits better. If you hand off big multi-file changes or want headless runs in scripts and CI (claude -p), Claude Code fits better. Many developers use both.",
 "", "Watch next:",
 "5 Bugs AI Coding Agents Ship: https://youtu.be/NS1a8GLcyao",
 "How to Use AI as a Developer: 7 Senior Dev Rules: https://youtu.be/t_uXaF6orNk",
 "System Design Interview: 5 Mistakes That Fail You: https://youtu.be/0YzZpwNnViw",
 "", "Subscribe for more AI coding tool breakdowns: https://www.youtube.com/@bytecodemedia?sub_confirmation=1",
 "", "Which one do you use, Claude Code or Cursor? Tell me in the comments.",
 "", "#coding #programming #developer #softwareengineer #tech"]
desc = "\n".join(body)
wc = len(desc.split()); assert 200 <= wc <= 350, wc
tags = ["claude code vs cursor", "claude code", "cursor ai", "claude code vs cursor ai", "cursor vs claude code",
        "claude code tutorial", "cursor ai tutorial", "ai coding tools", "best ai coding tool 2026", "ai coding agent",
        "claude code pricing", "cursor pricing", "vibe coding", "ai code editor"]
assert 10 <= len(tags) <= 15 and sum(len(t) + 1 for t in tags) < 500
pinned = "Be honest: are you team Claude Code, team Cursor, or using both? And which round decided it for you? 👇"
seo = {"title": title, "alternates": alts, "keyword": "claude code vs cursor", "description": desc, "description_words": wc,
       "chapters": chapters, "tags": tags, "hashtags": "#coding #programming #developer #softwareengineer #tech",
       "pinned_comment": pinned, "made_for_kids": False, "category": "Science & Technology",
       "playlist": "AI for Developers", "duration_s": round(total, 2),
       "thumbnail_variants": ["thumbnail_A.png", "thumbnail_B.png", "thumbnail_C.png"],
       "end_screen": "subscribe + 5 Bugs AI Coding Agents Ship (NS1a8GLcyao)", "captions": "captions.srt"}
json.dump(seo, open("seo.json", "w"), indent=1, ensure_ascii=False)
open("upload_description.txt", "w").write(desc + "\n")
open("upload_tags.txt", "w").write(", ".join(tags) + "\n")
open("upload_pinned_comment.txt", "w").write(pinned + "\n")
print(wc, chapters)
