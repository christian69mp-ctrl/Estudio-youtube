// Fotograma 3D para miniatura (1280x720 a 2x): node mini3d.js escena.html t salida.png "código JS de ajuste de escena" [ESCENA]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [html,t,out,ajuste,esc]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:2560,height:1440}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(`window.W=2560;window.H=1440;window.ESCENA='${esc||''}';window.ESTACION=${esc||0};`);
await p.goto('file://'+path.resolve(html));await p.waitForFunction('window.ready===true');
await p.evaluate(([t,aj])=>{const _r=R.render.bind(R);R.render=(s,c)=>{eval(aj);_r(s,c);};window.renderAt(+t);},[t,ajuste||'']);
await p.locator('canvas').screenshot({path:out});await b.close();})();
