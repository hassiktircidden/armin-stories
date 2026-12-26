#!/bin/bash
# usage (inside the work folder): bash build.sh OUTPUT.mp4   needs tl.json, voice.wav, mix.wav, ep.py
set -e
T=$(python3 -c "import json;print(int(json.load(open('tl.json'))['total']*30))"); H=$((T/2)); rm -f p0.mp4 p1.mp4
python3 ep.py 0 0 $H & A=$!; python3 ep.py 1 $H $T & C=$!; wait $A; wait $C
printf "file p0.mp4\nfile p1.mp4\n" > c.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i c.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$1"
ffprobe -v error -show_entries stream=codec_name,duration -show_entries format=size -of csv "$1"
