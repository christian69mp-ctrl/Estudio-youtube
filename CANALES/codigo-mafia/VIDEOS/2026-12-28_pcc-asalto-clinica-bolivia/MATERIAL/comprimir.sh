#!/bin/bash
# Reduce los clips descargados a 1920x1080 H.264 CRF 21 sin audio (espacio en disco). Salta los que se están escribiendo.
cd "$(dirname "$0")/clips"
while true; do
  for f in *.mp4; do
    [ -f "$f.ok" ] && continue
    [ $(( $(date +%s) - $(stat -c %Y "$f") )) -lt 40 ] && continue
    w=$(ffprobe -v error -select_streams v -show_entries stream=width -of csv=p=0 "$f" 2>/dev/null | head -1)
    if [ -z "$w" ]; then continue; fi
    s=$(stat -c %s "$f")
    if [ "$w" -gt 1920 ] || [ "$s" -gt 12000000 ]; then
      ffmpeg -v error -y -i "$f" -an -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" -c:v libx264 -crf 21 -preset veryfast -pix_fmt yuv420p "_tmp_$f" && mv "_tmp_$f" "$f"
    fi
    touch "$f.ok"
  done
  pgrep -f bajar2.py >/dev/null || { sleep 60; pgrep -f bajar2.py >/dev/null || break; }
  sleep 20
done
echo fin
