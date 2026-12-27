# uso: par.sh archivo.html carpeta "escena t1,t2,t3" ...  -> una carga por escena, 4 a la vez
S="${TEYLOR_TMP:?Pon en TEYLOR_TMP la carpeta temporal que contiene tres/node_modules}"; cd "$(dirname "$0")/../escenas3d" || exit 1; a=$1; c=$2; shift 2; mkdir -p $S/$c
printf '%s\n' "$@" | xargs -P4 -L1 bash -c 'i=$(date +%s); node foto.js '$a' "'$S/$c'/$0_%.jpg" --mods '$S'/tres --escena $0 --varias $1 --tam 1920x1080 2>&1 ; echo "$0 $(($(date +%s)-i))s"'; true
