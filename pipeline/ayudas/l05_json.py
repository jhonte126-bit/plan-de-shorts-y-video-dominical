# Arma videos/L05_historia_subway/video.json (documental de Subway Surfers). Tomas: l05_tomas.json (sale de las líneas X(...) de su1…su6.html)
import json,os
A0=os.path.dirname(os.path.abspath(__file__));D=os.path.dirname(os.path.dirname(A0))+'/videos/L05_historia_subway/'
T=json.load(open(D+'timing.json'));L=[l['s'] for l in T['lines']];LI=json.load(open(D+'lineas.json'))['lineas'];A=.45
cap=[('La tarea','#facc15'),('Cuatro compañeros','#38bdf8'),('Dos letras y dos letras','#2dd4bf'),('La llamada','#f59e0b'),('Cinco meses','#a78bfa'),('Con todo y errores','#fb7185'),('La vía torcida','#f97316'),('Una ciudad cada tres semanas','#34d399'),('Lo que se quedó guardado','#22d3ee'),('El día que borraron todo','#ef4444'),('Mil millones','#facc15'),('La historia que nunca pasó','#94a3b8'),('Empezar de cero','#60a5fa'),('No, gracias','#c084fc'),('La mitad de abajo','#f472b6'),('La ciudad que falta','#fbbf24')]
C=[{'t':round(L[i]-(A if i else 0),3),'titulo':n,'color':c} for i,(n,c) in enumerate(cap)]
R=json.load(open(A0+'/l05_tomas.json'));tom=[]
for k,a,b,h in R:
    c=[q['t'] for q in C if abs(q['t']-a)<.02];tom.append({'t':c[0] if c else a,'clave':k})
assert all(any(q['t']==t['t'] for t in tom) for q in C)
anos=[[3.0,'2009'],[13.2,'2012'],[17.2,None],[43.9,'2009'],[93.9,'2010'],[138.8,'2011'],[214.6,'1983'],[217.5,'2011'],[230.5,'2012'],[325.5,None],[356.3,'2013'],[364.6,None],[409.5,'2016'],[424.2,None],[427.2,'2021'],[433.5,None],[487.8,'2018'],[497.4,'2019'],[513.8,'2018'],[524.5,'2020'],[559.1,None],[564.6,'2009'],[565.5,None],[575.6,'2020'],[602.9,None],[604.0,'2022'],[608.6,'2023'],[614.4,None],[633.8,'2021'],[649.9,'2022'],[672.6,'2014'],[676.3,'2022'],[686.2,None],[712.6,'2026'],[729.6,None]]
OCULTA=json.load(open(A0+'/l05_oculta.json')) if os.path.exists(A0+'/l05_oculta.json') else []   # tramos donde un letrero de la escena queda en la esquina del año
for a,b in OCULTA:
    y=[q for q in anos if q[0]<=b][-1];anos=[q for q in anos if not a<=q[0]<=b]+[[a,None]]+([[b,y[1],1]] if y[1] else []);anos.sort(key=lambda q:q[0])
