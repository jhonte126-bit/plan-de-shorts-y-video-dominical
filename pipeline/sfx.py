#!/usr/bin/env python3
"""Efectos de sonido sintéticos a partir de events.json (lo escribe render.js).

    python3 sfx.py <carpeta_video>      -> sfx.wav

Golpe grave en el segundo 0 (gancho), whoosh en cada cambio de secreto, pop en cada píldora,
moneda cuando termina un contador y al llegar al cierre, tic de reloj por cada año de una línea de tiempo.
Las escenas 3D pueden pedir sonidos con nombre: resortera, estira, madera, explosion, disparo, fuego,
lapiz, papel, niega, cascabel, idea, motor, cohete, moneda, fallo, portal, rayo, ascensor, apagon, susto, globo,
agua, ladrido, lancha, retro, rugido, guitarra, meteoro, salto, bloque, telefono, cajita, aire, maullido, miau2, ronroneo, burbujas, aplauso, campanitas,
zumbido, zumba2, sello, marchita, miel, gotera, cristal, vapor, grito, grito2, balido, balido2, balido3, cuerno, cuerno2, cuerno3, cuerno4, viento, hielo,
spray, silbato, tren, bocina, teclado, monedas, mareo.
"""
import json, math, os, random, struct, sys, wave

d = os.path.abspath(sys.argv[1])
ev = json.load(open(os.path.join(d, 'events.json')))
SR = 44100
N = int(ev['total'] * SR)
buf = [0.0] * N


def add(t0, samples):
    i0 = int(t0 * SR)
    for k, v in enumerate(samples):
        if 0 <= i0 + k < N:
            buf[i0 + k] += v


def sq(f, dur, vol, decay=18):
    return [vol * (1 if math.sin(2 * math.pi * f * k / SR) >= 0 else -1) * math.exp(-decay * k / SR) for k in range(int(dur * SR))]


def whoosh(dur=0.35, vol=0.35):
    random.seed(1); o = []; lp = 0.0
    for k in range(int(dur * SR)):
        x = k / (dur * SR); a = 0.02 + 0.5 * x; lp += a * (random.uniform(-1, 1) - lp); o.append(vol * lp * math.sin(math.pi * x))
    return o


def pop(vol=0.14):
    o = []; ph = 0.0
    for k in range(int(0.12 * SR)):
        x = k / SR; f = 500 + 3500 * x; ph += 2 * math.pi * f / SR; o.append(vol * (1 if math.sin(ph) >= 0 else -1) * math.exp(-18 * x))
    return o


def golpe(vol=0.9):
    """Impacto grave para el segundo 0: barrido de 110 a 38 Hz más un poco de ruido al inicio."""
    random.seed(7); o = []; ph = 0.0
    for k in range(int(0.55 * SR)):
        x = k / SR; f = 38 + 72 * math.exp(-9 * x); ph += 2 * math.pi * f / SR
        ruido = random.uniform(-1, 1) * math.exp(-60 * x) * 0.5
        o.append(vol * (math.sin(ph) * math.exp(-5 * x) + ruido))
    return o


def moneda(t):
    add(t, sq(988, 0.08, 0.16, 10)); add(t + 0.08, sq(1319, 0.3, 0.16, 8))


for t in ev.get('hits', []): add(t, golpe())
def puno(vol=0.55):  # golpe corto de videojuego de pelea: ruido seco + bajón grave
    n = int(0.16 * SR); o = []; f = 0.0; b = 0.0
    for i in range(n):
        t = i / SR; f += 2 * math.pi * (190 * math.exp(-t * 16) + 55) / SR
        b += 0.45 * (random.uniform(-1, 1) - b)
        o.append(vol * (0.75 * b * math.exp(-t * 38) + 0.7 * math.sin(f) * math.exp(-t * 22)))
    return o
for t in ev.get('punos', []): add(t, puno())
# --- sonidos con nombre para las escenas 3D: "sonidos": [[segundo, "madera"], ...] en el gancho o en un secreto ---
def _n(dur, f):
    return [f(k / SR) for k in range(int(dur * SR))]


def ruido(dur, corte, env, semilla=3):
    """Ruido filtrado (pasa bajos de un polo). corte(x) entre 0 y 1; env(x) es el volumen."""
    random.seed(semilla); o = []; b = 0.0
    for k in range(int(dur * SR)):
        x = k / SR; b += corte(x) * (random.uniform(-1, 1) - b); o.append(b * env(x))
    return o


def suma(*L):
    o = [0.0] * max(len(a) for a in L)
    for a in L:
        for i, v in enumerate(a): o[i] += v
    return o


def tarde(s, a): return [0.0] * int(s * SR) + a


def tono(f, dur, vol, caida):
    ph = 0.0; o = []
    for k in range(int(dur * SR)):
        x = k / SR; ph += 2 * math.pi * f(x) / SR; o.append(vol * math.sin(ph) * math.exp(-caida * x))
    return o


