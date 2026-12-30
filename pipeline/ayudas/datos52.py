# Datos de los Shorts #52 (el cohete con estrella, NUNCA HAGAS ESTO EN MINECRAFT #4) y #53 (la pirita de Navajún, MINECRAFT EN LA VIDA REAL #2), sábado 2 de enero.
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
AQ=os.path.dirname(os.path.abspath(__file__));P=os.path.dirname(os.path.dirname(AQ))+'/videos/'
SON=json.load(open(AQ+'/sonidos52.json')) if os.path.exists(AQ+'/sonidos52.json') else {}
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
def son(car,x):return SON.get(car,{}).get(x,[])
def sec(car,titulo,color,img,pil):return {"titulo":titulo,"color":color,"imagen":img,"pildoras":pil,"vis":[],"sonidos":son(car,img),"secuencia":seq(car,img)}
A='52_elitros'
v52={"numero":52,"slug":"minecraft_cohete_elitros","juego":"Minecraft","emoji":"🚀","formato":"uno","archivo":"teylor_minecraft_nunca_4.mp4",
"serie":{"nombre":"NUNCA HAGAS ESTO EN MINECRAFT","n":4,"rotulo":"SUSCRÍBETE para el #5"},
"titulo":"Minecraft: nunca vueles con este cohete 🚀",
"descripcion":"Si vuelas con élitros en Minecraft, mira bien qué cohete usas. Si el cohete lleva una estrella de fuegos artificiales, explota al final del impulso y tú estás al lado: con una estrella te quita hasta tres corazones y medio, y con siete estrellas hasta nueve y medio, casi toda la vida. ¿Cómo lo reconoces? Míralo en tu inventario: si salen formas y colores, no lo uses para volar. El que sirve es el más barato: papel y pólvora, sin estrella, y te salen tres. ¿Ya te explotó uno? Sí o no 👇 Nunca hagas esto en Minecraft #4. #minecraft #shorts #elitros",
"etiquetas":["minecraft","elitros minecraft","elytra","cohete minecraft","fuegos artificiales minecraft","como volar en minecraft","nunca hagas esto en minecraft","trucos de minecraft","curiosidades de minecraft","minecraft español","errores en minecraft","teylor gamers"],
"comentario_fijado":"¿Ya te explotó un cohete volando? Sí o no 👇🚀 Hoy a las 6: un bloque de Minecraft que salió de la tierra 🟨",
"color":"#f97316","musica":{"estilo":"chip","compases":17,"brillos":[2.49,8.24,17.3]},
"resumen":"En Minecraft, usar para volar con élitros un cohete que lleva estrella de fuegos artificiales hace que explote junto al jugador: hasta 7 puntos (tres corazones y medio) con una estrella y hasta 19 (nueve y medio) con siete; el cohete seguro es papel y pólvora sin estrella (salen 3)",
"fuentes":["https://minecraft.wiki/w/Firework_Rocket","https://minecraft.wiki/w/Elytra","https://minecraft.wiki/w/Damage","https://www.vintageisthenewold.com/game-pedia/how-do-you-use-elytra-with-fireworks-without-damage"],
"resaltar":["nunca","cohete","estrella","explota","tú","tres","corazones","siete","nueve","todos","colores","barato","papel","pólvora","bloque","tierra"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.14,
"gancho":{"texto_pantalla":"Nunca vueles así","resaltar":["Nunca"],"promesa":"¿SABES CUÁL ES? 😨","tam":120,"sonidos":son(A,'hook'),"secuencia":seq(A,'hook',False)},
"lineas":["Nunca vueles con este cohete.",
"Si lleva una estrella, explota al final del vuelo. ¿Y quién está al lado? Tú.",
"Con una estrella te quita hasta tres corazones y medio. Con siete, nueve y medio: casi todos.",
"¿Cómo lo reconoces? Míralo en tu inventario: si salen colores, no lo uses.",
"Para volar usa el más barato: papel y pólvora, sin estrella. Y te salen tres.",
"¿Ya te explotó uno? Sí o no. A las seis: un bloque que salió de la tierra. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿YA TE<br><b>EXPLOTÓ?</b>","respuesta":"SÍ o NO 👇","tam":118,"motivo":"Hoy a las 6: el bloque 🟨","bucle":True,"sonidos":son(A,'cierre'),"secuencia":seq(A,'cierre',False)},
"secretos":[sec(A,"LLEVA ESTRELLA","#ef4444","estrella",[["Explota a tu lado 💥","lado"]]),
sec(A,"¿CUÁNTO QUITA?","#e11d48","vida",[["Con 7: casi todos 💔","siete"]]),
sec(A,"ASÍ LO RECONOCES","#8b5cf6","inventario",[["Con colores, no ❌","colores"]]),
sec(A,"USA ESTE","#22c55e","barato",[["Papel + pólvora 📜","papel"],["Te salen 3 🚀","tres"]])]}
B='53_pirita'
v53={"numero":53,"slug":"minecraft_real_pirita_navajun","juego":"Minecraft","emoji":"🟨","formato":"uno","archivo":"teylor_minecraft_vida_real_2.mp4",
"serie":{"nombre":"MINECRAFT EN LA VIDA REAL","n":2,"rotulo":"SUSCRÍBETE para el #3"},
"titulo":"Minecraft: nadie talló este cubo 🟨",
"descripcion":"Parece un bloque de Minecraft, pero salió así de la tierra. Es pirita, el «oro de los tontos», de la mina de Navajún, en La Rioja, España. Es un cubo porque sus átomos se acomodan en cuadritos y el cristal crece capa por capa dentro de la roca. Los sacan a mano, con golpes suaves para no romperlos, en un pueblo que en 2021 tenía nueve habitantes. Y cuentan que, antes, los pastores los lanzaban con honda para espantar a los lobos: por eso les decían «cantalobos». ¿Creías que era de mentira? Sí o no 👇 Minecraft en la vida real #2. #minecraft #shorts #curiosidades",
"etiquetas":["minecraft","minecraft en la vida real","pirita","cubo de pirita","navajun","oro de los tontos","bloque de oro minecraft","minerales","cristales","curiosidades de minecraft","minecraft español","teylor gamers"],
"comentario_fijado":"¿Creías que era de mentira? Sí o no 👇🟨 El lunes: otro misterio de Brookhaven 👀",
"color":"#eab308","musica":{"estilo":"espacial","compases":18,"brillos":[1.64,8.3,14.97],"suave":[[22.0,24.3]]},
"resumen":"Los cubos de pirita de Navajún (La Rioja, España) son naturales: el «oro de los tontos» crece en forma de cubo por el orden de sus átomos, se saca a mano, el pueblo tenía 9 habitantes en 2021 y se cuenta que los pastores los lanzaban con honda contra los lobos («cantalobos»)",
"fuentes":["https://piritasdenavajun.com/la-historia","https://www.lanacion.com.ar/lifestyle/el-oro-de-los-tontos-el-mineral-perfecto-que-se-extrae-de-un-pueblo-de-nueve-habitantes-nid17052021/","https://earthwonders.com/guides/navajn_spain_176725","https://espeleogel.blogspot.com/2021/04/navajun-alcarama-y-valdenegrillos-la.html","https://www.tandfonline.com/doi/full/10.1080/00357529.2015.973205"],
"resaltar":["nadie","cubo","tierra","españa","oro","pirita","tontos","átomos","cuadritos","capa","mano","navajún","nueve","pastores","honda","lobos","mentira","misterio"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.14,
"gancho":{"texto_pantalla":"Nadie talló esto","resaltar":["Nadie"],"promesa":"SALIÓ ASÍ 😳","tam":124,"sonidos":son(B,'hook'),"secuencia":seq(B,'hook',False)},
"lineas":["Nadie talló este cubo.",
"Salió así de la tierra, en España. Parece oro, pero es pirita: el oro de los tontos.",
"¿Por qué es un cubo? Porque sus átomos se acomodan en cuadritos, y crece capa por capa, dentro de la roca.",
"Lo sacan a mano en Navajún, un pueblo que en dos mil veintiuno tenía nueve habitantes.",
"Y antes, cuentan que los pastores los lanzaban con honda para espantar a los lobos.",
"¿Creías que era de mentira? Sí o no. El lunes, otro misterio de Brookhaven. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿CREÍAS QUE<br><b>ERA MENTIRA?</b>","respuesta":"SÍ o NO 👇","tam":104,"motivo":"El lunes: Brookhaven 👀","bucle":True,"sonidos":son(B,'cierre'),"secuencia":seq(B,'cierre',False)},
"secretos":[sec(B,"SALIÓ DE LA TIERRA","#eab308","tierra",[["El oro de los tontos 🤡","tontos"]]),
sec(B,"¿POR QUÉ ES CUBO?","#38bdf8","atomos",[["Crece capa por capa 🧊","crece"]]),
sec(B,"LO SACAN A MANO","#f97316","mina",[["9 habitantes en 2021 🏘️","nueve"]]),
sec(B,"CONTRA LOS LOBOS","#22c55e","lobos",[["Les decían cantalobos 🐺","honda"]])]}
for car,v in ((A,v52),(B,v53)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']))
