# uso: arma.sh carpeta archivo.mp4 partes  -> render, sonidos, mezcla y validación
cd "$(dirname "$0")/../.." || exit 1; D=videos/$1; M=$PWD/$D/$2
node pipeline/render.js $D --partes $3 2>&1 | tail -3 && python3 pipeline/sfx.py $D 2>&1 | tail -2 && bash pipeline/mezcla.sh $D $M 2>&1 | tail -4 && python3 pipeline/validar.py $D 2>&1 | tail -25; TZ=America/Bogota date +%T
