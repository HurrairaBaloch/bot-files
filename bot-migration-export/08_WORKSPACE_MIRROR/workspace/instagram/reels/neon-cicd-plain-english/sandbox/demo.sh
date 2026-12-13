#!/bin/bash
# The CI test step reproduced locally: python3 -m unittest (same command the workflow runs)
cd "$(dirname "$0")"; python3 --version
echo '--- broken push (cart.py: s += 5) ---'
python3 -m unittest 2>&1 | grep -E "AssertionError|Ran|FAILED|OK"
mkdir -p /tmp/cifix && cp test_cart.py /tmp/cifix/ && cp cart_fixed.py /tmp/cifix/cart.py
echo '--- fixed push (cart.py: s -= 5) ---'
(cd /tmp/cifix && python3 -m unittest 2>&1 | grep -E "Ran|FAILED|OK")
