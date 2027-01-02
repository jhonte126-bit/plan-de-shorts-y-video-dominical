# Datos de los Shorts #58 (la calabaza maldita, NUNCA HAGAS ESTO EN MINECRAFT #6) y #59 (la gata ángel, MISTERIOS DE BROOKHAVEN #5), miércoles 6 de enero.
# Correr desde la raíz del repositorio; volver a correrlo después de grabar las escenas para que "n" quede bien.
import json,os
AQ=os.path.dirname(os.path.abspath(__file__));P=os.path.dirname(os.path.dirname(AQ))+'/videos/'
SON=json.load(open(AQ+'/sonidos58.json')) if os.path.exists(AQ+'/sonidos58.json') else {}
def n(car,seq):
    d=f'{P}{car}/img/{seq}';return len(os.listdir(d)) if os.path.isdir(d) else 1
def seq(car,x,ab=True):
    q={"carpeta":f"img/{x}_seq","n":n(car,x+'_seq'),"brillo":1.06}
    if ab:q["accion"]="abajo"
    return q
def son(car,x):return SON.get(car,{}).get(x,[])
def sec(car,titulo,color,img,pil):return {"titulo":titulo,"color":color,"imagen":img,"pildoras":pil,"vis":[],"sonidos":son(car,img),"secuencia":seq(car,img)}
A='58_calabaza'
v58={"numero":58,"slug":"minecraft_calabaza_maldita","juego":"Minecraft","emoji":"🎃","formato":"uno","archivo":"teylor_minecraft_nunca_6.mp4",
"serie":{"nombre":"NUNCA HAGAS ESTO EN MINECRAFT","n":6,"rotulo":"SUSCRÍBETE para el #7"},
"titulo":"Minecraft: nunca te pongas esta calabaza 🎃",
"descripcion":"Si una calabaza tallada tiene la Maldición de ligamiento, en supervivencia no te la puedes quitar y te tapa casi toda la pantalla. Un casco maldito al menos se rompe con los golpes, pero la calabaza no se gasta: solo sale si mueres, y en modo extremo se queda para siempre. Además, otro jugador te la puede poner con un dispensador si no llevas casco. Para borrar la maldición, ponla en el suelo y rómpela antes de usarla (la piedra de afilar no sirve). Ojo: si tu mundo guarda el inventario al morir, sigue puesta. ¿Se la pondrías a un amigo? Sí o no 👇 Nunca hagas esto en Minecraft #6. #minecraft #shorts #calabaza",
"etiquetas":["minecraft","calabaza minecraft","maldicion de ligamiento","curse of binding","calabaza maldita","nunca hagas esto en minecraft","trucos de minecraft","minecraft español","bromas minecraft","dispensador minecraft","minecraft hardcore","teylor gamers"],
"comentario_fijado":"¿Se la pondrías a un amigo? Sí o no 👇🎃 Hoy a las 6: una gata ángel escondida en Brookhaven 😇",
"color":"#ff8a1f","musica":{"estilo":"chip","compases":18,"brillos":[]},
"resumen":"La calabaza tallada con la Maldición de ligamiento no se puede quitar en supervivencia, tapa casi toda la pantalla, no se gasta como un casco y solo sale al morir (en extremo, nunca); un amigo la puede poner con un dispensador; ponerla en el suelo y romperla borra la maldición",
"fuentes":["https://minecraft.wiki/w/Carved_Pumpkin","https://minecraft.wiki/w/Curse_of_Binding","https://minecraft.fandom.com/wiki/Pumpkin","https://techyorker.com/how-to-remove-carved-pumpkin-with-curse-of-binding/"],
"resaltar":["nunca","calabaza","maldita","maldito","quitar","tapa","pantalla","casco","rompe","gasta","sale","mueres","extremo","siempre","peor","amigo","dispensador","suelo","rómpela","borra","maldición","seis","gata","escondida"],
"retro":False,"imagenes":{},"correcciones":{"sales":"sale","¿Lo":"Lo","peor?":"peor:"},"tempo":1.14,
"gancho":{"texto_pantalla":"No te la pongas","resaltar":["No"],"promesa":"NO TE LA PUEDES QUITAR 😱","tam":120,"sonidos":son(A,'hook'),"secuencia":seq(A,'hook',False)},
"lineas":["Nunca te pongas esta calabaza en Minecraft.",
"Está maldita. En supervivencia, si te la pones, ya no te la puedes quitar. Y te tapa casi toda la pantalla.",
"Un casco maldito al menos se rompe con los golpes. La calabaza no se gasta nunca: solo sale si te mueres.",
"Y en modo extremo se queda para siempre. Lo peor: un amigo te la puede poner con un dispensador.",
"¿Ya la tienes guardada? Ponla en el suelo y rómpela. Así se borra la maldición.",
"¿Se la pondrías a un amigo? Sí o no. A las seis: una gata escondida en Brookhaven. Sígueme, y recuerda:"],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿SE LA PONDRÍAS<br><b>A UN AMIGO?</b>","respuesta":"SÍ o NO 👇","tam":98,"motivo":"Hoy a las 6: una gata ángel 😇","bucle":True,"sonidos":son(A,'cierre'),"secuencia":seq(A,'cierre',False)},
"secretos":[sec(A,"ESTÁ MALDITA","#a855f7","maldita",[["No te la puedes quitar 🔒","quitar"],["Te tapa la pantalla 🎃","pantalla"]]),
sec(A,"NUNCA SE GASTA","#ef4444","gasta",[["El casco sí se rompe 🪖","rompe"],["Solo sale si mueres 💀","mueres"]]),
sec(A,"LA PEOR BROMA","#facc15","amigo",[["En extremo: para siempre","siempre"],["Con un dispensador 😈","dispensador"]]),
sec(A,"ASÍ LA SALVAS","#22c55e","borra",[["Ponla y rómpela ⛏️","rómpela"],["Adiós, maldición ✅","maldición"]])]}
B='59_gata'
v59={"numero":59,"slug":"brookhaven_gata_angel","juego":"Roblox","emoji":"😇","formato":"uno","archivo":"teylor_brookhaven_misterios_5.mp4",
"serie":{"nombre":"MISTERIOS DE BROOKHAVEN","n":5,"rotulo":"SUSCRÍBETE para el #6"},
"titulo":"Brookhaven: hay una gata ángel escondida 😇",
"descripcion":"En Brookhaven, entra al centro comercial (Haven Plaza), sube al segundo piso y busca el gimnasio de Rosie. Detrás de la mesita de la entrada, casi en el piso, hay un dibujo pequeño de una gata con alas de ángel. Es Rosie, la gata del youtuber OnlyOneGam3r (O1G), que hace videos de Brookhaven. Según las wikis del juego, cuando murió, el creador la puso ahí en su honor. En la remodelación de 2025 el dibujo cambió de lugar, pero no lo borraron. En algunos eventos el centro comercial se mueve de sitio. ¿Ya la visitaste? Sí o no 👇 Misterios de Brookhaven #5. #brookhaven #roblox #shorts",
"etiquetas":["brookhaven","roblox","brookhaven rp","secretos de brookhaven","misterios de brookhaven","gata angel brookhaven","rosie brookhaven","gimnasio de rosie","haven plaza","roblox español","brookhaven secretos 2027","teylor gamers"],
"comentario_fijado":"¿Ya visitaste a Rosie? Sí o no 👇😇 Mañana: un animal del agua que se puede ahogar 🐬",
"color":"#f9a8d4","musica":{"estilo":"caricia","compases":16,"brillos":[],"suave":[[10.9,17.5]]},
"resumen":"En el gimnasio de Rosie, segundo piso de Haven Plaza, detrás de la mesita de la entrada, hay un dibujo pequeño de una gata con alas de ángel: es Rosie, la gata del youtuber O1G, puesta por el creador de Brookhaven en su honor cuando murió; en la remodelación de 2025 la cambiaron de lugar",
"fuentes":["https://solve.bhmystery.com/casebook/interesting/special_messages/","https://brookhaven.fandom.com/wiki/Haven_Plaza","https://brookhaven.fandom.com/wiki/Secrets_and_Easter_Eggs","https://games.gg/brookhaven-rp/guides/brookhaven-rp-secrets-easter-eggs/","https://bloxodes.com/wiki/brookhaven-rp/secrets"],
"resaltar":["gata","ángel","escondida","centro","comercial","segundo","gimnasio","Rosie","detrás","mesita","piso","dibujo","alas","existió","verdad","youtuber","murió","escondió","honor","remodelaron","borraron","mudaron","mañana","ahogar"],
"retro":False,"imagenes":{},"correcciones":{},"tempo":1.14,
"gancho":{"texto_pantalla":"Mira quién se esconde","resaltar":["esconde"],"promesa":"Y EXISTIÓ DE VERDAD 😇","tam":108,"sonidos":son(B,'hook'),"secuencia":seq(B,'hook',False)},
"lineas":["Hay una gata ángel escondida en Brookhaven.",
"Entra al centro comercial, sube al segundo piso y busca el gimnasio de Rosie.",
"Mira detrás de la mesita de la entrada, casi en el piso. Hay un dibujo pequeño: una gata con alas de ángel.",
"Es Rosie, y existió de verdad. Era la gata de un youtuber de Brookhaven. Cuando murió, el creador del juego la escondió ahí, en su honor.",
"Después remodelaron todo el centro comercial. Pero a Rosie no la borraron: la mudaron a su gimnasio.",
"¿Ya la visitaste? Sí o no. Mañana: un animal del agua que se puede ahogar. Sígueme."],
"pausas":{"entre_lineas":0.17,"dentro":0.11,"inicio":0.04},
"cierre":{"pregunta":"¿YA LA<br><b>VISITASTE?</b>","respuesta":"SÍ o NO 👇","tam":112,"motivo":"Mañana: un animal del agua 🐬","bucle":True,"sonidos":son(B,'cierre'),"secuencia":seq(B,'cierre',False)},
"secretos":[sec(B,"CÓMO LLEGAR","#38bdf8","entra",[["Segundo piso ⬆️","piso"],["Gimnasio de Rosie 💪","Rosie"]]),
sec(B,"CASI EN EL PISO","#facc15","mesita",[["Detrás de la mesita 👀","mesita"],["Con alas de ángel 😇","alas"]]),
sec(B,"ROSIE EXISTIÓ","#f472b6","rosie",[["Era la gata de O1G 🐱","youtuber"],["En su honor 🤍","honor"]]),
sec(B,"NO LA BORRARON","#22c55e","muda",[["La cambiaron de lugar 🧳","mudaron"]])]}
for car,v in ((A,v58),(B,v59)):
    os.makedirs(P+car+'/img',exist_ok=True)
    json.dump(v,open(f'{P}{car}/video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(car,len(v['titulo']),[len(p[0]) for s in v['secretos'] for p in s['pildoras']],len(v['descripcion']))
