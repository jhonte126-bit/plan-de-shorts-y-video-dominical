#!/usr/bin/env python3
"""Revisa un Short antes de subirlo. Si algo falla, termina con error y NO se debe subir.

    python3 validar.py <carpeta_video>                 # revisa y, si todo está bien, escribe guion_NN_slug.md
    python3 validar.py <carpeta_video> --auto-titulo   # si el título no sirve, pone uno generado y sigue
    python3 validar.py <carpeta_video> --registrar     # después de publicar: agrega el tema y los secretos a temas_usados.md

Revisa:
  - Título: no vacío, no una fecha, no genérico, con el nombre del juego y de 60 caracteres o menos.
  - Tema: que el juego no esté ya hecho (salvo "parte_2": true) y avisa si un secreto se parece a uno ya contado.
  - Duración: 40 s como máximo, 55 s con "formato": "profundo" (aviso si dura menos de 25 s). La voz empieza antes de 0,15 s.
  - "formato": "uno" (un solo dato, serie numerada): 34 s como máximo y 15 s como mínimo, título de 45 letras o menos sin
    "5 secretos" ni "casi nadie conoce", y el resumen y las 2 fuentes van en la raíz de video.json.
  - Gancho en pantalla: 8 palabras como máximo.
  - Comentario para fijar, descripción con #shorts, etiquetas (máx. 30 y 500 letras) y 2 fuentes por secreto.
  - Zona segura y frame 0 (resultado de: node render.js <carpeta> --check).
"""
import glob, json, os, re, subprocess, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
PROYECTO = os.path.dirname(AQUI)
TEMAS = os.path.join(PROYECTO, 'temas_usados.md')
HOOKSCORE = next(iter(glob.glob(os.path.expanduser('~/.claude/plugins/synced/*/yt-script/skills/yt-script/hookscore.py'))), '')
MESES = 'enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre'
GENERICOS = {'video', 'videos', 'short', 'shorts', 'nuevo video', 'video nuevo', 'mi video', 'sin titulo', 'sin título',
             'untitled', 'titulo', 'título', 'test', 'prueba', 'gaming', 'videojuegos', 'secretos', 'curiosidades'}
MAX_TITULO = 60


