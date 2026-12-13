#!/bin/bash
# Restore the ByteCode IG/FB pipeline + venv after a box wipe (made 2026-10-12). Never overwrites existing files.
set -e
D=/workspace/backup/instagram-pipeline-2026-10-12
mkdir -p /workspace/instagram/pipeline
cp -rn $D/pipeline/. /workspace/instagram/pipeline/
for f in PUBLISHED.json rotation-log.md calendar-v2-progress.json palette-history.json; do [ -e /workspace/instagram/$f ] || cp $D/$f /workspace/instagram/; done
[ -x /workspace/.venv-ig/bin/python ] || { python3 -m venv /workspace/.venv-ig && /workspace/.venv-ig/bin/pip install -r $D/venv-ig-requirements.txt; }
echo restored
