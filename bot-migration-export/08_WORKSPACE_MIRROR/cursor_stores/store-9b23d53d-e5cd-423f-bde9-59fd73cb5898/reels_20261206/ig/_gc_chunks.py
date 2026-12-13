"""Simulate ReelUpgrades.buildKeywordChunks on garbage-collection data.json; flag lone digits / split number+unit."""
import json, re, sys
d = json.load(open("04_projects/remotion-studio/src/videos/garbage-collection/data.json"))
ws = d["words"]; phrases = []; cur = []
for i, w in enumerate(ws):
    cur.append(w); nx = ws[i + 1] if i + 1 < len(ws) else None
    if re.search(r"[.?!,;:]$", w["text"]) or not nx or nx["scene"] != w["scene"] or nx["start"] - w["end"] > 0.6:
        phrases.append(cur); cur = []
if cur: phrases.append(cur)
i = 0
while i < len(phrases):
    if len(phrases[i]) != 1: i += 1; continue
    sc = phrases[i][0]["scene"]
    if i + 1 < len(phrases) and phrases[i + 1][0]["scene"] == sc:
        phrases[i + 1] = phrases[i] + phrases[i + 1]; phrases.pop(i); continue
    elif i > 0 and phrases[i - 1][0]["scene"] == sc:
        phrases[i - 1] = phrases[i - 1] + phrases[i]; phrases.pop(i); continue
    i += 1
out = []
for p in phrases:
    k = -(-len(p) // 3); j = 0
    for g in range(k):
        n = len(p) // k + (1 if g < len(p) % k else 0)
        out.append(p[j:j + n]); j += n
bad = 0
for ch in out:
    t = " | ".join(w["text"] for w in ch)
    flag = ""
    if len(ch) == 1: flag += " LONE"
    for w in ch:
        if re.fullmatch(r"[\d,]+[.,]?", w["text"]): flag += " BARE-NUMBER"
    if flag: bad += 1
    print(f'{ch[0]["start"]:7.2f} {ch[0]["scene"]:8s} {t}{flag}')
print("chunks", len(out), "flagged", bad, "max words", max(len(c) for c in out))
