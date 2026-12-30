# Arma videos/L04_historia_mk/video.json (documental de Mortal Kombat). Tomas: l04_tomas.txt
import json,os,re
A0=os.path.dirname(os.path.abspath(__file__));D=os.path.dirname(os.path.dirname(A0))+'/videos/L04_historia_mk/'
T=json.load(open(D+'timing.json'));L=[l['s'] for l in T['lines']];LI=json.load(open(D+'lineas.json'));LI=LI['lineas'] if isinstance(LI,dict) else LI
A=.45
cap=[('El actor que no estuvo','#facc15'),('Entraron de noche','#38bdf8'),('El plan Van Damme','#f59e0b'),('El cuarto de los trastos','#22d3ee'),('Un solo ninja','#facc15'),('Acábalo','#ef4444'),('La noche de los Bulls','#ef4444'),('El ninja que nadie conocía','#22c55e'),('El lunes mortal','#f97316'),('Sudor gris','#cbd5e1'),('El juicio de los videojuegos','#c9a15a'),('Tres mil dólares','#34d399'),('Treinta y tres millones','#a78bfa'),('La Corte Suprema','#c9a15a'),('La lotería','#facc15')]
C=[{'t':round(L[i]-(A if i else 0),3),'titulo':n,'color':c} for i,(n,c) in enumerate(cap)]
tom=[];CL=set()
for l in open(A0+'/l04_tomas.txt'):
    m=re.match(r'@(\d+) mk\d: (.*)',l.strip())
    for j,x in enumerate(m[2].split('|')):
        t,k=x.split();i=int(m[1]);CL.add(k)
        tom.append({'t':C[i]['t'],'clave':k,'ini':-A} if j==0 and i else {'t':float(t),'clave':k})
anos=[[1.7,'1991'],[19.5,'1993'],[24.2,None],[39.6,'1991'],[315.6,'1992'],[349.9,'1993'],[359.4,None],[364.7,'1992'],[409.8,'1995'],[417.8,None],[423.3,'1993'],[568.2,'1994'],[583.4,None],[607.7,'1997'],[616.4,'2023'],[627.2,None],[633.3,'1995'],[648.9,None],[651.8,'1999'],[662.9,'2009'],[685.1,'2011'],[728.6,None],[737.2,'2023'],[765.0,None]]
OCULTA=[]   # tramos donde un letrero de la escena queda en la esquina del año
if os.path.exists(A0+'/l04_oculta.json'):OCULTA=json.load(open(A0+'/l04_oculta.json'))
for a,b in OCULTA:
    y=[q for q in anos if q[0]<=b][-1];anos=[q for q in anos if not a<=q[0]<=b]+[[a,None]]+([[b,y[1],1]] if y[1] else []);anos.sort(key=lambda q:q[0])
