// Graba un Short a partir de la plantilla y los datos de una carpeta de video.
//
//   node render.js <carpeta_video>                      -> video_only.mp4 + events.json
//   node render.js <carpeta_video> --partes 3           -> lo mismo, armado en 3 partes a la vez (más rápido) y unido sin perder calidad
//   node render.js <carpeta_video> --preview 0 3.5 10   -> pv/pv_<t>.png  (agrega --guia para ver la zona segura en rojo)
//   node render.js <carpeta_video> --check              -> safezone.json  (falla si algún texto se sale de la zona segura,
//                                                          si el frame 0 no tiene imagen y gancho, o si falta una palabra clave)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
if (!args.length) { console.log('uso: node render.js <carpeta_video> [--preview t...] [--guia] [--check]'); process.exit(1); }
const DIR = path.resolve(args[0]);
const PREVIEW = args.includes('--preview') ? args.slice(args.indexOf('--preview') + 1).filter(x => !x.startsWith('--')).map(Number) : null;
const CHECK = args.includes('--check');
const GUIA = args.includes('--guia');
const FPS = 30;
const PARTES = args.includes('--partes') ? +args[args.indexOf('--partes') + 1] : 1;
const TRAMO = args.includes('--tramo') ? args.slice(args.indexOf('--tramo') + 1, args.indexOf('--tramo') + 3).map(Number) : null; // uso interno: parte k de n