def s_resortera():  # liga que se suelta: vibración que baja + aire
    return suma(tono(lambda x: 210 + 60 * math.exp(-8 * x) + 26 * math.sin(2 * math.pi * 21 * x), 0.42, 0.42, 8), tarde(0.03, ruido(0.4, lambda x: 0.12 + 0.3 * x, lambda x: 0.7 * math.sin(math.pi * min(1, x / 0.4)))))


def s_estira():  # liga que se tensa: chirrido que sube
    return _n(0.55, lambda x: 0.10 * math.sin(2 * math.pi * (150 * x + 170 * x * x)) * math.sin(math.pi * min(1, x / 0.55)) * (0.6 + 0.4 * math.sin(2 * math.pi * 34 * x)))


def s_madera():  # tablas que se rompen y caen: varios golpes secos con tono de madera
    random.seed(5); L = []
    for i in range(13):
        t0 = 0.0 if i == 0 else random.uniform(0.02, 0.75); f = random.uniform(170, 520); v = 0.75 if i == 0 else random.uniform(0.18, 0.45) * (1 - t0 * 0.6)
        L.append(tarde(t0, suma(tono(lambda x, f=f: f * (1 + 0.25 * math.exp(-60 * x)), 0.13, v, 34), ruido(0.07, lambda x: 0.55, lambda x, v=v: v * math.exp(-60 * x), 20 + i))))
    return suma(*L)


def s_explosion():
    return suma(tono(lambda x: 34 + 70 * math.exp(-7 * x), 0.9, 0.75, 4.5), ruido(1.0, lambda x: 0.05 + 0.5 * math.exp(-7 * x), lambda x: 1.1 * math.exp(-4.2 * x), 9))


def s_disparo():
    return suma(ruido(0.5, lambda x: 0.12 + 0.75 * math.exp(-28 * x), lambda x: 0.95 * math.exp(-11 * x), 4), tono(lambda x: 60 + 170 * math.exp(-30 * x), 0.2, 0.55, 16))


def s_fuego():  # crepitar corto
    random.seed(8); L = [ruido(1.3, lambda x: 0.08, lambda x: 0.55 * math.sin(math.pi * min(1, x / 1.3)), 12)]
    for i in range(18): L.append(tarde(random.uniform(0, 1.2), ruido(0.02, lambda x: 0.9, lambda x: 0.3 * math.exp(-160 * x), 40 + i)))
    return suma(*L)


def s_lapiz():  # trazos sobre papel
    return ruido(0.55, lambda x: 0.75, lambda x: 0.13 * abs(math.sin(2 * math.pi * 3.6 * x)) ** 0.7, 6)


def s_papel():
    return ruido(0.7, lambda x: 0.6, lambda x: 0.16 * abs(math.sin(2 * math.pi * 5.2 * x + math.sin(9 * x))) * (1 - x / 0.7), 14)


def s_niega():  # señal de alto: dos zumbidos graves
    return suma(sq(150, 0.13, 0.22, 4), tarde(0.17, sq(118, 0.24, 0.24, 5)))


def s_cascabel():  # cascabeles de Navidad
    random.seed(2); L = []
    for i in range(5):
        for f in (4200, 5100, 6350): L.append(tarde(i * 0.17, tono(lambda x, f=f: f, 0.16, 0.055 if i % 2 else 0.085, 20)))
        L.append(tarde(i * 0.17, ruido(0.05, lambda x: 0.95, lambda x: 0.10 * math.exp(-60 * x), 60 + i)))
    return suma(*L)


def s_idea():  # arpegio brillante
    return suma(*[tarde(i * 0.07, tono(lambda x, f=f: f, 0.5, 0.13, 7)) for i, f in enumerate((784, 988, 1175, 1568))])


def s_motor():  # hélice que pasa de lejos a cerca y se va
    return _n(1.5, lambda x: 0.20 * math.sin(math.pi * min(1, x / 1.5)) ** 1.6 * (math.sin(2 * math.pi * (92 - 12 * x) * x) + 0.6 * math.sin(2 * math.pi * (184 - 24 * x) * x)) * (0.65 + 0.35 * math.sin(2 * math.pi * 27 * x)))


def s_cohete():  # sale disparado hacia arriba
    return suma(ruido(1.3, lambda x: 0.05 + 0.5 * min(1, x), lambda x: 0.85 * math.exp(-1.6 * x) * min(1, x * 14)), tono(lambda x: 140 + 900 * x * x, 1.1, 0.16, 1.8))


def s_moneda():
    return suma(sq(988, 0.08, 0.16, 10), tarde(0.08, sq(1319, 0.3, 0.16, 8)))


def s_fallo():  # error de computador: notas que se caen
    return suma(sq(392, 0.1, 0.13, 6), tarde(0.11, sq(311, 0.1, 0.13, 6)), tarde(0.22, sq(208, 0.34, 0.15, 6)))


