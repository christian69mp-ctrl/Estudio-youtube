// Uso: node render.js params.json carpeta_salida  → f_00000.jpg ... (fps y dur en params)
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const P = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const out = process.argv[3]; fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files']});
  const pg = await b.newPage({viewport: {width: 1920, height: 1080}, deviceScaleFactor: 1});
  pg.on('console', m => { if (m.type() === 'error') console.error('PAGE', m.text()); });
  pg.on('pageerror', e => console.error('PAGEERROR', e.message));
  await pg.addInitScript(p => { window.P = p; }, P);
  await pg.goto('file://' + path.join(__dirname, P.pagina || 'globo.html'));
  await pg.waitForFunction(() => window.listo && window.listo(), null, {timeout: 60000});
  const n = Math.round(P.dur * P.fps), i0 = P.desde || 0, i1 = Math.min(n, P.hasta || n);
  for (let i = i0; i < i1; i++) {
    await pg.evaluate(t => window.frame(t), i / P.fps);
    await pg.screenshot({path: path.join(out, `f_${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 92});
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
