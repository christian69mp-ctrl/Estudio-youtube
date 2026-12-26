// Renderiza una lista de tramos 3D seguidos en una sola carpeta de fotogramas.
// Uso: node render_lista.js lista.json salida_dir W H FPS
// lista: [{"html":"starship.html","escena":"orbita","desde":0,"dur":5.7,"variante":"A"}, …]
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const [lista,out,W,H,FPS]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});const L=JSON.parse(fs.readFileSync(lista));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});let k=0;
 for(const s of L){const p=await b.newPage({viewport:{width:+W,height:+H}});
  await p.addInitScript(`window.W=${W};window.H=${H};window.ESCENA='${s.escena||''}';window.VARIANTE='${s.variante||'A'}';window.TACC=${s.tacc||0};window.DUR=${s.durEscena||s.dur};`);
  await p.goto(s.html.startsWith('http')?s.html:'file://'+path.resolve(s.html));await p.waitForFunction('window.ready===true');
  const n=Math.round(s.dur*FPS);for(let i=0;i<n;i++){await p.evaluate(t=>window.renderAt(t),s.desde+i/FPS);
   await p.locator('canvas').screenshot({path:path.join(out,String(k++).padStart(5,'0')+'.jpg'),type:'jpeg',quality:92});}
  await p.close();process.stdout.write(s.escena+' ');}
 await b.close();console.log('ok',k);})();
