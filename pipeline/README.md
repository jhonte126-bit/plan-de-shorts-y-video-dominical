# Cómo se hace un Short (plantilla nueva, desde el #14)

Idioma: con el dueño del canal se habla siempre en español (mensajes, resúmenes y preguntas).

Cada Short vive en `videos/NN_slug/` y todo sale de `video.json` (guion, secretos, imágenes,
título, descripción, tags, comentario fijado y fuentes). Ver `videos/14_fortnite/video.json` como ejemplo.

Antes de escribir, leer `pipeline/competencia.md` (qué le funciona a la competencia y qué estamos probando).

**Desde el #40 se usa el formato "uno" (un solo dato, serie numerada): ver la sección al final. Lo que sigue es del formato viejo de 5 secretos.**

Requisitos del guion:
- 30 a 38 segundos (máximo 40). El Short de las 6 p. m. de la semana de prueba usa `"formato": "profundo"`:
  3 secretos, 40 a 55 segundos y un título de las fórmulas de `competencia.md`.
- Gancho de 8 palabras o menos, dicho desde el segundo 0.
- El segundo mejor secreto va primero y el mejor al final ("Y cinco, el mejor").
- Cada secreto con al menos 2 fuentes.
- En `lineas` los números van escritos en palabras para la voz.

## Pasos
1. Escribir `video.json`. Revisar antes `temas_usados.md` y `temas_pendientes.md`.
2. Imágenes (gratis, sin personajes ni logos):
   `python3 pipeline/imagenes.py videos/NN_slug [claves] [--variantes N]` genera N variantes (2 por defecto)
   con Pollinations en `raw/`. Pollinations deja 1 imagen cada 45 s por red; si da 402, espera 47 s y reintenta.
   Mejor calidad (FLUX schnell, gratis): `python3 pipeline/hf_img.py videos/NN_slug [claves] --variantes 1`
   escribe `raw/<clave>_<n>.jpg`. Funciona a ratos (cuota de ZeroGPU); si falla, reintentar más tarde.
   Se mira cada una y se elige con `python3 pipeline/imagenes.py videos/NN_slug --usar clave variante`.
   Pon el sujeto en el centro del prompt: lo de abajo queda tapado por los subtítulos.
3. Voz: Speko, voz "Dario" de Cartesia (unos 8 centavos de dólar con la transcripción). Se guarda en `voz_raw.wav`.
4. Transcripción con marcas de tiempo por palabra en `transcripcion.json`, luego
   `python3 pipeline/audio.py videos/NN_slug`, que quita pausas, ajusta la velocidad y escribe
   `voz.wav` y `timing.json`.
5. Vista previa: `node pipeline/render.js videos/NN_slug --preview 0 1 5 --guia`. Con `--guia` se ven
   en rojo las zonas que tapa YouTube.
6. Zona segura: `node pipeline/render.js videos/NN_slug --check`. Si algo se sale, falla.
7. Video: `node pipeline/render.js videos/NN_slug --partes 3` (3 partes a la vez, unos 4 minutos), que escribe `video_only.mp4` y `events.json`.
8. Efectos: `python3 pipeline/sfx.py videos/NN_slug` escribe `sfx.wav`.
9. Mezcla final con ffmpeg (voz a −14 LUFS y efectos al 22 %), que da `teylor_5_secretos_<slug>.mp4`.
10. `python3 pipeline/validar.py videos/NN_slug`. Revisa título, duración, gancho, tema repetido,
    comentario fijado, #shorts, tags, fuentes y zona segura, y escribe `guion_NN_slug.md`.
11. Subir con vidIQ solo si el paso 10 pasa, y publicar solo después de que el dueño del canal vea el borrador.
12. Después de publicar: `python3 pipeline/validar.py videos/NN_slug --registrar` agrega el tema y los
    secretos a `temas_usados.md`.

## A mano en YouTube Studio
- Marcar "Contenido alterado o sintético: Sí".
- Publicar y fijar el comentario que trae `guion_NN_slug.md`.

## Si fallan los generadores de imágenes (plan B, sin IA)
Pollinations puede devolver 402 (límite gratis) y los Spaces de Hugging Face piden un token válido.
En ese caso, `node pipeline/fondos.js videos/NN_slug spec.json` dibuja fondos con degradado y emojis en
raw/<clave>_9.jpg; luego `imagenes.py ... --usar clave 9` como siempre.
spec.json: `{"clave":{"main":"🏘️","extra":["⭐","🎮"],"c1":"#hex","c2":"#hex","tam":520}}`.
Con estos fondos, pon en video.json `"aviso_imagenes": "Imágenes ilustrativas"` (no son de IA).
`"etiqueta"` cambia el texto de la píldora de arriba (por defecto "5 SECRETOS DE <JUEGO>").

