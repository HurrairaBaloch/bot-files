import json, math
sc = json.load(open("script_scenes.json"))["scenes"]
tl = json.load(open("timeline.json"))
st = [s["start"] for s in tl["scenes"]]
total = tl["total"]
def ts(x): x = int(math.floor(x)); return f"{x // 60:02d}:{x % 60:02d}"
CH = [(0, "The AI bug that skips page 1"), (2, "Rule 1: Review AI code like a PR"), (5, "Rule 2: Context, not wishes"),
      (8, "Rule 3: Tests before code"), (11, "Rule 4: No secrets in prompts"), (14, "Rule 5: Let AI read legacy code"),
      (17, "Rule 6: Verify with tools, not vibes"), (21, "Rule 7: When to skip AI"), (23, "Recap: all 7 rules"),
      (24, "Which rule do you break?")]
chapters = []
for k, (i, t) in enumerate(CH):
    s0 = 0.0 if i == 0 else st[i]
    s1 = st[CH[k + 1][0]] if k + 1 < len(CH) else total
    assert s1 - s0 >= 10, (t, s1 - s0)
    chapters.append({"timestamp": ts(s0), "title": t, "seconds": round(s0, 2), "length_s": round(s1 - s0, 1)})
title = "How Senior Developers Use AI in 2026: 7 Rules"
assert len(title) <= 60
L1 = "How senior developers use AI for coding in 2026: 7 rules with real code. Review AI drafts, write tests first, never paste secrets."
L2 = "AI coding best practices for Python devs: better prompts, pytest, redacting logs, reading legacy code, and checking the docs."
L3 = "Resource (OWASP LLM02, sensitive data in prompts): https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM02_SensitiveInformationDisclosure.md"
desc = "\n".join([L1, L2, L3, "", "Chapters:"] + [f"{c['timestamp']} {c['title']}" for c in chapters] + [
    "",
    "What's covered: how to use AI for coding the way senior developers do. Reviewing an AI-written pagination bug, junior vs senior prompts, tests-first with pytest, redacting API keys and emails before you paste, using AI to explain legacy code, catching an invented requests argument, the real urllib3 Retry fix, package hallucinations (slopsquatting), and when not to use AI at all.",
    "Who it's for: junior and mid-level developers who already use ChatGPT, Claude, Copilot or Cursor and want fewer AI bugs in production. Examples are Python, but the rules apply to any stack.",
    "",
    "Sources:",
    "Package hallucinations study (USENIX Security 2025): https://arxiv.org/abs/2406.10279",
    "urllib3 Retry: https://urllib3.readthedocs.io/en/stable/reference/urllib3.util.html",
    "requests adapters: https://requests.readthedocs.io/en/latest/user/advanced/#transport-adapters",
    "",
    "Which rule do you break the most? Comment the number (1-7).",
    "",
    "#AI #programming #python #softwareengineering #coding"])
tags = ["how senior developers use ai", "ai coding best practices", "how to use ai for coding", "ai for developers",
        "senior developer", "ai coding assistant", "prompt engineering for developers", "code review", "pytest",
        "python", "LLM security", "OWASP LLM top 10", "slopsquatting", "AI generated code", "ByteCode Media"]
