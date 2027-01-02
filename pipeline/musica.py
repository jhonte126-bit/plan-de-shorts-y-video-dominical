#!/usr/bin/env python3
"""Música de fondo propia para un Short (melodías originales, sin derechos de nadie).

    python3 musica.py <carpeta_video>      -> musica.wav   (mezcla.sh la usa si existe)

En video.json:  "musica": {"estilo": "chip" | "espacial" | "caricia", "compases": 18, "brillos": [segundos...]}
El tempo sale de la duración: caben justo esos compases, y las colas de las notas dan la vuelta al principio,
así que la música se repite sin corte igual que el video. Antes del mejor secreto se hace un silencio corto con subida.
"""
import json, os, sys, wave
import numpy as np

d = os.path.abspath(sys.argv[1])
cfg = json.load(open(os.path.join(d, 'video.json'), encoding='utf-8'))
T = json.load(open(os.path.join(d, 'timing.json'), encoding='utf-8'))
M = cfg.get('musica') or {}
SR = 44100
TOTAL = T['total']; N = int(round(TOTAL * SR))
COMP = M.get('compases', 18); PASOS = COMP * 16; PASO = TOTAL / PASOS   # semicorcheas
ENTRADAS = [l['s'] for l in T['lines'][1:]]          # cambio de cada secreto y cierre
MEJOR = T['lines'][-2]['s']                           # donde empieza el mejor secreto
buf = np.zeros(N)
rng = np.random.default_rng(38)


def pon(t0, x):
    """Suma x desde t0; lo que se pasa del final entra por el principio."""
    i = int(round(t0 * SR)) % N
    while len(x):
        k = min(len(x), N - i); buf[i:i + k] += x[:k]; x = x[k:]; i = 0


def ej(dur): return np.arange(int(dur * SR)) / SR
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def pulso(f, x, a=.25): return np.where((f * x) % 1 < a, 1.0, -1.0)
def tri(f, x): return 4 * np.abs((f * x) % 1 - .5) - 1


def bajos(x, fc):
    """Pasa bajos suave (dos polos) por FFT."""
    F = np.fft.rfft(x); w = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (w / fc) ** 2), len(x))


def bombo(v=1.0, f0=48, dur=.28):
    x = ej(dur); return v * np.sin(2 * np.pi * (f0 * x + 90 / 30 * (1 - np.exp(-30 * x)))) * np.exp(-11 * x)


def caja_(v=.5):
    x = ej(.16); return v * bajos(rng.uniform(-1, 1, len(x)), 5200) * np.exp(-24 * x) + v * .35 * np.sin(2 * np.pi * 190 * x) * np.exp(-28 * x)


def plato(v=.16, c=70):
    x = ej(.07); r = rng.uniform(-1, 1, len(x)); return v * (r - bajos(r, 6500)) * np.exp(-c * x)


def subida(t1, dur, v=.3):
    x = ej(dur); r = rng.uniform(-1, 1, len(x)); k = x / dur
    pon(t1 - dur, v * k ** 2 * (bajos(r, 900) * (1 - k) + bajos(r, 5000) * k) + v * .22 * k * np.sin(2 * np.pi * (220 * x + 330 * x ** 2 / dur)))


def zona(t): return sum(t >= e - .01 for e in ENTRADAS)   # 0 gancho, 1..n secretos, n+1 cierre
ULT = len(ENTRADAS) - 1
def suave(t): return any(a <= t < b for a, b in M.get('suave', []))   # momento tranquilo: sin batería ni bajo, solo acordes y campanitas
def callado(t): return MEJOR - 2.2 * 4 * PASO <= t < MEJOR - .01 or suave(t)   # silencio de medio compás antes del mejor secreto


