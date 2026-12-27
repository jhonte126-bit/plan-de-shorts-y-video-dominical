# hojah.sh salida.jpg columnas ancho archivos...
o=$1; c=$2; w=$3; shift 3; n=$#; f=$(( (n+c-1)/c )); a=(); for x in "$@"; do a+=(-i "$x"); done
l=""; k=""; for ((i=0;i<n;i++)); do l+="[$i]scale=$w:-2[s$i];"; k+="[s$i]"; done
p=""; for ((i=0;i<n;i++)); do p+="$(( (i%c)*w ))_$(( (i/c)*(w*9/16) ))"; [ $i -lt $((n-1)) ] && p+="|"; done
if [ $n -eq 1 ]; then ffmpeg -v error -y "${a[@]}" -vf scale=$w:-2 "$o"; else ffmpeg -v error -y "${a[@]}" -filter_complex "$l${k}xstack=inputs=$n:layout=$p:fill=black" -q:v 3 "$o"; fi
