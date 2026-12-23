// uso: node render3d.js keys.json out_dir t0 t1 [opts.json]
const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
const [,,keysF,outD,T0,T1,optsF]=process.argv;const keys=JSON.parse(fs.readFileSync(keysF));const opts=optsF?JSON.parse(fs.readFileSync(optsF)):[];
const root=__dirname;fs.mkdirSync(outD,{recursive:true});
const srv=http.createServer((q,s)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));const ext=path.extname(f);s.setHeader('Content-Type',{'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.png':'image/png'}[ext]||'application/octet-stream');fs.createReadStream(f).on('error',()=>{s.statusCode=404;s.end()}).pipe(s)}).listen(+(process.env.PORT||8765),async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const VW=+(process.env.VW||1920),VH=+(process.env.VH||1080);const p=await b.newPage({viewport:{width:VW,height:VH}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 const OBJ=process.env.OBJ?JSON.parse(process.env.OBJ):{type:'book'};const PAGE=process.env.SCENE||'scene.html';await p.addInitScript(([k,o,w,h])=>{window.KEYS=k;window.OBJ=o;window.VW=w;window.VH=h},[keys,OBJ,VW,VH]);await p.goto('http://127.0.0.1:'+(process.env.PORT||8765)+'/'+PAGE);await p.waitForFunction(()=>window.renderAt&&window.READY);await p.evaluate(()=>window.READY);
 const t0=+T0,t1=+T1;const st=Date.now();
 for(let f=Math.round(t0*30);f<Math.round(t1*30);f++){const t=f/30;let o={};for(const x of opts){if(t>=x[0]&&t<x[1])o=Object.assign({},o,x[2])}
  if(process.env.SEQ){const k=f-Math.round(t0*30);await p.evaluate(u=>window.setPanel(u),'/'+process.env.SEQ.replace('%04d',String(k).padStart(4,'0')))}
  const u=await p.evaluate(([t,o])=>window.renderAt(t,o),[t,o]);fs.writeFileSync(path.join(outD,`f${String(f).padStart(4,'0')}.jpg`),Buffer.from(u.split(',')[1],'base64'));
  if(f%30==0)console.log(t.toFixed(1),((Date.now()-st)/1000).toFixed(1)+'s')}
 await b.close();srv.close()});