assert len(tags) <= 15 and len(",".join(tags)) <= 500
seo = {
  "title": title, "title_chars": len(title),
  "title_alternates_kept": ["How to Use AI for Coding Like a Senior Dev (7 Rules)", "AI Coding Best Practices: 7 Rules From Senior Devs"],
  "titles_considered": [title, "7 Rules Senior Developers Follow When Coding With AI", "AI Coding Best Practices: 7 Rules From Senior Devs",
    "How Senior Devs Actually Use AI (7 Rules, Real Code)", "Senior Developer AI Workflow: 7 Rules for 2026",
    "Stop Using AI Like a Junior: 7 Senior Dev Rules", "How to Use AI for Coding Like a Senior Dev (7 Rules)",
    "7 AI Coding Rules Senior Developers Never Break", "AI Wrote This Bug: 7 Rules Senior Developers Use",
    "Senior Developers vs AI Code: 7 Rules (2026)"],
  "target_queries": ["how senior developers use ai", "ai coding best practices", "how to use ai for coding"],
  "description": desc,
  "tags": tags, "tags_char_count": len(",".join(tags)),
  "hashtags": ["#AI", "#programming", "#python", "#softwareengineering", "#coding"],
  "chapters": chapters,
  "cta": "Which rule do you break the most? Comment the number (1-7).",
  "pinned_comment": "Quick check: the AI draft used start = page * size. What's the one-line fix so page 1 starts at id 1? (Answer at " + ts(st[3]) + ".) And which of the 7 rules do you break most? Reply with the number.",
  "thumbnails": {"A": {"file": "thumbnail_A.png", "text": "YOU'RE USING AI WRONG", "visual": "shocked man, hands on head (Pexels 13581712, JJY Media) + laptop with circled off-by-one bug + red X", "note": "recommended first"},
                 "B": {"file": "thumbnail_B.png", "text": "AI WROTE THIS BUG", "visual": "shocked man at monitor (Pexels 5621971, Gustavo Fring) + laptop with circled bug, red X, arrow", "note": "A/B test alternate"},
                 "dark_backups": ["thumbnail_A_dark.png", "thumbnail_B_dark.png"]},
  "end_screen": {"from": ts(st[24]), "to": ts(total), "layout": "right-side 'WATCH NEXT' frame (x 1150-1830, y 230-612 on 1920x1080) for a video element (suggest the Jev AI explainer); subscribe element fits bottom-right"},
  "playlist": "AI for Developers: LLMs, RAG & Agents", "category": "Science & Technology", "language": "English",
  "made_for_kids": False, "altered_synthetic_content": False,
  "shorts_to_cut": ["Hook + rule 3 payoff (00:00-00:15 + pytest fail/pass)", "Rule 2 junior vs senior prompt", "Rule 6 invented 'retries' argument + real fix"]
}
json.dump(seo, open("seo.json", "w"), indent=2, ensure_ascii=False)
# script.md
hooks = [
 ("H1 (chosen)", sc[0]["narration"].split(" By rule")[0] + " By rule three, you'll catch bugs like this with one line.", "specificity 7 + 'first ten users'; 'You' is word 1; stakes: skipped users; curiosity: how does rule 3 catch it; artifact on screen at 0:00"),
 ("H2 (kept)", "Your AI assistant just invented a function argument that doesn't exist. Senior developers have seven rules that catch that before it ships.", "strong stakes, but the artifact appears at rule 6, too late to prove the payoff"),
 ("H3", "You're prompting AI like a junior. Here's what senior developers type instead, across seven rules.", "good address, weaker stakes"),
 ("H4", "Senior developers use AI every day, but they never trust it. Here are their seven rules, with real code.", "no 'you' in first 6 words; reads like a summary"),
 ("H5", "This AI code passed review and still broke page one. Seven senior rules, and rule four protects your API keys.", "two ideas in one hook"),
]
md = [f"# {title}", "", f"**Duration:** {total:.2f}s ({int(total // 60)}:{int(total % 60):02d}) | **Voice:** Kokoro-82M af_heart @ 0.98 | **Format:** 1920x1080 30fps H.264/AAC",
      "", "**Format reference:** numbered 'N rules of a senior dev' listicle (structure only; all content, code and visuals original).",
      "", "## Target searches", *[f"- {q}" for q in seo["target_queries"]], "", "## Hooks (5 written, 2 kept)",
      *[f"- **{a}:** \"{b}\" ({c})" for a, b, c in hooks], "",
      "On-screen text 0-2s: \"AI wrote this. Spot the bug?\" (differs from the spoken line).", "",
      "Turn (0:16): \"So here are the seven rules senior developers use with AI in 2026, each one with real code.\"", "",
      "CTA (one, at close): \"Which rule do you break the most? Tell me the number in the comments.\" End screen-friendly last "
      f"{total - st[24]:.0f}s.", "", "## Chapters", *[f"- {c['timestamp']} {c['title']}" for c in chapters], "", "## Scenes"]
for i, s in enumerate(sc):
    a, b = st[i], st[i] + tl["scenes"][i]["dur"]
    on = s.get("heading") or s.get("headline") or s.get("title") or " / ".join(s.get("lines", []) if isinstance(s.get("lines", [""])[0], str) else [])
    md += ["", f"### {i + 1}. [{ts(a)}-{ts(b)}] `{s['type']}`: {on}"]
    if s.get("code"):
        md += ["", f"```{s.get('lang', 'python')}", *s["code"], "```"]
        if s.get("output"):
            md += ["Output: " + " | ".join(s["output"]) + ("  (verified by running)" if s.get("check") else "")]
    md += ["", "> " + s["narration"]]
open("script.md", "w").write("\n".join(md) + "\n")
print("docs ok", [c["timestamp"] for c in chapters])
