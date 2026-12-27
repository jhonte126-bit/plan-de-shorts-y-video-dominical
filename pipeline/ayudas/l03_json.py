import json
import os
D=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/videos/L03_historia_cod/'
T=json.load(open(D+'timing.json'));L=[l['s'] for l in T['lines']];V=json.load(open(D+'video.json'))
base={k:V[k] for k in('largo','numero','slug','juego','color','tempo','lineas','pausas') if k in V}
A=.45   # el capítulo entra un poco antes que la voz
cap=[('Los despidieron','#22c55e'),('El hijo de Spielberg','#38bdf8'),('La oficina vacía','#f59e0b'),('El asesino de Medal of Honor','#ef4444'),('Nadie pelea solo','#22c55e'),('Una guerra más','#a78bfa'),('“Es una locura”','#f97316'),('Zombis a la hora del almuerzo','#84cc16'),('Proyecto Icebreaker','#38bdf8'),('310 millones en un día','#facc15'),('La venganza','#ef4444'),('Volver a la vida','#22d3ee'),('El asesino y el Óscar','#c9a15a'),('69.000 millones','#facc15'),('Vince Zampella','#e2e8f0')]
C=[{'t':round(L[i]-(A if i else 0),3),'titulo':n,'color':c} for i,(n,c) in enumerate(cap)]
R='''0 trampilla|4.3 dinero|8.7 dinero2|13.1 calle|21.3 of_fuga|25.4 archivo|28.3 renace 1.3|30.1 nino1
@1 set|39 nino2|44.6 nino3|52.5 medalla|59.8 pc|63.5 ocupado|67.8 tulsa
@2 of_joven|83.3 clima|89.4 playa1|94 playa2|98.1 pastel|105 plan|110.3 lideres|115.5 of_fuga_b|117.6 of_vuelve|123.2 equipo
@3 cinta|135.5 hundir|143.3 tarjeta|150 trato|157.5 asesino
@4 torre|177.5 dospantallas|184.5 heroe|189.2 tres|198 riel|208.7 mudanza|213 c2003|218.7 compra|230.2 guarda
@5 no|241.3 firma|249.8 consola|260.8 telefono|264.6 crece|269.2 escondite|275.1 prueba|285.0 tres4
@6 barras|301.4 moderna|304.1 locura|311.6 graficas|316.1 pelea|319.3 c2007|324 niveles|332.5 copias|336.5 pila
@7 relevo|355 isla|359.6 animacion|368 almuerzo|378.6 mudo|382.95 directivos|393.3 secreto|399.2 puertaz
@8 pulso|413.7 firma2|423.8 clausula|430.9 archivo|437.6 rompehielos|440 rompehielos_b|441.8 espia|448.9 trapos|459.3 candado|465.6 simulacro|473.9 testigo
@9 of_joven_b|482.4 c2009|485.85 fila|493 escala|503.1 fiesta|506.3 sala|514.5 celulares|521.2 despedidos|525.2 juzgado
@10 acusa|540.9 balanza|548.6 of_renuncia|556 sigue|563.6 c2011|567 carrera|575.2 cheque|580.6 acuerdo|586.2 confid
@11 renace|599.5 tubo|605.7 puente|609.5 dos|613.2 robot|618.7 aplastado|626.6 dislikes|635.3 gratis|641.9 salto
@12 caida|656.8 cajon|661.3 vr|667 abrazo|670.5 francia|677 gala
@13 responde|695.2 calles|704.4 montana|713 abre|719.3 copias500|723 of_final
@14 tributo|738 repisa4|744.05 jugadores|748.5 comenta|752 arcade|762.01 final'''
tom=[]
for x in R.replace('\n','|').split('|'):
    p=x.split();
    if p[0][0]=='@':
        i=int(p[0][1:]);tom.append({'t':C[i]['t'],'clave':p[1],'ini':-A})
    else:
        o={'t':float(p[0]),'clave':p[1]}
        if len(p)>2:o['ini']=float(p[2])
        tom.append(o)
anos=[[34.2,'1997'],[54.9,'1999'],[75.7,'2001'],[91.2,'2002'],[211.6,'2003'],[257.0,'2005'],[319.6,'2007'],[353.8,'2008'],[431.9,'2009'],[500.2,'2010'],[564.0,'2011'],[575.4,'2012'],[592.0,'2010'],[609.9,'2013'],[613.6,'2014'],[618.6,'2016'],[635.6,'2019'],[652.5,'2013'],[661.4,'2020'],[677.2,'2021'],[689.0,None],[695.6,'2020'],[705.0,'2023'],[719.3,None],[731.0,'2025'],[738.0,None]]
# el año se esconde donde un letrero de la escena queda en esa esquina
for a,b in [(143.4,157.5),(241.4,249.8),(275.2,285.0),(406.95,423.8),(533.45,540.9)]:
    y=[q for q in anos if q[0]<=b][-1]; assert not [q for q in anos if a<=q[0]<=b],(a,b); anos+=[[a,None],[b,y[1],1]]; anos.sort(key=lambda q:q[0])
