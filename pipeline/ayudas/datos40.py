import json,os,sys
import os
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/videos/'
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
A='40_loro'
v40={"numero":40,"slug":"loro_galleta","juego":"Minecraft","emoji":"🦜","formato":"uno","archivo":"teylor_minecraft_nunca_1.mp4",
"serie":{"nombre":"NUNCA HAGAS ESTO EN MINECRAFT","n":1,"rotulo":"SUSCRÍBETE para el #2"},
"titulo":"Minecraft: nunca le des esto a un loro 🦜",
"descripcion":"En Minecraft los loros se domestican con semillas, pero si les das una galleta se mueren. En las versiones de prueba de 2017 era al revés: la galleta servía para domesticarlos. Alguien avisó en Reddit que el chocolate es tóxico para los loros de verdad, el mensaje pasó de 37.000 votos y Mojang lo cambió antes de sacar la versión 1.12. ¿Lo sabías? Sí o no 👇 Nunca hagas esto en Minecraft #1. #minecraft #shorts #gaming",
"etiquetas":["minecraft","loro minecraft","loros minecraft","galleta loro minecraft","nunca hagas esto en minecraft","datos de minecraft","curiosidades de minecraft","como domesticar un loro en minecraft","minecraft 1.12","minecraft español","teylor gamers"],
"comentario_fijado":"¿Lo sabías? Sí o no 👇🦜 El lunes va el #2 👀",
"color":"#16a34a","musica":{"estilo":"chip","compases":14,"brillos":[]},
"resumen":"Darle una galleta a un loro en Minecraft lo mata; en las versiones de prueba de la 1.12 (2017) la galleta servía para domesticarlo, hasta que un mensaje de Reddit con más de 37.000 votos avisó que el chocolate es tóxico para los loros reales y Mojang lo cambió",
"fuentes":["https://minecraft.wiki/w/Parrot","https://www.neowin.net/news/minecraft-takes-away-cookies-from-parrots-following-an-outcry-on-reddit/","https://www.wuot.org/2017-05-20/dont-feed-parrots-chocolate-despite-what-happens-in-minecraft"],
"resaltar":["minecraft","semillas","amigo","galleta","muere","revés","domesticarlo","reddit","chocolate","envenena","verdad","votos","mojang","días","veneno"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.1,
"gancho":{"texto_pantalla":"No le des galletas","resaltar":["galletas"],"promesa":"MIRA LO QUE LE PASA 👀","tam":118,"sonidos":[[0.0,"cascabel",0.5],[1.16,"bloque",1.0],[1.18,"niega",0.8]],"secuencia":seq(A,'hook',False)},
"lineas":["Nunca le des una galleta a este loro.",
"En Minecraft, con semillas un loro se vuelve tu amigo. Con una galleta, se muere.",
"Lo raro es que al principio era al revés: la galleta servía para domesticarlo.",
"Hasta que alguien avisó en Reddit: el chocolate envenena a los loros de verdad, y muchos niños lo iban a copiar.",
"El aviso pasó de treinta y siete mil votos, y Mojang lo cambió en días. Ahora la galleta es veneno.",
"¿Lo sabías? El lunes va el número dos. Sígueme."],
"pausas":{"entre_lineas":0.2,"dentro":0.13,"inicio":0.04},
"cierre":{"pregunta":"¿LO<br><b>SABÍAS?</b>","respuesta":"SÍ o NO 👇","tam":128,"motivo":"El lunes va el #2 🔔","bucle":True,"sonidos":[[0.1,"salto",0.4],[0.95,"globo",0.6],[1.75,"moneda",0.8],[2.25,"cascabel",0.9]],"secuencia":seq(A,'cierre',False)},
"secretos":[
{"titulo":"SEMILLA O GALLETA","color":"#22c55e","imagen":"semillas","pildoras":[["Con semillas ❤️","semillas"],["Con una galleta 💀","Con una"]],"vis":[],"sonidos":[[0.1,"aire",0.4],[1.05,"bloque",0.4],[1.28,"bloque",0.4],[1.51,"bloque",0.4],[1.95,"cascabel",0.8],[2.4,"globo",0.4],[3.02,"aire",0.5],[3.42,"madera",0.7],[3.6,"estira",0.5],[4.0,"explosion",0.45],[4.02,"globo",0.8]],"secuencia":seq(A,'semillas')},
{"titulo":"ERA AL REVÉS","color":"#facc15","imagen":"reves","pildoras":[["Versión de prueba, 2017 🧪","principio"]],"vis":[{"tipo":"insignia","palabra":"domesticarlo","texto":"🍪 = ❤️"}],"sonidos":[[0.0,"retro",0.9],[0.65,"retro",0.6],[1.34,"globo",0.5],[2.42,"madera",0.7],[2.98,"cascabel",0.9],[3.0,"idea",0.6]],"secuencia":seq(A,'reves')},
{"titulo":"EL AVISO","color":"#fb923c","imagen":"aviso","pildoras":[["Lo avisó un jugador 📢","alguien"]],"vis":[{"tipo":"insignia","palabra":"chocolate","texto":"🍫 ES TÓXICO"}],"sonidos":[[0.05,"telefono",0.7],[1.02,"idea",0.5],[1.6,"bloque",0.9],[2.04,"niega",0.7],[3.56,"salto",0.5],[3.66,"salto",0.5],[3.76,"salto",0.5],[4.78,"bloque",1.0],[4.8,"niega",0.6]],"secuencia":seq(A,'aviso')},
{"titulo":"LO CAMBIARON","color":"#a855f7","imagen":"votos","pildoras":[["Cambió en la 1.12 🔧","cambió"]],"vis":[{"tipo":"contador","palabra":"37.000","desde":0,"hasta":37000,"despues":" VOTOS","dur":1.1,"ancho":720}],"sonidos":[[0.85,"moneda",0.4],[1.9,"moneda",0.7],[2.16,"motor",0.5],[2.84,"explosion",0.6],[2.86,"bloque",1.0],[3.62,"aire",0.5],[4.47,"globo",0.7],[4.5,"niega",0.5]],"clics":[0.9,1.0,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8],"secuencia":seq(A,'votos')}]}
B='41_arbol'
v41={"numero":41,"slug":"arbol_brookhaven","juego":"Brookhaven","emoji":"🌳","formato":"uno","archivo":"teylor_brookhaven_misterio_1.mp4",
"serie":{"nombre":"MISTERIOS DE BROOKHAVEN","n":1,"rotulo":"SUSCRÍBETE para el #2"},
"titulo":"Brookhaven: este árbol esconde un código 🌳",
"descripcion":"En el campamento de Brookhaven (Roblox) hay un árbol raro que apareció en julio de 2026. Si cuentas sus partes sale 4359: cuatro ramas, tres átomos, cinco raíces y nueve rocas. Ese código se escribe en la sala secreta de la Agencia, debajo de la planta nuclear (se entra con la tarjeta azul). No regala premios: enciende las pantallas y queda esperando otra clave, que los jugadores todavía no encuentran. ¿Qué crees que fabrican ahí? 👇 Misterios de Brookhaven #1. #roblox #brookhaven #shorts",
"etiquetas":["brookhaven","roblox","brookhaven rp","secretos de brookhaven","misterios de brookhaven","agencia brookhaven","codigo 4359 brookhaven","arbol brookhaven","planta nuclear brookhaven","secretos de roblox","roblox español","teylor gamers"],
"comentario_fijado":"¿Qué crees que fabrican ahí abajo? 👇🌳 El código es 4359 y necesitas la tarjeta azul para entrar. El lunes va el misterio #2.",
"color":"#7c3aed","musica":{"estilo":"espacial","compases":14,"brillos":[]},
"resumen":"En el campamento de Brookhaven hay un árbol cuyas partes (4 ramas, 3 átomos, 5 raíces, 9 rocas) forman el código 4359, que enciende las pantallas de la sala de la Agencia bajo la planta nuclear y las deja esperando otra clave",
"fuentes":["https://solve.bhmystery.com/lore/quests/a28_boot_sequence/","https://www.youtube.com/watch?v=JHQM2CJx5f4"],
"resaltar":["brookhaven","árbol","código","campamento","cuatro","tres","cinco","nueve","secreta","planta","nuclear","sistema","producción","pausa","clave","jugadores"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.14,
"gancho":{"texto_pantalla":"Este árbol es un código","resaltar":["código"],"promesa":"CUENTA SUS PARTES 👀","tam":118,"sonidos":[[0.02,"portal",0.5],[1.49,"idea",0.8],[1.5,"globo",0.5]],"secuencia":seq(B,'hook',False)},
"lineas":["Este árbol de Brookhaven esconde un código.",
"Está en el campamento. Cuenta sus partes: cuatro ramas, tres átomos, cinco raíces, nueve rocas.",
"Ahora baja a la sala secreta, debajo de la planta nuclear, y escribe: cuatro, tres, cinco, nueve.",
"Las pantallas se encienden: sistema en línea, producción en pausa, esperando la siguiente clave.",
"¿Producción de qué? No lo dice. Y los jugadores todavía no encuentran la clave que sigue.",
"¿Qué crees que es? El lunes va el número dos. Sígueme."],
"pausas":{"entre_lineas":0.18,"dentro":0.12,"inicio":0.04},
"cierre":{"pregunta":"¿QUÉ CREES<br><b>QUE ES?</b>","respuesta":"Comenta tu teoría 👇","tam":112,"motivo":"El lunes va el #2 🔔","bucle":True,"sonidos":[[0.05,"globo",0.4],[0.2,"globo",0.4],[0.35,"globo",0.4],[1.5,"moneda",0.8],[1.52,"globo",0.6]],"secuencia":seq(B,'cierre',False)},
"secretos":[
{"titulo":"CUENTA SUS PARTES","color":"#22c55e","imagen":"partes","pildoras":[["En el campamento 🏕️","campamento"]],"vis":[],"sonidos":[[0.1,"aire",0.5],[2.0,"globo",0.35],[2.15,"globo",0.35],[2.3,"globo",0.35],[2.45,"globo",0.35],[2.72,"moneda",0.6],[2.94,"idea",0.3],[3.11,"idea",0.3],[3.28,"idea",0.3],[3.6,"moneda",0.6],[3.84,"madera",0.35],[3.97,"madera",0.35],[4.1,"madera",0.35],[4.23,"madera",0.35],[4.36,"madera",0.35],[4.56,"moneda",0.6],[4.86,"bloque",0.35],[4.93,"bloque",0.35],[5.0,"bloque",0.35],[5.07,"bloque",0.35],[5.14,"bloque",0.35],[5.21,"bloque",0.35],[5.28,"bloque",0.35],[5.35,"bloque",0.35],[5.42,"bloque",0.35],[5.52,"moneda",0.9]],"secuencia":seq(B,'partes')},
{"titulo":"ESCRIBE EL CÓDIGO","color":"#38bdf8","imagen":"teclado","pildoras":[["Lleva la tarjeta azul 🟦","sala"]],"vis":[],"sonidos":[[0.42,"ascensor",0.8],[2.2,"bloque",0.5],[2.86,"aire",0.5],[3.55,"idea",0.2],[3.55,"bloque",0.7],[4.07,"bloque",0.7],[4.72,"bloque",0.7],[5.38,"bloque",0.8],[5.43,"moneda",0.9]],"secuencia":seq(B,'teclado')},
{"titulo":"SE ENCIENDE","color":"#4ade80","imagen":"pantallas","pildoras":[["¡Funciona! ⚡","encienden"]],"vis":[],"sonidos":[[0.62,"rayo",0.5],[1.22,"idea",0.7],[2.12,"apagon",0.4],[2.14,"globo",0.4],[3.22,"telefono",0.6]],"secuencia":seq(B,'pantallas')},
{"titulo":"NADIE LO SABE","color":"#f43f5e","imagen":"fabrica","pildoras":[["Falta otra clave 🔑","encuentran"]],"vis":[],"sonidos":[[0.02,"bloque",1.0],[0.62,"bloque",1.0],[1.18,"rugido",0.35],[2.5,"fallo",0.7],[3.02,"fallo",0.7],[3.46,"fallo",0.8]],"clics":[1.6,1.7,1.8,1.9,2.0,2.1,2.2,2.3,2.4],"secuencia":seq(B,'fabrica')}]}
for car,v in ((A,v40),(B,v41)):
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);print(car,len(v['titulo']))
