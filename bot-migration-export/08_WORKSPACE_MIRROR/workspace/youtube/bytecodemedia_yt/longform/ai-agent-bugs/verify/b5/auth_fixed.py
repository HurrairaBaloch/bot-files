import logging, sys
from flask import Flask, request, jsonify
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
log = logging.getLogger("auth")
app = Flask(__name__)
USERS = {"ana@shop.io": {"id": 17, "password": "<PASSWORD>"}}


def authenticate(email, password):
    u = USERS.get(email)
    return u if u and u["password"] == password else None  # demo only: real apps compare hashes


@app.post("/login")
def login():
    body = request.get_json()
    if not body or "email" not in body or "password" not in body:
        return jsonify(error="missing fields"), 400
    user = authenticate(body["email"], body["password"])
    log.info("login ok=%s user_id=%s", bool(user),
             user and user["id"])
    if not user:
        return jsonify(error="invalid"), 401
    return jsonify(ok=True)
