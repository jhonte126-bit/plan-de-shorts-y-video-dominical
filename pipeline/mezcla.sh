#!/bin/bash
# Mezcla final de un Short: bash pipeline/mezcla.sh <carpeta_video> <salida.mp4>   (voz a -14 LUFS, efectos suaves, limitador a -1 dB)
# Si existe musica.wav (pipeline/musica.py), va muy por debajo de la voz y baja sola cada vez que se habla.
set -e
cd "$1"
if [ -f musica.wav ]; then
  ffmpeg -y -loglevel error -i video_only.mp4 -i voz.wav -i sfx.wav -i musica.wav -filter_complex "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,apad,asplit=2[v][k];[2:a]volume=0.22[s];[3:a]volume=${VOL_MUSICA:-0.85}[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=3:attack=25:release=320[m];[v][s][m]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.87:level=false[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart "$2"
else
  ffmpeg -y -loglevel error -i video_only.mp4 -i voz.wav -i sfx.wav -filter_complex "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,apad[v];[2:a]volume=0.22[s];[v][s]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.87:level=false[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart "$2"
fi
