#!/bin/bash
# Chunked render for GarbageCollection (same approach as HowGitWorks: muted 500-frame chunks + one WAV, then mux).
set -e
cd /workspace/video_project/ai-yotube/04_projects/remotion-studio
OUT=../../03_exports/shorts/garbage-collection_chunks
mkdir -p "$OUT"
N=3238; STEP=500
for ((a=0; a<N; a+=STEP)); do
  b=$((a+STEP-1)); [ $b -ge $N ] && b=$((N-1))
  f=$OUT/v_$(printf %05d $a).mp4
  [ -s "$f" ] && { echo "have $f"; continue; }
  for try in 1 2 3 4; do
    if npx remotion render src/index.ts GarbageCollection "$f" --frames=$a-$b --muted --codec=h264 --crf=18 --concurrency=3 --timeout=240000 --browser-executable=/usr/bin/google-chrome > $OUT/log_$a.txt 2>&1; then echo "ok $a-$b"; break; fi
    echo "retry $a-$b ($try)"; rm -f "$f"
  done
  [ -s "$f" ] || { echo "FAILED $a-$b"; exit 1; }
done
if [ ! -s $OUT/audio.wav ]; then
  npx remotion render src/index.ts GarbageCollection $OUT/audio.wav --codec=wav --concurrency=3 --timeout=240000 --browser-executable=/usr/bin/google-chrome > $OUT/log_audio.txt 2>&1 && echo "audio ok"
  [ -s $OUT/audio.wav ] || { echo "FAILED audio"; exit 1; }
fi
ls $OUT/v_*.mp4 | sed 's#.*/#file #' > $OUT/list.txt
cd $OUT && ffmpeg -v error -y -f concat -safe 0 -i list.txt -i audio.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest ../garbage-collection_raw.mov && echo "muxed"
