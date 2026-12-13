import os, signal, subprocess, sys, time

CHILD = '''
import sys, time
from signal import signal, SIGTERM
def bye(sig, frame):
    print("cleanup done")
    sys.exit(0)
signal(SIGTERM, bye)
print("ready")
time.sleep(30)
'''


def run(sig):
    p = subprocess.Popen([sys.executable, "-u", "-c", CHILD], stdout=subprocess.PIPE, text=True)
    assert p.stdout.readline().strip() == "ready"
    p.send_signal(sig)
    out = p.stdout.read().strip()
    p.wait()
    return out or "no output", p.returncode


a = run(signal.SIGTERM)
b = run(signal.SIGKILL)
print(f"kill    -> {a[0]}")
print(f"kill -9 -> {b[0]} (exit {b[1]})")
