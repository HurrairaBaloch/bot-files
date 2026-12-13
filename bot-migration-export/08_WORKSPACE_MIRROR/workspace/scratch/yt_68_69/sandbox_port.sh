#!/bin/bash
# Sandbox for #68: reproduce "Address already in use" and find the holder with ss (port 8080, no root needed for own process)
echo "\$ python3 -m http.server 8080 &   # holder"
python3 -m http.server 8080 >/dev/null 2>&1 &
P=$!; sleep 1
echo "\$ python3 -c 'bind second socket to :8080'"
python3 - <<'EOF'
import socket
s=socket.socket(); 
try: s.bind(('0.0.0.0',8080)); print('bound (unexpected)')
except OSError as e: print('OSError:', e.errno, e.strerror)
EOF
echo "\$ ss -ltnp 'sport = :8080'"
ss -ltnp 'sport = :8080'
echo "\$ (holder pid was $P)"
echo "\$ lsof -i :8080"; (command -v lsof >/dev/null && lsof -i :8080) || echo "lsof not installed on the box (not run)"
kill $P; wait $P 2>/dev/null; sleep 0.5
echo "\$ ss -ltnp 'sport = :8080'   # after stopping the holder"
ss -ltnp 'sport = :8080'
