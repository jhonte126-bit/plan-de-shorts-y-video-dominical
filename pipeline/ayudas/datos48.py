# Datos de los Shorts #48 (la tumba de la Agencia, MISTERIOS DE BROOKHAVEN #3) y #49 (fuegos artificiales de creeper, TRUCOS DE MINECRAFT #1).
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/videos/'
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
# Sonidos de cada escena: [segundo dentro de la escena, nombre, volumen]
SON={"48_tumba": {"hook": [[0, "susto", 0.35], [0.14, "bloque", 0.4], [0.46, "bloque", 0.45], [0.8, "madera", 0.7], [0.86, "aire", 0.6], [1.4, "explosion", 0.35], [1.62, "zumba2", 0.3]],
 "lapida": [[0.02, "sello", 0.4], [0.2, "sello", 0.42], [0.38, "sello", 0.5], [0.72, "moneda", 0.4], [1.2, "aire", 0.45], [1.98, "portal", 0.35], [2.55, "lapiz", 0.35], [2.9, "lapiz", 0.35], [3.36, "aire", 0.6], [3.4, "globo", 0.4]],
 "ataud": [[0.3, "madera", 0.4], [1.02, "madera", 0.65], [1.06, "aire", 0.6], [1.66, "madera", 0.8], [1.68, "explosion", 0.4], [2.02, "bloque", 0.5], [3.23, "sello", 0.9]],
 "luz": [[0.27, "madera", 0.55], [0.84, "susto", 0.9], [0.86, "apagon", 0.6], [1.93, "ascensor", 0.5], [4.56, "zumbido", 0.5], [4.58, "moneda", 0.3], [5.15, "retro", 0.5], [5.74, "lapiz", 0.3], [6.0, "lapiz", 0.3], [6.3, "lapiz", 0.3], [6.6, "susto", 0.4]],
 "bestia": [[0.15, "susto", 0.45], [0.58, "idea", 0.5], [1.74, "aire", 0.4], [2.84, "papel", 0.5], [2.92, "vapor", 0.45]],
 "cierre": [[0.02, "globo", 0.3], [0.71, "madera", 0.45], [1.13, "niega", 0.35], [1.42, "cristal", 0.45], [2.57, "moneda", 0.65], [3.02, "aire", 0.35], [3.36, "salto", 0.4]]},
"49_fuegos": {"hook": [[0, "cohete", 0.55], [0.62, "explosion", 0.85], [0.8, "fuego", 0.45], [1.02, "campanitas", 0.35]],
 "estrella": [[0.2, "globo", 0.35], [0.82, "bloque", 0.5], [0.94, "burbujas", 0.35], [1.54, "bloque", 0.5], [1.92, "susto", 0.35], [2.72, "bloque", 0.6], [3.16, "portal", 0.55], [3.6, "cristal", 0.85], [3.62, "moneda", 0.5]],
 "cohete": [[0.6, "campanitas", 0.35], [1.02, "aire", 0.3], [1.24, "bloque", 0.4], [1.3, "papel", 0.6], [1.66, "papel", 0.5], [2.06, "globo", 0.35], [2.42, "papel", 0.35], [2.8, "portal", 0.5], [3.24, "moneda", 0.6], [3.28, "fuego", 0.6]],
 "cielo": [[0.1, "cohete", 0.6], [1.24, "explosion", 0.85], [1.42, "fuego", 0.45], [1.72, "campanitas", 0.35], [2.66, "idea", 0.5], [3.08, "bloque", 0.4], [4.3, "bloque", 0.6], [4.46, "cohete", 0.3], [4.8, "explosion", 0.5], [5.03, "bloque", 0.6], [5.53, "explosion", 0.5], [6.0, "bloque", 0.6], [6.5, "explosion", 0.5], [6.62, "campanitas", 0.4], [7.06, "portal", 0.4], [7.38, "explosion", 0.9], [7.42, "cristal", 0.5]],
 "vuelo": [[0, "aire", 0.4], [0.1, "fuego", 0.4], [0.6, "fallo", 0.55], [0.62, "sello", 0.6], [1.56, "aire", 0.4], [1.76, "moneda", 0.55]],
 "cierre": [[0.02, "explosion", 0.55], [0.3, "explosion", 0.4], [0.62, "explosion", 0.45], [0.8, "fuego", 0.35], [1.05, "explosion", 0.42], [1.35, "explosion", 0.4], [1.99, "explosion", 0.8], [2.02, "campanitas", 0.5], [2.12, "aplauso", 0.4], [3.05, "cohete", 0.5]]}}