def s_portal():  # remolino que se abre: aire que gira + tono que baja y sube
    return suma(ruido(1.2, lambda x: 0.08 + 0.4 * math.sin(math.pi * min(1, x / 1.2)), lambda x: 0.75 * math.sin(math.pi * min(1, x / 1.2)) ** 0.8 * (0.65 + 0.35 * math.sin(2 * math.pi * 7 * x)), 31), tono(lambda x: 90 + 520 * min(1, x) ** 2, 1.1, 0.24, 1.4), tarde(0.12, tono(lambda x: 1320 + 60 * math.sin(2 * math.pi * 9 * x), 0.9, 0.05, 3)))


def s_rayo():  # chispazo eléctrico
    return _n(0.45, lambda x: 0.26 * math.exp(-3.2 * x) * (1 if math.sin(2 * math.pi * 57 * x) > -0.2 else 0.15) * (1 if math.sin(2 * math.pi * (118 + 40 * math.sin(90 * x)) * x) > 0 else -1) * (0.55 + 0.45 * math.sin(2 * math.pi * 1730 * x)))


def s_ascensor():  # campanita de ascensor
    return suma(tono(lambda x: 1046, 0.7, 0.22, 5), tono(lambda x: 2093, 0.5, 0.07, 7), tarde(0.24, tono(lambda x: 784, 0.8, 0.2, 4)))


def s_apagon():  # la luz se va: zumbido que cae
    return suma(_n(0.75, lambda x: 0.24 * math.exp(-2.2 * x) * math.sin(2 * math.pi * (190 * x - 105 * x * x))), ruido(0.05, lambda x: 0.8, lambda x: 0.5 * math.exp(-70 * x), 33))


def s_susto():  # golpe grave + cuerdas desafinadas
    return suma(tono(lambda x: 42 + 60 * math.exp(-10 * x), 1.0, 0.6, 3.5), *[tono(lambda x, f=f: f * (1 + 0.012 * math.sin(2 * math.pi * 11 * x)), 0.95, 0.10, 2.2) for f in (740, 784, 831, 1109, 1175)])


def s_globo():  # globo que revienta / tapa que salta
    return suma(ruido(0.09, lambda x: 0.9, lambda x: 0.8 * math.exp(-55 * x), 21), tono(lambda x: 260 + 700 * math.exp(-60 * x), 0.12, 0.4, 28))


def s_agua():  # chapuzón
    random.seed(17); L = [ruido(0.75, lambda x: 0.12 + 0.35 * math.exp(-5 * x), lambda x: 0.85 * math.exp(-5 * x) * min(1, x * 40), 27)]
    for i in range(9): L.append(tarde(random.uniform(0.1, 0.6), tono(lambda x, f=random.uniform(500, 1300): f * (1 + 2.2 * x), 0.08, 0.07, 26)))
    return suma(*L)


def s_ladrido():  # guau
    g = lambda: _n(0.19, lambda x: 0.42 * math.sin(math.pi * min(1, x / 0.19)) ** 0.7 * sum(math.sin(2 * math.pi * k * (330 + 260 * math.sin(math.pi * min(1, x / 0.17))) * x) / k ** 1.1 for k in (1, 2, 3, 4)) * 0.5)
    return suma(g(), tarde(0.02, ruido(0.12, lambda x: 0.35, lambda x: 0.22 * math.exp(-22 * x), 29)), tarde(0.3, g()))


def s_lancha():  # motor de lancha que acelera
    return _n(1.4, lambda x: 0.17 * min(1, x * 7) * min(1, (1.4 - x) * 4) * sum(math.sin(2 * math.pi * k * (62 * x + 34 * x * x)) / k for k in (1, 2, 3, 5)) * (0.7 + 0.3 * math.sin(2 * math.pi * 23 * x)))


def s_retro():  # arpegio de consola
    return suma(*[tarde(i * 0.055, sq(f, 0.1, 0.12, 9)) for i, f in enumerate((523, 659, 784, 1046, 784, 1046, 1319))])


def s_rugido():  # rugido de dinosaurio: garganta grave que tiembla + aire
    env = lambda x: math.sin(math.pi * min(1, x / 1.05)) ** 0.55
    f = lambda x: 118 - 46 * min(1, x) + 26 * math.sin(math.pi * min(1, x / 0.5))
    ph = [0.0]
    def g(x):
        ph[0] += 2 * math.pi * f(x) / SR; p = ph[0]
        return 0.34 * env(x) * math.tanh(1.8 * sum(math.sin(k * p) / k for k in (1, 2, 3, 4, 5, 7))) * (0.6 + 0.4 * math.sin(2 * math.pi * 31 * x + 3 * math.sin(2 * math.pi * 6 * x)))
    return suma(_n(1.05, g), ruido(1.05, lambda x: 0.22, lambda x: 0.75 * env(x) * (0.6 + 0.4 * math.sin(2 * math.pi * 27 * x)), 51))


