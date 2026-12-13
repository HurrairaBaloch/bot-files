#!/bin/bash
# Re-runs every on-screen example. Output -> outputs.txt (this is what the video shows).
cd "$(dirname "$0")"; V=$PWD/.venv/bin/python; P=$PWD/.venv/bin/pip
{
echo "== b1 bad: pip install flask-jwt-guard==1.2.0"; $P install --dry-run --no-deps -q flask-jwt-guard==1.2.0 2>&1 | tail -2
echo "== b1 fix: pip index versions flask-jwt-extended"; $P index versions flask-jwt-extended 2>/dev/null | head -1
echo "== b2"; (cd b2 && $V demo.py app_bad 2 && $V demo.py app_fixed 2 1)
echo "== b3"; (cd b3 && $V feed.py bad && $V feed.py fixed)
echo "== b4"; (cd b4 && $V checkout.py bad && $V checkout.py fixed)
echo "== b5"; (cd b5 && $V demo.py auth_bad && $V demo.py auth_fixed
  AUTH_MOD=auth_bad $V -m pytest -q -p no:cacheprovider test_login.py 2>&1 | tail -1
  AUTH_MOD=auth_fixed $V -m pytest -q -p no:cacheprovider test_login.py 2>&1 | tail -1)
} > outputs.txt
cat outputs.txt
