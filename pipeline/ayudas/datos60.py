# Datos de los Shorts #60 (el delfín que se ahoga, ANIMALES DE MINECRAFT #6) y #61 (el zorro en la nieve, MINECRAFT EN LA VIDA REAL #4), jueves 7 de enero.
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
AQ=os.path.dirname(os.path.abspath(__file__));P=os.path.dirname(os.path.dirname(AQ))+'/videos/'
SON=json.load(open(AQ+'/sonidos60.json')) if os.path.exists(AQ+'/sonidos60.json') else {}
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
def son(car,x):return SON.get(car,{}).get(x,[])
def sec(car,titulo,color,img,pil):return {"titulo":titulo,"color":color,"imagen":img,"pildoras":pil,"vis":[],"sonidos":son(car,img),"secuencia":seq(car,img)}
A='60_delfin'
v60={"numero":60,"slug":"minecraft_delfin_se_ahoga","juego":"Minecraft","emoji":"🐬","formato":"uno","archivo":"teylor_minecraft_animales_6.mp4",
"serie":{"nombre":"ANIMALES DE MINECRAFT","n":6,"rotulo":"SUSCRÍBETE para el #7"},
"titulo":"Minecraft: el delfín se puede ahogar 🐬",
"descripcion":"En Minecraft el delfín vive en el agua, pero si pasa unos 4 minutos sin salir a respirar se empieza a ahogar. Y fuera del agua, si no llueve, se seca a los 2 minutos. Por eso un acuario con techo es una trampa: déjale aire arriba o ponle arena de almas en el fondo, porque la columna de burbujas lo deja respirar. En la vida real es igual: el delfín no es un pez, es un mamífero que tiene que salir a tomar aire, y por eso duerme con medio cerebro y un ojo abierto. ¿Ya se te ahogó uno? Sí o no 👇 Animales de Minecraft #6. #minecraft #shorts #delfin",
"etiquetas":["minecraft","delfin minecraft","minecraft dolphin","acuario minecraft","arena de almas","animales de minecraft","curiosidades de minecraft","secretos de minecraft","minecraft español","delfines","como duermen los delfines","teylor gamers"],
"comentario_fijado":"¿Ya se te ahogó uno? Sí o no 👇🐬 Hoy a las 6: el animal que se clava de cabeza en la nieve 🦊",
"color":"#22d3ee","musica":{"estilo":"espacial","compases":18,"brillos":[]},
"resumen":"El delfín de Minecraft se ahoga si pasa unos 4 minutos sin salir a respirar y, fuera del agua y sin lluvia, se seca a los 2 minutos; un acuario con techo lo mata y la columna de burbujas (arena de almas) lo deja respirar; en la vida real es un mamífero que decide cada respiro y duerme con medio cerebro y un ojo abierto",
"fuentes":["https://minecraft.wiki/w/Dolphin","https://minecraft.fandom.com/wiki/Dolphin","https://artemispvp.com/minecraft/dolphins.html","https://us.whales.org/whales-dolphins/how-do-dolphins-sleep","https://www.mentalfloss.com/article/56538/how-do-dolphins-sleep-without-drowning","https://pmc.ncbi.nlm.nih.gov/articles/PMC4948738"],
"resaltar":["delfín","ahogar","agua","4","2","minutos","respirar","afuera","llueve","seca","acuario","techo","muere","aire","arriba","arena","almas","burbujas","real","pez","duerme","medio","cerebro","ojo","abierto","ahogó","cabeza","nieve","6"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.14,
"gancho":{"texto_pantalla":"Se puede ahogar","resaltar":["ahogar"],"promesa":"¡Y VIVE EN EL AGUA! 😱","tam":116,"sonidos":son(A,'hook'),"secuencia":seq(A,'hook',False)},
"lineas":["El delfín de Minecraft se puede ahogar.",
"Vive en el agua, pero si pasa unos cuatro minutos sin salir a respirar, se empieza a ahogar.",
"Y afuera tampoco se salva: si no llueve, a los dos minutos se seca.",
"Por eso, si le haces un acuario con techo, se muere. Déjale aire arriba, o ponle arena de almas: sus burbujas lo dejan respirar.",
"Y en la vida real es igual: no es un pez, y tiene que salir a respirar. Por eso duerme con medio cerebro, y un ojo abierto.",
"¿Ya se te ahogó uno? Sí o no. A las seis: el animal que se clava de cabeza en la nieve. Sígueme, y no lo olvides:"],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿YA SE TE<br><b>AHOGÓ UNO?</b>","respuesta":"SÍ o NO 👇","tam":108,"motivo":"Hoy a las 6: de cabeza 🦊","bucle":True,"sonidos":son(A,'cierre'),"secuencia":seq(A,'cierre',False)},
"secretos":[sec(A,"SE LE ACABA EL AIRE","#22d3ee","aire",[["Solo 4 minutos ⏱️","4"]]),
sec(A,"AFUERA SE SECA","#fb923c","seca",[["2 minutos sin lluvia ☀️","2"]]),
sec(A,"EL ACUARIO PERFECTO","#a78bfa","acuario",[["Con techo, se muere ❌","techo"],["Arena de almas 🫧","almas"]]),
sec(A,"EN LA VIDA REAL","#22c55e","duerme",[["No es un pez 🐬","pez"],["Medio cerebro dormido 💤","cerebro"]])]}
B='61_zorro'
v61={"numero":61,"slug":"minecraft_zorro_nieve","juego":"Minecraft","emoji":"🦊","formato":"uno","archivo":"teylor_minecraft_vida_real_4.mp4",
"serie":{"nombre":"MINECRAFT EN LA VIDA REAL","n":4,"rotulo":"SUSCRÍBETE para el #5"},
"titulo":"Minecraft: por qué el zorro cae de cabeza 🦊",
"descripcion":"En Minecraft, si un zorro salta y cae sobre una capa de nieve, se queda atorado un momento con la cabeza enterrada. En la vida real también lo hacen: oyen un ratón debajo de la nieve, saltan y le caen encima. En un estudio de 2011, científicos de la República Checa anotaron casi 600 saltos de 84 zorros: hacia el nordeste atrapaban al ratón 73 de cada 100 veces, hacia el lado contrario 60, y hacia los demás lados menos de 18. Creen que el zorro siente el campo magnético de la Tierra y lo usa para calcular el salto, pero todavía es una hipótesis. ¿Tú lo sabías? Sí o no 👇 Minecraft en la vida real #4. #minecraft #shorts #zorro",
"etiquetas":["minecraft","zorro minecraft","minecraft fox","zorro en la nieve","minecraft en la vida real","zorro rojo","campo magnetico","animales de minecraft","curiosidades de minecraft","minecraft español","datos curiosos","teylor gamers"],
"comentario_fijado":"¿Tú lo sabías? Sí o no 👇🦊 Mañana: el cofre que nunca debes abrir 📦",
"color":"#fb923c","musica":{"estilo":"chip","compases":22,"brillos":[]},
"resumen":"El zorro de Minecraft se queda atorado de cabeza cuando salta sobre una capa de nieve; en la vida real se lanza así sobre los ratones que oye debajo de la nieve, y en un estudio checo de 2011 (84 zorros, casi 600 saltos) acertó 73 de cada 100 veces hacia el nordeste y menos de 18 hacia casi todos los otros lados; los científicos creen que usa el campo magnético de la Tierra (hipótesis)",
"fuentes":["https://minecraft.wiki/w/Fox","https://zolth.com/minecraft/fox","https://pubmed.ncbi.nlm.nih.gov/21227977","https://www.nationalgeographic.com/science/article/foxes-use-the-earths-magnetic-field-as-a-targeting-system","https://www.nps.gov/articles/fox.htm"],
"resaltar":["zorro","cabeza","salta","nieve","atorado","cola","verdad","oyen","ratón","debajo","encima","científicos","600","saltos","nordeste","73","100","18","siente","magnético","tierra","brújula","cofre","nunca","mañana","amigo"],
"retro":False,"imagenes":{},"correcciones":{"noreste":"nordeste"},"tempo":1.16,
"gancho":{"texto_pantalla":"¡De cabeza!","resaltar":["cabeza"],"promesa":"Y LOS REALES TAMBIÉN 😱","tam":128,"sonidos":son(B,'hook'),"secuencia":seq(B,'hook',False)},
"lineas":["¿Por qué el zorro se clava de cabeza?",
"En Minecraft, si salta y cae en la nieve, se queda atorado un momento, con la cola al aire.",
"Y los de verdad también lo hacen: oyen un ratón debajo de la nieve, saltan, y le caen encima.",
"Pero mira esto: unos científicos vieron casi seiscientos saltos. Hacia el nordeste, lo atrapan setenta y tres de cada cien veces. Hacia casi todos los otros lados, menos de dieciocho.",
"¿Por qué? Creen que el zorro siente el campo magnético de la Tierra, como si llevara una brújula en la cabeza.",
"¿Tú lo sabías? Sí o no. Mañana: el cofre que nunca debes abrir. Sígueme, y pregúntale a un amigo:"],
"pausas":{"entre_lineas":0.15,"dentro":0.09,"inicio":0.04},
"cierre":{"pregunta":"¿TÚ<br><b>LO SABÍAS?</b>","respuesta":"SÍ o NO 👇","tam":112,"motivo":"Mañana: no abras ese cofre 📦","bucle":True,"sonidos":son(B,'cierre'),"secuencia":seq(B,'cierre',False)},
"secretos":[sec(B,"EN EL JUEGO","#fb923c","juego",[["Atorado en la nieve 😂","atorado"]]),
sec(B,"EN LA VIDA REAL","#22c55e","raton",[["Lo oye bajo la nieve 👂","debajo"]]),
sec(B,"CASI 600 SALTOS","#38bdf8","saltos",[["Nordeste: 73 de 100 🎯","73"],["Otros: menos de 18 ❌","18"]]),
sec(B,"¿UNA BRÚJULA?","#a78bfa","brujula",[["Siente la Tierra 🧭","siente"]])]}
for car,v in ((A,v60),(B,v61)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']),[len(p[0]) for s in v['secretos'] for p in s['pildoras']],len(v['cierre']['motivo']))
