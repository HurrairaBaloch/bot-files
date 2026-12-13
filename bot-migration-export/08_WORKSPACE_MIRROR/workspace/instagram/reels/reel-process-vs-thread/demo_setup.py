import multiprocessing as _mp
from threading import Thread
Process = _mp.get_context("fork").Process
count = 0
