#!/bin/bash
# Re-runs the exact terminal + table scene commands and asserts the shown output.
set -e; cd "$(dirname "$0")"
rm -f shop.db; sqlite3 shop.db < ../demo_setup.sql
[ "$(sqlite3 shop.db < filter_where.sql)" = "customers: 2" ] && echo "PASS filter_where -> customers: 2"
[ "$(sqlite3 shop.db < filter_on.sql)" = "customers: 6" ] && echo "PASS filter_on -> customers: 6"
want=$'Ali|1\nSara|2\nOmar|3\nZoya|NULL\nBilal|NULL\nHina|NULL'
got=$(sqlite3 -nullvalue NULL shop.db "SELECT c.name, o.id FROM customers c LEFT JOIN orders o ON o.customer_id = c.id;")
[ "$got" = "$want" ] && echo "PASS left join table rows (6 rows, 3 NULL)"
[ "$(tail -1 filter_where.sql)" = "WHERE o.status = 'paid';" ] && echo "PASS tail -1 filter_where.sql"
[ "$(tail -1 filter_on.sql)" = " AND o.status = 'paid';" ] && echo "PASS tail -1 filter_on.sql"
