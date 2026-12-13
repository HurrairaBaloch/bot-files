#!/bin/bash
# Usage: ./ytcompete.sh "query" [n] -> top YT search results (metadata only, no playback)
D=$(dirname "$0"); yt-dlp --flat-playlist --skip-download -j "ytsearch${2:-8}:$1" 2>/dev/null | python3 "$D/fmt.py"
