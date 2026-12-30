# Datos de los Shorts #50 (el panda café, ANIMALES DE MINECRAFT #3) y #51 (el conejo asesino, ANIMALES DE MINECRAFT #4), viernes 1 de enero.
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/videos/'
SON=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/sonidos50.json')) if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/sonidos50.json') else {}
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
def son(car,x):return SON.get(car,{}).get(x,[])
def sec(car,titulo,color,img,pil):return {"titulo":titulo,"color":color,"imagen":img,"pildoras":pil,"vis":[],"sonidos":son(car,img),"secuencia":seq(car,img)}
A='50_panda'
v50={"numero":50,"slug":"minecraft_panda_cafe","juego":"Minecraft","emoji":"🐼","formato":"uno","archivo":"teylor_minecraft_animales_3.mp4",
"serie":{"nombre":"ANIMALES DE MINECRAFT","n":3,"rotulo":"SUSCRÍBETE para el #4"},
"titulo":"Minecraft: este panda café sí existe 🐼",
"descripcion":"El panda café es el panda más raro de Minecraft: sale menos de 2 veces de cada 100, porque cada panda del juego tiene dos genes y el café necesita los dos iguales. En la vida real pasa lo mismo. Se llama Qizai, lo encontraron abandonado cuando era bebé en las montañas Qinling, en China, y es el único panda café en cautiverio del mundo. En 2024 unos científicos descubrieron que a los pandas cafés les falta un pedacito del mismo gen en las dos copias. Ya tuvo varios hijos y ninguno salió café. ¿Ya te salió uno? Sí o no 👇 Animales de Minecraft #3. #minecraft #shorts #pandas",
"etiquetas":["minecraft","panda café","panda marrón minecraft","qizai","pandas minecraft","panda raro","animales de minecraft","curiosidades de minecraft","minecraft español","minecraft en la vida real","pandas de china","teylor gamers"],
"comentario_fijado":"¿Ya te salió un panda café en tu mundo? Sí o no 👇🐼 Hoy a las 6 va el #4: un conejo asesino 🐰",
"color":"#8b5a2b","musica":{"estilo":"chip","compases":15,"brillos":[1.0,9.42,16.08]},
"resumen":"El panda café de Minecraft es el más raro (1 de cada 64, menos de 2 de cada 100) porque necesita los dos genes iguales; en la vida real Qizai, hallado de bebé en Qinling (China), es el único panda café en cautiverio, y la ciencia encontró en 2024 que también depende de las dos copias del gen Bace2; ninguno de sus hijos salió café",
"fuentes":["https://minecraft.wiki/w/Panda","https://www.scientificamerican.com/article/rare-brown-panda-mystery-solved-after-40-years/","https://pmc.ncbi.nlm.nih.gov/articles/PMC10945837/","https://edition.cnn.com/2024/03/22/asia/brown-giant-panda-genetic-trait-scn/index.html","https://en.people.cn/n3/2025/1128/c90000-20396443.html","https://news.sbs.co.kr/english/article.do?news_id=N1008869962"],
"resaltar":["panda","existe","café","raro","dos","100","genes","iguales","qizai","único","mundo","ninguno","conejo","asesino","4"],
"retro":False,"imagenes":{},"correcciones":{"Chizai":"Qizai"},"tempo":1.12,
"gancho":{"texto_pantalla":"Este panda sí existe","resaltar":["existe"],"promesa":"EL MÁS RARO 🤎","tam":116,"sonidos":son(A,'hook'),"secuencia":seq(A,'hook',False)},
"lineas":["Este panda de Minecraft sí existe.",
"Es el panda café, el más raro del juego: sale menos de dos veces de cada cien.",
"¿Por qué? Cada panda tiene dos genes, y el café necesita los dos iguales.",
"En la vida real pasa lo mismo. Se llama Chizái, lo encontraron solito de bebé, y es el único panda café en cautiverio del mundo.",
"Ya tuvo varios hijos, y ninguno salió café.",
"¿Ya te salió uno? Sí o no. A las seis va el número cuatro: un conejo asesino. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿YA TE<br><b>SALIÓ UNO?</b>","respuesta":"SÍ o NO 👇","tam":112,"motivo":"Hoy a las 6: el #4 🐰","bucle":True,"sonidos":son(A,'cierre'),"secuencia":seq(A,'cierre',False)},
"secretos":[sec(A,"EL MÁS RARO","#8b5a2b","raro",[["Menos de 2 de cada 100 🤯","menos"]]),
sec(A,"DOS GENES","#22c55e","genes",[["Los dos iguales 🧬","iguales"]]),
sec(A,"SE LLAMA QIZAI","#ef4444","qizai",[["Montañas de China 🇨🇳","encontraron"],["El único en cautiverio 🐼","único"]]),
sec(A,"¿Y SUS HIJOS?","#64748b","hijos",[["Ninguno salió café 🖤","ninguno"]])]}
B='51_conejo'
v51={"numero":51,"slug":"minecraft_conejo_asesino","juego":"Minecraft","emoji":"🐰","formato":"uno","archivo":"teylor_minecraft_animales_4.mp4",
"serie":{"nombre":"ANIMALES DE MINECRAFT","n":4,"rotulo":"SUSCRÍBETE para el #5"},
"titulo":"Minecraft: nunca te acerques a este conejo 🐰",
"descripcion":"Parece un conejo blanco normal, pero tiene los ojos rojos y acostados: es el conejo asesino de Minecraft (The Killer Bunny). Sin armadura te tumba en tres golpes en dificultad normal, y si no te encuentra ataca a tus lobos. En julio de 2014 salía solo en las versiones de prueba, pero lo quitaron: según su director creativo, Jeb, era una muerte al azar y un chiste muy repetido. Sigue escondido en la versión Java y solo sale con un comando. ¿Lo más raro? Si llevas una zanahoria en la mano, te sigue. ¿Lo sabías? Sí o no 👇 Animales de Minecraft #4. #minecraft #shorts #conejo",
"etiquetas":["minecraft","conejo asesino","killer bunny","conejo asesino minecraft","conejos minecraft","minecraft java","comandos minecraft","animales de minecraft","curiosidades de minecraft","minecraft español","secretos de minecraft","teylor gamers"],
"comentario_fijado":"¿Sabías que existía el conejo asesino? Sí o no 👇🐰 Mañana te digo con qué cohete nunca debes volar 🚀",
"color":"#ef4444","musica":{"estilo":"espacial","compases":17,"brillos":[11.66,22.28],"suave":[[17.0,18.3]]},
"resumen":"El conejo asesino de Minecraft (The Killer Bunny) es blanco con ojos rojos horizontales, tumba en tres golpes sin armadura y ataca a los lobos; salía solo en las versiones de prueba de 2014 (1 de cada 1.000) y Jeb lo quitó por ser «una muerte al azar»; sigue en Java solo con un comando y sigue a quien lleve una zanahoria",
"fuentes":["https://minecraft.net/en-us/article/who-framed-killer-rabbit","https://minecraft.wiki/w/Rabbit","https://minecraft.wiki/w/Java_Edition_14w27a"],
"resaltar":["nunca","conejo","ojos","rojos","acostados","asesino","tres","lobos","2014","solo","azar","java","comando","zanahoria","sigue","cohete","mañana"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.12,
"gancho":{"texto_pantalla":"Nunca te acerques","resaltar":["Nunca"],"promesa":"3 GOLPES Y YA 😨","tam":124,"sonidos":son(B,'hook'),"secuencia":seq(B,'hook',False)},
"lineas":["Nunca te acerques a este conejo de Minecraft.",
"Parece un conejo blanco normal, pero mira sus ojos: rojos y acostados. Es el conejo asesino.",
"Sin armadura, te tumba en tres golpes. Y si no te encuentra, va por tus lobos.",
"En dos mil catorce salía solo en las versiones de prueba. Lo quitaron, porque era una muerte al azar.",
"Pero sigue escondido en la versión Java: solo sale con un comando. ¿Y lo más raro? Si llevas una zanahoria, te sigue.",
"¿Lo sabías? Sí o no. Mañana te digo con qué cohete nunca debes volar. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿LO<br><b>SABÍAS?</b>","respuesta":"SÍ o NO 👇","tam":132,"motivo":"Mañana: el cohete 🚀","bucle":True,"sonidos":son(B,'cierre'),"secuencia":seq(B,'cierre',False)},
"secretos":[sec(B,"MIRA SUS OJOS","#ef4444","ojos",[["Rojos y acostados 👀","rojos"]]),
sec(B,"TRES GOLPES","#f97316","golpes",[["Va por tus lobos 🐺","lobos"]]),
sec(B,"LO QUITARON","#64748b","quitado",[["Una muerte al azar 🎲","azar"]]),
sec(B,"SIGUE ESCONDIDO","#a855f7","comando",[["Solo con un comando ⌨️","comando"],["Te sigue por comida 🥕","zanahoria"]])]}
for car,v in ((A,v50),(B,v51)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']))
