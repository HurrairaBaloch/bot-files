#!/usr/bin/env bash
# Runs both queries shown in the Reel (assets/queries.sql = broken.sql + fixed.sql) against a throwaway
# in-memory SQLite DB built from assets/setup.sql, using the sqlite3 CLI.
set -euo pipefail
cd "$(dirname "$0")"
sqlite3 :memory: ".read setup.sql" ".read queries.sql"
echo "-- users in table: $(sqlite3 :memory: '.read setup.sql' 'SELECT COUNT(*) FROM users;')"
