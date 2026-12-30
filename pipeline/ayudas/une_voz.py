"""Une los trozos de voz de un documental y escribe voz_raw.wav y transcripcion.json.

    python3 une_voz.py <carpeta_video> <registro_o_json_con_transcripciones>

Lee <carpeta>/voz_plan.json:
  {"lineas": "lineas.json", "pausa": 1.25,
   "trozos": [{"wav":"voz_0.wav","empieza":"Mortal Kombat iba","lineas":[0,1]}, ...],
   "cambios": [{"wav":"voz_4.wav","desde":73.2,"hasta":91.9,"por":"voz_4b.wav","empieza":"El programador ya"}]}
Los tiempos salen de la transcripción; las palabras, del guion (así los nombres y números quedan bien escritos).
"""
import difflib, json, os, re, subprocess, sys, unicodedata, wave
import numpy as np
d, LOG = os.path.abspath(sys.argv[1]), sys.argv[2]
P = json.load(open(os.path.join(d, 'voz_plan.json'), encoding='utf-8'))
L = json.load(open(os.path.join(d, P['lineas']), encoding='utf-8'))
if isinstance(L, dict): L = L['lineas']
SR = 44100
buscados = [x['empieza'] for x in P['trozos'] + P.get('cambios', [])]
hall = {}

def rec(o):
    if isinstance(o, str):
        for m in re.finditer(r'\{"cost_usd"', o):
            try: obj, _ = json.JSONDecoder().raw_decode(o[m.start():])
            except Exception: continue
            for t in buscados:
                if 'words' in obj and obj['text'].startswith(t): hall[t] = obj['words']
    elif isinstance(o, dict): [rec(v) for v in o.values()]
    elif isinstance(o, list): [rec(v) for v in o]

for l in open(LOG, encoding='utf-8'):
    if 'start_ms' in l: rec(json.loads(l))
falta = [t for t in buscados if t not in hall]
if falta: raise SystemExit(f'faltan transcripciones: {falta}')

def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    return re.sub('[^a-z0-9ñ]', '', ''.join(c for c in w if unicodedata.category(c) != 'Mn'))

def lee(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(d, f), '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'],
                       capture_output=True).stdout
    return np.frombuffer(r, np.int16).astype(np.float32) / 32768

def pals(t):
    # start_ms a veces viene roto: nunca antes del final de la palabra anterior
    out, p = [], 0.0
    for w in hall[t]:
        s, e = w['start_ms'] / 1000, w['end_ms'] / 1000
        s = max(s, p); e = max(e, s + .02); p = e
        out.append([w['text'], s, e])
    return out

def rms(a, win=882): return np.sqrt(np.convolve(a * a, np.ones(win) / win, 'same'))

def callado(e, x0, x1):
    i0, i1 = int(x0 * SR), int(x1 * SR)
    return (i0 + int(np.argmin(np.convolve(e[i0:i1], np.ones(2000) / 2000, 'same')))) / SR

out, W, t = [], [], 0.0
for tr in P['trozos']:
    a, ws = lee(tr['wav']), pals(tr['empieza'])
    for c in [c for c in P.get('cambios', []) if c['wav'] == tr['wav']]:
        b, wb, e = lee(c['por']), pals(c['empieza']), rms(a)
        x0, x1 = callado(e, c['desde'] - .25, c['desde'] + .25), callado(e, c['hasta'] - .25, c['hasta'] + .25)
        eb = np.where(rms(b) > .006)[0]; b0, b1 = max(0, eb[0] - 2205), min(len(b), eb[-1] + 5292)
        viejo = a[int(x0 * SR):int(x1 * SR)]; b = b[b0:b1]
        g = np.sqrt((viejo[np.abs(viejo) > .02] ** 2).mean()) / np.sqrt((b[np.abs(b) > .02] ** 2).mean())
        b = b * g; hueco = np.zeros(int(.35 * SR), np.float32)
        nuevo = np.concatenate([hueco, b, hueco]); off = x0 + .35 - b0 / SR; mueve = len(nuevo) / SR - (x1 - x0)
        ws = [w for w in ws if w[2] <= x0 + .1] + [[w[0], w[1] + off, w[2] + off] for w in wb] + \
             [[w[0], w[1] + mueve, w[2] + mueve] for w in ws if w[1] >= x1 - .1]
        a = np.concatenate([a[:int(x0 * SR)], nuevo, a[int(x1 * SR):]])
        print('cambio', c['por'], 'ganancia', round(float(g), 2), 'mueve', round(mueve, 2))
    g, ld = [], []
    for li in tr['lineas']:
        for x in L[li].split():
            if norm(x): g.append(x); ld.append(li)
    tie = [None] * len(g)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [norm(x) for x in g], [norm(w[0]) for w in ws], autojunk=False).get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1): tie[i1 + k] = (ws[j1 + k][1], ws[j1 + k][2])
        elif i2 > i1:
            s = ws[j1][1] if j2 > j1 else (ws[j1 - 1][2] if j1 else 0.0)
            f = ws[j2 - 1][2] if j2 > j1 else (ws[j1][1] if j1 < len(ws) else len(a) / SR)
            tam = [len(x) for x in g[i1:i2]]; tot = sum(tam); ac = 0
            if j2 == j1 or f - s > .5: print('   repartidas:', ' '.join(g[i1:i2]), f'{s:.1f}-{f:.1f}')
            for k, n in enumerate(tam):
                tie[i1 + k] = (s + (f - s) * ac / tot, s + (f - s) * (ac + n) / tot); ac += n
    e = rms(a); cor = [0.0]
    for li in tr['lineas'][1:]:
        i = ld.index(li); cor.append(callado(e, tie[i - 1][1] - .15, tie[i][0] + .15))
    cor.append(len(a) / SR)
    for q, li in enumerate(tr['lineas']):
        c0, c1 = cor[q], cor[q + 1]; seg = a[int(c0 * SR):int(c1 * SR)]
        on = np.where(e[int(c0 * SR):int(c1 * SR)] > .006)[0]
        i0, i1 = max(0, on[0] - int(.05 * SR)), min(len(seg), on[-1] + int(.12 * SR)); seg = seg[i0:i1].copy()
        f = int(.01 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        if out: out.append(np.zeros(int(P['pausa'] * SR), np.float32)); t += int(P['pausa'] * SR) / SR
        off = t - c0 - i0 / SR
        for i, x in enumerate(ld):
            if x == li: W.append(dict(text=g[i], start_ms=round(max(t, tie[i][0] + off) * 1000), end_ms=round((tie[i][1] + off) * 1000)))
        print('línea', li, 'inicia', round(t, 2), 'dura', round(len(seg) / SR, 2)); out.append(seg); t += len(seg) / SR
a = np.concatenate(out)
with wave.open(os.path.join(d, 'voz_raw.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump({'words': W}, open(os.path.join(d, 'transcripcion.json'), 'w'), ensure_ascii=False)
print('total', round(t, 2), len(W), 'palabras')
