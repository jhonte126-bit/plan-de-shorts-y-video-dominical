# Datos de los Shorts #54 (el tercer piso prohibido, MISTERIOS DE BROOKHAVEN #4) y #55 (el aldeano y el rayo, NUNCA HAGAS ESTO EN MINECRAFT #5), lunes 4 de enero.
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
AQ=os.path.dirname(os.path.abspath(__file__));P=os.path.dirname(os.path.dirname(AQ))+'/videos/'
SON=json.load(open(AQ+'/sonidos54.json')) if os.path.exists(AQ+'/sonidos54.json') else {}
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
def son(car,x):return SON.get(car,{}).get(x,[])
def sec(car,titulo,color,img,pil):return {"titulo":titulo,"color":color,"imagen":img,"pildoras":pil,"vis":[],"sonidos":son(car,img),"secuencia":seq(car,img)}
A='54_piso'
v54={"numero":54,"slug":"brookhaven_tercer_piso","juego":"Brookhaven","emoji":"🏥","formato":"uno","archivo":"teylor_brookhaven_misterio_4.mp4",
"serie":{"nombre":"MISTERIOS DE BROOKHAVEN","n":4,"rotulo":"SUSCRÍBETE para el #5"},
"titulo":"Brookhaven: no entres al tercer piso 🏥",
"descripcion":"En octubre Brookhaven renovó el hospital y le puso dos pisos más. En el tercero hay un letrero de prohibido el paso, pero tu personaje se puede apretar y entrar: adentro todo está abandonado, hay un líquido verde en el suelo y salas de la Agencia. Según los que ya entraron, en una mesa hay un cuerpo que no parece humano y un botón que prende fuego. Y en la sala de rayos X hay un túnel oscuro que sale al otro lado: lleva linterna. ¿Tú entrarías? Sí o no 👇 Misterios de Brookhaven #4. #brookhaven #roblox #shorts",
"etiquetas":["brookhaven","roblox","brookhaven rp","secretos de brookhaven","misterios de brookhaven","hospital brookhaven","la agencia brookhaven","tercer piso hospital brookhaven","roblox español","curiosidades de roblox","rayos x brookhaven","teylor gamers"],
"comentario_fijado":"¿Tú entrarías al tercer piso? Sí o no 👇🏥 Hoy a las 6: el rayo que cambia a tu aldeano ⚡",
"color":"#22c55e","musica":{"estilo":"espacial","compases":17,"brillos":[]},
"resumen":"El hospital de Brookhaven se renovó el 9 de octubre de 2026 (dos pisos más); el tercer piso dice «AREA CLOSED, DO NOT ENTER», pero se puede pasar apretándose: está abandonado, con líquido verde y salas de la Agencia; una guía cuenta que hay un cuerpo raro y un botón que prende fuego; en rayos X hay un túnel oscuro que sale al otro lado",
"fuentes":["https://brookhaven.fandom.com/wiki/Brookhaven_Map_History","https://brookhaven.fandom.com/wiki/Brookhaven_General_Hospital","https://www.ccaster.com/brookhaven-hospital-update-secrets/","https://www.youtube.com/watch?v=SFwBUCEhJR0"],
"resaltar":["no","tercer","hospital","octubre","dos","prohibido","aprietas","abandonado","verde","cuerpo","humano","botón","fuego","túnel","oscuro","linterna","entrarías","rayo","aldeano"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.14,
"gancho":{"texto_pantalla":"No entres aquí","resaltar":["No"],"promesa":"¿QUÉ ESCONDEN? 😨","tam":128,"sonidos":son(A,'hook'),"secuencia":seq(A,'hook',False)},
"lineas":["No entres al tercer piso de este hospital.",
"Brookhaven lo renovó en octubre y le puso dos pisos más. En el último hay un letrero: prohibido el paso.",
"Pero si empujas, te aprietas y pasas. Adentro todo está abandonado, y hay un líquido verde en el suelo.",
"Según los que ya entraron, en una mesa hay un cuerpo que no parece humano. Y un botón que prende fuego.",
"¿La otra sorpresa? En rayos equis hay un túnel oscuro que sale al otro lado. Lleva linterna.",
"¿Tú entrarías? Sí o no. A las seis: el rayo que cambia a tu aldeano. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿TÚ<br><b>ENTRARÍAS?</b>","respuesta":"SÍ o NO 👇","tam":118,"motivo":"Hoy a las 6: el rayo ⚡","bucle":True,"sonidos":son(A,'cierre'),"secuencia":seq(A,'cierre',False)},
"secretos":[sec(A,"CAMBIÓ EN OCTUBRE","#38bdf8","pisos",[["Prohibido el paso ⛔","prohibido"]]),
sec(A,"SÍ SE PUEDE ENTRAR","#22c55e","pasillo",[["Todo abandonado 🕸️","abandonado"]]),
sec(A,"¿QUÉ HAY EN LA MESA?","#ef4444","mesa",[["No parece humano 👽","humano"],["El botón: fuego 🔥","botón"]]),
sec(A,"EL TÚNEL","#8b5cf6","tunel",[["Lleva linterna 🔦","linterna"]])]}
B='55_aldeano'
v55={"numero":55,"slug":"minecraft_aldeano_rayo","juego":"Minecraft","emoji":"⚡","formato":"uno","archivo":"teylor_minecraft_nunca_5.mp4",
"serie":{"nombre":"NUNCA HAGAS ESTO EN MINECRAFT","n":5,"rotulo":"SUSCRÍBETE para el #6"},
"titulo":"Minecraft: nunca dejes así a tu aldeano ⚡",
"descripcion":"En Minecraft, si un rayo cae a cuatro bloques o menos de un aldeano, se convierte en bruja, y no hay forma de devolverlo: ahora te lanza pociones aunque le hayas comprado antes. El rayo también vuelve al cerdo un piglin zombificado y al creeper, un creeper cargado que explota mucho más fuerte. ¿Cómo lo salvas? Con un pararrayos: tres lingotes de cobre en fila. Ponlo sobre piedra y lejos del aldeano. ¿Ya te pasó? Sí o no 👇 Nunca hagas esto en Minecraft #5. #minecraft #shorts #aldeano",
"etiquetas":["minecraft","aldeano minecraft","bruja minecraft","rayo minecraft","pararrayos minecraft","tormenta minecraft","nunca hagas esto en minecraft","trucos de minecraft","curiosidades de minecraft","minecraft español","creeper cargado","teylor gamers"],
"comentario_fijado":"¿Ya se te volvió bruja un aldeano? Sí o no 👇⚡ El miércoles va el #6 👀",
"color":"#facc15","musica":{"estilo":"chip","compases":17,"brillos":[]},
"resumen":"En Minecraft, un rayo que cae a cuatro bloques o menos de un aldeano lo convierte en bruja para siempre; al cerdo lo vuelve piglin zombificado y al creeper, creeper cargado; se evita con un pararrayos (tres lingotes de cobre) sobre piedra y lejos del aldeano",
"fuentes":["https://minecraft.wiki/w/Thunderstorm","https://minecraft.wiki/w/Witch","https://minecraft.fandom.com/wiki/Lightning_Rod","https://vintageisthenewold.com/faq/how-do-i-protect-my-villagers-from-lightning","https://prenoca.com/en/games/minecraft/guides/minecraft-first-lightning-rod-placement"],
"resaltar":["nunca","aldeano","tormenta","rayo","cuatro","bruja","vuelta","pociones","cerdo","piglin","zombi","creeper","cargado","tres","cobre","pararrayos","piedra","lejos","seis"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.14,
"gancho":{"texto_pantalla":"Nunca lo dejes así","resaltar":["Nunca"],"promesa":"MIRA EN QUÉ SE VUELVE 😱","tam":116,"sonidos":son(B,'hook'),"secuencia":seq(B,'hook',False)},
"lineas":["Nunca dejes a un aldeano en la tormenta.",
"Si un rayo cae a cuatro bloques de él, se convierte en bruja.",
"Y no hay vuelta atrás. No importa cuánto le compraste: ahora te lanza pociones.",
"Y no es el único. El cerdo se vuelve un piglin zombi. Y el creeper, uno cargado, que explota mucho más fuerte.",
"¿Cómo lo salvas? Con tres lingotes de cobre haces un pararrayos. Ponlo sobre piedra, y lejos de él.",
"¿Ya te pasó? Sí o no. El miércoles va el número seis. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿YA TE<br><b>PASÓ?</b>","respuesta":"SÍ o NO 👇","tam":124,"motivo":"El miércoles va el #6 🔔","bucle":True,"sonidos":son(B,'cierre'),"secuencia":seq(B,'cierre',False)},
"secretos":[sec(B,"A 4 BLOQUES","#facc15","rayo",[["Se vuelve bruja 🧙","bruja"]]),
sec(B,"NO HAY VUELTA ATRÁS","#a855f7","bruja",[["Te lanza pociones 🧪","pociones"]]),
sec(B,"NO ES EL ÚNICO","#ec4899","otros",[["Piglin zombi 🐷","piglin"],["Creeper cargado 💥","cargado"]]),
sec(B,"ASÍ LO SALVAS","#f97316","pararrayos",[["3 lingotes de cobre 🟧","cobre"],["Sobre piedra y lejos","piedra"]])]}
for car,v in ((A,v54),(B,v55)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']))
