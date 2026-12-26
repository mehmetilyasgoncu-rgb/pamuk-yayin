#!/bin/bash
# Temiz bir oturumda uretim ortamini kurar. Kullanim: bash uretim/kur.sh  (depo klasorunun icinden)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p /home/claude/scripts /home/claude/work/out /home/claude/work/final /home/claude/work/thumbs /home/claude/work/tts_cache /home/claude/tts
# betikler: yoksa kopyala (varolanlari ezme; calistir.py her zaman guncellenir)
for f in "$HERE"/*.py; do
  b="$(basename "$f")"
  if [ ! -f "/home/claude/scripts/$b" ] || [ "$b" = "calistir.py" ]; then cp "$f" "/home/claude/scripts/$b"; fi
done
pip install --break-system-packages -q cairocffi numpy pillow scipy "sherpa-onnx==1.12.40"
command -v ffmpeg >/dev/null || { echo "ffmpeg yok"; exit 1; }
if [ ! -f /home/claude/tts/vits-piper-tr_TR-fettah-medium/tr_TR-fettah-medium.onnx ]; then
  curl -sL -o /home/claude/tts/fah.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-tr_TR-fettah-medium.tar.bz2
  tar xjf /home/claude/tts/fah.tar.bz2 -C /home/claude/tts
fi
ls /home/claude/tts/vits-piper-tr_TR-fettah-medium | head -5
# 3D motoru (three.js)
(cd "$(dirname "$0")/k3d" && rm -f node_modules && npm i three --silent 2>&1 | tail -1)
echo "kurulum tamam"
