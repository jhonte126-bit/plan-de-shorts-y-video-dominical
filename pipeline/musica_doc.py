#!/usr/bin/env python3
"""Música propia para un documental largo: un ánimo por capítulo (melodías originales, sin derechos de nadie).

    python3 musica_doc.py <carpeta_video>      -> musica.wav   (mezcla.sh la baja sola cuando hay voz)

En video.json:  "musica": {"animos": ["misterio","curioso",...uno por capítulo], "cambios": [[segundo,"animo"],...], "silencios": [[desde,hasta],...]}
Ánimos: misterio, curioso, tension, epico, triste, triunfo, zombi, arcade.
"""
import json, os, sys, wave
import numpy as np
d = os.path.abspath(sys.argv[1]); V = json.load(open(d + '/video.json', encoding='utf-8')); TI = json.load(open(d + '/timing.json', encoding='utf-8'))
M = V['musica']; SR = 44100; TOTAL = TI['total'] + M.get('final', 20); N = int(TOTAL * SR); rng = np.random.default_rng(7)
TR = sorted([[c['t'], a] for c, a in zip(V['capitulos'], M['animos'])] + [list(x) for x in M.get('cambios', [])]); FIN = [x[0] for x in TR[1:]] + [TOTAL]
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12); ej = lambda s: np.arange(int(s * SR)) / SR
def bajos(x, fc):
    F = np.fft.rfft(x); w = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (w / fc) ** 2), len(x))
MEM = {}
def nota(tipo, m, s=1.0):
    k = (tipo, m, round(s, 2))
    if k in MEM: return MEM[k]
    f = hz(m)
    if tipo == 'piano':   # cuerda golpeada suave
        x = ej(2.6); o = sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * x) * np.exp(-(1.3 + .9 * h) * x) / h ** 1.5 for h in range(1, 7)) * np.minimum(1, x * 250)
    elif tipo == 'pizz':  # cuerda pellizcada
        x = ej(.5); o = sum(np.sin(2 * np.pi * f * h * x) * np.exp(-(9 + 5 * h) * x) / h for h in range(1, 6)) * np.minimum(1, x * 500)
    elif tipo == 'cuerda':  # violines cortos
        x = ej(s + .12); o = sum(2 * ((f * (1 + e) * x + e * 90) % 1) - 1 for e in (-.004, 0, .005)); o = bajos(o, 1500) * np.minimum(1, x * 60) * np.minimum(1, np.maximum(0, x[-1] - x) * 12) * np.exp(-2.4 * x) * .5
    elif tipo == 'campana':
        x = ej(2.2); o = (np.sin(2 * np.pi * f * x) + .45 * np.sin(2 * np.pi * 2.76 * f * x) * np.exp(-5 * x) + .2 * np.sin(2 * np.pi * 5.4 * f * x) * np.exp(-9 * x)) * np.exp(-2.6 * x) * np.minimum(1, x * 400)
    elif tipo == 'bajo':
        x = ej(s); o = (np.sin(2 * np.pi * f * x) + .35 * np.sin(4 * np.pi * f * x) + .12 * np.sin(6 * np.pi * f * x)) * np.minimum(1, x * 80) * np.minimum(1, (x[-1] - x) * 25) * np.exp(-1.6 * x)
    elif tipo == 'chip':
        x = ej(.22); o = np.where((f * x) % 1 < .25, 1.0, -1.0) * np.exp(-11 * x) * .6
    elif tipo == 'colchon':  # acorde sostenido
        x = ej(s + 1.2); o = bajos(sum(2 * ((f * (1 + e) * x + e * 77) % 1) - 1 for e in (-.0035, .0, .0042)), 620) * np.minimum(1, x / .9) * np.minimum(1, np.maximum(0, x[-1] - x) / 1.2) * .34
    MEM[k] = o; return o
def tambor(v=1.0, f=46):
    x = ej(.75); return v * (np.sin(2 * np.pi * (f * x + 1.6 * (1 - np.exp(-26 * x)))) * np.exp(-5.5 * x) + .22 * bajos(rng.uniform(-1, 1, len(x)), 1400) * np.exp(-24 * x))
