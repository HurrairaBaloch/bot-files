# Code card lines (shown verbatim in scene 3) + assertions.
# PostgreSQL max_connections default "typically 100" (docs 19.3.1, verified 2026-10-11).
instances, pool = 20, 10
need = instances * pool
max_conn = 100  # Postgres default
print(need, "needed >", max_conn)
assert need == 200 and need > max_conn