notas=[dict(t=147.1,d=2.6,texto='Se llamaba Bullet Time'),dict(t=251.3,d=2.6,texto='Reseña de 2012'),dict(t=434.2,d=3.4,texto='Con la organización Ecologi'),dict(t=614.5,d=2.5,texto='La marca volvió después con otros juegos'),dict(t=672.2,d=3.0,texto='Se llamaba Duels'),dict(t=724.0,d=2.8,texto='Según PocketGamer.biz, 2026'),dict(t=736.6,d=3.0,texto='Listas de destinos de la comunidad')]
# sonidos: segundo del video, nombre, volumen. Cada uno se asigna solo a la escena que está en pantalla.
ef='''0.1 tren .7|1.5 papel .4|6.0 papel .4|8.9 spray .6|10.0 silbato .5|12.0 ladrido .45|15.6 globo .35|18.9 monedas .4|22.5 idea .4|25.8 mareo .5|28.0 apagon .5|30.3 susto .3|33.3 moneda .4|33.9 niega .4|37.8 idea .3|39.0 retro .35
50.1 lapiz .5|53.0 globo .3|54.3 globo .3|57.9 globo .3|58.7 globo .3|62.8 bloque .35|64.2 spray .45|65.3 lapiz .4|67.7 lapiz .5|70.9 sello .5|73.7 spray .6|74.9 silbato .5|75.9 ladrido .5|77.1 salto .3|79.6 aplauso .5|80.1 campanitas .3|83.7 retro .3|87.2 idea .5|91.6 madera .3
96.8 madera .3|101.2 bloque .4|101.8 bloque .4|104.0 bloque .4|104.7 bloque .4|106.1 explosion .35|109.5 campanitas .4|113.6 lapiz .45|117.6 niega .35|121.2 agua .5|123.8 motor .3|127.3 gotera .5|131.0 salto .4|131.6 salto .4|133.0 fallo .35|136.3 madera .35
141.9 telefono .35|144.1 retro .25|145.6 teclado .5|147.5 rugido .4|150.1 telefono .5|155.5 bloque .4|156.0 bloque .4|156.7 campanitas .5|160.4 idea .3|163.3 aplauso .4|168.2 aire .3|169.3 aire .4|171.4 idea .35|175.6 bloque .6|183.4 telefono .55|186.1 spray .6|186.3 explosion .35
189.1 papel .4|193.0 retro .3|194.7 lapiz .45|198.1 globo .35|200.0 globo .35|200.6 bloque .5|204.6 tren .5|207.0 ascensor .4|211.0 campanitas .25|213.9 spray .5|216.1 sello .45|218.3 moneda .35|221.1 burbujas .5|225.5 aire .3|227.4 aire .35|229.0 fallo .3|231.2 papel .4|233.8 explosion .35|234.7 aplauso .4
239.0 fallo .4|241.3 silbato .3|242.5 aire .5|244.6 globo .35|244.8 globo .35|246.5 monedas .45|250.0 niega .3|254.9 bloque .35|255.2 bloque .35|256.0 fallo .25|261.1 monedas .4|264.2 explosion .3|264.6 aplauso .4|268.1 aire .4|269.1 aire .4|269.8 salto .4|270.8 bloque .4|271.7 idea .3|275.4 niega .4|276.3 rugido .2|280.7 silbato .6|281.3 ladrido .4|283.5 campanitas .4
286.4 susto .3|290.6 idea .3|291.3 portal .4|300.9 madera .5|302.2 estira .5|307.6 campanitas .4|308.9 portal .35|311.5 aplauso .3|313.1 fuego .5|314.5 fallo .5|316.0 papel .4|317.4 rugido .2|320.2 mareo .6|322.2 burbujas .3|325.2 mareo .4|326.4 niega .5|327.8 bloque .5|329.4 idea .4|334.3 mareo .3|337.1 campanitas .35
344.1 retro .25|347.9 portal .4|350.6 bloque .5|351.9 globo .35|352.9 globo .35|354.5 sello .6|356.4 papel .4|358.2 sello .5|359.1 sello .5|359.9 sello .5|360.9 sello .5|362.1 campanitas .5|365.4 papel .5|367.0 papel .4|371.7 idea .35|374.7 globo .35|375.3 globo .35|376.4 globo .35|377.5 globo .35|378.4 globo .35|379.1 globo .35|380.6 explosion .25|382.5 niega .3|384.0 susto .2
391.2 aire .4|395.5 gotera .4|397.7 madera .35|399.6 bloque .4|400.5 bloque .4|401.5 bloque .4|404.5 aplauso .3|406.6 fallo .4|407.8 bloque .6|409.6 globo .4|414.4 campanitas .5|420.4 cristal .25|423.1 niega .5|426.3 idea .5|428.5 aplauso .3|430.4 lapiz .45|432.5 portal .4|436.4 aire .3|437.6 burbujas .35|439.8 burbujas .4|440.4 campanitas .5
443.2 globo .35|444.3 globo .4|447.5 ascensor .35|449.8 sello .4|451.1 papel .4|454.5 moneda .35|457.8 retro .35|461.2 aplauso .4|462.7 susto .3|469.5 apagon .7|471.4 papel .4|472.4 apagon .35|477.5 gotera .35|479.3 teclado .5|480.2 teclado .45|481.3 idea .6|481.6 aplauso .4|483.8 fallo .4|486.2 apagon .5
491.6 bloque .5|494.0 monedas .5|496.3 explosion .45|496.7 aplauso .5|501.0 papel .4|503.1 retro .3|506.9 bloque .5|508.5 campanitas .5|511.0 lapiz .5|513.0 idea .4|514.9 madera .35|515.6 aplauso .3|519.0 cajita .4|521.5 cajita .35
525.9 teclado .5|527.0 teclado .4|535.0 globo .35|535.4 globo .35|538.6 bloque .3|539.4 bloque .3|540.2 bloque .3|543.5 niega .4|545.9 campanitas .3|547.2 spray .4|550.5 papel .4|551.9 sello .5|553.9 papel .4|559.9 sello .7|564.7 retro .3|566.7 bocina .7|568.5 bloque .5|570.5 retro .35|573.2 gotera .3
577.7 papel .4|579.5 papel .5|583.4 campanitas .4|585.7 susto .25|588.9 estira .5|594.6 explosion .35|595.5 madera .5|596.7 bloque .4|597.2 bloque .4|597.8 bloque .5|599.5 fallo .35|605.5 tren .45|607.5 fallo .35|612.5 apagon .5|614.6 bloque .4|614.9 bloque .4|615.5 campanitas .35|616.4 bloque .5|617.0 niega .4
621.9 globo .3|624.9 telefono .45|626.9 telefono .4|629.7 sello .5|630.5 niega .3|637.5 campanitas .3|639.6 bloque .35|641.7 teclado .45|645.3 madera .3|647.6 papel .4|648.9 moneda .5|651.1 sello .55|651.3 aplauso .4|654.3 retro .35|656.1 madera .3
662.1 explosion .3|663.0 aplauso .4|664.0 susto .3|666.6 niega .35|667.5 moneda .3|669.1 globo .3|674.0 madera .35|675.7 fallo .3|678.3 bloque .35|682.7 retro .2|683.6 bloque .35|685.2 retro .3|689.4 niega .5|691.5 globo .3|692.4 idea .4|695.8 aire .35|700.5 burbujas .3|701.7 aplauso .3|703.0 idea .4|704.8 niega .35|706.5 campanitas .4|708.9 ascensor .3
712.7 papel .4|716.2 tren .5|717.2 explosion .35|718.8 monedas .4|721.8 susto .5|724.2 bloque .4|725.5 bloque .4|726.0 campanitas .4|727.6 bloque .5|728.6 bloque .5|731.7 agua .4|735.0 papel .4|739.3 niega .5|740.3 motor .25|742.4 idea .4|743.5 teclado .4|747.4 globo .3|748.9 papel .5|751.3 papel .4|752.1 gotera .4|754.0 spray .6|758.5 bloque .6|758.7 apagon .5|760.6 campanitas .4'''
EF={};fin={k:b for k,a,b,h in R}
for x in ef.replace('\n','|').split('|'):
    t,n,v=x.split();t=float(t);o=[q for q in tom if q['t']<=t+.02][-1];EF.setdefault(o['clave'],[]).append([round(max(0,t-o['t']),3),n,float(v)])
