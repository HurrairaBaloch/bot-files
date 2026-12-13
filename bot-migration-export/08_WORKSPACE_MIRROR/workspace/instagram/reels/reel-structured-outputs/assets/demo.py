"""Standalone check for reel-structured-outputs: runs the exact on-screen code and asserts its output.
Run from reels/reel-structured-outputs:  /workspace/.venv-ig/bin/python assets/demo.py
Model replies are simulated strings (no API keys)."""
import io, os, re, json, sys, contextlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "_vendor"))
from pydantic import BaseModel, ValidationError

# --- scene 2: regex + json.loads on a reply with one extra word ---
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    reply = 'Sure! {"name": "Ada"}'
    m = re.match(r'\{.*\}', reply)
    print("regex:", m)
    try:
        json.loads(reply)
    except ValueError as e:
        print("json:", e.msg)
assert buf.getvalue().splitlines() == ["regex: None", "json: Expecting value"], buf.getvalue()

# --- scene 5: Pydantic schema validates a schema-shaped reply ---
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    class User(BaseModel):
        name: str
        age: int

    reply = '{"name": "Ada", "age": 36}'
    u = User.model_validate_json(reply)
    print(u.name, u.age)
assert buf.getvalue().splitlines() == ["Ada 36"], buf.getvalue()

# --- narration claim: "or raises an error" (missing field / wrong type) ---
for bad in ('{"name": "Ada"}', '{"name": "Ada", "age": "old"}'):
    try:
        User.model_validate_json(bad)
        raise AssertionError("expected ValidationError for " + bad)
    except ValidationError as e:
        assert e.error_count() == 1
print("demo.py: all assertions PASS")