def tictac(v=.2): x = ej(.05); r = rng.uniform(-1, 1, len(x)); return v * (r - bajos(r, 5200)) * np.exp(-85 * x)
def aplauso(v=.3): x = ej(.22); return v * bajos(rng.uniform(-1, 1, len(x)), 3600) * np.exp(-20 * x)
#            pulso  acordes (bajo, notas)                                                                    
AN = {
 'misterio': (84, [(45, (57, 60, 64)), (41, (57, 60, 65)), (38, (57, 62, 65)), (40, (56, 59, 64))]),
 'curioso': (100, [(48, (60, 64, 67)), (45, (60, 64, 69)), (41, (60, 65, 69)), (43, (59, 62, 67))]),
 'tension': (104, [(38, (57, 62, 65)), (34, (58, 62, 65)), (43, (55, 58, 62)), (45, (57, 61, 64))]),
 'epico': (92, [(45, (57, 60, 64)), (41, (57, 60, 65)), (48, (60, 64, 67)), (43, (59, 62, 67))]),
 'triste': (66, [(45, (57, 60, 64)), (41, (57, 60, 65)), (48, (55, 60, 64)), (43, (55, 59, 62))]),
 'triunfo': (108, [(48, (60, 64, 67)), (43, (59, 62, 67)), (45, (60, 64, 69)), (41, (60, 65, 69))]),
 'zombi': (92, [(40, (55, 59, 64)), (36, (55, 60, 64)), (40, (55, 59, 64)), (47, (54, 59, 63))]),
 'arcade': (120, [(45, (57, 60, 64)), (43, (55, 59, 62)), (41, (53, 57, 60)), (40, (56, 59, 64))]),
}
MEL = {'epico': [76, None, 72, None, 74, None, 71, None], 'triunfo': [79, None, 76, 74, None, 72, 74, 76], 'curioso': [72, None, 76, None, 79, None, 76, 74], 'triste': [76, None, None, 72, None, None, 71, None], 'zombi': [76, None, 75, None, 71, None, 70, None], 'misterio': [None, None, 76, None, None, None, 74, None]}
def tramo(a, dur):
    bpm, AC = AN[a]; P = 60 / bpm / 4; comp = 16 * P; b = np.zeros(int((dur + 3) * SR))
    def pon(t, x, v=1.0):
        i = int(t * SR)
        if 0 <= i < len(b): k = min(len(x), len(b) - i); b[i:i + k] += v * x[:k]
    nc = int(np.ceil(dur / comp))
    for c in range(nc):
        t = c * comp; ba, no = AC[(c // (2 if a in ('misterio', 'zombi') else 1)) % 4]; sube = c >= 4; pleno = c >= 8 and c % 16 < 12
        for m in no: pon(t, nota('colchon', m, comp), {'triste': .8, 'misterio': 1.0, 'epico': .95, 'triunfo': .8, 'curioso': .5, 'arcade': .4}.get(a, .75))
        for q in range(16):
            u = t + q * P
            if u > dur: break
            if a == 'misterio':
                if q % 2 == 0: pon(u, nota('pizz', no[[0, 1, 2, 1, 0, 2, 1, 2][q // 2]], .5), .55)
                if q == 0: pon(u, nota('bajo', ba, comp * .9), .85); pon(u, tambor(.35))
                if sube and q % 4 == 2: pon(u, tictac(.16))
            elif a == 'curioso':
                if q in (0, 3, 6, 8, 11, 14): pon(u, nota('pizz', no[(q * 2 // 3) % 3] + (12 if q in (6, 14) else 0), .5), .8)
                if q in (0, 8): pon(u, nota('bajo', ba, P * 5), .7)
                if q % 4 == 2: pon(u, tictac(.2))
                if sube and q in (4, 12): pon(u, aplauso(.12))
            elif a == 'tension':
                if q % 2 == 0 or pleno: pon(u, nota('cuerda', no[0 if q % 4 < 2 else 1 + (c % 2)] - (0 if pleno and q % 4 == 3 else 0), P * 1.5), .75 if q % 4 == 0 else .5)
                if q in (0, 6, 12) if sube else q == 0: pon(u, tambor(.7 if q == 0 else .45))
                if q in (0, 8): pon(u, nota('bajo', ba, P * 7), .8)
                if q % 4 == 2: pon(u, tictac(.15))
            elif a == 'epico':
                if q % 2 == 0: pon(u, nota('cuerda', no[(q // 2) % 3] + (12 if pleno and q % 4 == 2 else 0), P * 1.8), .7)
                if q in ((0, 6, 8, 14) if pleno else (0, 8)): pon(u, tambor(.9 if q in (0, 8) else .5, 42))
                if q in (0, 8): pon(u, nota('bajo', ba - (12 if ba > 45 else 0), P * 7), .95)
                if sube and q in (4, 12): pon(u, aplauso(.2))
            elif a == 'triste':
                if q % 2 == 0: pon(u, nota('piano', [ba, no[0], no[1], no[2], no[1] + 12 if c % 2 else no[2], no[2], no[1], no[0]][q // 2] + (0 if q else 0), 1), .75 if q == 0 else .5)
            elif a == 'triunfo':
                if q % 2 == 0: pon(u, nota('piano', no[(q // 2) % 3] + (12 if (q // 2) % 4 == 3 else 0), 1), .42)
                if q in (0, 8, 10): pon(u, tambor(.7 if q != 10 else .4, 50))
                if q in (4, 12): pon(u, aplauso(.26))
                if q % 4 == 0: pon(u, nota('bajo', ba - (12 if ba > 45 else 0), P * 3.4), .85)
                if q % 2: pon(u, tictac(.1))
            elif a == 'zombi':
                if q % 4 == 0: pon(u, nota('campana', no[(q // 4) % 3] + 12, 1), .32)
                if q in (0, 7, 8): pon(u, tambor(.7 if q == 0 else .4, 38))
                if q == 0: pon(u, nota('bajo', ba, comp * .9), .9)
                if q in (4, 12): pon(u, aplauso(.1))
            elif a == 'arcade':
                pon(u, nota('chip', no[q % 3] + 12 + (12 if (q // 4) % 2 else 0), 1), .2)
                if q % 4 == 0: pon(u, tambor(.7, 50)); pon(u, nota('bajo', ba, P * 2.6), .8)
                if q in (4, 12): pon(u, aplauso(.24))
                if q % 2: pon(u, tictac(.16))
            me = MEL.get(a)
            if me and q % 2 == 0 and me[q // 2] and (c % 8 >= 4):   # melodía por ratos, para que respire
                n = me[q // 2] + (0 if (c // 2) % 2 == 0 else -2 if a != 'triunfo' else 0)
                n = min((x + 12 * o for x in no for o in (0, 1, 2)), key=lambda z: abs(z - n))
                pon(u, nota('piano' if a in ('triste', 'curioso') else 'campana', n, 1), .5 if a == 'triste' else .24)
    r = np.sqrt(np.mean(b[:int(dur * SR)] ** 2)); return b * ({'triste': .8, 'misterio': .85, 'curioso': .85}.get(a, 1.0) * .1 / r)
buf = np.zeros(N + SR * 4)
for (t0, a), t1 in zip(TR, FIN):
    dur = t1 - t0; x = tramo(a, dur); n = len(x); e = np.ones(n); k = int(.05 * SR); e[:k] = np.linspace(0, 1, k)
    j = int((dur - .25) * SR); f = int(1.5 * SR); e[j:] = 0; e[j:j + min(f, n - j)] = np.linspace(1, 0, f)[:min(f, n - j)] ** 1.6
    i = int(t0 * SR); m = min(n, len(buf) - i); buf[i:i + m] += (x * e)[:m]
    if t0 > 0 and any(abs(t0 - c['t']) < .01 for c in V['capitulos']):   # subida de aire antes del capítulo y golpe hondo al entrar
        w = ej(1.3); r = rng.uniform(-1, 1, len(w)); s = .09 * (w / 1.3) ** 2.2 * bajos(r, 3800); q = i - len(s)
        if a != 'triste': buf[q:q + len(s)] += s; g = tambor(.34, 36); buf[i:i + len(g)] += g
buf = buf[:N]
for a, z in M.get('silencios', []):   # la música calla para que un momento pese
    w = np.ones(N); i, j = int(a * SR), int(z * SR); k = int(.12 * SR); w[i:j] = 0; w[max(0, i - k):i] = np.linspace(1, 0, k)[-min(k, i):]; h = int(.6 * SR); w[j:j + h] = np.linspace(0, 1, h)[:len(w[j:j + h])]; buf *= w
h = int(3 * SR); buf[-h:] *= np.linspace(1, 0, h)
buf -= buf.mean(); buf *= .1 / np.sqrt(np.mean(buf ** 2)); buf = np.tanh(buf * 1.15) / 1.15
with wave.open(d + '/musica.wav', 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype('<i2').tobytes())
print('música lista', f'{TOTAL:.1f} s', [f'{int(t//60)}:{int(t%60):02d} {a}' for t, a in TR], 'pico', round(float(abs(buf).max()), 2))
