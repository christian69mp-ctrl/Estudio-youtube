// Escena 3D de Starbase (recreación genérica, sin logos): torre con «palillos», propulsor, nave, Tierra en órbita.
const W=window.W||1920,H=window.H||1080;
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.setPixelRatio(1);
R.shadowMap.enabled=true;R.toneMapping=THREE.ACESFilmicToneMapping;R.outputColorSpace=THREE.SRGBColorSpace;document.body.appendChild(R.domElement);
const S=new THREE.Scene();S.background=new THREE.Color(0xe9dcc6);S.fog=new THREE.Fog(0xe9dcc6,260,1400);
const cam=new THREE.PerspectiveCamera(40,W/H,0.5,20000);
S.add(new THREE.HemisphereLight(0xfff4e0,0x8a7a66,1.1));const sol=new THREE.DirectionalLight(0xffffff,2.2);sol.position.set(-120,220,160);sol.castShadow=true;
sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-200,right:200,top:260,bottom:-40,far:800});S.add(sol);
const M=(c,r=0.6,m=0.2)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m});
const acero=M(0xc9cdd3,0.42,0.3),negro=M(0x2a2a2e,0.8,0.3),tierra=M(0xcdb58c,1,0),torreM=M(0x3b3f46,0.6,0.6);
// suelo
const suelo=new THREE.Mesh(new THREE.CircleGeometry(900,64),tierra);suelo.rotation.x=-Math.PI/2;suelo.receiveShadow=true;S.add(suelo);
const plat=new THREE.Mesh(new THREE.CylinderGeometry(26,30,10,32),M(0x8e8a82,0.9,0.1));plat.position.set(0,5,0);plat.receiveShadow=true;plat.castShadow=true;S.add(plat);
// torre: celosía
const torre=new THREE.Group();S.add(torre);const TX=-34,TH=146;
for(const[x,z]of[[-7,-7],[7,-7],[-7,7],[7,7]]){const p=new THREE.Mesh(new THREE.BoxGeometry(1.6,TH,1.6),torreM);p.position.set(TX+x,TH/2,z);p.castShadow=true;torre.add(p);}
for(let y=6;y<TH;y+=9){for(const[a,b,rx,rz]of[[0,-7,0,0],[0,7,0,0],[-7,0,0,1],[7,0,0,1]]){const v=new THREE.Mesh(new THREE.BoxGeometry(14,0.7,0.7),torreM);v.position.set(TX+a,y,b);if(rz)v.rotation.y=Math.PI/2;v.castShadow=true;torre.add(v);
 const d=new THREE.Mesh(new THREE.BoxGeometry(17,0.45,0.45),torreM);d.position.set(TX+a,y+4.5,b);if(rz)d.rotation.y=Math.PI/2;d.rotation.z=(rz?0:0.55);if(rz)d.rotation.x=0.55;torre.add(d);}}
// palillos (brazos) con carro que sube y baja
const carro=new THREE.Group();carro.position.set(TX,100,0);S.add(carro);
const brazos=[];for(const s of[-1,1]){const g=new THREE.Group();g.position.set(7,0,s*6);const b=new THREE.Mesh(new THREE.BoxGeometry(46,5,2.6),M(0x50555e,0.5,0.7));b.position.set(23,0,0);b.castShadow=true;g.add(b);
 const pin=new THREE.Mesh(new THREE.BoxGeometry(3,2,3),M(0xd9a400,0.5,0.4));pin.position.set(40,3,-s*1.5);g.add(pin);carro.add(g);brazos.push([g,s]);}
const caja=new THREE.Mesh(new THREE.BoxGeometry(16,10,18),M(0x50555e,0.5,0.7));caja.castShadow=true;carro.add(caja);
function setBrazos(cierre){for(const[g,s]of brazos)g.rotation.y=s*(0.55*(1-cierre)+0.02);}
// cohetes
function motores(n,r){const g=new THREE.Group();for(let i=0;i<n;i++){const a=i/n*Math.PI*2,rr=i<3?0:r;const c=new THREE.Mesh(new THREE.CylinderGeometry(0.9,1.4,2.6,12),negro);c.position.set(Math.cos(a)*rr,-1.3,Math.sin(a)*rr);g.add(c);}return g;}
const booster=new THREE.Group();{const c=new THREE.Mesh(new THREE.CylinderGeometry(4.5,4.5,71,40),acero);c.position.y=35.5;c.castShadow=true;booster.add(c);
 for(let i=0;i<4;i++){const f=new THREE.Mesh(new THREE.BoxGeometry(5,0.6,4),negro);const a=i*Math.PI/2+Math.PI/4;f.position.set(Math.cos(a)*6,66,Math.sin(a)*6);f.rotation.y=-a;booster.add(f);}
 for(let y=6;y<70;y+=8){const r=new THREE.Mesh(new THREE.TorusGeometry(4.52,0.12,6,40),M(0x8f949b,0.4,0.8));r.rotation.x=Math.PI/2;r.position.y=y;booster.add(r);}booster.add(motores(13,3));}
