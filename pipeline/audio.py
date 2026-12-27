#!/usr/bin/env python3
"""Prepara la voz de un Short: corta silencios, acelera un poco y saca el tiempo de cada palabra.

    python3 audio.py <carpeta_video> [--transcripcion archivo]

Necesita en la carpeta:
  - voz_raw.wav    la voz de Speko (Cartesia "Dario"), leyendo video.json -> "lineas" unidas con espacios
  - words.json     palabras con tiempos ({"words":[{"text","start","end"}]}). Con --transcripcion se crea
                   desde el resultado de la transcripción de Speko (palabras con start_ms / end_ms).
Escribe voz.wav y timing.json (inicio de cada línea y de cada palabra).

En video.json se puede ajustar:
  "tempo": 1.08                                   velocidad final (1.0 = igual)
  "pausas": {"entre_lineas": 0.30, "dentro": 0.16}  silencios que se dejan, en segundos
  "correcciones": {"Bugga": "Bugha"}              arreglos a palabras mal transcritas (se ven en los subtítulos)
"""
import difflib, json, os, re, subprocess, sys, unicodedata


def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r"[^a-z0-9ñ]", '', w)


def cargar_transcripcion(path):
    raw = open(path, encoding='utf-8').read()
    # el resultado de la herramienta puede venir envuelto; se busca la lista de palabras
    i = raw.find('{')
    data = None
    for start in [m.start() for m in re.finditer(r'\{', raw)][:50]:
        try:
            data = json.loads(raw[start:]); break
        except Exception:
            continue
    if data is None:
        raise SystemExit('no pude leer la transcripción')

    def buscar(o):
        if isinstance(o, dict):
            if isinstance(o.get('words'), list):
                return o['words']
            for v in o.values():
                r = buscar(v)
                if r: return r
        if isinstance(o, list):
            for v in o:
                r = buscar(v)
                if r: return r
        if isinstance(o, str) and '"words"' in o:
            try:
                return buscar(json.loads(o))
            except Exception:
                return None
        return None
    ws = buscar(data) or []
    out = []
    for w in ws:
        txt = w.get('text') or w.get('word') or ''
        if 'start_ms' in w:
            s, e = w['start_ms'] / 1000, w['end_ms'] / 1000
        else:
            s, e = w['start'], w['end']
        if txt.strip():
            out.append({'text': txt.strip(), 'type': 'word', 'start': s, 'end': e})
    return out


