import json,re,sys
SP={'1988':'mil novecientos ochenta y ocho','1260':'mil doscientos sesenta','1390':'mil trescientos noventa','2026,':'dos mil veintiséis','2006,':'dos mil seis','1.700':'mil setecientos','ADN':'a de ene'}
def words(iv,texts):
    out=[]
    for (a,b),t in zip(iv,texts):
        toks=t.split(); wts=[len(SP.get(w,w))+1.5 for w in toks]; tot=sum(wts); c=a
        for w,x in zip(toks,wts):
            d=(b-a)*x/tot; out.append(f"{c:.2f}-{c+d-0.02:.2f} {w}"); c+=d
    return " ".join(out)
sab_iv=[(0,2.14),(2.72,8.96),(9.65,10.77),(11.34,12.96),(13.30,16.37),(17.04,18.54),(19.24,24.50),(25.10,29.35),(29.99,31.62),(32.14,33.61)]
sab_tx=["No, el caso no está cerrado.","En 1988, tres laboratorios de tres países analizaron un trocito de la Sábana Santa de Turín.","Su veredicto fue claro:","la tela es de la Edad Media,","de entre 1260 y 1390.","Parecía el final de la historia.","Pero en 2026, un equipo de genetistas ha leído el ADN que quedó atrapado en sus fibras…","y ha encontrado rastros de plantas, de animales y de personas de medio mundo.","Así que la pregunta sigue en el aire:","¿qué es realmente este lienzo?"]
jud_iv=[(0,1.64),(2.36,10.45),(11.0,12.41),(13.40,17.78),(18.32,20.24),(21.31,24.51),(25.08,27.79),(28.71,29.92),(30.59,31.48)]
jud_tx=["Judas no fue un traidor.","Eso es lo que anunciaron los titulares de medio mundo en abril de 2006, cuando se presentó un papiro de 1.700 años con un título imposible:","el Evangelio de Judas.","Según la primera traducción, Judas era el discípulo que mejor entendía a Jesús.","El elegido para una misión secreta.","Pero un año después, una especialista leyó el mismo texto…","y encontró una sola palabra que lo cambiaba todo.","¿Héroe o demonio?","Esa es la pregunta."]
cfg=[{"name":"sabana/sabana_short_01_caso-cerrado","src":"sabana_src.mp4","segs":[[0,34.2]],"words":words(sab_iv,sab_tx),
 "hook1":"¿CASO CERRADO?","hook2":"Carbono 14: Edad Media.\\NEl ADN cuenta más","end":"¿Qué es este lienzo?\\NEl vídeo, en el canal","kw":["cerrado","1988","1260","1390","edad","media","adn","mundo","lienzo","2026"]},
 {"name":"judas/judas_short_01_no-fue-traidor","src":"judas_src.mp4","segs":[[0,32.0]],"words":words(jud_iv,jud_tx),
 "hook1":"NO FUE UN TRAIDOR","hook2":"Un papiro de 1.700 años\\Nlo decía… ¿o no?","end":"¿Héroe o demonio?\\NEl vídeo, en el canal","kw":["judas","traidor","2006","1.700","papiro","imposible","palabra","héroe","demonio"]}]
json.dump(cfg,open(sys.argv[1],"w"),ensure_ascii=False)
