#!/bin/bash
# App listens only on port 3000 (stand-in for a Node/Python app). Nothing listens on 443.
python3 -m http.server 3000 --bind 127.0.0.1 >/dev/null 2>&1 & APP=$!; sleep 1
echo '$ curl https://localhost:443'; curl -sS https://localhost:443 2>&1 | head -1; echo "exit=$?"
echo '$ curl -v http://localhost:443 (connect detail)'; curl -v http://localhost:443 2>&1 | grep -i "refused\|failed" | head -2
echo '$ curl -I http://localhost:3000'; curl -sI http://localhost:3000 | head -1
kill $APP
