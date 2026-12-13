import sys,json
for l in sys.stdin:
    d=json.loads(l); print("%11s | %s | %s | %ss"%(format(d.get("view_count") or 0,","),d.get("channel"),d.get("title"),d.get("duration")))
