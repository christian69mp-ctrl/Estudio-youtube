// Renderiza una escena three.js fotograma a fotograma con Chromium headless. Uso: node render3d.js escena.html DUR FPS salida_dir [W H]
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const [html,dur,fps,out,W='1920',H='1080']=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:+W,height:+H}});await p.addInitScript(`window.W=${W};window.H=${H};window.VARIANTE='${process.env.VARIANTE||'A'}';`);
 await p.goto('file://'+path.resolve(html));await p.waitForFunction('window.ready===true');
 const n=Math.round(dur*fps);for(let i=0;i<n;i++){await p.evaluate(t=>window.renderAt(t),i/fps);
  await p.locator('canvas').screenshot({path:path.join(out,String(i).padStart(5,'0')+'.jpg'),type:'jpeg',quality:92});
  if(i%50==0)process.stdout.write(i+' ');}
 await b.close();console.log('ok',n);})();
