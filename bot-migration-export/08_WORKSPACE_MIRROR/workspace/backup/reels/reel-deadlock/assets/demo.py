"""Deadlock demo (run on build day, output asserted by build.py CodeCheck).
Two threads, two locks. Crossed order (X then Y vs Y then X) forms a wait cycle: both threads are still blocked
after 2 s (daemon threads so the demo can exit). Same order (X then Y for both) always finishes.
Extra (spoken, not shown): acquire(timeout=1) lets a thread give up and back off instead of waiting forever."""
import threading
import time
from threading import Lock, Thread

X, Y = Lock(), Lock()


def worker(first, second):
    with first:
        time.sleep(0.1)
        with second:
            pass


def run(t1, t2, wait=2.0):
    for t in (t1, t2):
        t.daemon = True
        t.start()
    for t in (t1, t2):
        t.join(timeout=wait)
    return [t1.is_alive(), t2.is_alive()]


# 1) crossed order -> both still waiting after 2 s
# crossed order
t1 = Thread(target=worker, args=(X, Y))
t2 = Thread(target=worker, args=(Y, X))
alive = run(t1, t2)
assert alive == [True, True], alive
print("crossed: both stuck after 2s")

# 2) same order on fresh locks -> both finish
X, Y = Lock(), Lock()
# same order
t1 = Thread(target=worker, args=(X, Y))
t2 = Thread(target=worker, args=(X, Y))
alive = run(t1, t2)
assert alive == [False, False], alive
print("same order: both done")

# 3) try-lock with timeout on fresh locks -> at least one thread gives up instead of hanging
P, Q = threading.Lock(), threading.Lock()
got = {}


def careful(first, second, name):
    with first:
        time.sleep(0.1)
        ok = second.acquire(timeout=1)
        if ok:
            second.release()
        got[name] = ok


ts = [threading.Thread(target=careful, args=(P, Q, "t1")), threading.Thread(target=careful, args=(Q, P, "t2"))]
for t in ts:
    t.start()
for t in ts:
    t.join(timeout=5)
assert not any(t.is_alive() for t in ts) and False in got.values(), got
print("timeout: one gives up, no hang")