(async () => {
  const VIDEO = JSON.parse(fs.readFileSync(path.join(DIR, 'video.json'), 'utf8'));
  const TIMING = JSON.parse(fs.readFileSync(path.join(DIR, 'timing.json'), 'utf8'));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.addInitScript(([v, t, base, assets, guia]) => {
    window.VIDEO = v; window.TIMING = t; window.BASE = base; window.ASSETS = assets; window.GUIA = guia;
  }, [VIDEO, TIMING, 'file://' + DIR + '/', 'file://' + path.join(__dirname, 'assets') + '/', GUIA]);
  await p.goto('file://' + path.join(__dirname, 'plantilla.html'));
  await p.evaluate(async () => { await document.fonts.ready; await window.ready; });
  if (errs.length) { console.log('errores en la página:', errs); await b.close(); process.exit(1); }

  if (PREVIEW) {
    fs.mkdirSync(path.join(DIR, 'pv'), { recursive: true });
    for (const t of PREVIEW) {
      await p.evaluate(t => window.render(t), t);
      await p.screenshot({ path: path.join(DIR, 'pv', `pv_${t}.png`) });
    }
    console.log('vistas previas en', path.join(DIR, 'pv'), 'errores:', errs);
    await b.close(); return;
  }

  if (CHECK) {
    const total = TIMING.total;
    const times = [0];
    const fin = VIDEO.cierre && VIDEO.cierre.bucle ? total - 0.3 : total; // el paso al primer cuadro (0,3 s) hace zoom a propósito
    for (let t = 0.25; t < fin; t += 0.25) times.push(+t.toFixed(2));
    const malos = new Map();
    let frame0 = null;
    for (const t of times) {
      await p.evaluate(t => window.render(t), t);
      const r = await p.evaluate((t) => {
        const S = window.SAFE, TOL = 3, out = [];
        const opac = el => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity); return o; };
        for (const el of document.querySelectorAll('#stage .t')) {
          if (opac(el) < 0.05) continue;
          const b = el.getBoundingClientRect();
          if (b.width < 2 || b.height < 2) continue;
          const txt = el.textContent.trim().slice(0, 40);
          const fallas = [];
          if (b.top < S.top - TOL) fallas.push(`arriba (y=${Math.round(b.top)} < ${S.top})`);
          if (b.bottom > S.bottom + TOL) fallas.push(`abajo (y=${Math.round(b.bottom)} > ${S.bottom})`);
          if (b.left < 48 - TOL || b.right > 1032 + TOL) fallas.push(`bordes (x=${Math.round(b.left)}..${Math.round(b.right)})`);
          if (b.bottom > S.mid && b.right > S.rightLow + TOL) fallas.push(`botones de la derecha (x=${Math.round(b.right)} > ${S.rightLow})`);
          if (fallas.length) out.push({ t, texto: txt, fallas });
        }
        let f0 = null;
        if (t === 0) {
          const imgs = [...document.querySelectorAll('#imgs > div')].map(d => parseFloat(d.style.opacity || 0));
          const big = [...document.querySelectorAll('#stage .t')].map(el => ({ fs: parseFloat(getComputedStyle(el).fontSize), o: opac(el), txt: el.textContent.trim() }))
            .filter(x => x.fs >= 90 && x.o > 0.95);
          f0 = { imagen_visible: Math.max(...imgs) >= 0.95, gancho_visible: big.length > 0, gancho: big.map(x => x.txt).join(' / ') };
        }
        return { out, f0 };
      }, t);
      if (r.f0) frame0 = r.f0;
      for (const v of r.out) { const k = v.texto + '|' + v.fallas.join(','); if (!malos.has(k)) malos.set(k, v); }
    }
    const faltan = await p.evaluate(() => [...new Set(window.MISSING)]);
    const res = { ok: malos.size === 0 && frame0.imagen_visible && frame0.gancho_visible && faltan.length === 0 && errs.length === 0,
      frame0, violaciones: [...malos.values()], palabras_no_encontradas: faltan, errores: errs, revisados: times.length };
    fs.writeFileSync(path.join(DIR, 'safezone.json'), JSON.stringify(res, null, 1));
    console.log(res.ok ? 'zona segura OK' : 'zona segura con problemas', JSON.stringify({ frame0, violaciones: res.violaciones.length, faltan }));
    for (const v of res.violaciones.slice(0, 15)) console.log(' ', v.t + 's', JSON.stringify(v.texto), v.fallas.join('; '));
    await b.close(); process.exit(res.ok ? 0 : 1);
  }

  const ev = await p.evaluate(() => window.EVENTS);
  if (PARTES > 1 && !TRAMO) {
    await b.close();
    fs.writeFileSync(path.join(DIR, 'events.json'), JSON.stringify(ev));
    const ks = [...Array(PARTES).keys()];
    const cods = await Promise.all(ks.map(k => new Promise(res => spawn(process.execPath, [__filename, DIR, '--tramo', k, PARTES], { stdio: 'inherit' }).on('close', res))));
    if (cods.some(c => c)) { console.log('ERROR: falló una parte', cods); process.exit(1); }
    const lista = path.join(DIR, 'partes.txt');
    fs.writeFileSync(lista, ks.map(k => `file 'parte_${k}.mp4'`).join('\n'));
    const out = path.join(DIR, 'video_only.mp4');
    const c = await new Promise(res => spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-i', lista, '-c', 'copy', out], { stdio: 'inherit' }).on('close', res));
    if (c) { console.log('ERROR al unir las partes'); process.exit(1); }
    for (const k of ks) fs.unlinkSync(path.join(DIR, `parte_${k}.mp4`));
    fs.unlinkSync(lista);
    console.log('listo', out, Math.round(ev.total * FPS), 'frames en', PARTES, 'partes');
    return;
  }
  if (!TRAMO) fs.writeFileSync(path.join(DIR, 'events.json'), JSON.stringify(ev));
  const OUT = path.join(DIR, TRAMO ? `parte_${TRAMO[0]}.mp4` : 'video_only.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.round(ev.total * FPS);
  const [I0, I1] = TRAMO ? [Math.round(N * TRAMO[0] / TRAMO[1]), Math.round(N * (TRAMO[0] + 1) / TRAMO[1])] : [0, N];
  for (let i = I0; i < I1; i++) {
    await p.evaluate(t => window.render(t), i / FPS);
    const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  console.log('listo', OUT, I1 - I0, 'frames', 'errores:', errs);
})();
