const {chromium}=require('playwright');const path=require('path');
(async()=>{const [html,esc,dur,out,...ts]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:960,height:540}});await p.addInitScript(`window.W=960;window.H=540;window.ESCENA='${esc}';window.DUR=${dur};`);
p.on('console',m=>console.log('console',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+path.resolve(html));await p.waitForFunction('window.ready===true',{timeout:60000});
for(const t of ts){await p.evaluate(t=>window.renderAt(t),+t);await p.locator('canvas').screenshot({path:`${out}_${esc}_${t}.jpg`,type:'jpeg',quality:85});}
await b.close();})();
