#!/bin/bash
# 2026-10-29 sandbox for neon-languages-easiest-to-hardest
cd "$(dirname "$0")"
echo '$ gcc first.c && ./a.out'; gcc first.c -o a.out && bash -c './a.out'; echo "exit=$?"
echo '$ python3 first.py'; python3 first.py; echo "exit=$?"
echo '$ rustc main.rs'; rustc main.rs 2>&1 | head -12; echo "exit=${PIPESTATUS[0]}"
gcc --version | head -1; python3 --version; rustc --version
echo '$ python3 fixed.py'; python3 fixed.py