## Animaciones de la plantilla (desde el Short #23)
Todo sale solo, sin tocar video.json:
- Cada secreto entra con zoom, desenfoque, sacudida y un destello del color del secreto.
- Un número gigante (1 a 5) cae de golpe al empezar cada secreto y se va en 0,8 s.
- El título entra letra por letra con rebote.
- Subtítulos tipo karaoke: cada palabra salta cuando se dice y las que faltan se ven tenues.
- Chispas del color del secreto flotan sobre la imagen; barrido de luz cada 3,2 s; cámara con vaivén y giro suave.
- En cada dato (píldora, contador, tachado, destello) hay golpe de cámara y, en contador/tachado/destello,
  explosión de partículas con anillo. Confeti en el cierre.
La plantilla anterior quedó en la copia de seguridad de Drive del 15 de diciembre.

- Subtítulos karaoke: la palabra que se dice salta 16 px y crece solo 9 % (con margen de 0,07em). Más crecimiento tapaba los espacios ("deBrasilque").
- validar.py marca error si una píldora pasa de 26 letras.
- Transición de velocidad (desde el Short #25): al entrar cada secreto, durante 0,36 s, un barrido del color del secreto y líneas de velocidad cruzan la pantalla, junto con el whoosh de sfx.py.

## Fondos de respaldo (fondos.js), desde el Short #26
- Los dos primeros emojis de adorno ya no van arriba (alturas 520 y 600, donde cae el título del secreto), sino a los lados del emoji principal (alturas 860 y 940). Antes tapaban el final del título.
- Cuando una imagen de IA sale borrosa dos veces seguidas, usar el fondo de respaldo: se entiende mejor que una foto borrosa.

## Video largo del domingo: la historia de un videojuego (desde el 27 de diciembre)
Ver `pipeline/competencia.md`. Un solo juego, 15 a 20 minutos, en capítulos con nombre.
- `video.json` con `"modo": "historia"`, `intro.titulo` {arriba, grande, tam, pildora} y `outro` {arriba, abajo, pildora}.
  Con nombres largos (más de 16 letras) usar `tam` 100.
- Pantalla completa (desde el 27 de diciembre): con `"modo": "historia"` cada imagen ocupa los 1920x1080 con un zoom
  lento (como un documental), sin la tarjeta vertical; el título del capítulo se va a los 6 s y deja la imagen limpia.
  `imagenes.py` genera las imágenes horizontales (1344x768 → 1920x1080) automáticamente en ese modo.
  Para volver a la tarjeta vertical: `"layout": "tarjeta"`.
- Cada capítulo va en `secretos` (en orden: n = 1, 2, 3…), con `titulo` del capítulo y `juego` = etiqueta de época.
- Los pasos son los del video largo #2 (`videos/L02_20_secretos`): voz en trozos de ≤ 2.300 caracteres, transcripción,
  `audio.py`, `render_largo.js --check`, `--preview`, `--part N/3`, `--meta`, `sfx.py`, mezcla y miniatura.


## Formato profundo y animaciones nuevas (desde el Short #31, 21 de diciembre)
- `"formato": "profundo"`: 3 secretos de 40 a 55 s (dato + por qué + consecuencia). La barra de progreso,
  la etiqueta de arriba ("3 SECRETOS DE ...") y el cierre ("Comenta 1, 2 o 3") se ajustan solos al número de secretos.
- `"archivo"` en video.json fija el nombre del MP4 final (si falta: `teylor_5_secretos_<slug>.mp4`).
- `vis` puede ser una lista: varias animaciones por secreto, cada una entra en su `palabra` y se queda
  hasta que empieza la siguiente.
- Animación `busqueda`: `{"tipo":"busqueda","palabra":"buscarlo","fin_en":"encontraron","texto":"🔍 8 MESES BUSCANDO"}`.
  Una barra se llena de 0 a 100 % con cursor; al llegar a `fin_en` (o tras `dur` segundos) se pone verde,
  sale "✅ ¡ENCONTRADO!" (cambia con `final`) con sonido de moneda y partículas verdes.
- `tachar` sirve para revelar un nombre: `tachar_en` y `nuevo_en` marcan la palabra exacta del tachado y del cambio.
- No repitas en el título del secreto el texto del recuadro animado (Short #30: "ZOMBI BAILARÍN" salía dos veces).

## Escenas 3D propias y más movimiento (desde los Shorts #32 y #33, 22 de diciembre)
- `pipeline/escenas3d/`: escenas hechas con three.js, sin IA ni cupos. three no viene incluido: `npm i three@0.170.0` en
  una carpeta aparte y pasarla con `--mods <carpeta>`.
  - Un cuadro: `node foto.js pelea.html salida.jpg --mods X --escena carro --t 9.1`
  - Secuencia: `node foto.js pelea.html <video>/img/carro_seq --mods X --escena carro --secuencia 15.4` (0001.jpg… a 30 fps, unos 0,65 s por cuadro).
  - `podio.html` (cubo que sube al primer lugar) y `pelea.html` (`--escena hook|carro|revista|combo`, luchadores originales de bloques).
  - Contrato: `window.cuadro(t)` dibuja el segundo t siempre igual y `document.title='listo'` avisa que cargó.
  - Los tiempos de los golpes van escritos en la escena, en segundos desde que empieza el secreto (sacarlos de `transcripcion.json`).
- Usarla en el video: `secretos[i].secuencia = {"carpeta":"img/carro_seq","n":462,"accion":"abajo"}` (también en `gancho`).
  `"accion":"abajo"` quita la sombra de y 1190 a 1750: diseñar la acción en esa franja, debajo de los subtítulos (`baja(D)` en pelea.html).
  También debe existir la imagen fija `img/<imagen>.jpg`.
- `golpes` y `clics` (listas de segundos dentro del secreto o del gancho): suman sonido de golpe o de botón sincronizado con la escena.
- Animación `linea_tiempo`: `{"tipo":"linea_tiempo","palabra":"31","desde":1992,"hasta":2023,"texto":"✅ ¡AHORA ES REAL!","fin_en":"real"}`;
  los años avanzan con tictac hasta `fin_en` (o `dur` segundos).
- `imagenes.<clave>.encuadre` = {"o","s0","s1","ty0","ty1"} mueve el encuadre; el gancho debe mostrar al protagonista desde el cuadro 0.
- Los títulos largos bajan solos hasta 64 px; si aun así no caben, acortarlos.
- Mezcla final: `bash pipeline/mezcla.sh <carpeta> <ruta completa de salida.mp4>` (−14 LUFS, limitador a −1 dB).
- Imágenes con IA: `hf_img.py --krea` usa FLUX Krea; ElevenLabs (Seedream) da 3 imágenes al día gratis: guardarlas para los ganchos.

## Escenas 3D con el módulo común (desde el #34)
- `pipeline/escenas3d/base3d.js` trae todo lo compartido: luces, cielo, personas de bloques (`persona`),
  chispas, confeti, humo, golpes de cámara y física real (`Mundo`, con cannon-es) para derrumbes y explosiones.
  Cada Short solo escribe sus escenas: ver `pajaros.html` (#34) y `sanandreas.html` (#35), `navidad.html` (#36), `portal.html` (#37).
  Desde el #36: `mar({...})` agua con reflejos de verdad, `nieve(n)`, `placa(w,h,px,dibujo,{brilla})` letreros, y `f.retro=t=>0..1` filtro de consola vieja (pixeles).
  Para apagar la luz hay que bajar también `s.environmentIntensity`. Regrabar solo un tramo: `foto.js ... --secuencia S --desde N --hasta M` (cuadros). También sirve para grabar en paralelo.
  Cada video necesita `img/hook.jpg` (cuadro fijo del gancho) además de los `img/<imagen>.jpg`; si falta, la vista previa da 'The source image cannot be decoded'.
- Todos los secretos van animados cuadro por cuadro; la acción debe quedar abajo (`baja(480)` a `baja(500)`).
- Todo HTML nuevo lleva `<meta charset="utf-8">`, o las tildes salen mal en las pantallas dibujadas.
- Fotos de prueba con `foto.js`; las secuencias se graban en paralelo (unos 3 cuadros por segundo en total).
- Sonidos propios: `"sonidos": [[segundo, "nombre", volumen]]` dentro de `gancho` o de cada secreto.
  Nombres: portal, rayo, ascensor, apagon, susto, globo, agua, ladrido, lancha, retro, resortera, estira, madera, explosion, disparo, fuego, lapiz, papel, niega, cascabel, idea, motor,
  cohete, moneda, fallo. El segundo cuenta desde el inicio de la línea.
- El secreto 1 siempre lleva una píldora, porque reemplaza el aviso "EL ÚLTIMO ES EL MEJOR".

## Música propia, cierre animado y repetición sin corte (desde los Shorts #38 y #39, 25 de diciembre)
- Música: `python3 pipeline/musica.py <carpeta>` escribe `musica.wav` (melodías propias, sin derechos de nadie). En video.json:
  `"musica": {"estilo": "chip" | "espacial", "compases": 18, "brillos": [segundos]}`. El tempo sale de la duración, así la música da la vuelta sin corte;
  baja medio compás y sube antes del mejor secreto. `mezcla.sh` la usa si existe: unos 20 dB por debajo de la voz (`VOL_MUSICA=0.6 bash pipeline/mezcla.sh ...` la baja más).
  Orden: voz y timing → musica.py → render → sfx.py → mezcla.sh → validar.py.
- Cierre animado: `"cierre": {"secuencia": {"carpeta": "img/cierre_seq", "n": 90, "brillo": 1.06}, "sonidos": [[0.6, "bloque", 0.5]], "motivo": "Shorts nuevos de lunes a sábado 🔔", "bucle": true}`.
  Hace falta también `img/cierre.jpg`. Zona libre para la acción: y 650-980 y y 1300-1750. `bucle`: en los últimos 0,3 s la cámara se acerca y cae en el primer cuadro.
- Sonidos nuevos: rugido, guitarra, meteoro, salto, bloque, telefono, cajita, aire.
- La acción importante de cada secreto va entre y=1300 y y=1750: entre 990 y 1290 la tapan la píldora y los subtítulos. Se corrige con `baja(D)` en la escena.
- base3d.js trae además: `fuente()` + `letras(txt,alto,fondo,color)`, `contador(n)`, `cieloVivo()`, `mezcla(a,b,k)`, `dinosaurio()`, `trota()`, `soldado()` (con casco que se quita y gorro), `anilloMundo(radio, alto)`.
- `foto.js --varias t1,t2,...` (con % en el nombre) saca varias fotos con una sola carga.
- Comentario fijado: pregunta corta + enlace al último video largo (suma horas de reproducción).

## Publicar sin esperar aprobación (desde el 25 de diciembre)
- El usuario pidió: «Para la próxima no me preguntes nada solo publica todo». Cada video terminado y revisado se programa enseguida (12:00 p. m., 6:00 p. m., domingo 3:00 p. m.) y después se le avisa con el enlace.
- Si una hora ya pasó, se publica en ese momento. Vale solo para los videos del plan: no incluye gastar créditos de vidIQ, comprar, ni borrar videos.

## Formato "uno" (desde el Short #40): la fórmula actual
- En video.json: `"formato": "uno"`, `"serie": {"nombre","n","rotulo"}`, `"cierre": {"pregunta","respuesta","tam","motivo","bucle": true}`,
  `resumen` y `fuentes` (2 o más) en la raíz, título de 45 letras o menos, 15 a 34 s. Ejemplos: `videos/40_loro` y `videos/41_arbol`.
- Voz: trozos de 2.300 letras como máximo (con más, Cartesia corta el audio).

## Documental animado del domingo (desde el #3, 27 de diciembre): `"modo": "documental"`
Ejemplo completo: `videos/L03_historia_cod`. Orden de trabajo:
1. `investigacion.md` (cada dato con 2 fuentes) → `lineas` y `pausas` en video.json → voz por trozos → `audio.py` → `timing.json`.
2. Escenas en `pipeline/escenas3d/cod1..6.html` (usan `base3d.js` y `cod_kit.js`: gente, jefe, juego, cartel, control, monedas, zombi, haz de luz…).
   Una toma cada 3 a 10 s, con cortes directos. Fotos de prueba a 1920x1080: `foto.js ... --tam 1920x1080 --varias t1,t2`.
   Mirar TODAS las escenas en fotos antes de grabar: letreros cortados, texto tapado, cifras quemadas.
3. Grabar: `cola.py` lee `cola.txt` (`html|escena|segundos|clave|cámara|desde`) con 3 a la vez, unos 150 cuadros por minuto
   (13 minutos de video = unas 3 horas). Quedan en `seq/<clave>/0001.jpg…`.
4. Datos de pantalla en video.json: `capitulos`, `tomas` [{t, clave, ini, vel}], `anos`, `nombres`, `citas`, `notas`, `resaltar`,
   `efectos` {clave: [[segundo de la escena, sonido, volumen]]}, `outro_t`, `final`, `musica`.
5. `python3 pipeline/musica_doc.py <carpeta>`: música propia, un ánimo por capítulo (misterio, curioso, tension, epico, triste, triunfo, zombi, arcade),
   con cambios a mitad de capítulo y silencios.
6. `node pipeline/render_largo.js <carpeta> --preview t…` (una escena sin grabar sale como tarjeta con su nombre), `--check`, `--meta`,
   `--part 1/3` … `3/3`, unir con ffmpeg, `sfx.py`, `mezcla.sh`.
7. Miniatura: escena `mini` + `miniatura.html` a 1920x1080 (JPG de menos de 2 MB).
