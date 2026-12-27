#!/usr/bin/env python3
"""Plan B de imágenes (gratis): FLUX.1 schnell en el Space público de Hugging Face, por su API de Gradio.

    python3 hf_img.py <carpeta_video> [clave ...] [--variantes 2] [--krea]

Con --krea usa el Space de FLUX.1 Krea dev (otra cuota; más lento, más detalle) y numera las variantes desde 5.

Escribe raw/<clave>_1.jpg, raw/<clave>_2.jpg... con el mismo estilo que imagenes.py. Luego se elige con
    python3 imagenes.py <carpeta_video> --usar <clave> <n>
"""
import json, os, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imagenes import ESTILO, ESTILO_H, horizontal

BASE = 'https://evalstate-flux1-schnell.hf.space/gradio_api'
KREA = '--krea' in sys.argv
if KREA:
    BASE = 'https://mcp-tools-flux-1-krea-dev.hf.space/gradio_api'


def pedir(prompt, seed, w, h):
    data = [prompt, seed, False, w, h, 4.5, 22] if KREA else [prompt, seed, False, w, h, 4]
    body = json.dumps({'data': data}).encode()
    r = urllib.request.Request(BASE + '/call/infer', body, {'Content-Type': 'application/json'})
    eid = json.load(urllib.request.urlopen(r, timeout=60))['event_id']
    txt = urllib.request.urlopen(BASE + '/call/infer/' + eid, timeout=300).read().decode()
    for line in txt.splitlines():
        if line.startswith('data:') and '"url"' in line:
            return json.loads(line[5:])[0]['url']
    raise RuntimeError(txt[-300:])


def una(d, cfg, clave, n):
    hz = horizontal(cfg)
    prompt = cfg['imagenes'][clave]['prompt'] + (ESTILO_H if hz else ESTILO)
    w, h = (1344, 768) if hz else (768, 1344)
    out = os.path.join(d, 'raw', f'{clave}_{n}.jpg')
    if os.path.exists(out) and os.path.getsize(out) > 20000:
        return f'{clave}_{n} ya existe'
    for intento in range(3):
        try:
            url = pedir(prompt, 1000 * n + 7 * intento + sum(map(ord, clave)), w, h)
            tmp = os.path.join(d, 'raw', f'{clave}_{n}.webp')
            urllib.request.urlretrieve(url, tmp)
            out = os.path.join(d, 'raw', f'{clave}_{n}.jpg')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-q:v', '2', out], check=True)
            os.remove(tmp)
            return f'{clave}_{n} ok'
        except Exception as e:
            err = e
    return f'{clave}_{n} FALLÓ: {err}'


def main():
    a = sys.argv[1:]
    d = os.path.abspath(a[0])
    nv = int(a[a.index('--variantes') + 1]) if '--variantes' in a else 2
    claves = [x for x in a[1:] if not x.startswith('--') and not x.isdigit()]
    cfg = json.load(open(os.path.join(d, 'video.json'), encoding='utf-8'))
    claves = claves or list(cfg['imagenes'])
    os.makedirs(os.path.join(d, 'raw'), exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        n0 = 5 if KREA else 1
        for r in ex.map(lambda kn: una(d, cfg, *kn), [(k, n) for k in claves for n in range(n0, n0 + nv)]):
            print(r, flush=True)


if __name__ == '__main__':
    main()
