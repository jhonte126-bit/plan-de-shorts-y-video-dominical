# Datos de los Shorts #44 (la gata Jellie) y #45 (el ajolote): serie ANIMALES DE MINECRAFT.
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/videos/'
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
A='44_gata'
v44={"numero":44,"slug":"gata_jellie","juego":"Minecraft","emoji":"🐱","formato":"uno","archivo":"teylor_minecraft_animales_1.mp4",
"serie":{"nombre":"ANIMALES DE MINECRAFT","n":1,"rotulo":"SUSCRÍBETE para el #2"},
"titulo":"Minecraft: esta gata existió de verdad 🐱",
"descripcion":"En Minecraft hay una gata gris con blanco que existió de verdad. Se llamaba Jellie y era la mascota del youtuber GoodTimesWithScar. En 2018 Mojang hizo un concurso para meter al juego el gato de un jugador, la comunidad votó y ganó ella. Guinness la registró como la primera mascota real añadida oficialmente a Minecraft. Jellie murió el 4 de enero de 2024, a los 17 años, pero sigue apareciendo en las aldeas: búscala gris con blanco y de ojos verdes, acércate despacio con bacalao o salmón crudo y se queda contigo. ¿Ya la tenías? Sí o no 👇 Animales de Minecraft #1. #minecraft #shorts #gatos",
"etiquetas":["minecraft","jellie minecraft","gato jellie","gata de minecraft","gatos de minecraft","goodtimeswithscar","animales de minecraft","datos de minecraft","curiosidades de minecraft","minecraft español","mascotas minecraft","teylor gamers"],
"comentario_fijado":"¿Ya tenías a Jellie en tu mundo? Sí o no 👇🐱 El #2 es un animal que casi no existe 👀",
"color":"#0891b2","musica":{"estilo":"espacial","compases":14,"brillos":[10.95,12.7],"suave":[[10.6,13.8]]},
"resumen":"Jellie, la gata gris con blanco de Minecraft, era la mascota real del youtuber GoodTimesWithScar: ganó el concurso de 2018, Guinness la registró como primera mascota real añadida al juego y murió en enero de 2024 a los 17 años",
"fuentes":["https://www.guinnessworldrecords.com/world-records/561896-first-real-life-pet-officially-added-to-minecraft","https://minecraft.wiki/w/Cat","https://sportskeeda.com/minecraft/popular-minecraft-cat-jellie-passed-away-fans-send-heartfelt-condolences","https://feedback.minecraft.net/hc/en-us/community/posts/22938105724685-Add-Queen-Jellie-Lives-On-Minecraft-Splash-Text-to-Honor-Jellie-the-Cat"],
"resaltar":["gata","existió","verdad","jellie","mascota","youtuber","concurso","votado","ganó","récord","guinness","murió","17","sigue","aldeas","gris","verdes","pescado","contigo","dos"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.12,
"gancho":{"texto_pantalla":"Esta gata existió de verdad","resaltar":["existió"],"promesa":"Y SIGUE EN TU ALDEA 👀","tam":112,"sonidos":[[0.0, "maullido", 0.55], [0.88, "portal", 0.35], [1.04, "globo", 0.6], [1.08, "campanitas", 0.4], [1.56, "miau2", 0.45]],"secuencia":seq(A,'hook',False)},
"lineas":["Esta gata de Minecraft existió de verdad.",
"Se llamaba Jellie, y era la mascota de un youtuber al que le dicen Scar.",
"En dos mil dieciocho hubo un concurso: el gato más votado entraba al juego. Ganó ella, y hasta tiene un récord Guinness.",
"Jellie murió en enero de dos mil veinticuatro, con diecisiete años.",
"Pero sigue en las aldeas. Búscala: gris con blanco, y ojos verdes. Dale pescado crudo, y se queda contigo.",
"¿Ya la tenías? Sí o no. El número dos es un animal que casi no existe. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿YA LA<br><b>TENÍAS?</b>","respuesta":"SÍ o NO 👇","tam":128,"motivo":"El #2 casi no existe 🔔","bucle":True,"sonidos":[[0.27, "miau2", 0.4], [1.3, "agua", 0.5], [1.5, "burbujas", 0.5], [2.4, "burbujas", 0.4], [2.9, "rayo", 0.45], [3.9, "aire", 0.4]],"secuencia":seq(A,'cierre',False)},
"secretos":[
{"titulo":"SE LLAMABA JELLIE","color":"#f59e0b","imagen":"casa","pildoras":[["Mascota de un youtuber 🎬","mascota"]],"vis":[],"sonidos":[[0.02, "aire", 0.35], [0.42, "bloque", 0.5], [0.47, "idea", 0.4], [1.02, "aire", 0.4], [1.68, "globo", 0.5], [1.95, "ronroneo", 0.7], [2.5, "miau2", 0.35]],"secuencia":seq(A,'casa')},
{"titulo":"EL CONCURSO","color":"#22c55e","imagen":"votos","pildoras":[["El más votado entraba 🗳️","concurso"],["Récord Guinness 🏅","ganó"]],"vis":[],"sonidos":[[0.16, "bloque", 0.6], [0.2, "moneda", 0.4], [1.42, "papel", 0.35], [1.9, "papel", 0.35], [2.4, "papel", 0.35], [2.9, "papel", 0.35], [3.7, "globo", 0.6], [3.72, "aplauso", 0.9], [3.76, "campanitas", 0.4], [4.78, "bloque", 0.9], [4.82, "moneda", 0.6]],"secuencia":seq(A,'votos')},
{"titulo":"17 AÑOS","color":"#a78bfa","imagen":"cielo","pildoras":[["Enero de 2024 🕊️","enero"]],"vis":[],"sonidos":[[0.1, "campanitas", 0.45], [0.5, "portal", 0.18], [1.9, "campanitas", 0.7]],"secuencia":seq(A,'cielo')},
{"titulo":"BÚSCALA ASÍ","color":"#10b981","imagen":"aldea","pildoras":[["Sigue en las aldeas 🏡","aldeas"],["Gris y de ojos verdes 💚","gris"],["Pescado crudo 🐟","pescado"]],"vis":[],"sonidos":[[0.1, "miau2", 0.3], [1.12, "aire", 0.35], [1.42, "aire", 0.3], [1.76, "globo", 0.55], [1.82, "maullido", 0.5], [2.5, "aire", 0.4], [3.02, "cascabel", 0.35], [3.52, "aire", 0.3], [4.1, "papel", 0.6], [4.22, "papel", 0.5], [4.62, "idea", 0.4], [4.74, "ronroneo", 0.85]],"secuencia":seq(A,'aldea')}]}
B='45_ajolote'
v45={"numero":45,"slug":"ajolote_mexico","juego":"Minecraft","emoji":"🇲🇽","formato":"uno","archivo":"teylor_minecraft_animales_2.mp4",
"serie":{"nombre":"ANIMALES DE MINECRAFT","n":2,"rotulo":"SUSCRÍBETE para el #3"},
"titulo":"Minecraft: el ajolote solo vive en México 🇲🇽",
"descripcion":"El ajolote de Minecraft existe de verdad y, en libertad, solo queda en los canales de Xochimilco, en Ciudad de México. En 1998 había unos 6.000 por kilómetro cuadrado; en el conteo de la UNAM de 2014 quedaban 36. Mojang explicó que añade animales en peligro para que la gente lo sepa. En el juego, el azul sale una vez entre 1.200 crías: según la wiki de Minecraft, porque esa era la cantidad aproximada que quedaba libre. En 2025 la UNAM volvió a buscarlos: no pescó ninguno, pero encontró su ADN en el agua. ¿Ya tienes el azul? Sí o no 👇 Animales de Minecraft #2. #minecraft #shorts #ajolote",
"etiquetas":["minecraft","ajolote minecraft","ajolote azul","ajolote azul minecraft","ajolote mexicano","xochimilco","animales de minecraft","axolotl minecraft","datos de minecraft","curiosidades de minecraft","minecraft español","teylor gamers"],
"comentario_fijado":"¿Ya tienes el ajolote azul? Sí o no 👇💙 El viernes va el #3 de Animales de Minecraft 👀",
"color":"#db2777","musica":{"estilo":"chip","compases":14,"brillos":[]},
"resumen":"El ajolote de Minecraft solo vive libre en Xochimilco (México): de unos 6.000 por km² en 1998 a 36 en 2014 según la UNAM; el azul sale 1 de cada 1.200 crías, según se cuenta por los que quedaban libres",
"fuentes":["https://www.gaceta.unam.mx/levantan-nuevo-censo-del-axolote-en-xochimilco/","https://expansion.mx/ciencia-y-salud/2024/11/21/la-unam-realiza-nuevo-censo-del-ajolote-en-xochimilco","https://minecraft.wiki/w/Axolotl","https://www.sportskeeda.com/minecraft/minecraft-rarest-axolotl-guide","https://animalpolitico.com/sociedad/disminucion-ajolotes-vida-silvestre-censo"],
"resaltar":["minecraft","méxico","ajolote","libertad","xochimilco","1998","6.000","2014","36","juego","peligro","azul","1.200","quedaban","tres"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.12,
"gancho":{"texto_pantalla":"Solo vive en México","resaltar":["México"],"promesa":"Y CASI NO QUEDAN 😳","tam":122,"sonidos":[[0.0, "burbujas", 0.6], [0.88, "aire", 0.35], [0.95, "burbujas", 0.5], [1.6, "bloque", 0.7], [1.7, "idea", 0.45], [1.74, "burbujas", 0.4]],"secuencia":seq(B,'hook',False)},
"lineas":["Este animal de Minecraft solo vive en México.",
"Es el ajolote. En libertad, solo queda en los canales de Xochimilco.",
"En mil novecientos noventa y ocho había seis mil por kilómetro cuadrado. En dos mil catorce quedaban treinta y seis.",
"Mojang lo metió en el juego para que todos sepan que está en peligro.",
"Y el azul sale una vez entre mil doscientas. Según se cuenta, porque esos eran los que quedaban libres.",
"¿Ya tienes el azul? Sí o no. El viernes va el número tres. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿TIENES<br><b>EL AZUL?</b>","respuesta":"SÍ o NO 👇","tam":128,"motivo":"El viernes va el #3 🔔","bucle":True,"sonidos":[[0.34, "globo", 0.3], [0.42, "burbujas", 0.4], [1.72, "madera", 0.6], [1.74, "bloque", 0.55], [2.72, "madera", 0.5], [2.74, "moneda", 0.8], [3.5, "agua", 0.5], [3.52, "burbujas", 0.5]],"secuencia":seq(B,'cierre',False)},
"secretos":[
{"titulo":"EL AJOLOTE","color":"#ec4899","imagen":"canales","pildoras":[["Solo en Xochimilco 🛶","canales"]],"vis":[],"sonidos":[[0.05, "burbujas", 0.5], [0.27, "agua", 0.4], [0.95, "agua", 0.25], [1.25, "burbujas", 0.4], [2.76, "cascabel", 0.35], [2.8, "idea", 0.4]],"secuencia":seq(B,'canales')},
{"titulo":"CASI NO QUEDAN","color":"#ef4444","imagen":"cuenta","pildoras":[["Por kilómetro cuadrado 📉","kilómetro"]],"vis":[],"sonidos":[[0.1, "globo", 0.3], [1.0, "burbujas", 0.6], [1.3, "burbujas", 0.55], [1.6, "burbujas", 0.5], [2.18, "moneda", 0.6], [3.8, "apagon", 0.6], [4.0, "burbujas", 0.4], [4.4, "burbujas", 0.3], [4.97, "bloque", 1.0], [4.99, "susto", 0.32]],"secuencia":seq(B,'cuenta')},
{"titulo":"¿POR QUÉ ESTÁ AHÍ?","color":"#22c55e","imagen":"juego","pildoras":[["Para que todos lo sepan 🌎","todos"]],"vis":[],"sonidos":[[0.52, "aire", 0.35], [0.9, "agua", 0.9], [0.94, "retro", 0.5], [1.5, "globo", 0.3], [1.57, "globo", 0.3], [1.64, "globo", 0.3], [1.71, "globo", 0.3], [2.42, "bloque", 0.8], [2.44, "niega", 0.7]],"secuencia":seq(B,'juego')},
{"titulo":"EL AZUL","color":"#3b82f6","imagen":"azul","pildoras":[["1 de cada 1.200 💙","azul"]],"vis":[],"sonidos":[[0.14, "campanitas", 0.55], [0.2, "burbujas", 0.4], [0.92, "globo", 0.4], [1.24, "globo", 0.3], [1.5, "moneda", 0.8], [2.44, "aire", 0.35], [2.6, "burbujas", 0.4], [4.35, "aire", 0.3], [4.8, "idea", 0.3]],"secuencia":seq(B,'azul')}]}
for car,v in ((A,v44),(B,v45)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']))
