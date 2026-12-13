#!/bin/bash
# Chunked muted render of SshLogin (retry each chunk), then concat + mux the -14 LUFS voice.
cd /workspace/research/smooth_ref/pilot/app
OUT=/workspace/youtube/bytecodemedia_yt/longform/ssh-key-login/render
N=20416; C=4; S=$(( (N + C - 1) / C ))
for i in $(seq 0 $((C-1))); do a=$((i*S)); b=$(( (i+1)*S-1 )); [ $b -ge $N ] && b=$((N-1))
  for try in 1 2 3; do
    [ -s $OUT/part_$i.mp4 ] && break
    npx remotion render src/index.ts SshLogin $OUT/part_$i.tmp.mp4 --frames=$a-$b --muted --concurrency=6 --timeout=120000 --codec=h264 --crf=18 --log=info >> $OUT/log.txt 2>&1 && mv $OUT/part_$i.tmp.mp4 $OUT/part_$i.mp4
  done
  [ -s $OUT/part_$i.mp4 ] || { echo "CHUNK $i FAILED" >> $OUT/log.txt; exit 1; }
done
: > $OUT/list.txt; for i in $(seq 0 $((C-1))); do echo "file 'part_$i.mp4'" >> $OUT/list.txt; done
ffmpeg -y -v error -f concat -safe 0 -i $OUT/list.txt -c copy $OUT/raw.mp4
ffmpeg -y -v error -i $OUT/raw.mp4 -i /workspace/youtube/bytecodemedia_yt/longform/ssh-key-login/audio/vo_norm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ac 1 -ar 48000 -shortest -movflags +faststart /workspace/youtube/bytecodemedia_yt/longform/ssh-key-login/video.mp4
echo RENDER_DONE >> $OUT/log.txt
