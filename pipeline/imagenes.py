#!/usr/bin/env python3
"""Genera y prepara las imágenes de un Short.

    python3 imagenes.py <carpeta_video>                 # genera 2 variantes de cada imagen en raw/
    python3 imagenes.py <carpeta_video> hook f2         # solo esas claves
    python3 imagenes.py <carpeta_video> --variantes 1   # una sola variante (el plan gratis da 1 imagen cada 45 s)
    python3 imagenes.py <carpeta_video> --usar hook 1   # recorta y mejora raw/hook_1.jpg -> img/hook.jpg

Usa Pollinations (gratis). Las indicaciones están en video.json -> "imagenes" -> clave -> "prompt".
Siempre se agrega el estilo de abajo: sin personas, sin personajes, sin texto y sin logos.
"""
import json, os, re, subprocess, sys, time, urllib.parse

ESTILO = (", cinematic movie still, photorealistic, dramatic lighting, high contrast, sharp focus, highly detailed, "
          "vertical composition, main subject centered in the middle of the frame, no people, no characters, "
          "no text, no letters, no logos, no watermark")
FILTRO = ("crop=iw:ih*0.94:0:0,scale=-2:1920:flags=lanczos,crop=1080:1920,"
          "unsharp=5:5:0.6:5:5:0.0,eq=contrast=1.05:saturation=1.1")
# Video largo de historia ("modo": "historia"): imágenes horizontales a pantalla completa (1920x1080).
ESTILO_H = ESTILO.replace("vertical composition, main subject centered in the middle of the frame",
                          "wide horizontal 16:9 composition, cinematic establishing shot")
FILTRO_H = ("crop=iw:ih*0.94:0:0,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,"
            "unsharp=5:5:0.6:5:5:0.0,eq=contrast=1.05:saturation=1.1")


def horizontal(cfg):
    return cfg.get('modo') == 'historia' or cfg.get('horizontal')


def generar(d, cfg, claves, nv=2):
    os.makedirs(os.path.join(d, 'raw'), exist_ok=True)
    for k in claves:
        prompt = cfg['imagenes'][k]['prompt'] + (ESTILO_H if horizontal(cfg) else ESTILO)
        w, h = (1344, 768) if horizontal(cfg) else (768, 1344)
        for v in range(nv):
            out = os.path.join(d, 'raw', f'{k}_{v}.jpg')
            if os.path.exists(out) and os.path.getsize(out) > 20000:
                print(k, v, 'ya existe', flush=True)
                continue
            for intento in range(40):
                seed = 2000 + cfg.get('numero', 0) * 7 + v * 37
                url = ('https://image.pollinations.ai/prompt/' + urllib.parse.quote(prompt)
                       + f'?width={w}&height={h}&nologo=true&seed={seed}')
                r = subprocess.run(['curl', '-sS', '-L', '--max-time', '200', '-o', out, '-w', '%{http_code}', url],
                                   capture_output=True, text=True)
                print(k, v, r.stdout, flush=True)
                if r.stdout == '200' and os.path.getsize(out) > 20000:
                    break
                # la red es compartida: el aviso 402 dice cuántos segundos faltan para el próximo turno;
                # se espera justo eso (+1 s) para pedir apenas se abre, en vez de 47 s fijos
                try:
                    espera = int(re.search(r'Retry after (\d+)s', open(out, errors='ignore').read()).group(1)) + 1
                except Exception:
                    espera = 47
                time.sleep(max(2, espera))


def usar(d, clave, variante, cfg=None):
    filtro = FILTRO_H if cfg and horizontal(cfg) else FILTRO
    src = os.path.join(d, 'raw', f'{clave}_{variante}.jpg')
    dst = os.path.join(d, 'img', f'{clave}.jpg')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-vf', filtro, '-q:v', '2', dst], check=True)
    print('lista', dst)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(1)
    d = os.path.abspath(a[0])
    cfg = json.load(open(os.path.join(d, 'video.json'), encoding='utf-8'))
    if '--usar' in a:
        i = a.index('--usar')
        usar(d, a[i + 1], a[i + 2], cfg)
    else:
        nv = int(a[a.index('--variantes') + 1]) if '--variantes' in a else 2
        claves = [x for x in a[1:] if not x.startswith('--') and not x.isdigit()]
        generar(d, cfg, claves or list(cfg['imagenes']), nv)
