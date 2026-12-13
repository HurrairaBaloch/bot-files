set -e
R=/workspace/instagram/reels/neon-languages-easiest-to-hardest; MUS=electro_drive_124bpm.wav
cd $R/work
/workspace/.venv-ig/bin/python ../render.py > render.log 2>&1
python3 -c "import json;[print(f\"file '{s['id']}.wav'\") for s in json.load(open('timing.json'))]" > vlist.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i vlist.txt -ar 44100 voice.wav
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 voice.wav); FST=$(python3 -c "print(round($DUR-2.3,2))")
ffmpeg -y -loglevel error -i voice.wav -stream_loop -1 -i /workspace/instagram/pipeline/assets/music/$MUS -filter_complex "[1:a]aresample=44100,volume=-23dB,afade=t=out:st=$FST:d=2.3[m];[0:a][m]amix=inputs=2:duration=first:normalize=0" premix.wav
J=$(ffmpeg -i premix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -loglevel error -i premix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 mix.wav
ffmpeg -y -loglevel error -i mix.wav -af "alimiter=limit=0.79:level=false:attack=1:release=50" -ar 48000 mix_lim.wav
ffmpeg -y -loglevel error -i video.mp4 -i mix_lim.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../out/reel.mp4
echo BUILD_DONE
