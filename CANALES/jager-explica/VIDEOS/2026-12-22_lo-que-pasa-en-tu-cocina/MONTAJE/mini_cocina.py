exec(open('/tmp/claude-0/s/559610332127/scratchpad/code/mini_v2.py').read().split('# Tierra A')[0])
from PIL import ImageFilter
C=V+'2026-12-22_lo-que-pasa-en-tu-cocina/'
a=fit(C+'MATERIAL/fotos/px701450.jpg',1.6,.5,.5); a=ImageEnhance.Contrast(a).enhance(1.15); a=ImageEnhance.Color(a).enhance(1.2)
pills(a,[('9 ATMÓSFERAS',CORAL,BL)],40,520,120)
a.save(C+'MINIATURAS/mini_A_9_atmosferas.jpg',quality=93)
b=fit(C+'MATERIAL/fotos/px2779828.jpg',1.2,.5,.55); b=ImageEnhance.Contrast(b).enhance(1.1)
pills(b,[('NO QUEMA',AMA,NG)],'r',40,140)
b.save(C+'MINIATURAS/mini_B_no_quema.jpg',quality=93)
s=Image.new('RGB',(1280,360)); s.paste(a.resize((640,360)),(0,0)); s.paste(b.resize((640,360)),(640,0)); s.save('/tmp/claude-0/s/559610332127/scratchpad/v/cocina_minis.jpg')
