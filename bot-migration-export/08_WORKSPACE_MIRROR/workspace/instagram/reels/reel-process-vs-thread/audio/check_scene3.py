import multiprocessing as _mp
from threading import Thread
Process = _mp.get_context("fork").Process
count = 0

def bump():
    global count; count += 1
t = Thread(target=bump)
t.start(); t.join()
print("after thread:", count)
p = Process(target=bump)
p.start(); p.join()
print("after process:", count)
