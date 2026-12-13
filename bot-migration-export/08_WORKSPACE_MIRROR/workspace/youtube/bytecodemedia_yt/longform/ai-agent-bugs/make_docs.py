"""seo.json, script.md, upload_description.txt, upload_tags.txt from timeline.json + words.json (real timestamps)."""
import json, math, os
D = json.load(open("script_scenes.json")); sc = D["scenes"]
tl = json.load(open("timeline.json" if os.path.exists("timeline.json") else "audio/timeline.json"))
st = [s["start"] for s in tl["scenes"]]; total = tl["total"]
def ts(x): x = int(math.floor(x)); return f"{x // 60:02d}:{x % 60:02d}"
CH = [(0, "AI pull request leaks passwords"), (2, "Bug 1: Hallucinated packages (slopsquatting)"), (5, "Bug 2: Missing authorization check (IDOR)"),
      (8, "Bug 3: N+1 queries in a loop"), (11, "Bug 4: Swallowed errors, empty except"), (14, "Bug 5: Passwords and PII in logs"),
      (17, "AI PR review checklist"), (18, "Which bug did your AI ship?")]
chapters = []
for k, (i, t) in enumerate(CH):
    s0 = 0.0 if i == 0 else st[i]
    s1 = st[CH[k + 1][0]] if k + 1 < len(CH) else total
    assert s1 - s0 >= 10, (t, s1 - s0)
    chapters.append({"timestamp": ts(s0), "title": t, "seconds": round(s0, 2), "length_s": round(s1 - s0, 1)})
title = "5 Bugs AI Coding Agents Ship to Production"
assert len(title) <= 60
L1 = "5 bugs AI coding agents ship to production: AI generated code that passes every test, then fails in prod. Real code, real output, real fixes."
L2 = "Use this AI code review checklist to catch common AI coding agent mistakes: fake packages, missing auth checks, N+1 queries, swallowed errors and secrets in logs."
L3 = "Free reference (OWASP Top 10:2025, A01 Broken Access Control): https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/"
HASH = "#coding #programming #developer #softwareengineer #tech"
desc = "\n".join([L1, L2, L3, "", "Chapters:"] + [f"{c['timestamp']} {c['title']}" for c in chapters] + [
    "",
    "What's covered: each bug is shown as the AI agent's pull request (a real diff), the failure running for real, and the fix a senior reviewer would request, with the one review comment that catches it. "
    "1) A hallucinated package (flask-jwt-guard does not exist on PyPI) and slopsquatting. 2) An invoice endpoint that checks login but not ownership (IDOR / broken access control). "
    "3) An N+1 query loop: 101 queries for one page, fixed with a single JOIN. 4) try / except / pass that marks a declined order as paid. 5) Debug logging that writes plain-text passwords to your logs.",
    "Who it's for: developers who use Claude Code, Cursor, Copilot or other AI coding agents and review their pull requests. Every terminal output in the video comes from actually running the code (Python 3, Flask, SQLite).",
    "",
    "Sources:",
    "Package hallucinations study (Spracklen et al.): https://arxiv.org/abs/2406.10279",
    "OWASP Logging Cheat Sheet (data to exclude): https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html",
    "",
    "Which of the 5 bugs has your AI agent shipped? Comment the number (1-5).",
    "",
    HASH])
assert desc.splitlines()[-1] == "#coding #programming #developer #softwareengineer #tech"
tags = ["AI generated code bugs", "AI code review checklist", "AI coding agent mistakes", "AI code review", "AI coding agents",
        "Claude Code", "Cursor AI", "GitHub Copilot", "slopsquatting", "IDOR", "N+1 query", "secrets in logs",
        "code review", "secure coding", "ByteCode Media"]
assert len(tags) == 15 and len(",".join(tags)) <= 500
backups = ["AI Wrote This Bug: 5 Mistakes Senior Devs Catch", "AI Code Review Checklist: 5 Bugs AI Agents Ship",
           "AI Generated Code Bugs That Pass Every Test"]
