#!/bin/bash
# usage: engine/new.sh NN  -> prepares /home/claude/work/NN from the previous episode's sources
set -e
R=$(cd "$(dirname "$0")/.." && pwd); N=$1; P=$(ls "$R/episodes" | grep '^[0-9]' | sort | tail -1); W=/home/claude/work/$N; M=/home/claude/work/model
mkdir -p "$W/st" "$M"; cp -r "$R/engine/." "$W/"; cp "$R/episodes/$P/"* "$W/"
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi cairosvg opencv-python-headless scipy 2>&1 | tail -1 || true
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s "$M/voices.bin" ] || curl -fsSL -o "$M/voices.bin" $B/voices-v1.0.bin
[ -s "$M/model.onnx" ] || curl -fsSL -o "$M/model.onnx" $B/kokoro-v1.0.onnx
ln -sf "$M/voices.bin" "$M/model.onnx" "$W/"
if ! fc-list | grep -qi poppins; then (cd /tmp && npm pack @fontsource/poppins >/dev/null 2>&1 && tar xzf fontsource-poppins-*.tgz && pip install --break-system-packages -q fonttools brotli && mkdir -p ~/.fonts && python3 -c "
from fontTools.ttLib import TTFont;import os
f=TTFont('/tmp/package/files/poppins-latin-700-normal.woff2');f.flavor=None;f.save(os.path.expanduser('~/.fonts/poppins700.ttf'))" && fc-cache -f); fi
echo "ready: $W (copied from episode $P)"