print('escenas sin sonido propio:',len([1 for q in tom if q['clave'] not in EF]),'· sonidos:',sum(map(len,EF.values())))
titulo='Subway Surfers empezó como una tarea | La historia completa'
def mm(t):
    t=int(round(t));return f'{t//60}:{t%60:02d}'
caps='\n'.join(f"{mm(0 if i==0 else c['t'])} {c['titulo']}" for i,c in enumerate(C))
desc=f'''Cuatro compañeros de una escuela de animación tenían que entregar un corto para graduarse. Hicieron el de un muchacho que pinta un tren y sale corriendo. Tres años después, esa escena estaba en millones de celulares.

Esta es la historia real de Subway Surfers: la actualización que mareó a la gente, el día en que alguien borró la empresa entera, el rumor triste que nunca pasó, la oferta de compra de cada semana y por qué el juego sale debajo de tantos videos.

¿Qué ciudad le pondrías tú? Escríbela en los comentarios.

CAPÍTULOS
{caps}

Suscríbete: cada domingo, la historia completa de un videojuego.

FUENTES
Entrevista de Unity a Sylvester Rishøj (2012), charla de Thomas Frøhlich en DevGAMM (2025), minidocumental oficial de SYBO (2023), The Animation Workshop, PocketGamer.biz, mobilegamer.biz, VentureBeat, Android Authority, We Animate, Game World Observer, Danish Founders, Gamigion, India Today y Vishvas News (verificación del rumor), Variety, Polygon, Wikipedia (con sus fuentes) y las listas de destinos de la comunidad (Subway Surfers Wiki y Reddit).
Cuando algo solo lo cuenta una persona, en el video se dice quién lo contó.

Subirse o acercarse a las vías de un tren de verdad es muy peligroso. Eso es solo para el juego.

Las escenas son recreaciones 3D hechas para este video: no son imágenes reales ni del juego. La voz es sintética.
Subway Surfers y las demás marcas pertenecen a sus dueños. Este video es informativo y no tiene relación con ellos.

#SubwaySurfers #HistoriaDeLosVideojuegos #TeylorGamers'''
V=dict(largo=True,numero=105,slug='L05_historia_subway',juego='Subway Surfers',color='#facc15',tempo=1.0,lineas=LI,pausas={"entre_lineas":1.5,"dentro":0.3,"inicio":0.04},
 modo='documental',sin_barrido=True,sonido_cambio=['tren',.62,.85],titulo=titulo,capitulos=C,tomas=tom,anos=anos,nombres=[],citas=[],notas=notas,efectos=EF,outro_t=760.35,
 resaltar='tarea tren guardia perro mareó borró rumor oferta debajo iguales grafiti trainbombing películas sybo celular piratas cajón kiloo nokia temple run corredor ganas vesterport bubble bobble iphone errores empujar dedo atrapar torcían izquierda furiosa mareando curvas escuchar ciudad york world tour cartas uno techos patinaje rey personajes árboles camisetas banco jefe empresa perdón lograron android mundo verdad viral homenaje facebook nunca peligro segunda paz imposible cero metroland solo no cincuenta semana miniclip reto moneda arriba abajo permiso mueve vayas horas city rival filipinas colombia comentarios pereza muchacho domingo suscríbete'.split(),
 musica=dict(animos=['arcade','curioso','curioso','arcade','epico','curioso','misterio','triunfo','misterio','curioso','triunfo','misterio','epico','curioso','misterio','epico'],
  cambios=[[23.5,'misterio'],[36.0,'curioso'],[72.3,'arcade'],[78.0,'triunfo'],[88.3,'curioso'],[107.0,'triunfo'],[122.0,'curioso'],[127.0,'triste'],[134.0,'misterio'],[157.4,'triunfo'],[170.7,'misterio'],[182.9,'arcade'],[212.2,'arcade'],[222.5,'tension'],[233.7,'triunfo'],[259.4,'triunfo'],[272.7,'misterio'],[280.6,'tension'],[305.8,'curioso'],[312.3,'tension'],[328.5,'curioso'],[380.0,'misterio'],[394.3,'arcade'],[405.1,'triste'],[408.4,'curioso'],[424.2,'triunfo'],[452.4,'curioso'],[462.0,'tension'],[481.0,'triunfo'],[482.3,'misterio'],[509.4,'curioso'],[517.5,'triste'],[544.2,'curioso'],[559.1,'triste'],[565.5,'tension'],[591.5,'arcade'],[598.4,'triste'],[603.0,'curioso'],[608.3,'triste'],[632.9,'tension'],[642.9,'triunfo'],[655.1,'misterio'],[657.8,'triunfo'],[663.6,'arcade'],[676.5,'misterio'],[686.4,'curioso'],[702.2,'triunfo'],[707.2,'curioso'],[721.3,'tension'],[729.6,'triunfo'],[732.9,'misterio'],[740.0,'triunfo'],[746.0,'curioso'],[755.0,'misterio'],[760.3,'arcade']],
  silencios=[[183.9,184.35],[469.6,471.1],[477.0,477.9],[543.2,544.1],[560.2,560.85],[616.9,617.6],[739.5,740.0]],final=20),
 final=dict(arriba='GRACIAS POR VER',abajo='El próximo domingo: otra historia',video='MIRA OTRA HISTORIA'),
 etiquetas=['subway surfers','historia de subway surfers','subway surfers historia completa','sybo','kiloo','trainbombing','world tour','subway surfers city','temple run','subway surfers debajo de los videos','juegos de celular','historia de los videojuegos','documental videojuegos','teylor gamers'],
 descripcion=desc,comentario_fijado='¿Qué ciudad le pondrías tú a Subway Surfers? 🚇👇 Revisé todos los destinos y Colombia nunca ha salido 👀 El próximo domingo: el juego que su propio creador borró cuando más dinero le daba 💸')
assert len(LI)==16 and len(C)==16 and [t['t'] for t in tom]==sorted(t['t'] for t in tom)
json.dump(V,open(D+'video.json','w'),ensure_ascii=False,indent=1)
print(len(tom),'tomas',len(desc),'letras;',len(titulo),'título',len(','.join(V['etiquetas'])));print(caps)