assert all(len(b) <= 60 for b in backups)
seo = {
  "title": title, "title_chars": len(title), "backup_titles": backups,
  "title_check": f"{len(title)} chars, subject in first 40, number + named topic, no banned hype words; all target-query words appear in title + description lines 1-2",
  "target_queries": ["AI generated code bugs", "AI code review checklist", "AI coding agent mistakes"],
  "description": desc, "tags": tags, "tags_char_count": len(",".join(tags)), "hashtag_line": HASH,
  "chapters": chapters,
  "cta": "Which of these five has your AI agent shipped? Tell me the number in the comments.",
  "thumbnails": {
    "1": {"file": "thumb_1.png", "text": "ALL TESTS PASSED", "visual": "glowing PR card with green CI check, one red leaked-password log line as the focal point, diagram users -> API -> burning log file"},
    "2": {"file": "thumb_2.png", "text": "WHO REVIEWED THIS?", "visual": "robot (AI agent) pushing a diff into a burning server: one red failure focal point"},
    "note": "Neither repeats title words (title/thumb say different halves of one promise)."},
  "end_screen": {"from": ts(st[18]), "to": ts(total), "length_s": round(total - st[18], 1),
                 "layout": "right-side 'WATCH NEXT' frame (x 1150-1830, y 230-612) for a video element -> 'How Senior Developers Use AI in 2026'; subscribe element bottom-left"},
  "playlist": "AI for Developers", "category": "Science & Technology", "language": "English",
  "made_for_kids": False, "altered_synthetic_content": False,
}
json.dump(seo, open("seo.json", "w"), indent=2, ensure_ascii=False)
open("upload_description.txt", "w").write(desc + "\n")
open("upload_tags.txt", "w").write(", ".join(tags) + "\n")
hooks = [
 ("H1 (chosen)", sc[0]["narration"], "the user's hook, with 'Your' as word 7; concrete failure on screen from frame 0 (red X on the log file and the real leaked log line, next to a green '3 passed' CI chip); the question it leaves open: how did tests miss it?"),
 ("H2", "Your AI agent's pull request just marked an unpaid order as paid, and every test is green.", "strong, but that's bug 4, so the payoff comes late"),
 ("H3", "This package doesn't exist. Your AI agent added it anyway, and an attacker can register it tonight.", "very concrete, but security-only framing undersells the other four"),
 ("H4", "Alice changed one number in a URL and read Bob's invoice. The AI wrote that endpoint.", "great story, weaker 'you'"),
 ("H5", "AI coding agents ship the same five bugs. Here's each one, and the comment that catches it.", "a summary, not a failure; leaks the hook"),
]
md = [f"# {title}", "", f"**Duration:** {total:.2f}s ({int(total // 60)}:{int(total % 60):02d}) | **Voice:** Kokoro-82M af_heart @ 0.98 | **Format:** 1920x1080 30fps H.264/AAC | **Style:** infographic + GitHub-PR review cards",
      "", "## Target searches", *[f"- {q}" for q in seo["target_queries"]], "", "## Hooks (5 written, 1 chosen)",
      *[f"- **{a}:** \"{b}\" ({c})" for a, b, c in hooks], "",
      "On-screen text 0-2s: tag \"PR #482 · ALL CHECKS PASSED\" + headline \"Every test green. Then prod.\" (differs from the spoken line).", "",
      "## Chapters", *[f"- {c['timestamp']} {c['title']}" for c in chapters], "", "## Scenes"]
for i, s in enumerate(sc):
    a, b = st[i], st[i] + tl["scenes"][i]["dur"]
    g = s["ig"]
    md += ["", f"### {i + 1}. [{ts(a)}-{ts(b)}] `{g['kind']}`{(' / ' + g['state']) if g.get('state') else ''}: {g.get('head', '')}"]
    if g["kind"] == "pr":
        p = g["pr"]
        md += ["", f"[PR CARD] {p['file']}", "```diff", *[f"{x}{y}" for x, y in p["lines"]], "```"]
        if p.get("comment"): md += [f"[REVIEW COMMENT] {p['comment']['text']}"]
        if g.get("term"): md += [f"[TERMINAL, real output] `{g['term']['cmd']}` → " + " | ".join(f"`{o[0]}`" for o in g["term"]["out"])]
    md += ["", "> " + s["narration"]]
open("script.md", "w").write("\n".join(md) + "\n")
print("docs ok", [c["timestamp"] for c in chapters], len(title))
