#!/usr/bin/env bash
# smoke test of the whole pipeline (placeholder script + placeholder visuals). Run from long01/.
set -e; cd "$(dirname "$0")/.."
rm -f assets/p*; cp test/assets/* assets/
python3 scripts/tts.py --script test/script.txt
python3 scripts/plan_timeline.py --scene-len 3.6 --titles test/titles.json
python3 scripts/mix.py
time npx remotion render src/index.ts Long out/raw.mp4 --codec=h264 --pixel-format=yuv420p --crf=18 --concurrency=7
scripts/finalize.sh test/smoke_long_test.mp4
