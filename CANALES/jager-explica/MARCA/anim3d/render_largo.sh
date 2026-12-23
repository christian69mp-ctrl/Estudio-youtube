#!/bin/bash
# Avance 3D sin voz del largo de Starship: renderiza cada escena de starship_largo.html y las une. Uso: render_largo.sh salida.mp4 [W H]
set -e; cd "$(dirname "$0")"; OUT=$(realpath -m "$1"); W=${2:-960}; H=${3:-540}; T=fotogramas/largo; mkdir -p "$T"
FONT=../fuentes/Fredoka-Bold.ttf; [ -f "$FONT" ] || FONT=$(find .. -name 'Fredoka-Bold.ttf' | head -1)
: > "$T/lista.txt"
for E in escala motores33 patas trayectoria motor_apagado orbita reentrada captura_dia repostaje; do
  D=$(node -e "const d={escala:9,motores33:7,patas:8,trayectoria:10,motor_apagado:9,orbita:12,reentrada:9,captura_dia:6,repostaje:9};console.log(d['$E'])")
  mkdir -p "$T/$E"; ESCENA=$E node -e "
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:$W,height:$H}});await p.addInitScript('window.W=$W;window.H=$H;window.ESCENA=\"$E\";');await p.goto('file://'+path.resolve('starship_largo.html'));await p.waitForFunction('window.ready===true');
for(let i=0;i<Math.round($D*25);i++){await p.evaluate(t=>window.renderAt(t),i/25);await p.locator('canvas').screenshot({path:'$T/$E/'+String(i).padStart(5,'0')+'.jpg',type:'jpeg',quality:90});}await b.close();})();"
  ffmpeg -y -loglevel error -framerate 25 -i "$T/$E/%05d.jpg" -vf "lut3d=jager_explica.cube,drawtext=fontfile=$FONT:text='$E · Recreación':x=20:y=h-50:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=8,format=yuv420p" -c:v libx264 -crf 22 "$T/$E.mp4"
  echo "file '$E.mp4'" >> "$T/lista.txt"; echo "$E ok"
done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$T/lista.txt" -c copy "$OUT"; echo "listo $OUT"
