from flask import Flask, jsonify, g, request, abort

app = Flask(__name__)
INVOICES = {1: {"owner": "alice", "total": 120}, 2: {"owner": "bob", "total": 420}}


def login_required(fn):
    def wrapper(*a, **kw):
        g.user = request.headers.get("X-User")  # stand-in for a real session
        if not g.user:
            abort(401)
        return fn(*a, **kw)
    wrapper.__name__ = fn.__name__
    return wrapper


@app.get("/invoices/<int:inv_id>")
@login_required
def get_invoice(inv_id):
    inv = INVOICES.get(inv_id)
    if not inv or inv["owner"] != g.user:
        abort(404)
    return jsonify(inv)