A='48_tumba'
v48={"numero":48,"slug":"brookhaven_tumba_agencia","juego":"Brookhaven","emoji":"⚰️","formato":"uno","archivo":"teylor_brookhaven_misterio_3.mp4",
"serie":{"nombre":"MISTERIOS DE BROOKHAVEN","n":3,"rotulo":"SUSCRÍBETE para el #4"},
"titulo":"Brookhaven: no te pares en esta tumba ⚰️",
"descripcion":"En el cementerio de Brookhaven, detrás del hospital, hay una tumba en la que te hundes: es la tercera desde la izquierda y su lápida dice «te dije que estaba enfermo». Abajo hay un ataúd marcado como propiedad de la Agencia. Si lo tocas suena algo horrible y, según los jugadores que investigan estos misterios, en el búnker secreto se enciende una luz con el mensaje «despierta a la bestia». Ninguna misión la usa todavía. ¿Y los creadores? En su página oficial dicen que nadie en Brookhaven te va a decir qué es la Agencia. ¿Tú lo tocarías? Sí o no 👇 Misterios de Brookhaven #3. #brookhaven #roblox #shorts",
"etiquetas":["brookhaven","roblox","brookhaven rp","secretos de brookhaven","misterios de brookhaven","la agencia brookhaven","cementerio brookhaven","tumba brookhaven","roblox español","curiosidades de roblox","bunker brookhaven","teylor gamers"],
"comentario_fijado":"¿Tú tocarías el ataúd? Sí o no 👇⚰️ El lunes va el #4 de Misterios de Brookhaven 👀",
"color":"#8b5cf6","musica":{"estilo":"espacial","compases":16,"brillos":[2.3,9.03,14.75,24.27],"suave":[[10.9,12.0]]},
"resumen":"En el cementerio de Brookhaven (detrás del hospital) la tercera tumba desde la izquierda, con la lápida «I TOLD YOU I WAS SICK», se puede atravesar: abajo hay un ataúd marcado como propiedad de la Agencia; si lo tocas suena algo horrible y, según los jugadores, en el búnker se enciende la luz A23 con el mensaje «Awaken the beast» (despierta a la bestia), que ninguna misión usa; los creadores dicen que nadie en Brookhaven te dirá qué es la Agencia",
"fuentes":["https://www.brookhavenrp.com/guides/secrets","https://brookhaven.fandom.com/wiki/Secrets_and_Easter_Eggs","https://ign.com/wikis/brookhaven-rp/All_Secret_Places_and_Rooms","https://solve.bhmystery.com/casebook/light_panel/","https://brook-haven.wiki/games/brookhaven-rp/map/cemetery-location","https://gulfjulu.weebly.com/blog/brookhaven-secrets"],
"resaltar":["tumba","tercera","enfermo","hundes","ataúd","agencia","horrible","búnker","luz","bestia","nadie","creadores","tocarías","lunes","cuatro"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.12,
"gancho":{"texto_pantalla":"No te pares aquí","resaltar":["No"],"promesa":"¿QUÉ HAY ABAJO? 😨","tam":124,"sonidos":SON[A]["hook"],"secuencia":seq(A,'hook',False)},
"lineas":["No te pares en esta tumba de Brookhaven.",
"Es la tercera desde la izquierda. La lápida dice: te dije que estaba enfermo.",
"Das un paso y te hundes. Abajo hay un ataúd con una marca: propiedad de la Agencia.",
"Si lo tocas, suena algo horrible. Y según los jugadores, en el búnker secreto se enciende una luz con un mensaje: despierta a la bestia.",
"¿Cuál bestia? Todavía nadie lo sabe. Y los creadores avisan: nadie te va a decir qué es la Agencia.",
"¿Tú lo tocarías? Sí o no. El lunes va el número cuatro. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿TÚ LO<br><b>TOCARÍAS?</b>","respuesta":"SÍ o NO 👇","tam":118,"motivo":"El lunes va el #4 🔔","bucle":True,"sonidos":SON[A]["cierre"],"secuencia":seq(A,'cierre',False)},
"secretos":[
{"titulo":"LA TERCERA TUMBA","color":"#64748b","imagen":"lapida","pildoras":[["Detrás del hospital 🏥","tercera"]],"vis":[],"sonidos":SON[A]["lapida"],"secuencia":seq(A,'lapida')},
{"titulo":"TE HUNDES","color":"#8b5cf6","imagen":"ataud","pildoras":[["De la Agencia ⚠️","agencia"]],"vis":[],"sonidos":SON[A]["ataud"],"secuencia":seq(A,'ataud')},
{"titulo":"SI LO TOCAS","color":"#ef4444","imagen":"luz","pildoras":[["Suena horrible 🔊","horrible"],["Se enciende la A23 🔴","luz"]],"vis":[],"sonidos":SON[A]["luz"],"secuencia":seq(A,'luz')},
{"titulo":"¿CUÁL BESTIA?","color":"#22c55e","imagen":"bestia","pildoras":[["Nadie lo sabe 🤫","nadie"]],"vis":[],"sonidos":SON[A]["bestia"],"secuencia":seq(A,'bestia')}]}
B='49_fuegos'
v49={"numero":49,"slug":"minecraft_fuegos_creeper","juego":"Minecraft","emoji":"🎆","formato":"uno","archivo":"teylor_minecraft_truco_1.mp4",
"serie":{"nombre":"TRUCOS DE MINECRAFT","n":1,"rotulo":"SUSCRÍBETE para el sábado"},
"titulo":"Minecraft: fuegos artificiales de creeper 🎆",
"descripcion":"Para Año Nuevo: en Minecraft puedes lanzar un fuego artificial que dibuja la cara de un creeper en el cielo. Junta pólvora, un tinte verde y la cabeza de una criatura y te sale una estrella de fuegos artificiales. Une esa estrella con papel y más pólvora y ya tienes el cohete. Lo raro es que no importa de quién sea la cabeza: zombi, esqueleto o dragón, siempre sale la cara del creeper. Pero ojo: nunca vueles con élitros usando ese cohete. El sábado te cuento qué pasa. ¿Lo sabías? Sí o no 👇 Trucos de Minecraft #1. #minecraft #shorts #añonuevo",
"etiquetas":["minecraft","fuegos artificiales minecraft","creeper","cohete minecraft","estrella de fuegos artificiales","trucos de minecraft","año nuevo minecraft","como hacer fuegos artificiales en minecraft","curiosidades de minecraft","minecraft español","elitros minecraft","teylor gamers"],
"comentario_fijado":"¿Lo sabías? Sí o no 👇🎆 El sábado te cuento por qué nunca debes volar con ese cohete 👀 ¡Feliz Año Nuevo!",
"color":"#22c55e","musica":{"estilo":"chip","compases":15,"brillos":[0.62,5.8,9.79,11.59,17.75,23.21]},
"resumen":"En Minecraft, una estrella de fuegos artificiales hecha con pólvora, tinte y cualquier cabeza (zombi, esqueleto, dragón, jugador…) siempre explota con la forma de la cara del creeper; la estrella se une con papel y pólvora para hacer el cohete",
"fuentes":["https://minecraft.wiki/w/Firework_Star","https://minecraft.wiki/w/Firework_Rocket","https://sportskeeda.com/minecraft/all-firework-patterns-minecraft-craft","https://blog.curseforge.com/how-to-make-fireworks-in-minecraft/"],
"resaltar":["fuego","creeper","pólvora","verde","cabeza","estrella","papel","cohete","cielo","cara","zombi","esqueleto","dragón","siempre","nunca","sábado","feliz","año","nuevo"],
"retro":False,"imagenes":{},"correcciones":{"zombie":"zombi"},"tempo":1.12,
"gancho":{"texto_pantalla":"Dibuja un creeper","resaltar":["creeper"],"promesa":"HAZLO ESTA NOCHE 🎆","tam":120,"sonidos":SON[B]["hook"],"secuencia":seq(B,'hook',False)},
"lineas":["Este fuego artificial dibuja un creeper.",
"Junta pólvora, un tinte verde y la cabeza de una criatura. Te sale una estrella.",
"Ahora une esa estrella con papel y más pólvora, y tienes el cohete.",
"Lo lanzas, y en el cielo aparece la cara del creeper. ¿Lo raro? No importa si la cabeza es de zombi, de esqueleto o de dragón: siempre sale él.",
"Pero nunca vueles con ese cohete. El sábado te cuento qué pasa.",
"¿Lo sabías? Sí o no. Sígueme, y feliz Año Nuevo."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿LO<br><b>SABÍAS?</b>","respuesta":"SÍ o NO 👇","tam":132,"motivo":"¡Feliz Año Nuevo! 🎉","bucle":True,"sonidos":SON[B]["cierre"],"secuencia":seq(B,'cierre',False)},
"secretos":[
{"titulo":"LA ESTRELLA","color":"#22c55e","imagen":"estrella","pildoras":[["Con una cabeza 💀","cabeza"]],"vis":[],"sonidos":SON[B]["estrella"],"secuencia":seq(B,'estrella')},
{"titulo":"EL COHETE","color":"#ef4444","imagen":"cohete","pildoras":[["Estrella + papel 🚀","papel"]],"vis":[],"sonidos":SON[B]["cohete"],"secuencia":seq(B,'cohete')},
{"titulo":"SIEMPRE ES ÉL","color":"#a855f7","imagen":"cielo","pildoras":[["Con cualquier cabeza 🤯","importa"]],"vis":[],"sonidos":SON[B]["cielo"],"secuencia":seq(B,'cielo')},
{"titulo":"PERO CUIDADO","color":"#f97316","imagen":"vuelo","pildoras":[["Nunca vueles con él ⚠️","nunca"]],"vis":[],"sonidos":SON[B]["vuelo"],"secuencia":seq(B,'vuelo')}]}
for car,v in ((A,v48),(B,v49)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']))
