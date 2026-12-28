#!/bin/bash
# Renderiza todas las escenas 3D de «aviones y mapas» a 1920×1080 y 25 fps en fotogramas/avi_<escena>/ (salta lo ya hecho). Dos colas en paralelo.
cd "$(dirname "$0")"
cola(){ for par in "$@"; do e=${par%%:*}; d=${par##*:}; node render_avi.js $e $d 25 fotogramas/avi4_$e; done; }
cola gancho:8 despliegue:10 regla:8 viaje:14 excepciones:8 antipoda:8 &
cola rutas:12 tissot:10 tubo:10 naranja:9 elipsoide:8 peters:8 paralelos:9 &
wait