def s_guitarra():  # acorde de guitarra eléctrica con distorsión (quinta: La-Mi-La)
    return _n(1.25, lambda x: 0.23 * math.exp(-1.7 * x) * min(1, x * 160) * math.tanh(3.2 * math.exp(-0.8 * x) * sum(math.sin(2 * math.pi * f * k * x) / k for f in (110, 164.8, 220) for k in (1, 2, 3))))


def s_meteoro():  # cae desde lejos: silbido que baja + retumbar que crece
    return suma(tono(lambda x: 1500 - 1000 * min(1, x / 1.15), 1.15, 0.13, 0.3), ruido(1.15, lambda x: 0.05 + 0.3 * x, lambda x: 0.75 * min(1, x / 1.1) ** 1.6, 41))


def s_salto():  # salto de juego viejo
    ph = 0.0; o = []
    for k in range(int(0.2 * SR)):
        x = k / SR; ph += 2 * math.pi * (330 + 2300 * x) / SR; o.append(0.13 * (1 if math.sin(ph) >= 0 else -1) * math.exp(-9 * x))
    return o


def s_bloque():  # algo pesado que cae y se queda quieto
    return suma(tono(lambda x: 58 + 120 * math.exp(-26 * x), 0.26, 0.7, 15), ruido(0.08, lambda x: 0.4, lambda x: 0.6 * math.exp(-48 * x), 44))


def s_telefono():  # timbre de teléfono viejo: dos campanas que se turnan muy rápido
    return _n(0.62, lambda x: 0.15 * min(1, (0.62 - x) * 9) * (math.sin(2 * math.pi * 1180 * x) + 0.6 * math.sin(2 * math.pi * 2950 * x) if int(x * 24) % 2 else math.sin(2 * math.pi * 1410 * x) + 0.6 * math.sin(2 * math.pi * 3525 * x)))


def s_cajita():  # cajita de música: melodía propia, corta
    return suma(*[tarde(i * 0.13, suma(tono(lambda x, f=f: f, 0.9, 0.13, 5), tono(lambda x, f=f: 3 * f, 0.4, 0.035, 11))) for i, f in enumerate((988, 1319, 1568, 1480, 1976, 1568, 2349, 1976))])


def s_aire():  # paso rápido de cámara
    return ruido(0.42, lambda x: 0.10 + 0.6 * math.sin(math.pi * min(1, x / 0.42)), lambda x: 0.8 * math.sin(math.pi * min(1, x / 0.42)) ** 1.4, 61)


def _tramos(x, P):  # interpola suave entre puntos [(t, valor), ...]
    if x <= P[0][0]: return P[0][1]
    for (a, va), (b, vb) in zip(P, P[1:]):
        if x <= b: u = (x - a) / (b - a); u = u * u * (3 - 2 * u); return va + (vb - va) * u
    return P[-1][1]


def s_maullido(D=0.62, tono_=1.0):  # miau: la voz sube y baja mientras la boca pasa de "i" a "a" y a "u"
    o = []; ph = 0.0
    for k in range(int(D * SR)):
        x = k / SR; u = x / D
        f = tono_ * _tramos(u, [(0, 520), (0.3, 760), (0.62, 700), (1, 430)]) * (1 + 0.012 * math.sin(2 * math.pi * 7 * x)); ph += 2 * math.pi * f / SR
        f1 = _tramos(u, [(0, 380), (0.18, 480), (0.5, 1050), (1, 480)]); f2 = _tramos(u, [(0, 2500), (0.2, 2500), (0.55, 1650), (1, 950)])
        s = 0.0
        for h in range(1, 13):
            q = h * f
            if q > 7000: break
            s += math.sin(h * ph) * (math.exp(-((q - f1) / 330) ** 2) + 0.75 * math.exp(-((q - f2) / 480) ** 2) + 0.16 * math.exp(-((q - 3900) / 700) ** 2) + 0.05) / h ** 0.35
        o.append(0.42 * s * min(1, u * 9) * min(1, (1 - u) * 3.2))
    return o


def s_miau2():  # respuesta corta y más aguda
    return s_maullido(0.36, 1.32)


def s_ronroneo():  # motorcito de gato: aire grave que late 24 veces por segundo
    D = 1.7; a = ruido(D, lambda x: 0.07, lambda x: 3.4 * min(1, x * 5) * min(1, (D - x) * 4) * (0.25 + 0.75 * max(0, math.sin(2 * math.pi * 24 * x)) ** 2) * (0.75 + 0.25 * math.sin(2 * math.pi * 0.8 * x)), 71)
    return suma(a, _n(D, lambda x: 0.12 * min(1, x * 5) * min(1, (D - x) * 4) * math.sin(2 * math.pi * 52 * x) * (0.4 + 0.6 * max(0, math.sin(2 * math.pi * 24 * x)))))


