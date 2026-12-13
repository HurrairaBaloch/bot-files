#!/bin/bash
# .env demo: Node does not auto-load .env; --env-file (Node >= 20.6) does.
cd "$(dirname "$0")"
node -v
echo '$ node app.js'; node app.js
echo '$ node --env-file=.env app.js'; node --env-file=.env app.js
