# Datos de los Shorts #46 (la abeja y la rosa del Wither, NUNCA HAGAS ESTO #3) y #47 (la cueva de Naica, MINECRAFT EN LA VIDA REAL #1).
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/videos/'
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
A='46_abeja'
v46={"numero":46,"slug":"abeja_rosa_wither","juego":"Minecraft","emoji":"🐝","formato":"uno","archivo":"teylor_minecraft_nunca_3.mp4",
"serie":{"nombre":"NUNCA HAGAS ESTO EN MINECRAFT","n":3,"rotulo":"SUSCRÍBETE para el #4"},
"titulo":"Minecraft: nunca le des esto a una abeja 🐝",
"descripcion":"En Minecraft hay una flor que mata a las abejas: la rosa del Wither. Si la plantas cerca del panal, la abeja la ve como una flor más, va por su néctar y el efecto Wither la va marchitando hasta que muere. Un jugador lo reportó como error en 2019 (reporte MC-159396) y se cerró como «funciona como debe». En la vida real también pasa: un estudio del Trinity College de Dublín encontró que el néctar del rododendro es tóxico para las abejas de la miel, aunque a los abejorros no les hace daño. Mejor planta margaritas: con su néctar llenan el panal de miel. ¿Lo sabías? Sí o no 👇 Nunca hagas esto en Minecraft #3. #minecraft #shorts #abejas",
"etiquetas":["minecraft","abejas minecraft","rosa del wither","wither rose","abeja minecraft","miel minecraft","nunca hagas esto en minecraft","datos de minecraft","curiosidades de minecraft","minecraft español","animales de minecraft","teylor gamers"],
"comentario_fijado":"¿Lo sabías? Sí o no 👇🐝 El sábado va el #4 de Nunca hagas esto en Minecraft 👀",
"color":"#d97706","musica":{"estilo":"espacial","compases":16,"brillos":[]},
"resumen":"La rosa del Wither de Minecraft mata a las abejas: van por su néctar y el efecto Wither las marchita; se reportó como error (MC-159396, 2019) y se cerró como «funciona como debe». En la vida real el néctar del rododendro mata a las abejas de la miel (Trinity College de Dublín, 2015)",
"fuentes":["https://minecraft.wiki/w/Wither_Rose","https://minecraft.wiki/w/Bee","https://bugs.mojang.com/browse/MC-159396","https://tcd.ie/news_events/articles/toxic-tastes--irelands-bees-and-non-native-rhododendron-nectar","https://besjournals.onlinelibrary.wiley.com/doi/pdfdirect/10.1111/1365-2435.12588"],
"resaltar":["nunca","flor","abeja","rosa","wither","néctar","marchita","morir","reportó","error","funcionar","real","rododendro","matar","miel","margaritas","sábado","cuatro"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.12,
"gancho":{"texto_pantalla":"Nunca le des esta flor","resaltar":["Nunca"],"promesa":"Y MOJANG LO DEJÓ ASÍ 😳","tam":116,"sonidos":[[0.0,"zumbido",0.55],[0.78,"marchita",0.3],[1.10,"niega",0.8],[1.10,"bloque",0.6]],"secuencia":seq(A,'hook',False)},
"lineas":["Nunca le des esta flor a una abeja.",
"Es la rosa del Wither. Si la plantas cerca, la abeja va por su néctar, y se marchita hasta morir.",
"Un jugador lo reportó como un error. Y le respondieron: así debe funcionar.",
"En la vida real también pasa. El néctar del rododendro, esta flor tan bonita, puede matar a las abejas de la miel.",
"Mejor planta margaritas: con ellas te hacen miel.",
"¿Lo sabías? Sí o no. El sábado va el número cuatro. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿LO<br><b>SABÍAS?</b>","respuesta":"SÍ o NO 👇","tam":132,"motivo":"El sábado va el #4 🔔","bucle":True,"sonidos":[[0.05,"zumba2",0.45],[0.76,"globo",0.3],[1.62,"madera",0.4],[2.22,"moneda",0.7],[2.24,"bloque",0.4],[2.85,"zumbido",0.35]],"secuencia":seq(A,'cierre',False)},
"secretos":[
{"titulo":"LA ROSA DEL WITHER","color":"#6b7280","imagen":"rosa","pildoras":[["La abeja va por néctar 🥀","néctar"]],"vis":[],"sonidos":[[0.02,"portal",0.25],[1.02,"aire",0.35],[1.34,"bloque",0.65],[2.2,"zumba2",0.6],[2.95,"campanitas",0.4],[3.55,"marchita",0.8],[4.06,"globo",0.4]],"secuencia":seq(A,'rosa')},
{"titulo":"LO REPORTARON","color":"#ef4444","imagen":"error","pildoras":[["«Así debe funcionar» ✅","respondieron"]],"vis":[],"sonidos":[[0.02,"papel",0.5],[1.30,"sello",0.9],[1.86,"aire",0.35],[2.92,"sello",1.0],[3.0,"fallo",0.45]],"secuencia":seq(A,'error')},
{"titulo":"EN LA VIDA REAL","color":"#ec4899","imagen":"real","pildoras":[["Rododendro: es tóxico 🌸","rododendro"]],"vis":[],"sonidos":[[0.0,"zumbido",0.65],[1.42,"aire",0.35],[1.85,"campanitas",0.45],[2.5,"zumba2",0.4],[3.15,"burbujas",0.35],[3.72,"campanitas",0.35],[4.3,"marchita",0.85]],"secuencia":seq(A,'real')},
{"titulo":"MEJOR MARGARITAS","color":"#f59e0b","imagen":"miel","pildoras":[["Y te hacen miel 🍯","miel"]],"vis":[],"sonidos":[[0.08,"zumba2",0.4],[0.14,"globo",0.25],[0.44,"globo",0.4],[0.62,"globo",0.35],[1.28,"aire",0.35],[1.45,"miel",0.6],[1.98,"bloque",0.55],[2.0,"miel",0.6]],"secuencia":seq(A,'miel')}]}
B='47_naica'
v47={"numero":47,"slug":"naica_cueva_cristales","juego":"Minecraft","emoji":"💎","formato":"uno","archivo":"teylor_minecraft_vida_real_1.mp4",
"serie":{"nombre":"MINECRAFT EN LA VIDA REAL","n":1,"rotulo":"SUSCRÍBETE para el #2"},
"titulo":"Minecraft: esta cueva existe en México 🇲🇽",
"descripcion":"Parece una geoda de Minecraft, pero existe: es la Cueva de los Cristales de Naica, en Chihuahua, México. Está a unos 300 metros bajo tierra y la encontraron unos mineros en el año 2000. Sus cristales de selenita miden hasta 11 metros, como un edificio de cuatro pisos. Adentro hace más de 45 grados con una humedad de más del 90 %, y sin un traje con hielo solo se aguantaban unos 10 minutos. Hoy no se puede visitar: la mina apagó las bombas y la cueva volvió a quedar bajo el agua, que es donde crecieron los cristales. ¿Tú entrarías? Sí o no 👇 Minecraft en la vida real #1. #minecraft #shorts #mexico",
"etiquetas":["minecraft","naica","cueva de los cristales","cueva de naica","chihuahua","mexico","geoda minecraft","amatista minecraft","minecraft en la vida real","curiosidades de minecraft","minecraft español","teylor gamers"],
"comentario_fijado":"¿Tú entrarías a esta cueva? Sí o no 👇💎 El sábado va el #2 de Minecraft en la vida real 👀",
"color":"#7c3aed","musica":{"estilo":"espacial","compases":16,"brillos":[]},
"resumen":"La Cueva de los Cristales de Naica (Chihuahua, México) parece una geoda de Minecraft: a unos 300 m bajo tierra, hallada por mineros en 2000, cristales de hasta 11 m, más de 45 °C, unos 10 minutos sin traje con hielo; desde que la mina apagó las bombas quedó bajo el agua",
"fuentes":["https://es.wikipedia.org/wiki/Cueva_de_los_cristales_(Naica)","https://en.wikipedia.org/wiki/Cave_of_the_Crystals","https://aprendidelavida.com/cueva-cristales-naica","https://pmc.ncbi.nlm.nih.gov/articles/PMC6311688","https://minecraft.net/en-us/article/amethyst-geode"],
"resaltar":["cueva","minecraft","existe","naica","chihuahua","300","mineros","2000","cristales","11","cuatro","45","hielo","10","nadie","bombas","agua","entrarías","sábado","dos"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.12,
"gancho":{"texto_pantalla":"Esta cueva existe","resaltar":["existe"],"promesa":"MÁXIMO 10 MINUTOS 🥵","tam":124,"sonidos":[[0.0,"gotera",0.55],[0.05,"cristal",0.4],[0.78,"campanitas",0.3],[1.46,"aire",0.45],[1.52,"explosion",0.45],[1.55,"cristal",0.85]],"secuencia":seq(B,'hook',False)},
"lineas":["Esta cueva parece de Minecraft, pero existe.",
"Está en Naica, Chihuahua, a trescientos metros bajo tierra. La encontraron unos mineros en el año dos mil.",
"Hay cristales de once metros, como un edificio de cuatro pisos.",
"Pero adentro hace más de cuarenta y cinco grados. Sin un traje con hielo, aguantabas diez minutos.",
"Hoy nadie puede entrar: la mina apagó las bombas, y la cueva quedó bajo el agua.",
"¿Tú entrarías? Sí o no. El sábado va el número dos. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿TÚ<br><b>ENTRARÍAS?</b>","respuesta":"SÍ o NO 👇","tam":118,"motivo":"El sábado va el #2 🔔","bucle":True,"sonidos":[[0.05,"globo",0.3],[0.74,"gotera",0.4],[1.10,"niega",0.35],[1.50,"madera",0.45],[1.98,"cristal",0.45],[2.38,"moneda",0.7],[2.40,"bloque",0.4],[2.86,"aire",0.35],[3.2,"gotera",0.4]],"secuencia":seq(B,'cierre',False)},
"secretos":[
{"titulo":"NAICA, MÉXICO","color":"#10b981","imagen":"mina","pildoras":[["A 300 m bajo tierra ⛏️","tierra"],["Hallada en el 2000 👷","mineros"]],"vis":[],"sonidos":[[0.02,"portal",0.2],[0.20,"madera",0.5],[1.0,"ascensor",0.7],[2.04,"moneda",0.55],[2.88,"aire",0.35],[3.30,"bloque",0.8],[3.70,"bloque",0.9],[4.06,"explosion",0.6],[4.12,"cristal",0.7],[4.44,"globo",0.4]],"secuencia":seq(B,'mina')},
{"titulo":"11 METROS","color":"#8b5cf6","imagen":"gigantes","pildoras":[["Como 4 pisos 🏢","edificio"]],"vis":[],"sonidos":[[0.0,"cristal",0.6],[0.26,"resortera",0.25],[0.60,"campanitas",0.45],[1.36,"aire",0.3],[1.58,"bloque",0.75],[1.78,"bloque",0.75],[2.0,"bloque",0.8],[2.28,"bloque",0.95]],"secuencia":seq(B,'gigantes')},
{"titulo":"MÁS DE 45 GRADOS","color":"#ef4444","imagen":"calor","pildoras":[["Solo 10 minutos ⏱️","hielo"]],"vis":[],"sonidos":[[0.0,"vapor",0.6],[0.35,"estira",0.3],[1.46,"fuego",0.5],[2.12,"aire",0.3],[2.40,"globo",0.45],[3.18,"cristal",0.9],[3.26,"bloque",0.5],[3.5,"vapor",0.45],[3.78,"campanitas",0.35],[4.04,"cohete",0.35]],"secuencia":seq(B,'calor')},
{"titulo":"HOY ESTÁ ASÍ","color":"#0ea5e9","imagen":"agua","pildoras":[["Bajo el agua 🌊","bombas"]],"vis":[],"sonidos":[[0.0,"gotera",0.4],[0.62,"madera",0.7],[0.68,"sello",0.8],[1.18,"aire",0.35],[1.30,"motor",0.35],[1.86,"bloque",0.7],[2.28,"apagon",0.7],[2.95,"agua",0.9],[3.45,"burbujas",0.8]],"secuencia":seq(B,'agua')}]}
for car,v in ((A,v46),(B,v47)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']))
