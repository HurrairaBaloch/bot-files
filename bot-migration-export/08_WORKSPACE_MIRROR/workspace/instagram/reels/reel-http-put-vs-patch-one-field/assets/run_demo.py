"""Real local HTTP server (http.server on 127.0.0.1) with spec semantics:
PUT replaces the stored user with the request body (RFC 9110 9.3.4); PATCH merges the sent fields (JSON merge
patch, RFC 7396 / RFC 5789). The client sends each request with urllib and prints the user the server then returns."""
import json, threading, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DB = {}

class Users(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass
    def _body(self):
        return json.loads(self.rfile.read(int(self.headers["Content-Length"])))
    def _send(self, obj):
        data = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        self._send(DB["user"])
    def do_PUT(self):
        DB["user"] = self._body()            # replace the whole resource
        self._send(DB["user"])
    def do_PATCH(self):
        DB["user"].update(self._body())      # change only the sent fields
        self._send(DB["user"])

srv = ThreadingHTTPServer(("127.0.0.1", 0), Users)
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/users/7"

def send(method, body):
    DB["user"] = {"name": "Ana", "city": "Rome"}   # same starting user for each request
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), method=method,
                                 headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req).read()
    user = json.loads(urllib.request.urlopen(URL).read())   # GET it back from the server
    print(f"{method}: {json.dumps(user, separators=(',', ':'))}")

print('start: {"name":"Ana","city":"Rome"}')
send("PUT", {"city": "Oslo"})
send("PATCH", {"city": "Oslo"})
srv.shutdown()
