import sys, json
mod = __import__(sys.argv[1])
c = mod.app.test_client()
for inv in (sys.argv[2:] or ["2"]):
    r = c.get(f"/invoices/{inv}", headers={"X-User": "alice"})
    body = json.dumps(r.get_json(), separators=(",", ":")) if r.is_json else ""
    print(f"alice GET /invoices/{inv} -> {r.status_code} {body}".rstrip())
