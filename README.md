# plan-de-shorts-y-video-dominical

Todo lo que hace falta para producir los videos del canal de YouTube TEYLOR GAMERS: de lunes a sábado, dos Shorts al día
(12:00 p. m. y 6:00 p. m., hora de Colombia); el domingo a las 3:00 p. m., un video largo con la historia de un videojuego.

## Qué hay aquí
- `temas_pendientes.md`: el plan, lo publicado con su enlace y lo que sigue.
- `temas_usados.md`: los datos ya contados, para no repetir ninguno.
- `guion_*.md`: guion, fuentes, título, descripción y comentario fijado de cada video.
- `videos/<video>/`: `video.json` (de aquí sale todo el video), tiempos, transcripción, imágenes elegidas y miniatura.
- `pipeline/`: los programas que arman los videos. Los pasos están en `pipeline/README.md`; las metas y lo aprendido, en
  `pipeline/competencia.md`; las reglas de escritura, en `pipeline/claude_youtube/voice.md`.
- `pipeline/escenas3d/`: las escenas 3D. `pipeline/ayudas/`: programas cortos para revisar y medir.

## Qué no se guarda
Los videos terminados, los audios y los cuadros sueltos de las escenas (unos 9 GB) no están en el repositorio: ver `.gitignore`.
Los cuadros, los efectos y la música se generan otra vez con `pipeline/`; la voz hay que volver a pedirla a Speko, que cobra
unos centavos por Short. Tampoco se guardan claves ni enlaces firmados: el repositorio es público.

## Para usarlo en otra máquina
Hacen falta Node con Playwright y Chromium, Python 3 con numpy, y ffmpeg. Para las escenas 3D:

    export TEYLOR_TMP=/una/carpeta/temporal
    mkdir -p $TEYLOR_TMP/tres && (cd $TEYLOR_TMP/tres && npm init -y && npm install three@0.170.0 cannon-es@0.20.0)

Todos los comandos se corren desde la raíz del repositorio.
