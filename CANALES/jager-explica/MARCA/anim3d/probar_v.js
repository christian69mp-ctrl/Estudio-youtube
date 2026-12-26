// Prueba vertical: node probar_v.js escena.html prefijo ESC1:t1,t2 ESC2:t3 …  (540×960)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [html,out,...esc]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const e of esc){const [E,ts]=e.split(':');const p=await b.newPage({viewport:{width:540,height:960}});p.on('pageerror',x=>console.log('ERR',E,x.message));
await p.addInitScript(`window.W=540;window.H=960;window.ESCENA='${E}';`);await p.goto('file://'+path.resolve(html));await p.waitForFunction('window.ready===true',null,{timeout:30000});
for(const t of ts.split(',')){const t0=Date.now();await p.evaluate(x=>window.renderAt(+x),t);await p.locator('canvas').screenshot({path:`${out}_${E}_${t}.jpg`});process.stdout.write(`${E}@${t} ${Date.now()-t0}ms\n`);}await p.close();}
await b.close();})();
