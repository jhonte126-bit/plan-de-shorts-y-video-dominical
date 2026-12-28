import json,os
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/videos/'
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
A='42_johnny'
v42={"numero":42,"slug":"nombre_johnny","juego":"Minecraft","emoji":"🪓","formato":"uno","archivo":"teylor_minecraft_nunca_2.mp4",
"serie":{"nombre":"NUNCA HAGAS ESTO EN MINECRAFT","n":2,"rotulo":"SUSCRÍBETE para el #3"},
"titulo":"Minecraft: nunca uses este nombre 🪓",
"descripcion":"En Minecraft, si le pones la etiqueta «Johnny» a un vindicador (el aldeano malo del hacha), deja de buscarte solo a ti y ataca a casi todas las criaturas: vacas, zombis, creepers… El nombre es un guiño a El resplandor, la película de terror de 1980 en la que un hombre rompe una puerta con un hacha y grita «¡Aquí está Johnny!». Y en la versión Java no tiene vuelta atrás: aunque uses otra etiqueta para cambiarle el nombre, sigue atacando. ¿Lo sabías? Sí o no 👇 Nunca hagas esto en Minecraft #2. #minecraft #shorts #gaming",
"etiquetas":["minecraft","johnny minecraft","vindicador minecraft","etiqueta minecraft","nunca hagas esto en minecraft","nombres secretos minecraft","datos de minecraft","curiosidades de minecraft","easter egg minecraft","minecraft java","minecraft español","teylor gamers"],
"comentario_fijado":"¿Lo sabías? Sí o no 👇🪓 El miércoles va el #3 👀",
"color":"#dc2626","musica":{"estilo":"chip","compases":14,"brillos":[]},
"resumen":"Un vindicador llamado «Johnny» en Minecraft ataca a casi todas las criaturas, no solo al jugador; el nombre viene de El resplandor (1980), y en la versión Java cambiarle el nombre con otra etiqueta no lo calma",
"fuentes":["https://minecraft.wiki/w/Vindicator","https://www.sportskeeda.com/minecraft/what-johnny-easter-egg-minecraft","https://bugs-legacy.mojang.com/browse/MC-108481","https://bugs-legacy.mojang.com/browse/MC-271514"],
"resaltar":["minecraft","nombre","etiqueta","johnny","vindicador","hacha","vacas","zombis","creepers","todo","resplandor","1980","puerta","grita","java","atrás","sigue","atacando"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.12,
"gancho":{"texto_pantalla":"No uses este nombre","resaltar":["nombre"],"promesa":"MIRA LO QUE HACE 👀","tam":118,"sonidos":[[0.0, "rugido", 0.5], [0.3, "madera", 0.25], [0.55, "globo", 0.3], [1.08, "salto", 0.5], [1.36, "bloque", 1.0], [1.38, "rayo", 0.45]],"secuencia":seq(A,'hook',False)},
"lineas":["Nunca uses este nombre en Minecraft.",
"Toma una etiqueta, escribe Johnny, y pónsela a un vindicador: el del hacha.",
"Ahora no te busca solo a ti. Ataca vacas, zombis, creepers, y casi todo lo que se mueve.",
"El nombre sale de El resplandor, una película de mil novecientos ochenta: un hombre rompe una puerta con un hacha y grita: ¡aquí está Johnny!",
"Y en la versión Java no hay vuelta atrás. Le cambias el nombre, y sigue atacando.",
"¿Lo sabías? El miércoles va el número tres. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿LO<br><b>SABÍAS?</b>","respuesta":"SÍ o NO 👇","tam":128,"motivo":"El miércoles va el #3 🔔","bucle":True,"sonidos":[[0.05, "rugido", 0.25], [0.3, "madera", 0.3], [1.72, "moneda", 0.9], [1.74, "globo", 0.5], [2.55, "aire", 0.4]],"secuencia":seq(A,'cierre',False)},
"secretos":[
{"titulo":"ESCRIBE JOHNNY","color":"#22c55e","imagen":"etiqueta","pildoras":[["En una etiqueta 🏷️","etiqueta"],["El del hacha 🪓","vindicador"]],"vis":[],"sonidos":[[0.02, "aire", 0.4], [0.8, "lapiz", 0.7], [0.92, "madera", 0.3], [1.04, "madera", 0.3], [1.16, "madera", 0.3], [1.28, "madera", 0.3], [1.4, "moneda", 0.5], [1.72, "bloque", 0.8], [2.14, "susto", 0.4], [2.9, "cascabel", 0.9]],"secuencia":seq(A,'etiqueta')},
{"titulo":"ATACA A TODOS","color":"#ef4444","imagen":"ataca","pildoras":[["Ya no busca solo a ti 😳","busca"]],"vis":[],"sonidos":[[0.1, "madera", 0.3], [0.95, "aire", 0.5], [2.02, "bloque", 0.8], [2.04, "resortera", 0.6], [2.44, "globo", 0.5], [2.74, "bloque", 0.8], [2.76, "resortera", 0.6], [3.16, "globo", 0.5], [3.4, "explosion", 0.7], [4.3, "apagon", 0.35], [5.0, "bloque", 0.8]],"secuencia":seq(A,'ataca')},
{"titulo":"¿POR QUÉ JOHNNY?","color":"#38bdf8","imagen":"puerta","pildoras":[["Una película de terror 🎬","película"]],"vis":[],"sonidos":[[0.05, "retro", 0.5], [0.9, "portal", 0.35], [2.66, "bloque", 0.9], [2.7, "susto", 0.4], [3.5, "aire", 0.6], [4.42, "madera", 1.0], [4.44, "bloque", 0.6], [4.9, "madera", 1.0], [4.92, "bloque", 0.6], [5.36, "madera", 1.0], [5.38, "bloque", 0.6], [5.82, "madera", 1.0], [5.84, "explosion", 0.35], [6.22, "susto", 0.5], [6.5, "idea", 0.5]],"secuencia":seq(A,'puerta')},
{"titulo":"SIN VUELTA ATRÁS","color":"#a855f7","imagen":"cambio","pildoras":[["En la versión Java ☕","Java"]],"vis":[],"sonidos":[[0.45, "retro", 0.6], [1.42, "fallo", 0.9], [2.02, "aire", 0.5], [2.32, "globo", 0.7], [2.45, "cajita", 0.5], [3.0, "rugido", 0.5], [3.1, "salto", 0.5], [3.56, "bloque", 0.9]],"secuencia":seq(A,'cambio')}]}
B='43_planta'
v43={"numero":43,"slug":"planta_brookhaven","juego":"Brookhaven","emoji":"☢️","formato":"uno","archivo":"teylor_brookhaven_misterio_2.mp4",
"serie":{"nombre":"MISTERIOS DE BROOKHAVEN","n":2,"rotulo":"SUSCRÍBETE para el #3"},
"titulo":"Brookhaven: así explota la planta nuclear ☢️",
"descripcion":"En Brookhaven (Roblox) la planta nuclear puede explotar. Son cuatro pasos, en el orden que quieras: una bomba en el generador, una bomba en cada turbina, bajar la palanca de la sala de desechos y cerrar todas las válvulas de la torre de enfriamiento hasta que queden en rojo. Suena la alarma, se abre el reactor y adentro hay un cristal verde: si lo tocas, explota. En el núcleo roto aparece el logo de la Agencia, y los jugadores todavía no le encuentran un uso al cristal. ¿Para qué crees que es? 👇 Misterios de Brookhaven #2. #roblox #brookhaven #shorts",
"etiquetas":["brookhaven","roblox","brookhaven rp","secretos de brookhaven","misterios de brookhaven","planta nuclear brookhaven","cristal verde brookhaven","como explotar la planta brookhaven","agencia brookhaven","secretos de roblox","roblox español","teylor gamers"],
"comentario_fijado":"¿Para qué crees que sirve el cristal verde? 👇☢️ Los 4 pasos van en el orden que quieras. El jueves va el misterio #3.",
"color":"#16a34a","musica":{"estilo":"espacial","compases":14,"brillos":[]},
"resumen":"La planta nuclear de Brookhaven explota con cuatro pasos (bomba en el generador, bomba en cada turbina, palanca de desechos y válvulas en rojo); el reactor suelta un cristal verde al que los jugadores no le encuentran uso y en el núcleo roto aparece el logo de la Agencia",
"fuentes":["https://brookhaven.fandom.com/wiki/Power_Plant","https://solve.bhmystery.com/lore/quests/meltdown/","https://deltiasgaming.com/brookhaven-rp-green-crystal-guide-roblox/","https://games.gg/brookhaven-rp/guides/brookhaven-rp-secrets-easter-eggs/"],
"resaltar":["brookhaven","explotar","planta","nuclear","cuatro","uno","dos","tres","bomba","generador","turbina","palanca","válvulas","rojo","alarma","reactor","cristal","verde","explota","logo","agencia"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.18,
"gancho":{"texto_pantalla":"La planta puede explotar","resaltar":["explotar"],"promesa":"SON 4 PASOS 👀","tam":112,"sonidos":[[0.0, "ascensor", 0.35], [0.56, "bloque", 0.8], [0.9, "explosion", 1.0], [0.92, "meteoro", 0.5], [1.5, "aire", 0.5]],"secuencia":seq(B,'hook',False)},
"lineas":["En Brookhaven puedes explotar la planta nuclear.",
"Son cuatro pasos. Uno: pon una bomba en el generador. Dos: otra en cada turbina.",
"Tres: baja la palanca de los desechos. Cuatro: sube a la torre y cierra las válvulas, hasta que queden en rojo.",
"Suena la alarma y el reactor se abre. Adentro hay un cristal verde. Si lo tocas, todo explota.",
"¿Lo raro? En el núcleo roto aparece el logo de la Agencia, y los jugadores todavía no saben para qué sirve el cristal.",
"¿Para qué crees que es? El jueves va el número tres. Sígueme."],
"pausas":{"entre_lineas":0.16,"dentro":0.1,"inicio":0.04},
"cierre":{"pregunta":"¿PARA QUÉ<br><b>SIRVE?</b>","respuesta":"Comenta tu teoría 👇","tam":118,"motivo":"El jueves va el #3 🔔","bucle":True,"sonidos":[[0.1, "globo", 0.4], [0.22, "globo", 0.4], [0.34, "globo", 0.4], [2.02, "moneda", 0.9], [2.7, "bloque", 0.6]],"secuencia":seq(B,'cierre',False)},
"secretos":[
{"titulo":"PASOS 1 Y 2","color":"#fb923c","imagen":"bombas","pildoras":[["Generador 💣","generador"],["Dos turbinas 💣💣","turbina"]],"vis":[],"sonidos":[[0.1, "motor", 0.4], [0.95, "globo", 0.5], [1.16, "aire", 0.4], [1.5, "bloque", 0.8], [1.54, "telefono", 0.35], [2.25, "aire", 0.6], [2.44, "globo", 0.5], [3.0, "bloque", 0.8], [3.52, "bloque", 0.8], [3.56, "telefono", 0.35]],"secuencia":seq(B,'bombas')},
{"titulo":"PASOS 3 Y 4","color":"#ef4444","imagen":"valvulas","pildoras":[["Sala de desechos ☣️","desechos"],["Torre de enfriamiento 💨","torre"]],"vis":[],"sonidos":[[0.03, "globo", 0.5], [0.5, "salto", 0.5], [1.26, "madera", 0.9], [1.28, "fallo", 0.5], [1.95, "ascensor", 0.6], [3.5, "bloque", 0.5], [3.52, "estira", 0.35], [3.84, "bloque", 0.5], [4.2, "bloque", 0.5], [4.22, "estira", 0.35], [4.52, "bloque", 0.5], [4.92, "bloque", 0.8], [4.95, "niega", 0.6]],"secuencia":seq(B,'valvulas')},
{"titulo":"NO LO TOQUES","color":"#22c55e","imagen":"reactor","pildoras":[["Se abre solo 🚨","reactor"]],"vis":[],"sonidos":[[0.38, "fallo", 0.6], [0.75, "fallo", 0.5], [1.1, "motor", 0.6], [1.6, "portal", 0.5], [2.6, "cascabel", 0.8], [3.62, "rayo", 0.6], [4.06, "explosion", 1.0], [4.08, "meteoro", 0.4]],"secuencia":seq(B,'reactor')},
{"titulo":"NADIE LO SABE","color":"#a855f7","imagen":"nucleo","pildoras":[["Otra vez la Agencia 👁️","logo"]],"vis":[],"sonidos":[[0.1, "madera", 0.3], [1.64, "rayo", 0.5], [1.7, "idea", 0.6], [3.0, "globo", 0.4], [3.24, "globo", 0.4], [4.3, "portal", 0.5], [4.34, "cascabel", 0.8]],"secuencia":seq(B,'nucleo')}]}
for car,v in ((A,v42),(B,v43)):
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);print(car,len(v['titulo']))