def s_burbujas():  # burbujas que suben: gotas de tono que se estiran hacia arriba
    random.seed(83); L = []
    for i in range(15):
        f = random.uniform(380, 1150); d = random.uniform(0.05, 0.11)
        L.append(tarde(i * 0.045 + random.uniform(0, 0.05), _n(d, lambda x, f=f, d=d: 0.22 * math.sin(2 * math.pi * f * (x + 5.5 * x * x)) * math.sin(math.pi * x / d) ** 0.8)))
    return suma(*L)


def s_aplauso():  # público que aplaude: muchas palmas sueltas
    random.seed(97); L = [[0.0] * int(1.7 * SR)]
    for i in range(150):
        t = random.uniform(0, 1.45); v = 0.75 * min(1, t * 6 + 0.35) * (1 - t / 1.7)
        L.append(tarde(t, ruido(0.035, lambda x, c=random.uniform(0.25, 0.7): c, lambda x, v=v: v * math.exp(-95 * x), 100 + i)))
    return suma(*L)


def s_campanitas():  # brillo de estrellas: notas altas y suaves que caen una tras otra
    return suma(*[tarde(i * 0.09, suma(tono(lambda x, f=f: f, 1.1, 0.10, 4), tono(lambda x, f=f: 2.76 * f, 0.5, 0.02, 9))) for i, f in enumerate((1568, 1976, 2349, 2637, 3136, 2637, 3520))])


def _abeja(D, f0, ent, sal, vib=1.0):  # alas de abeja: onda rasposa con temblor, entra y sale volando
    ph = 0.0; o = []; b = 0.0
    for k in range(int(D * SR)):
        x = k / SR; u = x / D; f = f0 * (1 + 0.05 * vib * math.sin(2 * math.pi * 5.3 * x) + 0.03 * math.sin(2 * math.pi * 13 * x) + 0.10 * (0.5 - u))
        ph += f / SR; w = 2 * (ph % 1) - 1; w += 0.5 * (2 * ((2.01 * ph) % 1) - 1); b += 0.22 * (w - b)
        o.append(0.30 * b * min(1, x / ent) * min(1, (D - x) / sal) * (0.78 + 0.22 * math.sin(2 * math.pi * 27 * x)))
    return o


def s_zumbido():  # abeja que llega y se queda cerca
    return _abeja(1.5, 214, 0.18, 0.5)


def s_zumba2():  # abejita rápida que pasa
    return _abeja(0.75, 262, 0.10, 0.35, 2.2)


def s_sello():  # sello de goma sobre papel: golpe seco y papel que cruje
    return suma(tono(lambda x: 58 + 120 * math.exp(-40 * x), 0.28, 0.85, 15), ruido(0.05, lambda x: 0.7, lambda x: 0.8 * math.exp(-70 * x), 21), tarde(0.05, ruido(0.22, lambda x: 0.5, lambda x: 0.14 * math.exp(-13 * x), 22)))


def s_marchita():  # algo pierde la vida: notas de campana que bajan y se apagan
    return suma(*[tarde(i * 0.13, suma(tono(lambda x, f=f: f * (1 - 0.05 * x), 0.9, 0.17, 4.2), tono(lambda x, f=f: 2.02 * f * (1 - 0.06 * x), 0.5, 0.05, 7))) for i, f in enumerate((880, 740, 622, 466, 349))], ruido(1.1, lambda x: 0.06, lambda x: 0.5 * math.sin(math.pi * min(1, x / 1.1)), 23))


def s_miel():  # miel espesa que cae
    random.seed(24); L = []
    for i in range(5):
        f = random.uniform(150, 260); L.append(tarde(i * 0.11 + random.uniform(0, 0.03), _n(0.16, lambda x, f=f: 0.34 * math.sin(2 * math.pi * f * (x + 2.6 * x * x)) * math.sin(math.pi * x / 0.16))))
    return suma(*L)


def s_gotera():  # gotas que caen en una cueva, con eco
    random.seed(25); L = []
    for i in range(4):
        f = random.uniform(900, 1500); t0 = i * 0.36 + random.uniform(0, 0.12)
        for e in range(4): L.append(tarde(t0 + e * 0.17, _n(0.09, lambda x, f=f, e=e: 0.30 * 0.48 ** e * math.sin(2 * math.pi * f * (x + 3.2 * x * x)) * math.exp(-38 * x) * min(1, x * 400))))
    return suma(*L)


def s_cristal():  # cristal que vibra: acorde de vidrio largo
    return suma(*[tarde(i * 0.05, suma(tono(lambda x, f=f: f * (1 + 0.0015 * math.sin(2 * math.pi * 5 * x)), 1.6, 0.13, 2.6), tono(lambda x, f=f: 2.756 * f, 0.7, 0.04, 6), tono(lambda x, f=f: 5.404 * f, 0.3, 0.015, 14))) for i, f in enumerate((1046, 1318, 1568, 2093))])


