#!/bin/bash
# usage: review_sheet.sh REEL_DIR  -> evidence/review_sheet.png (6x2 contact sheet from out/reel.mp4)
D=$1; V=$D/out/reel.mp4; dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V)
ffmpeg -y -v error -i $V -vf "fps=12/$dur,scale=360:640,drawtext=text='%{pts\:hms}':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x2:padding=6" -frames:v 1 $D/evidence/review_sheet.png