notas=[dict(t=150.4,d=2.7,texto='Una Hi-8, de las de grabar cumpleaños'),dict(t=255.6,d=3.2,texto='31 años y 20 días con la misma voz'),dict(t=337.2,d=1.9,texto='Lo contó Tobias en su blog'),dict(t=356.9,d=2.3,texto='1993, en Estados Unidos'),dict(t=516.2,d=4.2,texto='Según varias fuentes'),dict(t=704.6,d=3.9,texto='Audiencia: 2 de noviembre de 2010'),dict(t=717.4,d=4.1,texto='Sentencia: 27 de junio de 2011')]
ef='''abre rayo 1.0 .6 explosion 1.02 .45|trato bloque .6 .7 niega .5 .4|cuarto madera .5 .3|dosc moneda .4 .4|senado madera .3 .3|mascara0 susto .7 .4|errorp rayo 1.1 .5 fallo .3 .3|patio papel .8 .35|vuelve campanitas 3.0 .4
sala retro .6 .4|filas retro 1.0 .3 moneda 2.4 .35|midway bloque .9 .35|duo lapiz 3.0 .4|imagina rayo 1.0 .4 bloque 2.3 .5 fuego 4.0 .4|amigos aire .8 .35 aire 2.4 .3|noche madera 1.2 .3|cinta cajita .3 .35 retro 1.4 .3|jefesno niega 1.8 .7
seguro bloque 2.35 .6|cine ascensor .6 .2 moneda 4.2 .35|furioso bloque .68 .6 bloque 1.58 .6 bloque 2.48 .6 bloque 3.38 .6 papel 3.2 .5 bloque 5.68 .5 bloque 6.38 .6|versiones lapiz .6 .5 portal 1.7 .35 niega 3.0 .45 papel 7.6 .6|vacio apagon .6 .5|insisten madera 1.2 .5 idea 4.5 .5|si campanitas .72 .5 bloque .72 .6 aplauso 1.0 .3|actor aplauso .3 .25 bloque 5.42 .8|jc bloque 2.0 .7 bloque 2.5 .7
closet madera .9 .4 bloque 1.5 .6 bloque 1.9 .6|impro ascensor .8 .25 aire 2.0 .3|caida aire .5 .5 bloque 1.27 .9|palo bloque 1.08 .5 bloque 2.48 .5 bloque 3.68 .5 globo 4.55 .35 globo 5.3 .35|puno bloque 1.07 .7 bloque 2.57 .7 bloque 4.07 .7|cuadros retro 1.0 .3 papel 2.6 .5|tienda cajita .4 .3 aire 2.5 .35|pega sello 4.88 .5 burbujas 1.0 .3|quita estira .3 .5 globo 1.34 .7|goro madera 3.6 .25 madera 4.6 .25 globo 5.0 .3 rugido 1.0 .3
memoria fallo 2.6 .4 bloque 3.68 .7|truco idea 1.0 .4 cristal 4.4 .35|tres fuego .3 .5 cristal 2.2 .5 gotera 4.1 .5|dibuja lapiz .6 .5 lapiz 2.6 .4|enemigos bloque 1.0 .5 rayo 2.35 .5|lazo aire 1.8 .3 niega 3.9 .4|cuerda aire 1.4 .5 bloque 3.6 .6|grito resortera .8 .4 aire 3.6 .4 bloque 4.0 .7 bloque 5.55 .6|voz retro .5 .25|record sello 2.1 .5 aplauso 2.5 .5
mareado bloque .3 .5 bloque .7 .5 bloque 1.1 .5 bloque 1.5 .6 cascabel 2.0 .4 bloque 4.34 .8|boonjuega retro .6 .35 fallo 2.0 .3 idea 6.5 .4|frase madera 1.0 .3 lapiz 5.2 .3|finish explosion .16 .5 rayo .16 .5|finales bloque .8 .6 fuego 1.6 .4 bloque 1.98 .6 bloque 3.28 .7|misterio papel 3.4 .4|sinnombre papel .8 .5 papel 2.6 .5 papel 4.2 .5|rechazo niega .75 .4 niega 1.6 .35 niega 2.5 .45|pizarra lapiz .6 .6 lapiz 4.0 .6|ritchie idea 2.8 .3 explosion 5.0 .6 fuego 5.4 .4
primera ascensor .5 .25 retro 2.4 .35|bulls aplauso .2 .5 globo 1.6 .4 globo 3.0 .35|cierran campanitas 1.0 .2 moneda 3.4 .3|suelo moneda 1.0 .4 moneda 2.3 .5|lista bloque 1.5 .6 aplauso 1.6 .35|miles bloque .5 .4 bloque 1.4 .4 idea 3.5 .3|dosmaq moneda 4.2 .4 aplauso 6.9 .4
secreto madera 1.4 .4 portal 3.2 .35|revista papel .4 .5 sello 6.3 .6|ideab idea .95 .5|foso agua 1.9 .4 portal 2.0 .4|puente aire .6 .2 bloque 1.08 .5 bloque 2.48 .5 bloque 3.68 .5 bloque 4.68 .5 rayo 6.5 .5 portal 7.0 .4|trampa fallo 1.4 .4 moneda 4.3 .4|ermacs retro 1.6 .4 portal 5.4 .3|macros bloque .62 .5 bloque 3.2 .6 retro 4.2 .3|insis globo .3 .3 niega .8 .4 rayo 5.05 .7|ermac campanitas 1.0 .3
casas motor .3 .3 cajita 1.5 .4|lunes papel .5 .4 bloque 5.45 .6 explosion 5.6 .5|anuncios globo .5 .35 globo 1.0 .35 globo 1.5 .35 globo 2.0 .35 papel 3.7 .4|llamadas telefono .2 .5 telefono 1.8 .5 telefono 3.4 .45|bolsa telefono .3 .3 papel 1.9 .4 moneda 4.6 .4|duerme gotera .8 .2|fabrica motor .3 .35 bloque 1.4 .3 bloque 2.6 .3 bloque 3.8 .3|tresm moneda .6 .5 bloque 2.1 .6
gris sello 7.05 .5 niega 2.6 .4 agua 5.4 .3|revision sello .5 .5 sello 1.35 .5 sello 2.2 .5 campanitas 3.05 .35|esqueleto fuego .9 .7 cascabel 2.4 .4 campanitas 4.5 .3|escondio madera 1.5 .4 bloque 1.68 .5 portal 4.7 .5|clave niega 2.1 .35 retro 7.2 .4 retro 9.0 .4 portal 12.2 .5|disco guitarra .6 .45|cuadernos lapiz .4 .5 papel 3.4 .5 globo 5.6 .3|cincoauno moneda 1.3 .4 moneda 3.2 .4 moneda 3.7 .4 moneda 4.2 .4 moneda 4.7 .4 moneda 5.2 .45 bloque 5.35 .6
nino burbujas .5 .3|espantado susto .95 .6 madera 2.6 .4|senado2 madera .3 .3 bloque 3.74 .5 retro 5.0 .3|acusados susto 2.3 .6|cartas papel 4.4 .5 papel 5.4 .5 telefono 5.0 .3 globo 6.6 .4 globo 8.1 .4|crecen globo .5 .35 globo 1.0 .35 globo 1.5 .35 globo 2.0 .35|cambia aire .6 .35 globo 1.95 .5|reglas bloque 2.5 .9 bloque 3.97 .8|esrb sello 1.0 .4 bloque 4.9 .5 bloque 6.4 .5 bloque 8.0 .5|mkdos bloque 2.9 .6 campanitas 3.4 .35
espera gotera 1.0 .2 gotera 3.0 .2|escoger moneda 1.85 .5 bloque 3.75 .6|promesa bloque 4.95 .5|letrachica papel .4 .5 sello 2.4 .5|juicio bloque 2.3 .9 bloque 2.55 .8|ferreteria madera 1.2 .3 gotera 3.6 .35|mocap rayo 1.6 .4 portal 3.85 .4|gracias campanitas 2.0 .35
pelicula ascensor .3 .25 moneda 2.4 .5 aplauso 5.2 .5|otravez telefono .5 .35 niega 3.55 .6 madera 6.8 .4 rayo 7.4 .4|vacias apagon .5 .5 apagon 1.5 .4|seva madera 1.4 .3 bloque 5.38 .5 sello 6.65 .6|hunde agua .3 .5 agua 3.0 .4 fallo 5.05 .5|warner papel 1.2 .3 bloque 2.95 .5 bloque 4.3 .5 bloque 5.5 .5|balanza madera 1.2 .4 bloque 7.7 .8 moneda 7.9 .6
nether portal 1.15 .5 moneda 7.3 .4 bloque 7.75 .5|corte madera .5 .3|kagan madera .6 .25 globo 4.15 .4|asistentes bloque 1.05 .3 burbujas 3.2 .4|votos bloque .9 .6 bloque 1.6 .5|washington aire .5 .3 bloque 3.85 .6 aplauso 5.3 .6|cien moneda .6 .5 bloque 6.4 .6 aplauso 6.6 .5
mk1 explosion 1.7 .4 ascensor 4.45 .3|esta sello .8 .3 bloque 3.32 .8 aplauso 3.6 .4|loteria burbujas .4 .4 campanitas 1.9 .5|sihubiera aire .8 .4 aire 2.4 .4 aire 4.2 .4|puertano niega .5 .3 madera 1.6 .4 campanitas 2.0 .5|escoge retro .3 .35 globo 2.1 .4|proximo salto .8 .3 lapiz 3.0 .4 bloque 5.72 .5|final campanitas .4 .25'''
EF={}
for x in ef.replace('\n','|').split('|'):
    p=x.split();k=p[0];assert k in CL,k;q=p[1:];assert len(q)%3==0,x
    EF[k]=[[float(q[i+1]),q[i],float(q[i+2])] for i in range(0,len(q),3)]
