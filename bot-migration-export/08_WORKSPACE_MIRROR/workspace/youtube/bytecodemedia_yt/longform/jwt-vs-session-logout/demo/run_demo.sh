#!/bin/bash
# real curl run, output saved to evidence/curl_raw.txt
H=http://localhost:3000
c(){ echo "\$ curl $*"; curl -s -o /tmp/b -w '%{http_code}' "$@" | { read code; echo "$(cat /tmp/b)"; echo "HTTP $code"; }; }
echo "== JWT =="; TOKEN=$(curl -s -X POST $H/jwt/login | node -pe 'JSON.parse(require("fs").readFileSync(0)).token'); echo "TOKEN=${TOKEN:0:24}..."
c -X POST $H/jwt/logout; c $H/jwt/me -H "Authorization: Bearer $TOKEN"
echo "== SESSION =="; J=/tmp/cj; rm -f $J
c -c $J -X POST $H/session/login; c -b $J $H/session/me; cp $J /tmp/old; c -b $J -X POST $H/session/logout; c -b /tmp/old $H/session/me
echo "== FIXED JWT (jti denylist) =="; T2=$(curl -s -X POST $H/fixed/login | node -pe 'JSON.parse(require("fs").readFileSync(0)).token')
c $H/fixed/me -H "Authorization: Bearer $T2"; c -X POST $H/fixed/logout -H "Authorization: Bearer $T2"; c $H/fixed/me -H "Authorization: Bearer $T2"
echo "== FIXED JWT (tokenVersion) =="; T3=$(curl -s -X POST $H/fixed/login | node -pe 'JSON.parse(require("fs").readFileSync(0)).token')
c -X POST $H/fixed/logout-all -H "Authorization: Bearer $T3"; c $H/fixed/me -H "Authorization: Bearer $T3"
