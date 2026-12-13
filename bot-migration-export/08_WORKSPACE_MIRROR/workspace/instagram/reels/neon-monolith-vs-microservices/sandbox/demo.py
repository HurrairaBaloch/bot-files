"""Monolith vs microservices: what happens when the 'reports' code crashes the process."""
import subprocess,sys,time,urllib.request
SRV='''
import sys,os,http.server
routes=set(sys.argv[2].split(","))
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        r=s.path.strip("/")
        if r not in routes: s.send_response(404); s.end_headers(); return
        if r=="reports/crash": os._exit(1)   # simulate a fatal crash (e.g. out of memory) in reports code
        s.send_response(200); s.end_headers(); s.wfile.write((r+" OK").encode())
http.server.HTTPServer(("127.0.0.1",int(sys.argv[1])),H).serve_forever()
'''
def get(port,path):
    try: return urllib.request.urlopen(f"http://127.0.0.1:{port}/{path}",timeout=2).read().decode()
    except Exception as e: return f"FAILED ({type(e).__name__})"
def start(port,routes): return subprocess.Popen([sys.executable,"-c",SRV,str(port),routes])
print("== MONOLITH: one process serves checkout, login, reports (port 5000)")
m=start(5000,"checkout,login,reports,reports/crash"); time.sleep(0.8)
print("GET /checkout ->",get(5000,"checkout"))
print("GET /reports/crash ->",get(5000,"reports/crash"))
time.sleep(0.3)
print("GET /checkout ->",get(5000,"checkout"))
print("GET /login    ->",get(5000,"login"))
print("== MICROSERVICES: checkout:5001, login:5002, reports:5003 (separate processes)")
ps=[start(5001,"checkout"),start(5002,"login"),start(5003,"reports,reports/crash")]; time.sleep(0.8)
print("GET reports /reports/crash ->",get(5003,"reports/crash"))
time.sleep(0.3)
print("GET checkout /checkout ->",get(5001,"checkout"))
print("GET login    /login    ->",get(5002,"login"))
print("GET reports  /reports  ->",get(5003,"reports"))
for p in ps+[m]: p.kill()
