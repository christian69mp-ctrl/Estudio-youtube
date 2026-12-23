// Render de una escena 3D (escena.html + spec JSON) a MP4, fotograma a fotograma, con Chromium headless (WebGL).
// Uso: node render3d.js spec.json salida.mp4 duracion_s [fps=30]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
(async () => {
  const [specF, out, durS, fpsS] = process.argv.slice(2);
  const spec = JSON.parse(fs.readFileSync(specF, 'utf8'));
  const base = path.dirname(path.resolve(specF));
  // rutas relativas de imágenes → file:// absolutas
  for (const o of spec.objetos) for (const k of ['img', 'color', 'relieve']) if (o[k] && !o[k].startsWith('file:')) o[k] = 'file://' + path.resolve(base, o[k]);
  const W = spec.w || 1920, H = spec.h || 1080, fps = +(fpsS || 30), n = Math.round(+durS * fps);
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files', '--ignore-gpu-blocklist'] });
  const pg = await br.newPage({ viewport: { width: W, height: H } });
  pg.on('console', m => { if (m.type() === 'error') console.error('PAGE', m.text()); });
  await pg.goto('file://' + path.join(__dirname, 'escena.html'));
  await pg.evaluate(s => init(s), spec);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) {
    const b64 = await pg.evaluate(t => { render(t); return document.querySelector('canvas').toDataURL('image/jpeg', 0.92).split(',')[1]; }, i / fps);
    const ok = ff.stdin.write(Buffer.from(b64, 'base64'));
    if (!ok) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 60 === 0) process.stderr.write(`3d ${i}/${n}\n`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await br.close();
})();