nom=[dict(t=111.7,d=3.7,x=432,y=120,texto='Jason West',color='#3f8fff'),dict(t=112.95,d=2.45,x=968,y=120,texto='Vince Zampella',color='#ff6a4d'),dict(t=114.1,d=1.35,x=1500,y=120,texto='Grant Collier',color='#34d399')]
citas=[dict(t=449.9,d=6.6,texto='Busca trapos sucios',autor='Según declaró el jefe de sistemas de Activision',y=640,w=1150)]
notas=[dict(t=9.0,d=3.9,texto='Según la propia Activision'),dict(t=64.0,d=3.4,texto='Según cuentan quienes estuvieron ahí'),dict(t=442.2,d=6.4,texto='Según su declaración en el juicio'),dict(t=488.9,d=3.9,texto='4.700.000 copias en 24 horas'),dict(t=506.8,d=5.6,texto='Según la demanda de West y Zampella'),dict(t=641.9,d=5.8,texto='Apex Legends: 25 millones de personas en una semana',y=150)]
ef={'trampilla':[[1.62,'bloque',.8],[2.2,'fallo',.4]],'dinero':[[.1,'moneda',.5],[2.7,'moneda',.7]],'calle':[[3.52,'rayo',.35]],'archivo':[[1.2,'papel',.6],[3.6,'papel',.7]],
'medalla':[[2.85,'bloque',.5],[5.0,'globo',.4]],'pc':[[2.3,'bloque',.7]],'ocupado':[[2.91,'madera',.45]],'clima':[[2.6,'aire',.4]],'playa1':[[.6,'explosion',.3]],'playa2':[[.4,'explosion',.3]],'plan':[[.5,'lapiz',.6]],'equipo':[[3.35,'bloque',.4],[3.5,'globo',.4]],
'set':[[1.05,'madera',.35]],'hundir':[[2.2,'agua',.6],[5.0,'agua',.45]],'tarjeta':[[5.0,'rayo',.45]],'trato':[[.9,'moneda',.5]],'torre':[[2.4,'ascensor',.4]],'heroe':[[1.4,'disparo',.35]],'mudanza':[[.1,'motor',.45]],'compra':[[4.35,'moneda',.7],[9.75,'cajita',.45]],'guarda':[[2.6,'ascensor',.35]],
'no':[[4.05,'niega',.7]],'firma':[[2.6,'lapiz',.6]],'consola':[[1.4,'ascensor',.4],[8.9,'niega',.4]],'telefono':[[.3,'telefono',.6],[1.6,'telefono',.55]],'escondite':[[2.3,'disparo',.35]],'prueba':[[2.6,'fallo',.4]],'tres4':[[3.0,'moneda',.5]],
'barras':[[3.3,'salto',.4],[5.2,'salto',.4]],'moderna':[[1.72,'rayo',.4]],'locura':[[2.6,'niega',.5]],'graficas':[[.4,'papel',.5]],'niveles':[[1.2,'retro',.4],[4.4,'retro',.4]],'copias':[[1.0,'salto',.35]],'pila':[[3.4,'globo',.4]],
'relevo':[[8.6,'aire',.4]],'animacion':[[6.82,'susto',.6]],'almuerzo':[[2.7,'bloque',.3],[3.9,'bloque',.3],[5.1,'bloque',.3],[6.3,'bloque',.3],[7.6,'susto',.35]],'mudo':[[1.8,'niega',.35]],'directivos':[[5.2,'papel',.5],[6.6,'papel',.5]],'secreto':[[.8,'madera',.25]],'puertaz':[[1.75,'susto',.6]],
'pulso':[[5.0,'bloque',.6]],'firma2':[[2.6,'lapiz',.6],[4.6,'moneda',.5],[6.6,'moneda',.5]],'clausula':[[4.0,'idea',.3]],'rompehielos':[[.2,'bloque',.4],[1.4,'madera',.35]],'espia':[[2.2,'ascensor',.15],[5.4,'ascensor',.15]],'trapos':[[3.0,'papel',.4]],'candado':[[3.05,'niega',.7]],'simulacro':[[.1,'telefono',.5],[.9,'telefono',.5],[1.7,'telefono',.5],[4.4,'aire',.6]],'testigo':[[.1,'madera',.25]],
'escala':[[1.8,'moneda',.5],[5.5,'moneda',.55],[8.9,'moneda',.7],[9.3,'bloque',.6]],'fiesta':[[.1,'globo',.5]],'sala':[[.05,'apagon',.6]],'celulares':[[3.5,'niega',.4],[5.05,'bloque',.7]],'despedidos':[[.5,'papel',.5],[2.6,'golpe_',.9]],'juzgado':[[6.2,'moneda',.5]],
'acusa':[[3.6,'susto',.4]],'balanza':[[2.8,'bloque',.6],[6.4,'bloque',.8]],'carrera':[[.05,'aire',.4],[3.2,'globo',.5],[5.8,'salto',.4]],'cheque':[[.3,'papel',.5],[1.7,'moneda',.6]],'acuerdo':[[3.0,'papel',.4]],'confid':[[3.32,'bloque',.7]],
'renace':[[2.45,'portal',.6]],'tubo':[[1.2,'moneda',.5],[2.4,'moneda',.4],[3.6,'moneda',.4],[.3,'agua',.3]],'puente':[[1.6,'idea',.4]],'robot':[[.8,'explosion',.6],[3.3,'bloque',.4],[4.2,'bloque',.4]],'aplastado':[[4.6,'bloque',.8],[6.0,'bloque',.9]],'dislikes':[[2.6,'fallo',.4]],'gratis':[[2.8,'bloque',.6],[4.4,'globo',.6]],'salto':[[.05,'aire',.5]],
'caida':[[3.4,'agua',.25],[7.0,'bloque',.6]],'cajon':[[.05,'madera',.25],[2.1,'bloque',.6]],'vr':[[.5,'portal',.35],[4.9,'idea',.5]],'francia':[[.1,'cajita',.35]],'gala':[[2.4,'globo',.5]],'responde':[[3.0,'bloque',.8]],'calles':[[8.6,'moneda',.5]],'montana':[[3.4,'bloque',.5]],'copias500':[[.2,'papel',.4],[1.0,'moneda',.6]],
'repisa4':[[.78,'ascensor',.18],[2.98,'ascensor',.18],[3.87,'ascensor',.18],[4.87,'ascensor',.18]],'arcade':[[.3,'retro',.4],[5.0,'retro',.3]]}
for k in ef: ef[k]=[[a,'bloque' if n=='golpe_' else n,v] for a,n,v in ef[k]]
titulo='Crearon Call of Duty y los despidieron | La historia completa'
def mm(t):
    t=int(round(t));return f'{t//60}:{t%60:02d}'