print('escenas sin sonido propio:',sorted(CL-set(EF)))
titulo='Mortal Kombat iba a ser un juego de Van Damme | La historia completa'
def mm(t):
    t=int(round(t));return f'{t//60}:{t%60:02d}'
caps='\n'.join(f"{mm(0 if i==0 else c['t'])} {c['titulo']}" for i,c in enumerate(C))
desc=f'''El trato con una estrella de cine no se cerró, y cuatro personas terminaron haciendo uno de los juegos de pelea más famosos del mundo en un cuarto lleno de trastos.

Esta es la historia real de Mortal Kombat: la noche en que entraron a escondidas a grabar, el ninja que nació de un cambio de color, el personaje que existe porque el público se equivocó, el día que llegó al Senado y el actor que volvió 32 años después.

CAPÍTULOS
{caps}

Suscríbete: cada domingo, la historia completa de un videojuego.

FUENTES
MEL Magazine (historia oral de Mortal Kombat), The Digital Antiquarian (transcripción de la audiencia del Senado, 1993), Wikipedia (con sus fuentes), Smithsonian Magazine, Mental Floss, Syfy Wire, GameSpot, Game Developer, PC Gamer, Den of Geek, Gematsu, The Numbers, Guinness World Records, la sentencia Brown contra EMA (2011) y comunicados de Warner Bros. Games.
Cuando algo solo lo cuenta una persona, en el video se dice quién lo contó.

Las escenas son recreaciones 3D hechas para este video: no son imágenes reales ni del juego. La voz es sintética.
Mortal Kombat, Street Fighter, NBA Jam y las demás marcas pertenecen a sus dueños. Este video es informativo y no tiene relación con ellos.

#MortalKombat #HistoriaDeLosVideojuegos #TeylorGamers'''
V=dict(largo=True,numero=104,slug='L04_historia_mk',juego='Mortal Kombat',color='#facc15',tempo=1.0,lineas=LI,pausas={"entre_lineas":1.5,"dentro":0.3,"inicio":0.04},
 modo='documental',titulo=titulo,capitulos=C,tomas=tom,anos=anos,nombres=[],citas=[],notas=notas,efectos=EF,outro_t=768.3,
 resaltar='damme trastos senado máscara error código escondidas ninjas no sí furioso lentes cage clóset cámara palo ojos cintura pegamento goro muñeco truco amarillo scorpion azul sub-zero verde flojos enemigos lazo cuerda here boon guinness mareado finish him fatalities pizarra kombat pinball bulls monedas uno doscientas veinticuatro secreto mentira reptile luna trampa ermacs ermac equivocó lunes mortal bolsa cartuchos gris sudor huesos escondió sangre clave cuadernos cinco espantado senadores reglas esrb nintendo sega máquina contrato perdieron plomería pesina fabuloso película fighter vacías fracaso quiebra warner netherrealm corte kagan icónico siete ganó lotería'.split(),
 musica=dict(animos=['misterio','arcade','curioso','curioso','misterio','tension','arcade','misterio','epico','curioso','tension','triste','epico','epico','curioso'],
  cambios=[[71.8,'misterio'],[123.0,'triunfo'],[190.7,'misterio'],[213.2,'epico'],[219.6,'curioso'],[229.2,'epico'],[291.3,'curioso'],[308.5,'epico'],[322.1,'tension'],[330.0,'curioso'],[339.1,'triunfo'],[394.6,'zombi'],[408.4,'arcade'],[436.9,'misterio'],[450.0,'arcade'],[482.5,'misterio'],[506.4,'arcade'],[568.1,'triunfo'],[616.3,'triunfo'],[648.9,'triste'],[666.5,'tension'],[694.6,'tension'],[721.9,'triunfo'],[745.4,'triunfo'],[758.1,'misterio'],[765.1,'triunfo'],[768.3,'arcade']],
  silencios=[[122.35,123.05],[278.1,278.9],[347.9,348.65]],final=20),
 final=dict(arriba='GRACIAS POR VER',abajo='El próximo domingo: otra historia',video='MIRA OTRA HISTORIA'),
 etiquetas=['mortal kombat','historia de mortal kombat','mortal kombat historia completa','van damme','johnny cage','scorpion','sub zero','ed boon','john tobias','reptile','ermac','fatality','mortal kombat 1','midway','netherrealm','historia de los videojuegos','documental videojuegos','teylor gamers'],
 descripcion=desc,comentario_fijado='¿A quién escogías tú en Mortal Kombat? 👇 Yo quiero ver quién gana: ¿Scorpion o Sub-Zero? 🔥❄️ El próximo domingo: un juego que seguro has tenido en el celular.')
assert len(LI)==15 and len(C)==15 and sorted(t['t'] for t in tom)==[t['t'] for t in tom]
json.dump(V,open(D+'video.json','w'),ensure_ascii=False,indent=1)
print(len(tom),'tomas',len(desc),'letras;',len(titulo),'título',len(','.join(V['etiquetas'])));print(caps)
