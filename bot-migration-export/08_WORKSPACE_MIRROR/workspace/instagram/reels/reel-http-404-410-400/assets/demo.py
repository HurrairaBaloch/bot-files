"""Interview Question #9 demo: a tiny real HTTP API that answers 400 / 404 / 410 (RFC 9110 15.5.1, 15.5.5, 15.5.11)."""
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

USERS = {1: "ana"}
DELETED = {3}


class API(BaseHTTPRequestHandler):
    def do_GET(self):
        uid = self.path.rsplit("/", 1)[-1]
        if not uid.isdigit():  # e.g. abc
            code = 400  # broken
        elif int(uid) in DELETED:
            code = 410  # gone
        elif int(uid) not in USERS:
            code = 404  # missing
        else:
            code = 200
        self.send_response(code)
        self.end_headers()

    def log_message(self, *args):
        pass


srv = HTTPServer(("127.0.0.1", 0), API)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"


def status(path):
    try:
        return urllib.request.urlopen(base + path).status
    except urllib.error.HTTPError as e:
        return e.code


for path in ["/users/abc", "/users/7", "/users/3"]:
    print(path, status(path))
srv.shutdown()