def sin_acentos(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


def limpiar_titulo(t):
    t = re.sub(r'#\w+', '', t)
    t = ''.join(c for c in t if c.isalnum() or c.isspace() or c in "'’:,.-¿?¡!")
    return re.sub(r'\s+', ' ', t).strip()


def revisar_titulo(titulo, juego):
    p = []
    t = (titulo or '').strip()
    base = sin_acentos(limpiar_titulo(t))
    if not t:
        return ['está vacío']
    if re.fullmatch(rf'\s*\d{{1,2}}\s+de\s+({MESES})(\s+de\s+\d{{4}})?\s*', base) or \
       re.search(r'\b\d{4}[-/.]\d{1,2}[-/.]\d{1,2}\b', t) or re.search(r'\b\d{1,2}[-/.]\d{1,2}[-/.]\d{2,4}\b', t) or \
       re.match(r'^(vid|img|pxl|mov|video)[_ -]?\d{6,}', base):
        p.append('parece una fecha o el nombre de un archivo')
    if base in GENERICOS or len(base.split()) < 3:
        p.append('es genérico o muy corto')
    if sin_acentos(juego) not in base:
        p.append(f'no nombra el juego ({juego})')
    if len(t) > MAX_TITULO:
        p.append(f'tiene {len(t)} caracteres (máximo {MAX_TITULO})')
    return p


def titulo_sugerido(cfg):
    t = f"5 secretos de {cfg['juego']} que casi nadie conoce"
    e = cfg.get('emoji', '')
    if e and len(t) + 1 + len(e) <= MAX_TITULO:
        t += ' ' + e
    return t


def seccion(md, titulo):
    m = re.search(rf'^## {re.escape(titulo)}.*?$(.*?)(?=^## |\Z)', md, re.S | re.M)
    return m.group(1) if m else ''


PALABRAS_VACIAS = set('de la el los las un una y en que se su por con del al lo es para como mas más sus le les fue era a o'.split())


def significativas(s):
    return {w for w in re.findall(r'[a-z0-9ñ]+', sin_acentos(s)) if w not in PALABRAS_VACIAS and len(w) > 2}


def main():
    a = sys.argv[1:]
    d = os.path.abspath(a[0])
    cfgp = os.path.join(d, 'video.json')
    cfg = json.load(open(cfgp, encoding='utf-8'))
    errores, avisos = [], []
    uno = cfg.get('formato') == 'uno'
    DATOS = [cfg] if uno else cfg['secretos']
    if uno:
        tt = sin_acentos(cfg.get('titulo', ''))
        if len(cfg.get('titulo', '')) > 45:
            errores.append(f'título: tiene {len(cfg["titulo"])} caracteres (máximo 45 en el formato de un solo dato)')
        if re.search(r'5 secretos|casi nadie conoce', tt):
            errores.append('título: ya no se usa "5 secretos" ni "casi nadie conoce"')
        if not cfg.get('serie', {}).get('nombre') or not cfg['serie'].get('n'):
            errores.append('falta "serie": {"nombre", "n", "rotulo"}')

    if '--registrar' in a:
        sin_costos(d); registrar(cfg); return

    # título
    prob = revisar_titulo(cfg.get('titulo', ''), cfg['juego'])
    if prob:
        sug = titulo_sugerido(cfg)
        if '--auto-titulo' in a:
            cfg['titulo'] = sug
            json.dump(cfg, open(cfgp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            avisos.append(f'el título no servía ({"; ".join(prob)}); puse: "{sug}"')
        else:
            errores.append(f'título: {"; ".join(prob)}. Sugerido: "{sug}" (o corre con --auto-titulo)')

    # tema repetido
    md = open(TEMAS, encoding='utf-8').read() if os.path.exists(TEMAS) else ''
    hechos = seccion(md, 'Temas de video ya hechos')
    if not uno and sin_acentos(cfg['juego']) in sin_acentos(hechos) and not cfg.get('parte_2'):
        errores.append(f'tema repetido: {cfg["juego"]} ya está en temas_usados.md (usa "parte_2": true solo con secretos nuevos)')
    # secretos ya contados: todo lo que sigue a "## Secretos ya contados", sin el bloque "## Notas"
    resto = md.split('## Secretos ya contados', 1)[-1] if '## Secretos ya contados' in md else ''
    resto = re.sub(r'^## Notas.*?(?=^### |\Z)', '', resto, flags=re.S | re.M)
    usados = [l.strip('- ').strip() for l in resto.splitlines() if l.strip().startswith('-')]
    for i, s in enumerate(DATOS, 1):
        A = significativas(s.get('resumen', ''))
        for u in usados:
            B = significativas(u)
            if A and B and len(A & B) / len(A | B) >= 0.4:
                avisos.append(f'el secreto {i} se parece a uno ya contado: "{u}"')

    # duración y gancho
    tp = os.path.join(d, 'timing.json')
    if os.path.exists(tp):
        T = json.load(open(tp, encoding='utf-8'))
        maxd = 55 if cfg.get('formato') == 'profundo' else 34 if uno else 40
        if T['total'] > maxd:
            errores.append(f'dura {T["total"]} s (máximo {maxd}). Recorta el guion.')
        elif T['total'] < (15 if uno else 25):
            avisos.append(f'dura solo {T["total"]} s')
        if T['lines'][0]['s'] > 0.15:
            errores.append(f'la voz empieza en {T["lines"][0]["s"]} s (debe empezar antes de 0,15 s)')
        dur_gancho = T['lines'][1]['s']
        if dur_gancho > 3.0:
            avisos.append(f'el gancho dura {dur_gancho:.1f} s (ideal: 3 s o menos)')
    else:
        errores.append('falta timing.json (corre audio.py)')
    g = cfg.get('gancho', {})
    n = len(g.get('texto_pantalla', '').split())
    if n == 0 or n > 8:
        errores.append(f'el gancho en pantalla tiene {n} palabras (máximo 8)')
    if os.path.exists(HOOKSCORE):
        r = subprocess.run([sys.executable, HOOKSCORE, '--json', '--hook', cfg['lineas'][0]], capture_output=True, text=True)
        try:
            h = json.loads(r.stdout)[0]
            avisos.append(f'hookscore del gancho: {h["verdict"]} ({h["band"]}). Solo de referencia: castiga ganchos de menos de 9 palabras y sin "tú".')
        except Exception:
            pass

    # textos para YouTube
    if not cfg.get('comentario_fijado', '').strip():
        errores.append('falta "comentario_fijado"')
    if '#shorts' not in cfg.get('descripcion', '').lower():
        errores.append('la descripción no tiene #shorts')
    et = cfg.get('etiquetas', [])
    if not et or len(et) > 30 or sum(len(x) for x in et) > 500:
        errores.append('etiquetas: entre 1 y 30, y 500 letras en total como máximo')
    for i, s in enumerate(DATOS, 1):
        if len(s.get('fuentes', [])) < 2:
            errores.append(f'el secreto {i} tiene menos de 2 fuentes')
    for i, s in enumerate(cfg['secretos'], 1):
        for p in s.get('pildoras', []):
            if len(p[0]) > 26:  # más de 26 letras parte la píldora en 2 líneas y la letra se ve chiquita
                errores.append(f'la píldora "{p[0]}" del secreto {i} tiene {len(p[0])} letras (máximo 26)')

    # zona segura
    sp = os.path.join(d, 'safezone.json')
    if not os.path.exists(sp):
        errores.append('falta safezone.json (corre: node render.js <carpeta> --check)')
    else:
        sz = json.load(open(sp, encoding='utf-8'))
        if not sz.get('ok'):
            errores.append(f'zona segura: {len(sz.get("violaciones", []))} textos fuera, frame 0 {sz.get("frame0")}, '
                           f'palabras no encontradas {sz.get("palabras_no_encontradas")}')

    for x in avisos:
        print('AVISO:', x)
    if errores:
        for x in errores:
            print('ERROR:', x)
        print('\nNO SUBIR: hay que arreglar lo de arriba.')
        sys.exit(1)
    print('Todo bien. Título:', cfg['titulo'], f'({len(cfg["titulo"])} caracteres)')
    if '--no-guion' not in a:
        escribir_guion(cfg)


def archivo(cfg):
    # nombre del MP4 final; en video.json "archivo" lo cambia (p. ej. en el formato profundo)
    return cfg.get('archivo') or f'teylor_5_secretos_{cfg["slug"]}.mp4'


def escribir_guion(cfg):
    out = os.path.join(PROYECTO, f'guion_{cfg["numero"]}_{cfg["slug"]}.md')
    uno = cfg.get('formato') == 'uno'
    L = [f'# Short #{cfg["numero"]}: {cfg["serie"]["nombre"]} #{cfg["serie"]["n"]} ({cfg["juego"]})' if uno else f'# Short #{cfg["numero"]}: {len(cfg["secretos"])} secretos de {cfg["juego"]}' + (' (formato profundo)' if cfg.get('formato') == 'profundo' else ''), '',
         f'Video: {archivo(cfg)}. Voz "Dario" de Cartesia vía Speko. Hecho con la plantilla nueva (pipeline/).',
         'YouTube: todavía no se ha subido.', '', '## Guion']
    L += [l if not l.startswith('¿') else l for l in cfg.get('guion_legible', cfg['lineas'])]
    L += ['', f'En pantalla al empezar: "{cfg["gancho"]["texto_pantalla"]}" y "{cfg["gancho"].get("promesa", "EL ÚLTIMO ES EL MEJOR 👀")}".', '',
          '## Imágenes (IA, sin personajes, personas ni logos)']
    L += [f'- {k}: {v["prompt"]}' for k, v in cfg['imagenes'].items()]
    L += ['', '## Metadatos para YouTube', f'- Título: {cfg["titulo"]}', f'- Descripción: {cfg["descripcion"]}',
          f'- Etiquetas: {", ".join(cfg["etiquetas"])}', '- Categoría: Videojuegos (20)', '- Contenido alterado o sintético: Sí', '',
          '## Comentario para fijar', 'Publícalo desde la app de YouTube y fíjalo (los tres puntos del comentario → Fijar):', '',
          f'> {cfg["comentario_fijado"]}', '', '## Fuentes']
    for i, s in enumerate([cfg] if uno else cfg['secretos'], 1):
        L.append(f'- {i}. {s["resumen"]}: ' + ' y '.join(s['fuentes']))
    open(out, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('guion escrito en', out)


def sin_costos(d):
    """El repositorio es público: quita de transcripcion.json el costo y el saldo de la cuenta de voz."""
    p = os.path.join(d, 'transcripcion.json')
    if not os.path.exists(p): return
    t = json.load(open(p, encoding='utf-8'))
    for k in ('cost_usd', 'billed_quantity', 'billed_unit', 'rate', 'balance_after_usd'): t.pop(k, None)
    json.dump(t, open(p, 'w', encoding='utf-8'), ensure_ascii=False)


def registrar(cfg):
    md = open(TEMAS, encoding='utf-8').read()
    uno = cfg.get('formato') == 'uno'
    tema = f'- {cfg["serie"]["nombre"].capitalize()} #{cfg["serie"]["n"]}: {cfg["titulo"]} (Short #{cfg["numero"]}: {archivo(cfg)})' if uno else f'- Secretos de {cfg["juego"]} (Short #{cfg["numero"]}: {archivo(cfg)})'
    if tema in md:
        print('ya estaba registrado'); return
    m = re.search(r'^## Temas de video ya hechos.*?$(.*?)(?=^## )', md, re.S | re.M)
    fin = m.end(1)
    md = md[:fin].rstrip('\n') + '\n' + tema + '\n\n' + md[fin:]
    md = md.rstrip('\n') + f'\n\n### {cfg["juego"]} (Short #{cfg["numero"]})\n' + '\n'.join(f'- {s["resumen"]}' for s in ([cfg] if uno else cfg['secretos'])) + '\n'
    open(TEMAS, 'w', encoding='utf-8').write(md)
    print('agregado a temas_usados.md')


if __name__ == '__main__':
    main()