def s_vapor():  # chorro de vapor caliente
    return ruido(1.1, lambda x: 0.85, lambda x: 0.30 * min(1, x * 9) * math.exp(-2.6 * x), 26)


def s_grito(D=1.15, tono_=1.0):  # cabra que grita como una persona: "AAAAH" ronco, con la voz que se quiebra y tiembla
    random.seed(91); o = []; ph = 0.0; ru = 0.0
    for k in range(int(D * SR)):
        x = k / SR; u = x / D; t = min(1, max(0, (u - 0.12) * 4))
        f = tono_ * _tramos(u, [(0, 360), (0.1, 560), (0.45, 610), (0.8, 540), (1, 330)]) * (1 + 0.035 * t * math.sin(2 * math.pi * 11 * x) + 0.02 * math.sin(2 * math.pi * 63 * x))
        ph += 2 * math.pi * f / SR; ru += 0.35 * (random.uniform(-1, 1) - ru)
        f1 = _tramos(u, [(0, 620), (0.15, 980), (0.8, 920), (1, 620)]); f2 = 1480
        v = 0.0
        for h in range(1, 12):
            q = h * f
            if q > 7500: break
            v += math.sin(h * ph) * (math.exp(-((q - f1) / 360) ** 2) + 0.7 * math.exp(-((q - f2) / 420) ** 2) + 0.35 * math.exp(-((q - 3100) / 700) ** 2) + 0.06) / h ** 0.25
        v = math.tanh(1.6 * v) + 0.35 * ru * (0.5 + 0.5 * math.sin(ph))  # ronquera
        o.append(0.34 * v * (1 - 0.3 * t * (0.5 + 0.5 * math.sin(2 * math.pi * 11 * x))) * min(1, u * 14) * min(1, (1 - u) * 5))
    return o


def s_grito2():  # la respuesta: la voz de quien juega, más grave y limpia
    return s_grito(0.95, 0.62)


def s_balido(D=0.52, tono_=1.0):  # cabra normal: "beee" corto y tembloroso
    o = []; ph = 0.0
    for k in range(int(D * SR)):
        x = k / SR; u = x / D; te = 0.5 + 0.5 * math.sin(2 * math.pi * 17 * x)
        f = tono_ * _tramos(u, [(0, 300), (0.2, 345), (1, 285)]) * (1 + 0.03 * math.sin(2 * math.pi * 17 * x)); ph += 2 * math.pi * f / SR
        v = 0.0
        for h in range(1, 14):
            q = h * f
            v += math.sin(h * ph) * (math.exp(-((q - 560) / 260) ** 2) + 0.75 * math.exp(-((q - 1850) / 420) ** 2) + 0.3 * math.exp(-((q - 2700) / 500) ** 2) + 0.05) / h ** 0.3
        o.append(0.30 * v * (0.35 + 0.65 * te) * min(1, u * 12) * min(1, (1 - u) * 4))
    return o


def s_balido2(): return s_balido(0.42, 1.45)  # cabrita


def s_balido3(): return s_balido(0.55, 0.74)  # cabra grande


def s_cuerno(D=0.85, nota=196.0):  # cuerno soplado: nota llena que entra con aire
    o = []; ph = 0.0; random.seed(95); ru = 0.0
    for k in range(int(D * SR)):
        x = k / SR; u = x / D; f = nota * (0.97 + 0.03 * min(1, u * 8)) * (1 + 0.006 * math.sin(2 * math.pi * 5.2 * x) * min(1, u * 2)); ph += 2 * math.pi * f / SR; ru += 0.2 * (random.uniform(-1, 1) - ru)
        br = 0.35 + 0.65 * min(1, u * 5)
        v = sum(math.sin(h * ph) * br ** (h - 1) / h ** 0.9 for h in range(1, 9))
        o.append((0.26 * v + 0.10 * ru) * min(1, u * 10) * min(1, (1 - u) * 3.5))
    return o


def s_cuerno2(): return s_cuerno(0.85, 261.6)


def s_cuerno3(): return s_cuerno(0.85, 329.6)


def s_cuerno4(): return s_cuerno(1.1, 392.0)


def s_viento():  # viento frío de montaña: dos ráfagas que silban
    D = 2.2; a = ruido(D, lambda x: 0.05 + 0.10 * (0.5 + 0.5 * math.sin(2 * math.pi * 0.9 * x)), lambda x: 1.5 * min(1, x * 3) * min(1, (D - x) * 2) * (0.55 + 0.45 * math.sin(2 * math.pi * 0.9 * x - 0.6)), 97)
    return suma(a, tono(lambda x: 620 + 180 * math.sin(2 * math.pi * 0.9 * x), D, 0.022, 0.6))


