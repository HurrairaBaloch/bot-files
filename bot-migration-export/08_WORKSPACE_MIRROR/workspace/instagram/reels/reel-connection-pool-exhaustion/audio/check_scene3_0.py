
instances, pool = 20, 10
need = instances * pool
max_conn = 100  # Postgres default
print(need, "needed >", max_conn)
