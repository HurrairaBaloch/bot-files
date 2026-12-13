import os, importlib
app = importlib.import_module(os.environ.get("AUTH_MOD", "auth_bad")).app


def test_login_ok():
    r = app.test_client().post("/login", json={"email": "ana@shop.io", "password": "<PASSWORD>"})
    assert r.status_code == 200


def test_wrong_password():
    r = app.test_client().post("/login", json={"email": "ana@shop.io", "password": "nope"})
    assert r.status_code == 401


def test_missing_fields():
    r = app.test_client().post("/login", json={"email": "ana@shop.io"})
    assert r.status_code == 400