def s_hielo():  # hielo que cruje y se abre: chasquidos secos con brillo de cristal
    random.seed(99); L = []
    for i in range(9):
        t = i * 0.055 + random.uniform(0, 0.03); f = random.uniform(1500, 4200)
        L.append(tarde(t, suma(ruido(0.06, lambda x: 0.8, lambda x: 0.5 * math.exp(-70 * x), 100 + i), tono(lambda x, f=f: f, 0.16, 0.07, 26))))
    return suma(*L, tono(lambda x: 92 - 30 * x, 0.5, 0.22, 7))


def s_spray():  # lata de pintura: dos golpecitos de la bolita y el chorro
    return suma(tono(lambda x: 2300, 0.05, 0.16, 70), tarde(0.09, tono(lambda x: 2600, 0.05, 0.14, 70)), tarde(0.16, ruido(0.6, lambda x: 0.92, lambda x: 0.17 * min(1, x * 22) * min(1, (0.6 - x) * 9), 61)))


def s_silbato():  # silbato de guardia, con su bolita que tiembla
    return _n(0.5, lambda x: 0.15 * min(1, x * 40) * min(1, (0.5 - x) * 12) * (math.sin(2 * math.pi * (2350 * x + 7 * math.sin(2 * math.pi * 38 * x))) + 0.45 * math.sin(2 * math.pi * 2790 * x)) * (0.7 + 0.3 * math.sin(2 * math.pi * 38 * x)))


def s_tren():  # tren que pasa de cerca: retumbo, aire y traqueteo de las ruedas en las uniones
    D = 1.25; e = lambda x: math.sin(math.pi * min(1, x / D)) ** 1.3
    L = [ruido(D, lambda x: 0.05 + 0.22 * e(x), lambda x: 1.5 * e(x), 62), _n(D, lambda x: 0.26 * e(x) * math.sin(2 * math.pi * 52 * x))]
    for i, t in enumerate((0.2, 0.3, 0.5, 0.6, 0.8, 0.9)): L.append(tarde(t, suma(tono(lambda x: 210 - 500 * x, 0.1, 0.32 * e(t), 32), ruido(0.05, lambda x: 0.6, lambda x, t=t: 0.5 * e(t) * math.exp(-70 * x), 63 + i))))
    return suma(*L)


def s_bocina():  # bocina de tren a lo lejos: acorde de dos notas
    return _n(0.95, lambda x: 0.10 * min(1, x * 18) * min(1, (0.95 - x) * 5) * sum(math.sin(2 * math.pi * f * k * x) / k for f in (311, 370, 466) for k in (1, 2, 3)) * 0.6)


def s_teclado():  # dedos que escriben rápido en la pantalla
    random.seed(64); L = []; t = 0.0
    for i in range(9):
        L.append(tarde(t, suma(ruido(0.03, lambda x: 0.8, lambda x: 0.34 * math.exp(-130 * x), 70 + i), tono(lambda x, f=random.uniform(900, 1300): f, 0.03, 0.13, 90)))); t += random.uniform(0.06, 0.12)
    return suma(*L)


def s_monedas():  # racha de monedas, cada una un poco más aguda
    return suma(*[tarde(i * 0.085, suma(sq(880 * 1.06 ** i, 0.05, 0.10, 16), tarde(0.045, sq(1175 * 1.06 ** i, 0.16, 0.10, 14)))) for i in range(7)])


def s_mareo():  # el mundo da vueltas: silbido que sube y baja cada vez más lento
    return _n(1.1, lambda x: 0.17 * math.sin(math.pi * min(1, x / 1.1)) * math.sin(2 * math.pi * (430 * x - 95 * x * x + 9 * math.sin(2 * math.pi * 4.2 * x))))


def s_hueco():  # calabaza hueca que cae en la cabeza: toc redondo con eco corto adentro
    L = [tono(lambda x: 205 - 420 * x, 0.2, 0.55, 20), tono(lambda x: 520 - 900 * x, 0.09, 0.22, 42), ruido(0.05, lambda x: 0.5, lambda x: 0.4 * math.exp(-60 * x), 71)]
    return suma(*L, tarde(0.07, tono(lambda x: 180 - 300 * x, 0.18, 0.2, 22)), tarde(0.14, tono(lambda x: 165 - 250 * x, 0.16, 0.09, 24)))


def s_hechizo():  # maldición que se prende: notas torcidas que crecen y susurro
    D = 1.0; e = lambda x: min(1, x * 3.2) * min(1, (D - x) * 2.2)
    return suma(_n(D, lambda x: 0.055 * e(x) * sum(math.sin(2 * math.pi * f * (x + 0.06 * x * x) + 2 * math.sin(2 * math.pi * 5 * x)) for f in (233, 277, 330, 466))), ruido(D, lambda x: 0.25 + 0.3 * x, lambda x: 0.5 * e(x) * (0.4 + 0.6 * abs(math.sin(2 * math.pi * 6.5 * x))), 72))