def chip():
    ac = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]             # Am F C G
    mel = [[76, None, 74, 72, None, 69, None, 72], [74, None, 72, 69, None, 65, 67, 69], [67, None, 72, 74, None, 76, None, 74], [71, None, 74, 79, None, 78, 74, 71]]
    for p in range(PASOS):
        t = p * PASO; c = p // 16; q = p % 16; A = ac[c % 4]; z = zona(t); lleno = z == 0 or z >= ULT
        if callado(t): continue
        x = ej(PASO * .95); f = hz(A[[0, 1, 2, 1][q % 4]] + 12 + (12 if (q // 4) % 2 else 0))
        pon(t, (.10 if lleno else .075) * pulso(f, x, .25 if c % 2 else .125) * np.exp(-16 * x))
        if q % 2 == 0:
            x = ej(PASO * 1.7); b = A[0] - 24 + (12 if q % 4 == 2 else 0); pon(t, .34 * tri(hz(b), x) * np.minimum(1, (x[-1] - x) * 60))
            n = mel[c % 4][q // 2]
            if n and (lleno or c % 8 >= 6):
                x = ej(PASO * 1.9); v = 1 + .006 * np.sin(2 * np.pi * 6 * x); pon(t, .12 * pulso(hz(n) * v, x, .5) * np.exp(-6 * x)); pon(t + 3 * PASO, .035 * pulso(hz(n), x, .5) * np.exp(-6 * x))
        if q in (0, 8) or (lleno and q in (4, 12)): pon(t, bombo(.75))
        if q in (4, 12): pon(t, caja_(.42 if lleno else .28))
        if q % 2 == 0 or (lleno and q % 4 == 3): pon(t, plato(.2 if q % 4 == 2 else .12))


def espacial():
    ac = [(40, 52, 55, 59, 64), (36, 52, 55, 60, 64), (43, 50, 55, 59, 67), (38, 50, 57, 62, 66)]   # Em C G D
    oct_ = [0, 0, 12, 0, 7, 0, 12, 10]
    for c in range(COMP):
        t = c * 16 * PASO; A = ac[c % 4]; L = 16 * PASO; x = ej(L + .9); env = np.minimum(1, x / .5) * np.minimum(1, np.maximum(0, (L + .9 - x)) / .9); cu = np.zeros(len(x))
        if callado(t) and not suave(t): env = env * .3
        for m in A[1:]:
            for de in (-.07, .05): f = hz(m + de); cu += 2 * ((f * x + m * .37) % 1) - 1
        pon(t, .075 * env * bajos(cu, 700 + 500 * (c % 4 == 3) + (500 if zona(t) >= ULT else 0)))
    for p in range(PASOS):
        t = p * PASO; c = p // 16; q = p % 16; A = ac[c % 4]; z = zona(t); lleno = z == 0 or z >= ULT
        if callado(t): continue
        if q % 2 == 0:
            x = ej(PASO * 1.6); f = hz(A[0] + (oct_[q // 2] if oct_[q // 2] != 10 else 7)); s = bajos(2 * ((f * x) % 1) - 1, 420); pon(t, .30 * s * np.exp(-7 * x) * np.minimum(1, x * 300))
        if q == 0 or (q in (6, 10) and lleno) or (q == 10 and not lleno): pon(t, bombo(.95 if q == 0 else .6, 42, .5))
        if q in (4, 12) and lleno: pon(t, caja_(.22))
        if q % 4 == 2: pon(t, plato(.10 if lleno else .06))
        if lleno and q in (0, 3, 6, 9, 12, 14):
            x = ej(1.1); n = A[1 + (q // 3) % 4] + 24; b = np.sin(2 * np.pi * hz(n) * x) * np.exp(-5 * x) + .3 * np.sin(2 * np.pi * 3 * hz(n) * x) * np.exp(-12 * x)
            for e, v in ((0, .085), (3, .04), (6, .02)): pon(t + e * PASO, v * b)


def caricia():
    """Historia tierna: piano suave, cajita de música y colchón cálido. Sin batería; en las partes de movimiento entra un pizzicato."""
    ac = [(48, 60, 64, 67), (47, 59, 62, 67), (45, 57, 60, 64), (41, 57, 60, 65), (41, 57, 60, 65), (40, 55, 60, 64), (38, 57, 62, 65), (43, 55, 59, 62)]   # Do Sol/Si Lam Fa | Fa Do/Mi Rem Sol
    mel = [[76, 0, 79, 0, 0, 0, 76, 0], [74, 0, 79, 0, 0, 0, 0, 0], [72, 0, 76, 0, 81, 0, 79, 0], [81, 0, 0, 0, 79, 0, 77, 0],
           [77, 0, 81, 0, 84, 0, 81, 0], [79, 0, 0, 0, 76, 0, 0, 0], [77, 0, 76, 0, 74, 0, 0, 0], [71, 0, 74, 0, 79, 0, 0, 0]]
    def piano(m, v, dur=2.6):
        x = ej(dur); f = hz(m); y = sum(np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * x) * np.exp(-(1.1 + .55 * k + m / 90) * x) / k ** 1.7 for k in range(1, 7)); return v * y * np.minimum(1, x / .006) * np.minimum(1, (dur - x) / .2)
    def cajita(m, v):
        x = ej(1.9); f = hz(m); return v * np.minimum(1, x / .002) * (np.sin(2 * np.pi * f * x) * np.exp(-3 * x) + .28 * np.sin(2 * np.pi * 3.01 * f * x) * np.exp(-8 * x) + .12 * np.sin(2 * np.pi * 5.42 * f * x) * np.exp(-16 * x))
    def dedo(m, v): x = ej(.32); f = hz(m); return v * sum(np.sin(2 * np.pi * f * k * x) * np.exp(-(9 + 5 * k) * x) / k for k in range(1, 5)) * np.minimum(1, x / .003)
    for c in range(COMP):
        t = c * 16 * PASO; A = ac[c % 8]; L = 16 * PASO; x = ej(L + 1.0); env = np.minimum(1, x / .7) * np.minimum(1, (L + 1.0 - x) / 1.0); cu = np.zeros(len(x))
        for m in A[1:]:
            for de in (-.06, .06): cu += tri(hz(m + de), x + m * .013)
        pon(t, .050 * env * bajos(cu, 900)); tr = suave(t + .5)
        for q, n in ((0, 0), (0, 2), (4, 1), (6, 3), (8, 2), (10, 1), (12, 3), (14, 2)): pon(t + q * PASO, piano(A[n] - (12 if n == 0 and A[0] > 44 else 0), (.20 if n == 0 else .105) * (1.15 if tr else .85)))
        for q, n in enumerate(mel[c % 8]):
            if not n: continue
            pon(t + 2 * q * PASO, piano(n, .17) if tr else cajita(n, .15))
            if tr: pon(t + 2 * q * PASO, cajita(n + 12, .035))
            pon(t + (2 * q + 3) * PASO, cajita(n, .035))   # eco
        if not tr and zona(t + .3) in (0, 1, ULT, ULT + 1):
            for q in range(0, 16, 2): pon(t + q * PASO, dedo(A[1 + (q // 2) % 3] + (12 if q % 8 == 6 else 0), .085 if q % 4 else .11))


EST = M.get('estilo', 'chip')
{'chip': chip, 'caricia': caricia}.get(EST, espacial)()
if EST != 'caricia': subida(MEJOR, 2.0 * 4 * PASO, .32)
for e in ENTRADAS if EST != 'caricia' else []:   # platillo suave en cada cambio
    x = ej(1.1); r = rng.uniform(-1, 1, len(x)); pon(e, (.16 if e == MEJOR else .08) * (r - bajos(r, 4200)) * np.exp(-3.6 * x))
for t in M.get('brillos', []):   # campanitas propias en un momento clave
    for i, n in enumerate((83, 88, 91, 95)): x = ej(1.4); pon(t + i * .11, .10 * np.sin(2 * np.pi * hz(n) * x) * np.exp(-3.5 * x))
buf -= buf.mean(); buf *= 10 ** (-20 / 20) / np.sqrt(np.mean(buf ** 2)); buf = np.tanh(buf * 1.1) / 1.1
out = os.path.join(d, 'musica.wav')
with wave.open(out, 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype('<i2').tobytes())
print('música lista', out, f'{TOTAL} s, {COMP} compases, {60 / (4 * PASO):.1f} pulsos por minuto; salto en la unión: {abs(buf[0] - buf[-1]):.3f}')
