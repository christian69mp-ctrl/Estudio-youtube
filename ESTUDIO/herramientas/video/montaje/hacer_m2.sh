# Uso: sh hacer_m2.sh VIDEO_DIR NOMBRE_MONTAJE (p. ej. operacion_lagrima)  → MONTAJE/SALIDA_M2/<NOMBRE>_${VER:-v2}_MOTOR2_AUDIO_OK.mp4
set -e
cd "$1/MONTAJE"; export MOTOR2=1; mkdir -p SALIDA_M2
python3 montar.py reparto | tail -2
python3 montar.py video
REHACER_MUSICA=1 python3 montar.py audio
python3 montar.py final
python3 /home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje/entregar_m2.py SALIDA_M2/$2_montaje.mp4 SALIDA_M2/$2_${VER:-v2}_MOTOR2_AUDIO_OK.mp4
echo FIN $2
