#!/bin/bash
# Material de Pixabay (licencia Pixabay, autor y URL en catalogo.json). Uso: bash MATERIAL/bajar.sh
P=/home/user/Estudio-youtube/ESTUDIO/herramientas/video/material/pixabay.py; V=$(cd "$(dirname "$0")/.." && pwd)
f(){ python3 $P "$V" foto "$1" "$2" "${3:-3}"; }
v(){ python3 $P "$V" video "$1" "$2" "${3:-2}"; }
f "empty bar terrace night chairs" terraza 4
f "valencia spain street night" valencia 5
f "valencia spain city" valencia 3
f "street lamp night empty street" farola 4
f "wet street night city lights" calle_noche 4
f "bar shutter night closed" bar 3
f "skateboard street night" monopatin 4
f "skateboard" monopatin 2
f "london bridge night" londres 4
f "borough market london" londres 3
f "london city financial district" londres 3
f "tower bridge thames night" londres 2
f "flowers memorial candles" homenaje 4
f "ferrol galicia" ferrol 3
f "galicia port coast" ferrol 2
f "medal ribbon" medalla 3
f "madrid suburb street summer" majadahonda 3
f "hospital corridor empty" hospital 3
f "hospital monitor" hospital 2
f "prison gate" prision 3
f "courthouse justice building" justicia 3
f "gavel justice" justicia 2
f "police tape night" policia 3
f "police car spain" policia 2
f "apartment building windows night" ventanas 4
f "new york brick building fire escape" nyc 4
f "new york vintage black and white street" nyc 3
f "queens new york street" nyc 2
f "old intercom" intercom 2
f "security camera street" camara 4
f "cctv monitors" camara 2
f "amsterdam canal night" amsterdam 3
f "lancaster england" lancaster 2
f "cape town city street" ciudad_cabo 3
f "university lecture hall empty" aula 2
f "newspapers stack" prensa 3
f "old television" tv 2
f "clock street night" reloj 2
f "shadow on wall" sombra 3
f "people walking city night back" gente 3
f "empty chair dark" silla 3
f "paper documents desk old" archivo 4
f "typewriter" archivo 2
f "city crowd street day" gente 2
f "telephone emergency" telefono 2
v "night city street empty" calle_noche 3
v "street lamp night" farola 2
v "skateboard wheel" monopatin 2
v "london bridge" londres 2
v "thames night" londres 1
v "security camera" camara 2
v "rain window night" ventanas 2
v "candle flame dark" homenaje 2
v "hospital corridor" hospital 1
v "police lights night" policia 2
v "valencia spain" valencia 2
v "amsterdam night" amsterdam 1
v "typewriter typing" archivo 1
v "film projector" archivo 1
