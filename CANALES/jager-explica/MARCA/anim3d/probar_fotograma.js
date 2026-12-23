// Prueba rápida: node probar_fotograma.js escena.html t1,t2 prefijo_salida [ESCENA]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [html,t,out,esc]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:960,height:540}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('LOG',m.text()));
await p.addInitScript(`window.W=960;window.H=540;window.VARIANTE='A';window.ESCENA='${esc||''}';`);
await p.goto('file://'+path.resolve(html));await p.waitForFunction('window.ready===true',null,{timeout:20000});
for(const tt of t.split(',')){await p.evaluate(x=>window.renderAt(+x),tt);await p.locator('canvas').screenshot({path:out+'_'+tt+'.jpg'});}
await b.close();})();
