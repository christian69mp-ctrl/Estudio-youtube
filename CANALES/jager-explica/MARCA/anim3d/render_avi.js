// Renderiza una escena de avi_mapa.html fotograma a fotograma. Uso: node render_avi.js ESCENA DUR FPS salida_dir [W H]
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const [esc,dur,fps,out,W='1920',H='1080']=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:+W,height:+H}});await p.addInitScript(`window.W=${W};window.H=${H};window.ESCENA='${esc}';window.DUR=${dur};window.DIBUJO=${process.env.DIBUJO==='1'};`);
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('file://'+path.resolve(__dirname,'avi_mapa.html'));await p.waitForFunction('window.ready===true',{timeout:120000});
 const n=Math.round((process.env.HASTA?+process.env.HASTA:dur)*fps);for(let i=0;i<n;i++){const f=path.join(out,String(i).padStart(5,'0')+'.jpg');if(fs.existsSync(f))continue;
  await p.evaluate(t=>window.renderAt(t),i/fps);await p.locator('canvas').screenshot({path:f,type:'jpeg',quality:92});if(i%50==0)process.stdout.write(i+' ');}
 await b.close();console.log('ok',esc,n);})();