S.add(booster);
const nave=new THREE.Group();{const c=new THREE.Mesh(new THREE.CylinderGeometry(4.5,4.5,40,40),acero);c.position.y=20;c.castShadow=true;nave.add(c);
 const pt=[];for(let i=0;i<=20;i++){const u=i/20;pt.push(new THREE.Vector2(4.5*Math.sqrt(1-u*u*0.98),u*12));}const n=new THREE.Mesh(new THREE.LatheGeometry(pt,40),acero);n.position.y=40;n.castShadow=true;nave.add(n);
 const ts=new THREE.Mesh(new THREE.CylinderGeometry(4.55,4.55,40,40,1,true,Math.PI*0.5,Math.PI),M(0x1c1c20,0.9,0.1));ts.position.y=20;nave.add(ts);
 for(const[y,s]of[[6,1],[40,0.7]])for(const k of[-1,1]){const a=new THREE.Mesh(new THREE.BoxGeometry(s*7,s*8,0.5),M(0x1c1c20,0.8,0.2));a.position.set(k*(4.5+s*3),y,0);nave.add(a);}nave.add(motores(6,2.2));}
S.add(nave);
// llamas y humo (partículas)
function llama(){const g=new THREE.Group();for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.ConeGeometry(3-i*0.7,18-i*4,16,1,true),new THREE.MeshBasicMaterial({color:[0xfff2b0,0xffb347,0xff6a2a][i],transparent:true,opacity:0.85-i*0.15,depthWrite:false}));m.rotation.x=Math.PI;m.position.y=-9+i*2;g.add(m);}const L=new THREE.PointLight(0xffaa55,4000,300);L.position.y=-8;g.add(L);return g;}
const llB=llama(),llN=llama();booster.add(llB);nave.add(llN);
const humoG=new THREE.Group();S.add(humoG);const humo=[];for(let i=0;i<140;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(1,8,8),new THREE.MeshStandardMaterial({color:0xf2ece2,transparent:true,opacity:0.0,roughness:1}));humoG.add(m);humo.push({m,a:Math.random()*6.28,v:20+Math.random()*60,t0:Math.random()*2.5});}
// Tierra y órbita (lejos)
const tierraG=new THREE.Group();tierraG.position.set(0,4200,0);S.add(tierraG);
const cv=document.createElement('canvas');cv.width=1024;cv.height=512;const cx=cv.getContext('2d');cx.fillStyle='#4f8fe8';cx.fillRect(0,0,1024,512);
let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};
for(let k=0;k<10;k++){const x=rnd()*1024,y=120+rnd()*280,r=22+rnd()*50;cx.fillStyle="#7fb069";for(let j=0;j<9;j++){cx.beginPath();cx.arc(x+(rnd()-0.5)*r*1.6,y+(rnd()-0.5)*r,r*(0.3+rnd()*0.5),0,7);cx.fill();}}
cx.fillStyle='rgba(255,255,255,0.9)';cx.fillRect(0,0,1024,34);cx.fillRect(0,478,1024,34);
for(let k=0;k<60;k++){cx.fillStyle='rgba(255,255,255,0.35)';cx.beginPath();cx.ellipse(rnd()*1024,rnd()*512,40+rnd()*80,8+rnd()*14,0,0,7);cx.fill();}
const globo=new THREE.Mesh(new THREE.SphereGeometry(600,64,48),new THREE.MeshStandardMaterial({map:(()=>{const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;return tx;})(),roughness:0.8,metalness:0}));tierraG.add(globo);
const orb=new THREE.Mesh(new THREE.TorusGeometry(760,1.6,8,200),new THREE.MeshBasicMaterial({color:0x1f4bff}));orb.rotation.x=Math.PI/2.3;tierraG.add(orb);
const naveMini=new THREE.Mesh(new THREE.ConeGeometry(12,40,12),acero);tierraG.add(naveMini);
const sm=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x);},lp=(a,b,u)=>a+(b-a)*u;
