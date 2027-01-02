# Datos de los Shorts #56 (la cabra que grita, ANIMALES DE MINECRAFT #5) y #57 (los picos de hielo, MINECRAFT EN LA VIDA REAL #3), martes 5 de enero.
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
AQ=os.path.dirname(os.path.abspath(__file__));P=os.path.dirname(os.path.dirname(AQ))+'/videos/'
SON=json.load(open(AQ+'/sonidos56.json')) if os.path.exists(AQ+'/sonidos56.json') else {}
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
def son(car,x):return SON.get(car,{}).get(x,[])
def sec(car,titulo,color,img,pil):return {"titulo":titulo,"color":color,"imagen":img,"pildoras":pil,"vis":[],"sonidos":son(car,img),"secuencia":seq(car,img)}
A='56_cabra'
v56={"numero":56,"slug":"minecraft_cabra_grita","juego":"Minecraft","emoji":"🐐","formato":"uno","archivo":"teylor_minecraft_animales_5.mp4",
"serie":{"nombre":"ANIMALES DE MINECRAFT","n":5,"rotulo":"SUSCRÍBETE para el #6"},
"titulo":"Minecraft: si esta cabra te grita… 🐐",
"descripcion":"En Minecraft, 2 de cada 100 cabras nacen gritonas. Se ven igual a las demás, pero gritan casi como una persona y embisten mucho más seguido: cada 5 a 15 segundos, cuando una normal espera entre 30 segundos y 5 minutos. Si chocan con un tronco o una piedra se les cae el cuerno, y hay cuatro sonidos de cuerno que solo suelta la gritona. En la vida real también pasa: cada cabra tiene su propia voz y algunas suenan como una persona gritando. Y la leyenda que publicó Minecraft termina así: si una cabra te grita, grítale tú también. ¿Ya te gritó una? Sí o no 👇 Animales de Minecraft #5. #minecraft #shorts #cabra",
"etiquetas":["minecraft","cabra minecraft","cabra que grita","screaming goat minecraft","cuerno de cabra minecraft","animales de minecraft","curiosidades de minecraft","secretos de minecraft","minecraft español","minecraft datos","cabra gritando","teylor gamers"],
"comentario_fijado":"¿Ya te gritó una? Sí o no 👇🐐 Hoy a las 6: hielo gigante que existe de verdad 🧊",
"color":"#fb923c","musica":{"estilo":"chip","compases":17,"brillos":[]},
"resumen":"En Minecraft el 2 % de las cabras nacen gritonas: se ven iguales, gritan casi como una persona, embisten cada 5 a 15 segundos (las normales, cada 30 a 300) y sueltan cuatro cuernos con sonidos que solo ellas dan; en la vida real cada cabra tiene su voz y algunas suenan como una persona; la leyenda oficial termina con «si una cabra te grita, grítale tú también»",
"fuentes":["https://minecraft.wiki/w/Goat","https://minecraft.fandom.com/wiki/Goat","https://www.minecraft.net/en-us/article/the-legend-screaming-goat","https://slate.com/technology/2013/03/goats-that-scream-like-people-why-do-animals-sound-like-humans.html","https://www.nhm.ac.uk/discover/why-do-goats-faint-and-scream.html"],
"resaltar":["cabra","grita","gritan","grítale","dos","cien","iguales","boca","embiste","cinco","quince","orilla","montaña","tronco","piedra","cuerno","cuatro","real","voz","persona","gritando","gritó","seis","hielo","leyenda"],
"retro":False,"imagenes":{},"correcciones":{"existen":"existe"},"tempo":1.14,
"gancho":{"texto_pantalla":"Si te grita, grítale","resaltar":["grítale"],"promesa":"SOLO 2 DE CADA 100 😱","tam":112,"sonidos":son(A,'hook'),"secuencia":seq(A,'hook',False)},
"lineas":["Si una cabra te grita, grítale tú también.",
"En Minecraft, dos de cada cien cabras gritan. Y son iguales a las demás: solo lo sabes cuando abren la boca.",
"Y embiste mucho más: cada cinco a quince segundos. Si estás en la orilla, te tira de la montaña.",
"Pero si te quitas, y choca con un tronco o una piedra, se le cae el cuerno. Y hay cuatro sonidos que solo tiene ella.",
"Y existe en la vida real. Cada cabra tiene su propia voz, y algunas suenan como una persona gritando.",
"¿Ya te gritó una? Sí o no. A las seis: hielo gigante de verdad. Sígueme, y recuerda la leyenda:"],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿YA TE<br><b>GRITÓ UNA?</b>","respuesta":"SÍ o NO 👇","tam":112,"motivo":"Hoy a las 6: hielo gigante 🧊","bucle":True,"sonidos":son(A,'cierre'),"secuencia":seq(A,'cierre',False)},
"secretos":[sec(A,"2 DE CADA 100","#fb923c","cien",[["Por fuera, iguales 👀","iguales"]]),
sec(A,"CUIDADO EN LA ORILLA","#ef4444","embiste",[["Cada 5 a 15 segundos ⏱️","5"]]),
sec(A,"EL CUERNO SECRETO","#facc15","cuerno",[["Se le cae el cuerno 💥","cuerno"],["4 sonidos solo de ella 📯","cuatro"]]),
sec(A,"EN LA VIDA REAL","#22c55e","real",[["Cada una con su voz 🎙️","voz"]])]}
B='57_hielo'
v57={"numero":57,"slug":"minecraft_picos_de_hielo","juego":"Minecraft","emoji":"🧊","formato":"uno","archivo":"teylor_minecraft_vida_real_3.mp4",
"serie":{"nombre":"MINECRAFT EN LA VIDA REAL","n":3,"rotulo":"SUSCRÍBETE para el #4"},
"titulo":"Minecraft: estos picos de hielo existen 🧊",
"descripcion":"En Minecraft hay un bioma muy raro lleno de picos de hielo compacto, y algunos llegan a 50 bloques de alto. En la vida real existe algo parecido en los Andes de Chile y Argentina, a más de 4.000 metros: los penitentes, que se llaman así porque parecen personas arrodilladas. Algunos pasan de 5 metros. No los hace el viento: los talla el sol, porque el aire es tan seco que la nieve se vuelve vapor sin derretirse. Y los más grandes están en Plutón: son de hielo de metano y, según la NASA, altos como un rascacielos. ¿Tú caminarías por ahí? Sí o no 👇 Minecraft en la vida real #3. #minecraft #shorts #ciencia",
"etiquetas":["minecraft","picos de hielo minecraft","bioma de hielo minecraft","minecraft en la vida real","penitentes andes","penitentes de hielo","pluton","curiosidades de minecraft","minecraft español","biomas de minecraft","datos curiosos","teylor gamers"],
"comentario_fijado":"¿Tú caminarías entre esos picos? Sí o no 👇🧊 Mañana: la calabaza que nunca te debes poner 🎃",
"color":"#38bdf8","musica":{"estilo":"espacial","compases":17,"brillos":[]},
"resumen":"Los picos de hielo de Minecraft (bioma raro, hasta 50 bloques) se parecen a los penitentes de los Andes, a más de 4.000 m: los talla el sol porque la nieve pasa a vapor sin derretirse, y se llaman así porque parecen gente arrodillada; en Plutón hay unos de hielo de metano altos como un rascacielos, según la NASA",
"fuentes":["https://www.minecraft.net/en-us/article/around-block--ice-spikes","https://minecraft.wiki/w/Ice_Spike","https://es.wikipedia.org/wiki/Penitentes_(glaciolog%C3%ADa)","https://www.theguardian.com/news/2019/jan/04/weatherwatch-snow-penitents-sun-mountain-snowfields","https://www.dw.com/en/our-beautiful-planet-spires-of-ice/a-40421225","https://www.nasa.gov/missions/plutos-bladed-terrain-in-3-d/","https://phys.org/news/2017-09-mystery-pluto-giant-blades-ice.html"],
"resaltar":["picos","hielo","existen","bioma","raro","50","reales","andes","4.000","metros","penitentes","arrodillada","sol","seco","derrite","vapor","grandes","tierra","plutón","rascacielos","caminarías","mañana","calabaza"],
"retro":False,"imagenes":{},"correcciones":{"4000":"4.000","m":"metros","tierra":"Tierra"},"tempo":1.14,
"gancho":{"texto_pantalla":"Existen de verdad","resaltar":["verdad"],"promesa":"¿QUIÉN LOS HACE? 🧊","tam":116,"sonidos":son(B,'hook'),"secuencia":seq(B,'hook',False)},
"lineas":["Estos picos de hielo existen de verdad.",
"En Minecraft son un bioma muy raro, con picos de hasta cincuenta bloques de alto.",
"Los reales están en los Andes, a más de cuatro mil metros. Les dicen penitentes, porque parecen gente arrodillada.",
"¿Y quién los talla? El sol. El aire es tan seco, que la nieve no se derrite: se vuelve vapor, y quedan los picos.",
"Pero los más grandes ni siquiera están en la Tierra: están en Plutón, y son altos como un rascacielos.",
"¿Tú caminarías por ahí? Sí o no. Mañana: la calabaza que nunca te debes poner. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿TÚ<br><b>CAMINARÍAS?</b>","respuesta":"SÍ o NO 👇","tam":112,"motivo":"Mañana: la calabaza 🎃","bucle":True,"sonidos":son(B,'cierre'),"secuencia":seq(B,'cierre',False)},
"secretos":[sec(B,"EN EL JUEGO","#38bdf8","bioma",[["Hasta 50 bloques 🧊","50"]]),
sec(B,"EN LOS ANDES","#a78bfa","andes",[["A más de 4.000 metros ⛰️","metros"],["Se llaman penitentes","penitentes"]]),
sec(B,"LOS TALLA EL SOL","#facc15","sol",[["La nieve se vuelve vapor ☀️","vapor"]]),
sec(B,"LOS MÁS GRANDES","#fb7185","pluton",[["Están en Plutón 🪐","plutón"],["Como un rascacielos 🏙️","rascacielos"]])]}
for car,v in ((A,v56),(B,v57)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']),[len(p[0]) for s in v['secretos'] for p in s['pildoras']])
