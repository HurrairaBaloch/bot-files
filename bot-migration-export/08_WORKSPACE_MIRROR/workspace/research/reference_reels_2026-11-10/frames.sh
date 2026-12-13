for f in *.mp4; do b=${f%.mp4}; mkdir -p frames/$b scenes/$b
ffmpeg -loglevel error -y -i $f -vf "fps=1,scale=270:-1" frames/$b/f_%03d.jpg
ffmpeg -hide_banner -i $f -vf "select='gt(scene,0.15)',showinfo,scale=270:-1" -vsync vfr scenes/$b/s_%03d.jpg 2>&1 | grep -o "pts_time:[0-9.]*" | cut -d: -f2 > scenes/$b/times.txt
ffmpeg -hide_banner -i $f -vf "crop=1080:1350:0:285,scale=360:-1,mpdecimate=hi=64*12:lo=64*5:frac=0.33,showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*" | cut -d: -f2 > scenes/$b/decimate.txt
ffmpeg -loglevel error -y -i $f -vf "select=eq(n\,0)" -frames:v 1 frames/$b/frame0.png
done
