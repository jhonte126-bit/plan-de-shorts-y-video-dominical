#!/usr/bin/env python3
"""Música propia para los reels de BILLARES MARIELA (sin derechos de nadie): swing de salón.
   python3 billar/musica_billar.py <carpeta_video>  -> musica.wav   (dura lo mismo que el video y se repite sin corte)"""
import json, os, sys, wave
import numpy as np
d = os.path.abspath(sys.argv[1]); TOTAL = json.load(open(os.path.join(d, 'timing.json')))['total']
SR = 44100; N = int(TOTAL * SR); NEG = max(16, 4 * round(TOTAL * 124 / 60 / 4)); Q = TOTAL / NEG
buf = np.zeros(N); rng = np.random.default_rng(8); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pon(t, x):
    i = int(t * SR) % N; np.add.at(buf, (i + np.arange(len(x))) % N, x)
def ej(s): return np.arange(int(s * SR)) / SR
def bajo(m, v=.30):
    x = ej(Q * 1.05); f = hz(m); pon_ = sum(a * np.sin(2 * np.pi * f * k * x) for k, a in ((1, 1), (2, .45), (3, .16)))
    return v * pon_ * np.exp(-3.2 * x) * np.minimum(1, x * 250) * np.minimum(1, (x[-1] - x) * 60)
def piano(m, dur, v=.05):
    x = ej(dur); f = hz(m); return v * np.sin(2 * np.pi * f * x + 1.1 * np.exp(-5 * x) * np.sin(2 * np.pi * f * 2 * x)) * np.exp(-2.6 * x) * np.minimum(1, x * 200) * np.minimum(1, (x[-1] - x) * 30)
def escobilla(v, c):
    x = ej(.14); r = rng.uniform(-1, 1, len(x)); return v * np.diff(r, prepend=0) * np.exp(-c * x) * np.minimum(1, x * 300)
# vuelta en La menor: Am7 D7 Gmaj7 E7
BAJO = [[45, 48, 52, 49], [50, 54, 57, 53], [43, 47, 50, 53], [52, 50, 47, 46]]
ACO = [[60, 64, 67, 71], [60, 64, 66, 69], [59, 62, 66, 69], [59, 62, 65, 68]]
for n in range(NEG):
    c, b = (n // 4) % 4, n % 4; t = n * Q
    pon(t, bajo(BAJO[c][b])); pon(t, escobilla(.05 if b % 2 == 0 else .10, 34)); pon(t + Q * .66, escobilla(.045, 50))
    if b in (0, 1):
        for m in ACO[c]: pon(t + (Q * .66 if b == 1 else 0), piano(m, Q * (1.4 if b == 0 else .8)))
buf *= .30 / np.abs(buf).max()
with wave.open(os.path.join(d, 'musica.wav'), 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype('<i2').tobytes())
print('musica lista', TOTAL, 's,', round(60 / Q), 'negras por minuto')
