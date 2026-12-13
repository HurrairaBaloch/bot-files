"""totp-codes: simulate ReelUpgrades.buildKeywordChunks; give each chunk's first word capStart = 2nd word's start
(display only) so a first word never shows alone; flag 1-word chunks. Run after _totp_fix.py."""
import json, re
p = "04_projects/remotion-studio/src/videos/totp-codes/data.json"
d = json.load(open(p)); ws = d["words"]
for w in ws: w.pop("capStart", None)
phrases, cur = [], []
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
for ph in phrases:
    k = -(-len(ph) // 3); j = 0
    for g in range(k):
        n = len(ph) // k + (1 if g < len(ph) % k else 0)
        out.append(ph[j:j + n]); j += n
lone = 0
for ch in out:
    if len(ch) >= 2: ch[0]["capStart"] = ch[1]["start"]
    else: lone += 1
    print(("LONE " if len(ch) < 2 else "     ") + " | ".join(w["text"] for w in ch))
json.dump(d, open(p, "w"), indent=2)
print("chunks", len(out), "lone", lone)
