cd /workspace/video_project/ai-yotube
for i in $(seq 1 20); do
  ../.venv/bin/python 05_scripts/new_video.py 05_scripts/bluetooth.script.json && { echo DONE_OK; exit 0; }
  echo "ATTEMPT $i failed"; sleep 15
done