def s_risa(tono_=1.0):  # "ja ja ja ja": golpes de voz con boca abierta, cada uno más bajo
    L = []
    for i, (t, f0) in enumerate(((0, 330), (0.15, 372), (0.3, 340), (0.45, 312), (0.61, 285))):
        def g(x, f0=f0, i=i):
            f = tono_ * f0 * (1 + 0.10 * math.exp(-30 * x) - 0.5 * x); v = 0.0
            for h in range(1, 11):
                q = h * f; v += math.sin(2 * math.pi * q * x) * (math.exp(-((q - 820) / 300) ** 2) + 0.6 * math.exp(-((q - 1350) / 330) ** 2) + 0.25 * math.exp(-((q - 2700) / 500) ** 2) + 0.05) / h ** 0.3
            return 0.24 * v * min(1, x * 45) * math.exp(-13 * x) * (1 - 0.1 * i)
        L += [tarde(t, _n(0.19, g)), tarde(max(0, t - 0.02), ruido(0.07, lambda x: 0.6, lambda x: 0.13 * math.exp(-40 * x), 73 + i))]
    return suma(*L)


def s_candado():  # candado que se cierra: dos clics de metal
    def c(v): return suma(*[tono(lambda x, f=f: f, 0.14, v / (i + 1), 34) for i, f in enumerate((1180, 2310, 3470, 5200))], ruido(0.03, lambda x: 0.9, lambda x: 0.5 * v * 4 * math.exp(-120 * x), 74))
    return suma(c(0.13), tarde(0.085, c(0.22)), tarde(0.09, tono(lambda x: 240, 0.1, 0.3, 34)))


def s_metal():  # piedra contra casco: clang corto
    return suma(*[tono(lambda x, f=f: f, 0.5, 0.17 / (i + 1) ** 0.6, 8 + 4 * i) for i, f in enumerate((640, 1012, 1730, 2590, 3620))], ruido(0.03, lambda x: 0.8, lambda x: 0.5 * math.exp(-90 * x), 75))


def s_aleteo():  # alas de plumas: golpes de aire suaves
    return suma(*[tarde(i * 0.13, ruido(0.13, lambda x: 0.13 + 0.2 * x, lambda x, i=i: (1.15 - 0.14 * i) * math.sin(math.pi * min(1, x / 0.13)) ** 2, 76 + i)) for i in range(6)])


def s_arpa():  # arpa que sube: pentatónica suave
    return suma(*[tarde(i * 0.055, suma(tono(lambda x, f=261.6 * 2 ** (n / 12): f, 1.1, 0.12, 3.6), tono(lambda x, f=523.2 * 2 ** (n / 12): f, 0.6, 0.035, 7))) for i, n in enumerate((0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24))])


def s_pasos():  # cuatro pasos sobre piso duro
    return suma(*[tarde(i * 0.21, suma(tono(lambda x, i=i: 150 - 20 * (i % 2), 0.07, 0.3, 48), ruido(0.03, lambda x: 0.35, lambda x: 0.35 * math.exp(-90 * x), 82 + i))) for i in range(4)])


def s_borra():  # borrador que frota el papel
    return ruido(0.62, lambda x: 0.28 + 0.16 * math.sin(2 * math.pi * 7.6 * x), lambda x: 0.85 * abs(math.sin(2 * math.pi * 3.8 * x)) * min(1, (0.62 - x) * 9), 86)


_mem = {}
for t, nombre, vol in ev.get('sonidos', []):
    if nombre not in _mem: _mem[nombre] = globals()['s_' + nombre]()
    add(t, [v * vol for v in _mem[nombre]])
if ev.get('cambio'):  # el documental puede pedir otro sonido al cambiar de capítulo: "cambio": ["tren", 0.55, 0.9] = nombre, segundos antes y volumen
    _c = [v * ev['cambio'][2] for v in globals()['s_' + ev['cambio'][0]]()]
    for t in ev.get('scenes', []): add(t - ev['cambio'][1], _c)
else:
    for t in ev.get('scenes', []): add(t - 0.12, whoosh())
for t in ev.get('pops', []): add(t, pop())
for t in ev.get('coins', []): moneda(t)
for t in ev.get('ticks', []): add(t, sq(2600, 0.025, 0.07, 160))  # tic de reloj por cada año de la línea de tiempo
moneda(ev['outro'])
if ev.get('bucle'): add(ev['bucle'] - 0.06, s_aire())  # el final se une con el primer cuadro
# el nivel se ajusta con el resto de efectos (sin el golpe), y el golpe se limita suave con tanh
peak = min(0.6, max(abs(v) for v in buf[int(0.6 * SR):]) or 1)  # tope: una explosión fuerte no debe apagar los pops y monedas (tanh la suaviza)
out = os.path.join(d, 'sfx.wav')
with wave.open(out, 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b''.join(struct.pack('<h', int(math.tanh(v / peak * 0.8) * 32767)) for v in buf))
print('sfx listo', out, ev['total'])
