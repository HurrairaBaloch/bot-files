#!/usr/bin/env python3
"""Free YouTube autocomplete keyword probe. Usage: python3 ytsuggest.py "seed1" "seed2" ...
Prints suggestions per seed (+ a-z expansions with -x). Suggestion rank/count = demand proxy."""
import sys,json,urllib.request,urllib.parse,string
def sug(q):
    u="https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&gl=US&q="+urllib.parse.quote(q)
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=10).read().decode("utf-8","ignore"))[1]
    except Exception as e: return ["ERR "+str(e)]
args=[a for a in sys.argv[1:] if a!="-x"]
for s in args:
    r=sug(s); print(f"## {s} ({len(r)})"); [print("  ",x) for x in r]
    if "-x" in sys.argv:
        for c in string.ascii_lowercase[:8]: print(f"   [{c}]",", ".join(sug(s+" "+c)[:4]))
