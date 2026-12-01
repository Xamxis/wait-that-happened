#!/bin/sh
# Full build of one Short: WORK=<job dir with story.json> sh pipeline/make.sh
set -e
: "${WORK:?set WORK to the job dir}"
D=$(dirname "$0")
python3 "$D/tts.py"
node "$D/render.js"
python3 "$D/mix.py"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$WORK/final.mp4"