def main():
    a = sys.argv[1:]
    d = os.path.abspath(a[0])
    cfg = json.load(open(os.path.join(d, 'video.json'), encoding='utf-8'))
    if '--transcripcion' in a:
        W = cargar_transcripcion(a[a.index('--transcripcion') + 1])
        json.dump({'words': W}, open(os.path.join(d, 'words.json'), 'w'), ensure_ascii=False, indent=0)
    W = json.load(open(os.path.join(d, 'words.json'), encoding='utf-8'))['words']
    W = [w for w in W if w.get('type', 'word') == 'word']
    for k, v in (cfg.get('correcciones') or {}).items():
        for w in W:
            if w['text'].strip('.,:;¿?¡!') == k:
                w['text'] = w['text'].replace(k, v)

    # alinear el guion con la transcripción para saber dónde empieza cada línea
    lineas = cfg['lineas']
    guion, linea_de = [], []
    for li, l in enumerate(lineas):
        for tok in l.split():
            if norm(tok):
                guion.append(norm(tok)); linea_de.append(li)
    trans = [norm(w['text']) for w in W]
    sm = difflib.SequenceMatcher(None, guion, trans, autojunk=False)
    mapa = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            mapa[blk.a + k] = blk.b + k
    starts = []
    for li in range(len(lineas)):
        idx = [i for i, x in enumerate(linea_de) if x == li]
        j = None
        for off, i in enumerate(idx):
            if i in mapa:
                j = max(0, mapa[i] - off); break
        if j is None:
            raise SystemExit(f'no encontré la línea {li} en la transcripción: {lineas[li][:50]}')
        starts.append(j)
    starts[0] = 0
    for i in range(1, len(starts)):
        if starts[i] <= starts[i - 1]:
            raise SystemExit(f'las líneas {i-1} y {i} quedaron desordenadas; revisa words.json')
    print('líneas empiezan en:', [W[s]['text'] for s in starts])

    raw = os.path.join(d, 'voz_raw.wav')
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'silencedetect=noise=-40dB:d=0.18', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    S = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    E = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    pz = cfg.get('pausas', {})
    entre, dentro, inicio = pz.get('entre_lineas', 0.30), pz.get('dentro', 0.16), pz.get('inicio', 0.04)
    bounds = [(W[s - 1]['end'] + W[s]['start']) / 2 for s in starts[1:]]
    cuts = []
    # Silencio inicial corto (menos de 0,18 s): también se quita, para que la voz suene desde el primer cuadro.
    rl = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'silencedetect=noise=-40dB:d=0.03', '-f', 'null', '-'],
                        capture_output=True, text=True).stderr
    ml = re.search(r'silence_start: 0(?:\.0+)?\s.*?silence_end: ([\d.]+)', rl, re.S)
    if ml and (not S or S[0] >= 0.05):
        cuts.append((0.0, max(0.0, float(ml.group(1)) - inicio)))
    for s0, e0 in zip(S, E):
        keep = entre if any(s0 - 0.15 <= x <= e0 + 0.15 for x in bounds) else dentro
        if s0 < 0.05:
            cuts.append((0.0, max(0.0, e0 - inicio))); continue
        if e0 - s0 > keep + 0.02:
            cuts.append((s0 + keep / 2, e0 - keep / 2))
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', raw],
                               capture_output=True, text=True).stdout)
    keepsegs, p = [], 0.0
    for c0, c1 in cuts:
        if c0 > p: keepsegs.append((p, c0))
        p = max(p, c1)
    keepsegs.append((p, dur))

    def mp(t):
        n = 0.0
        for s0, e0 in keepsegs:
            if t <= s0: return n
            if t <= e0: return n + (t - s0)
            n += e0 - s0
        return n

    TEMPO = cfg.get('tempo', 1.08)
    newlen = sum(e0 - s0 for s0, e0 in keepsegs)
    f = ''.join(f'[0:a]atrim={s0:.3f}:{e0:.3f},asetpts=PTS-STARTPTS[c{i}];' for i, (s0, e0) in enumerate(keepsegs))
    f += ''.join(f'[c{i}]' for i in range(len(keepsegs)))
    f += f'concat=n={len(keepsegs)}:v=0:a=1,atempo={TEMPO},highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120[out]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-filter_complex', f, '-map', '[out]', '-ar', '44100',
                    os.path.join(d, 'voz.wav')], check=True)
    lines = []
    for li, s in enumerate(starts):
        e = starts[li + 1] if li + 1 < len(starts) else len(W)
        ws = [round(mp(W[j]['start']) / TEMPO, 3) for j in range(s, e)]
        end = mp(W[e - 1]['end']) / TEMPO
        lines.append({'s': ws[0], 'd': round(end - ws[0], 3), 't': ' '.join(W[j]['text'] for j in range(s, e)), 'w': ws})
    # Las marcas de la transcripción van de 0,1 en 0,1 s: la línea 0 empieza donde de verdad suena la voz.
    r0 = subprocess.run(['ffmpeg', '-hide_banner', '-i', os.path.join(d, 'voz.wav'), '-af', 'silencedetect=noise=-40dB:d=0.03',
                         '-f', 'null', '-'], capture_output=True, text=True).stderr
    m0 = re.search(r'silence_start: 0(?:\.0+)?\s.*?silence_end: ([\d.]+)', r0, re.S)
    onset = float(m0.group(1)) if m0 else 0.0
    if onset < lines[0]['s']:
        lines[0]['d'] = round(lines[0]['d'] + lines[0]['s'] - onset, 3)
        lines[0]['s'] = lines[0]['w'][0] = round(onset, 3)
    total = round(newlen / TEMPO + 0.4, 2)
    json.dump({'lines': lines, 'total': total}, open(os.path.join(d, 'timing.json'), 'w'), ensure_ascii=False)
    print('voz original', round(dur, 2), 's -> final', round(newlen / TEMPO, 2), 's; video', total, 's')
    for l in lines:
        print(f"  {l['s']:6.2f}s  {l['d']:5.2f}s  {l['t'][:70]}")


if __name__ == '__main__':
    main()
