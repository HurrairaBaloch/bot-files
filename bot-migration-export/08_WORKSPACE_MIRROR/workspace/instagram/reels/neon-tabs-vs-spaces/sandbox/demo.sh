#!/bin/bash
# fresh run on the box; total.py line 3 starts with a TAB, every other indented line with 4 spaces
cd "$(dirname "$0")"
python3 --version
echo '--- cat -A total.py (^I = tab)'; cat -A total.py
echo '--- python3 total.py'; python3 total.py 2>&1
echo '--- editor "Convert Indentation to Spaces" (simulated with expand -t 4) then run again'
expand -t 4 total.py > total_spaces.py; cat -A total_spaces.py | sed -n 3p; python3 total_spaces.py
echo '--- gofmt main.go (written with 4 spaces)'; go version; gofmt main.go | cat -A | sed -n 5,7p
