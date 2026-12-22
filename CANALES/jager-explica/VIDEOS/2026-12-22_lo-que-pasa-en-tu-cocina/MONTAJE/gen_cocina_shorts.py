import json,os,itertools
src=open('/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/vshort.py').read()
exec(src[src.index('def frases_de'):src.index("if cfg.get('frases')")])
V='/home/user/Estudio-youtube/CANALES/jager-explica/VIDEOS/2026-12-22_lo-que-pasa-en-tu-cocina'
cat=json.load(open(V+'/MATERIAL/catalogo.json')); veto=set(json.load(open(V+'/MATERIAL/veto.json')))
pool={}
for x in cat:
    if x['id'] not in veto: pool.setdefault(x['tema'],[]).append(x['ruta'])
fin=[['¿POR QUÉ?','amarillo',90],['las 7, en el vídeo largo','papel',75],['JAGER EXPLICA','tinta',70]]
G=[dict(tipo='circulo',x=540,y=900,rx=320,ry=220),dict(tipo='flecha',desde=[170,1180],hasta=[560,860]),dict(tipo='subrayado',x=540,y=470,largo=700),None]
S={
'cocina_s1_palomitas':('1',18.4,48.3,['maiz','palomitas','olla'],[('cada grano',['9 ATMÓSFERAS','coral',110],'14–20 %'),('calentarlo',['VAPOR ATRAPADO','amarillo',100],None),('presión sube',['UNAS 9 ATMÓSFERAS','coral',105],'180 °C'),('revienta',['¡PUM!','coral',130],None),('almidón',['×20 A ×50','amarillo',110],None),('olla',['OLLA A PRESIÓN','tinta',90],None)],['9 atm','180 °C'],['palomitas','atmósferas','vapor','presión','revienta','veces']),
'cocina_s2_picante':('1',50.9,91.3,['guindilla','fuego','boca','pajaro','laboratorio'],[('guindilla',['NO HAY FUEGO','coral',110],None),('molécula',['CAPSAICINA','amarillo',100],None),('sensor que sirve',['SENSOR DE CALOR','tinta',95],None),('trpv1',['TRPV1','tinta',110],'llave falsa'),('cerebro',['«¡ME QUEMO!»','coral',105],None),('no quema',['NO QUEMA: ENGAÑA','coral',95],None),('nobel',['NOBEL 2021','amarillo',110],'David Julius'),('pájaros',['LOS PÁJAROS, NO','tinta',95],None),('uva',['COMO UNA UVA','amarillo',100],None)],['TRPV1','2021'],['fuego','capsaicina','sensor','engaña','nobel','pájaros','quemo']),
'cocina_s3_cebolla':('1',93.7,112.0,['cebolla','celulas','lagrimas'],[('cortas',['¿POR QUÉ LLORAS?','coral',100],None),('enzima',['UNA ENZIMA, UN GAS','amarillo',90],None),('irrita',['TUS OJOS LO LIMPIAN','tinta',90],None),('química',['POR QUÍMICA','coral',110],None)],[],['células','enzima','gas','ojos','química','llorar']),
'cocina_s4_pan':('2',1.3,28.4,['pan','cristal','nevera'],[('piensas',['¿SE SECA?','coral',110],None),('almidón del pan',['EL ALMIDÓN CRISTALIZA','amarillo',85],None),('ordenado',['ORDENADO = DURO','tinta',95],None),('haces mal',['LO HACES MAL','coral',110],None),('nevera, ese',['NEVERA = MÁS DURO','tinta',95],None),('meter',['NEVERA = MÁS DURO','tinta',95],None),('congel',['MEJOR CONGELADO','amarillo',100],None)],[],['seca','almidón','cristalizar','nevera','duro','congélalo']),
'cocina_s5_hielo':('2',33.1,49.7,['hielo','iceberg','cubitos','cristal'],[('sustancias',['CASI TODO SE HUNDE','coral',95],None),('agua, no',['EL AGUA, NO','amarillo',110],None),('huecos',['8 % MENOS DENSO','tinta',100],'0,917'),('cubitos',['POR ESO FLOTA','coral',105],None)],['0,917','8 %'],['densas','hunden','agua','huecos','flotan']),
'cocina_s6_sal':('2',52.6,68.3,['sal','carretera','helado'],[('disuelta',['LA SAL Y EL HIELO','coral',95],None),('cocina',['HASTA −21 °C','amarillo',110],None),('carreteras',['SAL EN LA CARRETERA','tinta',85],None),('helado',['HELADO BLANDO','coral',105],None)],['−21 °C'],['sal','congelarse','líquida','carreteras','helado']),
'cocina_s7_cava':('2',73.4,95.4,['cava','burbujas','brindis','laboratorio'],[('copa',['MIRA LA COPA','coral',105],None),('mismos puntos',['SIEMPRE EL MISMO PUNTO','amarillo',80],None),('justo',['PEQUEÑAS FÁBRICAS','tinta',90],None),('imperfecciones',['IMPERFECCIONES Y FIBRAS','tinta',75],None),('sin esos',['SIN ELLOS, NO HAY BURBUJAS','coral',70],None),('filmado',['FILMADO A ALTA VELOCIDAD','coral',75],None)],[],['copa','puntos','fábricas','imperfecciones','fibras','burbujas']),
}
for k,(b,d0,d1,temas,rot,txts,claves) in S.items():
    ciclo=itertools.cycle([r for t in temas for r in pool.get(t,[])[:3]])
    P=json.load(open(V+'/AUDIO/palabras_whisper.json'))[b]
    PAL=[[w,a-d0,e-d0] for w,a,e in P if a>=d0-0.05 and e<=d1+0.05]
    T0=frases_de(PAL)
    frases=[]; ult=None
    for i,t0 in enumerate(T0):
        t1=T0[i+1] if i+1<len(T0) else 999
        txt=' '.join(w for w,a,e in PAL if t0-0.05<=a<t1-0.05).lower()
        f=dict(foto=next(ciclo))
        m=[r for r in rot if r[0] in txt]
        if m:
            f['rotulo']=m[0][1]
            if m[0][2]: f['garabato']=dict(tipo='texto',texto=m[0][2],x=540,y=820,tam=140)
        if 'garabato' not in f and G[i%len(G)]: f['garabato']=G[i%len(G)]
        frases.append(f)
    if 'rotulo' not in frases[0]: frases[0]['rotulo']=rot[0][1]
    r0=frases[0]['rotulo'][0]
    portada_txt=r0.split(' ',1) if len(r0)>9 else [r0]
    cfg=dict(video_dir=V,bloque=b,desde=d0,hasta=d1,salida=k+'.mp4',karaoke=True,arreglos={'Jagger':'Jager','cascaradura':'cáscara dura','congelalo':'congélalo'},claves=claves,
             portada=dict(foto=frases[0]['foto'],lineas=[[w,frases[0]['rotulo'][1],150] for w in portada_txt]),frases=frases,final=fin)
    json.dump(cfg,open(f'shorts_cfg/{k}.json','w'),ensure_ascii=False,indent=1)
print('ok')
