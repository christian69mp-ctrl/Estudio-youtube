const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1300, height: 1000 }, deviceScaleFactor: 2 });
  const out={};
  for (const [n,u] of [['val1','https://www.valencia.es/cas/actualidad/-/content/val%C3%A8ncia-condecorar%C3%A1-a-jos%C3%A9-vicente-ribas'],['val2','https://www.valencia.es/cas/actualidad/-/content/reconocimiento-jos%C3%A9-vicente-riba-ayuntamiento-de-valencia']]) {
    await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(3000);
    await p.evaluate(() => { document.querySelectorAll('[id*=cookie i],[class*=cookie i],[id*=onetrust i],[class*=consent i]').forEach(e => e.remove()); });
    out[n] = await p.evaluate(() => Array.from(document.querySelectorAll('h1,h2')).filter(e=>e.offsetParent).map(e => { const q=e.getBoundingClientRect(); return [e.innerText.slice(0,60), q.left+scrollX, q.top+scrollY, q.width, q.height]; }));
  } fs.writeFileSync('h1.json', JSON.stringify(out,null,1)); await b.close(); })();
