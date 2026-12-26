#!/bin/bash
# compresión suave + ganancia + limitador sobremuestreado (pico real); itera la ganancia hasta -14 LUFS ±0,3
IN="$1"; OUT="$2"; T=/tmp/claude-0/s/239389360154/scratchpad/audiook/_a_$$.wav
m(){ ffmpeg -nostdin -nostats -i "$1" -vn -af ebur128=peak=true -f null - 2>&1 | awk '/Summary/{s=1} s&&/I:/{i=$2} END{print i}'; }
G=0
for it in 1 2 3 4; do
  ffmpeg -nostdin -v error -y -i "$IN" -vn -af "aresample=192000,acompressor=threshold=0.1:ratio=2.5:attack=5:release=120:makeup=1,volume=${G}dB,alimiter=limit=0.62:attack=2:release=50:level=disabled,aresample=48000" -c:a pcm_s16le $T
  I2=$(m $T); D=$(python3 -c "print(-14-($I2))"); G=$(python3 -c "print(round($G+$D,2))")
  python3 -c "import sys;sys.exit(0 if abs($D)<0.3 else 1)" && break
done
ffmpeg -nostdin -v error -y -i "$IN" -i $T -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$OUT"
rm -f $T
