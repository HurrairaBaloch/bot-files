import sys, importlib
app = importlib.import_module(sys.argv[1]).app
app.test_client().post("/login", json={"email": "ana@shop.io", "password": "<PASSWORD>"})
