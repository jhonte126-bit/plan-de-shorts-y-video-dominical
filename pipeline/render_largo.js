// Graba un video largo (1920x1080) con plantilla_largo.html.
//
//   node render_largo.js <carpeta> --preview 0 12.5 60   -> pv/pv_<t>.png
//   node render_largo.js <carpeta> --check                -> revisa que ningún texto se salga del cuadro ni pise la tarjeta
//   node render_largo.js <carpeta> --part 1/3             -> part_1.mp4 (un tercio de los cuadros)
//   node render_largo.js <carpeta> --meta                 -> events.json y capitulos.json
// Las partes se unen con ffmpeg (concat) y se mezclan con la voz como en los Shorts.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const DIR = path.resolve(args[0]);
const PREVIEW = args.includes('--preview') ? args.slice(args.indexOf('--preview') + 1).filter(x => !x.startsWith('--')).map(Number) : null;
const CHECK = args.includes('--check');
const META = args.includes('--meta');
const PART = args.includes('--part') ? args[args.indexOf('--part') + 1].split('/').map(Number) : null;
const END = 20, FPS = 30;

(async () => {
  const VIDEO = JSON.parse(fs.readFileSync(path.join(DIR, 'video.json'), 'utf8'));
  const TIMING = JSON.parse(fs.readFileSync(path.join(DIR, 'timing.json'), 'utf8'));
  // "modo":"documental" usa plantilla_doc.html y las escenas 3D de seq/<clave>/
  const DOC = VIDEO.modo === 'documental', LARGOS = {};
  if (DOC) for (const k of new Set(VIDEO.tomas.map(o => o.clave))) { const q = path.join(DIR, 'seq', k); LARGOS[k] = fs.existsSync(q) ? fs.readdirSync(q).filter(f => f.endsWith('.jpg')).length : 0; }
  const b = await chromium.launch(DOC ? { args: ['--allow-file-access-from-files'] } : {});
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.addInitScript(([v, t, base, end, l]) => { window.VIDEO = v; window.TIMING = t; window.BASE = base; window.END = end; window.LARGOS = l; },
    [VIDEO, TIMING, 'file://' + DIR + '/', END, LARGOS]);
  await p.goto('file://' + path.join(__dirname, DOC ? 'plantilla_doc.html' : 'plantilla_largo.html'));
  await p.evaluate(async () => { await document.fonts.ready; await window.ready; });
  if (errs.length) { console.log('errores en la página:', errs); await b.close(); process.exit(1); }
  const total = await p.evaluate(() => window.TOTAL);

  if (META) {
    const ev = await p.evaluate(() => window.EVENTS);
    fs.writeFileSync(path.join(DIR, 'events.json'), JSON.stringify(ev));
    const ch = await p.evaluate(() => window.CHAPTERS);
    fs.writeFileSync(path.join(DIR, 'capitulos.json'), JSON.stringify(ch, null, 1));
    const faltan = await p.evaluate(() => [...new Set(window.MISSING)]);
    console.log('total', total.toFixed(2), 's; capítulos', ch.length, '; palabras no encontradas:', faltan);
    await b.close(); process.exit(faltan.length ? 1 : 0);
  }

  if (PREVIEW) {
    await p.evaluate(() => { window.BORRADOR = true; });  // en vistas previas, una escena sin grabar sale como tarjeta con su nombre
    fs.mkdirSync(path.join(DIR, 'pv'), { recursive: true });
    for (const t of PREVIEW) { await p.evaluate(t => window.render(t), t); await p.screenshot({ path: path.join(DIR, 'pv', `pv_${t}.png`) }); }
    console.log('vistas previas en', path.join(DIR, 'pv'), 'errores:', errs);
    await b.close(); return;
  }

  if (CHECK) {
    if (args.includes('--borrador')) await p.evaluate(() => { window.BORRADOR = true; });
    const malos = new Map();
    let n = 0;
    for (let t = 0; t < total; t += 0.25) {
      n++;
      await p.evaluate(t => window.render(t), t);
      const out = await p.evaluate((t) => {
        const opac = el => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity); return o; };
        const r = [];
        for (const el of document.querySelectorAll('#stage .t')) {
          if (opac(el) < 0.05) continue;
          const b = el.getBoundingClientRect(); if (b.width < 2) continue;
          const txt = el.textContent.trim().slice(0, 40); const f = [];
          if (b.left < 60 || b.right > 1860 || b.top < 30 || b.bottom > 1060) f.push(`fuera (${Math.round(b.left)},${Math.round(b.top)})-(${Math.round(b.right)},${Math.round(b.bottom)})`);
          const enTarjeta = b.left >= 1280 || window.FULL;  // en pantalla completa no hay tarjeta
          if (!enTarjeta && b.right > 1265 && b.bottom > 100 && b.top < 1000) f.push(`pisa la tarjeta (x=${Math.round(b.right)})`);
          if (f.length) r.push({ t, texto: txt, fallas: f });
        }
        return r;
      }, t);
      for (const v of out) { const k = v.texto + '|' + v.fallas.join(','); if (!malos.has(k)) malos.set(k, v); }
    }
    const faltan = await p.evaluate(() => [...new Set(window.MISSING)]);
    const ok = malos.size === 0 && faltan.length === 0 && errs.length === 0;
    console.log(ok ? 'revisión OK' : 'revisión con problemas', JSON.stringify({ revisados: n, problemas: malos.size, faltan, errs }));
    for (const v of [...malos.values()].slice(0, 20)) console.log(' ', v.t + 's', JSON.stringify(v.texto), v.fallas.join('; '));
    await b.close(); process.exit(ok ? 0 : 1);
  }

  const N = Math.round(total * FPS);
  let a = 0, z = N, OUT = path.join(DIR, 'video_only.mp4');
  if (PART) { const [i, k] = PART; a = Math.floor(N * (i - 1) / k); z = Math.floor(N * i / k); OUT = path.join(DIR, `part_${i}.mp4`); }
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'fast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', String(FPS), OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let i = a; i < z; i++) {
    await p.evaluate(t => window.render(t), i / FPS);
    const buf = await p.screenshot({ type: 'jpeg', quality: 90 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((i - a) % 900 === 0) console.log(`parte ${PART ? PART[0] : 1}: ${i - a}/${z - a} cuadros, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  console.log('listo', OUT, z - a, 'cuadros en', ((Date.now() - t0) / 1000).toFixed(0), 's', 'errores:', errs);
})();
