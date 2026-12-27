// Plan B sin IA: dibuja fondos gráficos (degradado + emojis) cuando no hay generador de imágenes.
// Uso: node pipeline/fondos.js videos/NN_slug fondos.json   -> escribe raw/<clave>_9.jpg
// fondos.json: {"clave": {"main": "🏘️", "extra": ["❄️","❄️"], "c1": "#22d3ee", "c2": "#0f172a"}}
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [DIR, SPEC] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(SPEC, 'utf8'));
function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  fs.mkdirSync(path.join(DIR, 'raw'), { recursive: true });
  let n = 1;
  for (const [k, s] of Object.entries(spec)) {
    const r = rnd(1234 + 97 * n++);
    const pos = [[150, 860], [930, 940], [170, 1250], [900, 1300], [540, 1520], [300, 1650], [820, 1700]];
    const extra = (s.extra || []).map((e, i) => {
      const [x, y] = pos[i % pos.length]; const sz = 150 + r() * 110, rot = (r() - .5) * 40, bl = r() < .4 ? 3 : 0;
      return `<div class="e" style="left:${x}px;top:${y}px;font-size:${sz}px;transform:translate(-50%,-50%) rotate(${rot}deg);filter:blur(${bl}px) drop-shadow(0 20px 30px rgba(0,0,0,.6));opacity:${bl ? .7 : .95}">${e}</div>`;
    }).join('');
    const dots = Array.from({ length: 70 }, () => `<i style="left:${r() * 1080}px;top:${r() * 1920}px;width:${2 + r() * 7}px;height:${2 + r() * 7}px;opacity:${.15 + r() * .5}"></i>`).join('');
    const html = `<html><body style="margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;
      background:radial-gradient(circle at 50% 46%, ${s.c1} 0%, ${s.c1}55 28%, ${s.c2} 70%), ${s.c2};font-family:'Noto Color Emoji'">
      <style>.e{position:absolute;line-height:1}i{position:absolute;border-radius:50%;background:#fff;box-shadow:0 0 12px #fff}</style>
      <div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 2px,transparent 2px 90px),repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 2px,transparent 2px 90px)"></div>
      ${dots}${extra}
      <div class="e" style="left:540px;top:900px;font-size:${s.tam || 520}px;transform:translate(-50%,-50%);filter:drop-shadow(0 0 60px ${s.c1}) drop-shadow(0 40px 40px rgba(0,0,0,.6))">${s.main}</div>
      <div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,transparent 55%,rgba(0,0,0,.65) 100%)"></div>
      </body></html>`;
    await p.setContent(html); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(DIR, 'raw', `${k}_9.jpg`), type: 'jpeg', quality: 92 });
    console.log('ok', k);
  }
  await b.close();
})();
