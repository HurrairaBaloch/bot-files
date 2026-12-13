# CPU-bound benchmark: serial vs 4 threads vs 4 processes (run on the box, standard GIL CPython)
import time, sys
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def work(n):
    s = 0
    for i in range(n):
        s += i * i
    return s

N = 6_000_000
def timed(fn):
    t = time.perf_counter(); fn(); return time.perf_counter() - t

if __name__ == "__main__":
    serial = timed(lambda: [work(N) for _ in range(4)])
    with ThreadPoolExecutor(4) as ex:
        th = timed(lambda: list(ex.map(work, [N]*4)))
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(work, [1]*4))  # warm up workers
        pr = timed(lambda: list(ex.map(work, [N]*4)))
    print(f"gil_enabled={getattr(sys, '_is_gil_enabled', lambda: True)()}")
    print(f"serial {serial:.2f}s  threads {th:.2f}s ({serial/th:.2f}x)  processes {pr:.2f}s ({serial/pr:.2f}x)")
