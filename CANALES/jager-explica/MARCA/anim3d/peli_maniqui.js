// Personaje 3D SIN CARA (maniquí articulado) para el estilo película (D-ESTUDIO-049). Uso: const p=maniqui(THREE,{piel:0xd9c2a7,ropa:0x2f5d8a,pantalon:0x2a2a30}); p.pose({...})
function maniqui(T,o={}){const M=(c,r=0.6)=>new T.MeshStandardMaterial({color:c,roughness:r});const piel=M(o.piel||0xd9c2a7,0.55),ropa=M(o.ropa||0x2f5d8a,0.8),pan=M(o.pantalon||0x2a2a30,0.85);
 const sh=m=>{m.castShadow=true;m.receiveShadow=true;return m;};const g=new T.Group();
 const cad=new T.Group();cad.position.y=9.6;g.add(cad);                                  // cadera
 const tor=new T.Group();cad.add(tor);const pecho=sh(new T.Mesh(new T.CapsuleGeometry(1.9,4.2,8,16),ropa));pecho.position.y=3.2;pecho.scale.set(1.15,1,0.72);tor.add(pecho);
 const cue=new T.Group();cue.position.y=6.4;tor.add(cue);const cuello=sh(new T.Mesh(new T.CylinderGeometry(0.55,0.65,1,12),piel));cuello.position.y=0.4;cue.add(cuello);
 const cab=sh(new T.Mesh(new T.SphereGeometry(1.45,24,18),piel));cab.scale.set(0.92,1.12,0.98);cab.position.y=1.9;cue.add(cab);   // sin cara
 const pelo=sh(new T.Mesh(new T.SphereGeometry(1.5,24,12,0,Math.PI*2,0,Math.PI*0.52),M(o.pelo||0x2a1d16,0.9)));pelo.position.y=2.05;pelo.scale.set(0.95,1.0,1.0);pelo.rotation.x=-0.25;cue.add(pelo);
 const brazo=(s)=>{const h=new T.Group();h.position.set(2.25*s,5.6,0);tor.add(h);const a=sh(new T.Mesh(new T.CapsuleGeometry(0.55,2.4,6,10),ropa));a.position.y=-1.5;h.add(a);
  const c=new T.Group();c.position.y=-3.1;h.add(c);const b=sh(new T.Mesh(new T.CapsuleGeometry(0.48,2.2,6,10),piel));b.position.y=-1.35;c.add(b);const m=sh(new T.Mesh(new T.SphereGeometry(0.6,12,10),piel));m.position.y=-2.75;c.add(m);return {h,c};};
 const pierna=(s)=>{const h=new T.Group();h.position.set(1.0*s,0,0);cad.add(h);const a=sh(new T.Mesh(new T.CapsuleGeometry(0.8,3.2,6,10),pan));a.position.y=-2.1;h.add(a);
  const c=new T.Group();c.position.y=-4.3;h.add(c);const b=sh(new T.Mesh(new T.CapsuleGeometry(0.68,3.0,6,10),pan));b.position.y=-2.0;c.add(b);const pie=sh(new T.Mesh(new T.BoxGeometry(1.2,0.7,2.4),M(0x1d1d1d,0.7)));pie.position.set(0,-4.0,0.5);c.add(pie);return {h,c};};
 const bi=brazo(-1),bd=brazo(1),pi=pierna(-1),pd=pierna(1);
 g.userData={cad,tor,cue,bi,bd,pi,pd};
 g.pose=function(p={}){const u=g.userData;u.tor.rotation.set(p.torX||0,p.torY||0,p.torZ||0);u.cue.rotation.set(p.cabX||0,p.cabY||0,p.cabZ||0);
  u.bi.h.rotation.set(p.biX||0,0,p.biZ!==undefined?p.biZ:0.12);u.bi.c.rotation.set(p.bicX||0,0,0);u.bd.h.rotation.set(p.bdX||0,0,p.bdZ!==undefined?p.bdZ:-0.12);u.bd.c.rotation.set(p.bdcX||0,0,0);
  u.pi.h.rotation.set(p.piX||0,0,0);u.pi.c.rotation.set(p.picX||0,0,0);u.pd.h.rotation.set(p.pdX||0,0,0);u.pd.c.rotation.set(p.pdcX||0,0,0);u.cad.position.y=9.6+(p.bajar||0);};
 g.pose({});return g;}