caps='\n'.join(f"{mm(0 if i==0 else c['t'])} {c['titulo'].replace('“','').replace('”','')}" for i,c in enumerate(C))
desc=f'''Vendieron 310 millones de dólares en un solo día. Menos de 4 meses después, los dos jefes del estudio estaban en la calle.

Esta es la historia real de Call of Duty: el niño que jugaba GoldenEye, la oficina que quedó vacía en Tulsa, el plan secreto llamado Icebreaker, los zombis que nadie pidió y el estudio que volvió de la muerte.

CAPÍTULOS
{caps}

Suscríbete: cada domingo, la historia completa de un videojuego.

FUENTES
Documentos y testimonios del juicio West y Zampella contra Activision (vía Ars Technica, GameSpot, Polygon y Kotaku), GamesRadar (historia oral de Infinity Ward), IGN, Game Informer, CNET, Wikipedia (con sus fuentes), Guinness World Records y comunicados de Activision, Electronic Arts y Microsoft.
Cuando algo solo lo cuenta una de las partes, en el video se dice "según".

Las escenas son recreaciones 3D hechas para este video: no son imágenes reales ni del juego. La voz es sintética.
Call of Duty, Medal of Honor, Titanfall, Apex Legends y las demás marcas pertenecen a sus dueños. Este video es informativo y no tiene relación con ellos.

#CallOfDuty #HistoriaDeLosVideojuegos #TeylorGamers'''
V=dict(base,modo='documental',titulo=titulo,capitulos=C,tomas=tom,anos=anos,nombres=nom,citas=citas,notas=notas,efectos=ef,outro_t=748.6,
 resaltar='despidieron despedían zombis zombi icebreaker rompehielos colette óscar respawn gratis microsoft titanfall warzone locura vacía goldeneye spielberg asesino tornado stalingrado secreto confidencial demanda demandaron resistencia battlefield apex zampella west collier tulsa activision regalo tarjeta apagado simulacro fumigación sucios trapos'.split(),
 musica=dict(animos=['misterio','curioso','curioso','tension','epico','curioso','tension','zombi','tension','epico','tension','triunfo','misterio','epico','triste'],cambios=[[117.6,'misterio'],[213.0,'triunfo'],[319.3,'triunfo'],[506.3,'misterio'],[548.6,'triste'],[563.6,'epico'],[609.5,'epico'],[667.0,'triunfo'],[704.4,'triunfo'],[748.5,'curioso'],[752.0,'arcade']],silencios=[[523.55,525.0]],final=20),
 final=dict(arriba='GRACIAS POR VER',abajo='El próximo domingo: otra historia',video='MIRA OTRA HISTORIA'),
 etiquetas=['call of duty','historia de call of duty','infinity ward','activision','vince zampella','jason west','modern warfare 2','medal of honor','respawn entertainment','titanfall','apex legends','warzone','zombies call of duty','historia de los videojuegos','documental videojuegos','call of duty español','proyecto icebreaker','teylor gamers'],
 descripcion=desc,comentario_fijado='¿Cuál fue tu primer Call of Duty? 👇 Y dime qué capítulo te sorprendió más (el de los zombis a la hora del almuerzo es difícil de superar 🧟). El próximo domingo: un juego de peleas tan violento que cambió las reglas.')
json.dump(V,open(D+'video.json','w'),ensure_ascii=False,indent=1)
print(len(tom),'tomas',len(desc),'letras;',len(titulo),'título');print(caps)
