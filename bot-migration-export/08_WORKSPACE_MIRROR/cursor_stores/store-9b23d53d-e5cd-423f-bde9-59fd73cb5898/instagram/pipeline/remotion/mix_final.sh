#!/bin/bash
# usage: mix_final.sh REEL_DIR MUSIC_WAV  -> out/reel.mp4 (soft bed under VO, then -14 LUFS)
set -e; R=$1; cd $R/out
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 reel_raw.mp4); ST=$(python3 -c "print($D-1.5)")
ffmpeg -y -loglevel error -i reel_raw.mp4 -stream_loop -1 -i "$2" -filter_complex "[1:a]volume=0.10,afade=t=out:st=$ST:d=1.5[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t $D reel.mp4
python3 -c "import sys;sys.path.insert(0,'/workspace/instagram/pipeline');import final_audio;from pathlib import Path;print(final_audio.final_loudnorm(Path('$R/out/reel.mp4')))"
