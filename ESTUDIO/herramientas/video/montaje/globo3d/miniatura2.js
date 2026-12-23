const {chromium} = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const P = JSON.parse(process.argv[2] || '{}'); const out = process.argv[3];
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files']});
  const pg = await b.newPage({viewport: {width: P.w || 2560, height: P.h || 1440}});
  pg.on('console', m => { if (m.type() === 'error') console.error('PAGE', m.text()); });
  await pg.addInitScript(p => { window.P = p; }, P);
  await pg.goto('file://' + path.join(__dirname, 'miniatura2.html'));
  await pg.waitForFunction(() => window.listo, null, {timeout: 60000});
  await pg.screenshot({path: out, type: 'png', omitBackground: !!P.transparente}); await b.close();
})().catch(e => { console.error(e); process.exit(1); });
