#!/usr/bin/env bash
# finalize.sh OUT.mp4 — mux raw video + master.wav, verify specs (ebur128, freezedetect, ffprobe)
set -e
cd "$(dirname "$0")/.."
OUT="${1:-final/long01.mp4}"
mkdir -p "$(dirname "$OUT")"
ffmpeg -y -v error -i out/raw.mp4 -i audio/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$OUT"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,bit_rate -of default=nw=1 "$OUT"
echo "--- ebur128"; ffmpeg -hide_banner -nostats -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E "I:|LRA:|Peak:"
echo "--- freezedetect (>=2s)"; ffmpeg -hide_banner -nostats -i "$OUT" -vf freezedetect=n=-60dB:d=2 -an -f null - 2>&1 | grep -E "freeze_(start|end)" || echo "no freezes >=2s"
sha256sum "$OUT"
