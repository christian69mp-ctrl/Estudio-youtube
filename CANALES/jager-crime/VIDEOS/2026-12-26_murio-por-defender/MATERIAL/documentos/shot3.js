const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1300, height: 1000 }, deviceScaleFactor: 2, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36' });
  const T = [['val1','https://www.valencia.es/cas/actualidad/-/content/val%C3%A8ncia-condecorar%C3%A1-a-jos%C3%A9-vicente-ribas',
     ['El Ayuntamiento condecorará a José Vicente Riba, el ciudadano fallecido tras ser apuñalado este domingo al mediar en una agresión','su gesto de no pasar de largo','sino de quedarse atendiendo a una persona que estaba sufriendo una agresión','en la confluencia de las calles Borriana y Joaquín Costa','condecorará a título póstumo','“por su gesto heroico que le costó la vida y que nos apena a todos”','la Policía Local fue quien efectuó las detenciones','09/12/2026']],
    ['val2','https://www.valencia.es/cas/actualidad/-/content/reconocimiento-jos%C3%A9-vicente-riba-ayuntamiento-de-valencia',
     ['El Gobierno Local impulsa el reconocimiento institucional a José Vicente Riba y destaca sus valores de valentía, solidaridad y responsabilidad cívica','la valentía de no permanecer indiferente ante la violencia','ha ratificado este viernes el reconocimiento institucional a título póstumo','11/12/2026']]];
  const out = {};
  for (const [n,u,frases] of T) {
    await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(3500);
    await p.evaluate(() => { document.querySelectorAll('[id*=cookie i],[class*=cookie i],[id*=onetrust i],[class*=consent i]').forEach(e => e.remove()); document.body.style.overflow='auto';
      for (const e of Array.from(document.querySelectorAll('body *'))) { if (/^\s*Utilizamos cookies/.test(e.innerText || '')) { let x = e; while (x.parentElement && x.parentElement !== document.body && getComputedStyle(x).position !== 'fixed') x = x.parentElement; x.remove(); break; } }
      document.querySelectorAll('*').forEach(e => { const st = getComputedStyle(e); if (st.position === 'fixed' && e.innerText && /cookie/i.test(e.innerText)) e.remove(); }); });
    await p.waitForTimeout(500);
    const r = await p.evaluate((frases) => {
      const res = {};
      for (const f of frases) {
        const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let nodo, hecho = false;
        while ((nodo = w.nextNode()) && !hecho) {
          const i = nodo.textContent.indexOf(f);
          if (i >= 0 && nodo.parentElement.offsetParent !== null) { const rg = document.createRange(); rg.setStart(nodo, i); rg.setEnd(nodo, i + f.length);
            res[f] = Array.from(rg.getClientRects()).map(q => [q.left + scrollX, q.top + scrollY, q.width, q.height]); hecho = true; }
        }
        if (!hecho) res[f] = null;
      }
      return res;
    }, frases);
    await p.screenshot({ path: n + '_full.png', fullPage: true });
    out[n] = r;
  }
  fs.writeFileSync('rects.json', JSON.stringify(out, null, 1)); await b.close();
})();
