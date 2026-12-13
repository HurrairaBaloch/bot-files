#!/bin/sh
cd "$(dirname "$0")"
./thumbgen --layout payoff --text "YOUR URL'S SECRET TRIP" --highlight SECRET --icon world-www --badge "0.1s" --out demo/payoff.png &&
./thumbgen --layout split --text "WHAT REALLY HAPPENS" --left "YOU THINK" --right "REALITY" --left-icon click --right-icon server-2 --icon arrow-right --highlight REALLY --out demo/split.png &&
./thumbgen --layout list --number 7 --text "STEPS AFTER YOU HIT ENTER" --highlight ENTER --icon network --icon-color '#4cc9ff' --out demo/list.png &&
/workspace/ai_venvs/chatterbox/bin/python3 preview_grid.py demo/payoff.png demo/split.png demo/list.png demo_grid.png
