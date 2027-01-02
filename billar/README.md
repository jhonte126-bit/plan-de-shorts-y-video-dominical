# BILLARES MARIELA · reels de billar para Facebook

Proyecto aparte de Teylor Gamers.

**Permiso para publicar (30 dic 2026):** el dueño del canal eligió que los reels terminados y revisados se programen directamente en la página de Facebook BILLARES MARIELA y se le avise después. Es solo para los reels de este plan: no incluye compras, promocionar publicaciones, borrar videos ni cambiar la cuenta. El reel #1 lo sube él mismo.

**Confirmado el 31 dic 2026: no volver a pedirle permiso para programar cada reel.** Se programa a las 7:00 a. m. (hora de Bogotá) en esa página y se le avisa. Sigue valiendo el límite de arriba.

**Etiqueta de IA (obligatoria, la voz es realista):** la conexión vidIQ → Facebook no tiene esa opción. El dueño aceptó activarla él apenas sale cada reel (tres puntos → Editar → Añadir etiqueta de IA); dejarle siempre un recordatorio a las 7:03 a. m. con el enlace.

**Cambio pedido el 1 ene 2027: que la etiqueta la ponga Claude.** Windsor (`facebook_organic`, acción `create_reel`, `is_ai_generated: true`) sí la pone, pero solo en lo que se publica con Windsor y los reels no se pueden programar: hay que publicarlo en el momento (7:00). Falta que el dueño conecte ahí la página. En cuanto aparezca en `get_connectors`, publicar siempre por ahí con la etiqueta; mientras tanto, vidIQ y recordatorio.

## Cómo se hace un reel
Usa las mismas piezas de `../pipeline/`:
1. `video.json` con el guion → voz → `python3 pipeline/audio.py billar/NN_nombre --transcripcion billar/NN_nombre/transcripcion.json`
2. Escenas 3D en `pipeline/escenas3d/billarN.html` (se graban con `foto.js --secuencia`).
3. `python3 billar/musica_billar.py billar/NN_nombre` (música propia, sin derechos de nadie)
4. `node pipeline/render.js billar/NN_nombre --check` y luego `--partes 3`
5. `python3 pipeline/sfx.py …` (sonidos propios de billar: taco, choque, banda, tronera) y `bash pipeline/mezcla.sh …`

Reglas de la casa (pedidas por el dueño del canal):
- **Mejorar siempre:** antes de cada reel nuevo, mirar vistas y comentarios de los anteriores y cambiar al menos una cosa concreta; anotar aquí qué se cambió y si funcionó.
- Las bolas llevan su número (la blanca no) y se ve la **mesa completa** con sus seis troneras; se acerca la cámara solo para explicar el detalle.
- Voz **suave** y sin prisa: velocidad 0.93 al generarla, `tempo` 1.04 y brillo rebajado en `voz.wav`.
- Al final se invita a **seguir** la página y a **comentar** con una pregunta de verdad (nunca "comenta SÍ" ni "síguenos para ver la parte 2").
- La física del tiro debe ser correcta; todo en español. Textos y mesa subidos (`sube` 170) para no dejar espacio vacío arriba. Subtítulos arriba, debajo del título (`sub_y`), para no tapar la mesa.

## Qué está funcionando (medido el 30 dic 2026)
| Reel (Facebook) | Vistas | Dura | Tema |
|---|---|---|---|
| J.billiard | 11,3 M | 12 s | media bola tapada: tiro massé |
| CueRunner (animado) | 1,56 M | 74 s | dónde pegar en la banda: "haz una X" |
| CalBilliards | 820 mil | 16 s | tiro de banda sin fallar |
| 3D Billiards (animado) | 524 mil | 36 s | sistema para tiros de banda |

- Lo que más se ve es **cómo apuntar o salvar un tiro difícil**, no la historia del billar.
- Son los éxitos, no lo normal: en sus 10 reels más recientes (de 0 a 3 días de publicados), la mediana es 9.950 vistas (3D Billiards) y 1.098 (CueRunner). Sirven para comparar temas, no como promesa.
- En CueRunner, lo que más superó su mediana fue "quizá no eres tú, es tu taco" (16.000, 15 veces) y "la raya no está pintada" (4.200, 4 veces).

## Reglas de Meta que cuidamos
- Contenido propio; nada de clips ajenos ni música con derechos.
- Nada de "comenta SÍ", "etiqueta a un amigo" o "comparte": es cebo de interacción y no monetiza. Una pregunta sincera sí vale.
- No producción en serie: cada reel lleva idea, tiro y escena propios. Mejor pocos y buenos.
- No monetizan: imagen fija, pase de fotos, videos en bucle repetido, montajes de texto, encuestas de imagen.
- Sin apuestas, alcohol, armas ni groserías.
- La voz es realista y hecha con IA: activar siempre la etiqueta de IA.
- Reels de 10 s o más; las vistas de menos de 5 s no cuentan.

Fuentes: facebook.com/business/help/1348682518563619 (contenido), /1049081556813520 (programa), /169845596919485 (socios), transparency.meta.com (etiqueta de IA).

## Próximos temas
Hechos: 1 bola fantasma (publicado 30 dic 2026) · 2 tiro de banda, la X (publicado 31 dic 2026, facebook.com/reel/1489339903319804; `02_tiro_de_banda`, escena `billar2.html`) · 3 la blanca se va a la tronera (publicado 1 ene 2027, facebook.com/reel/1175154861981686; `03_la_blanca_se_va`, escena `billar3.html`) · 4 la bola tapada, truco del espejo (publicado 2 ene 2027, facebook.com/reel/1735948631300339, salió sin etiqueta de IA: la pone el dueño; `04_la_bola_tapada`, escena `billar4.html`)

**Qué se cambió en cada uno**
- Vistas medidas el 31 dic 2026, 8:20 a. m.: reel 1 = 980 en un día; reel 2 = 133 recién salido.
- Reel 3: por primera vez sale una **persona atacando** (pedido por el dueño del canal), dura menos (26,7 s en vez de 32) y tiene 3 partes en vez de 4. Pendiente: comparar sus vistas con las de los reels 1 y 2 a la misma edad.
- **Vistas medidas el 2 ene 2027, 12:10 a. m.:** reel 1 = 7.900 · reel 2 (la X) = **84.000** · reel 3 = 1.000 (17 horas). Lo que pega es enseñar **dónde apuntar con una línea o una figura**; por eso el reel 4 es el espejo.
- Reel 4: más corto (24,8 s), un objeto que se entiende sin sonido (el espejo) y "SÍGUENOS" también al meter la bola, no solo al final. Comparar vistas y seguidores.
- El jugador (`jugador()` y `ataque()` en `billar3.html`) se puede reutilizar: ataca, se lamenta y celebra.

**Monetización (revisado el 31 dic 2026):** página tipo Creador, en regla, recomendaciones activas, 142 seguidores; estado "aún no cumple los requisitos". El programa es por invitación y Meta no publica un mínimo de seguidores. Meta propia, no de Facebook: 500 seguidores.

Siguen (dar prioridad a trucos de puntería): 5. Tiro a dos bandas o sistema de los rombos · 6. ¿Las bolas de billar explotaban? (el mito)
