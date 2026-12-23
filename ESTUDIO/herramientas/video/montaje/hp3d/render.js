// Render de la maqueta 3D de HistoriasProhibidas a fotogramas JPEG (Chromium headless con WebGL).
// Uso: node render.js escena.json carpeta_salida [t1 t2 …]  (con tiempos: solo esos fotogramas)
// Después: python3 acabado.py carpeta_salida salida.mp4  (LUT sepia fija, grano, viñeta y desenfoque de movimiento)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');

(async () => {
  const [, , escenaF, salida, ...ts] = process.argv;
  const E = JSON.parse(fs.readFileSync(escenaF, 'utf8'));
  fs.mkdirSync(salida, { recursive: true });
  // servidor local mínimo (módulos ES y fuentes no cargan desde file://)
  const raiz = path.resolve(__dirname, '..', '..');                    // ESTUDIO/herramientas/video
  const tipos = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf' };
  const srv = http.createServer((q, r) => {
    const f = path.join(raiz, decodeURIComponent(q.url.split('?')[0]));
    if (!f.startsWith(raiz) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': tipos[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
  }).listen(0);
  const port = srv.address().port;
  const nav = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pag = await nav.newPage({ viewport: { width: E.w || 1920, height: E.h || 1080 } });
  pag.on('console', m => { if (m.type() === 'error') console.error('pagina:', m.text()); });
  await pag.addInitScript(e => { window.ESCENA = e; }, E);
  await pag.goto(`http://127.0.0.1:${port}/montaje/hp3d/maqueta.html`);
  await pag.waitForFunction(() => window.LISTO === true, null, { timeout: 60000 });
  const fps = E.fps || 30;
  const tiempos = ts.length ? ts.map(Number) : Array.from({ length: Math.round(E.dur * fps) }, (_, i) => i / fps);
  const esq = [];
  for (let i = 0; i < tiempos.length; i++) {
    const url = await pag.evaluate(t => window.frameEn(t), tiempos[i]);
    if (E.mesa || E.tele) esq.push(await pag.evaluate(() => window.esquinas()));
    const nombre = ts.length ? `t_${tiempos[i]}.jpg` : `f_${String(i).padStart(5, '0')}.jpg`;
    fs.writeFileSync(path.join(salida, nombre), Buffer.from(url.split(',')[1], 'base64'));
    if (!ts.length && i % 60 === 0) console.log(`${i}/${tiempos.length}`);
  }
  if (E.mesa || E.tele) fs.writeFileSync(path.join(salida, ts.length ? 'esquinas_prueba.json' : 'esquinas.json'), JSON.stringify(esq));
  await nav.close(); srv.close();
})();
