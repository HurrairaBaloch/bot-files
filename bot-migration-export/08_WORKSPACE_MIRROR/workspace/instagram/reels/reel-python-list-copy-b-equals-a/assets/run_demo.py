"""Runs every snippet shown in the Reel (CPython) and prints their real stdout with headers."""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for title, f in [("b = a (broken)", "demo.py"), ("b = a.copy() (fixed)", "fix.py"),
                 ("nested lists: copy() vs copy.deepcopy()", "deep.py")]:
    print(f"-- {title}:")
    print(subprocess.run([sys.executable, str(HERE / f)], capture_output=True, text=True, check=True).stdout, end="")
