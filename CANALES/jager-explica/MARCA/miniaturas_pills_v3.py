import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/559610332127/scratchpad/code/mini_v2.py').read().split('# Tierra A')[0])
L=V+'2026-12-18_lewisuchus-admixtus/'
S='/tmp/claude-0/s/559610332127/scratchpad/lewis/'
# Lewisuchus A: cocodrilo + 236 MILLONES
a=fit(S+'9846352.jpg'); a=ImageEnhance.Contrast(a).enhance(1.12)
pills(a,[('236',AMA,NG),('MILLONES',AMA,NG)],'r',30,130)
a.save(L+'MINIATURAS/mini_A_v3_236_millones.jpg',quality=93)
# Lewisuchus B: cráneo + ANTES DEL T-REX
b=fit(S+'60588.jpg',flip=True)
pills(b,[('ANTES',CORAL,BL),('DEL T-REX',CORAL,BL)],40,30,125)
b.save(L+'MINIATURAS/mini_B_v3_antes_del_trex.jpg',quality=93)
# Dinosaurios A: paloma + SOBREVIVIÓ
c=fit(D+'MATERIAL/fotos/px7226981.jpg',1.7,.5,.62); c=ImageEnhance.Contrast(c).enhance(1.1)
pills(c,[('SE SALVÓ',CORAL,BL)],40,520,130)
c.save(D+'MINIATURAS/mini_A_v3_se_salvo.jpg',quality=93)
ims=[Image.open(p).resize((640,360)) for p in [L+'MINIATURAS/mini_A_v3_236_millones.jpg',L+'MINIATURAS/mini_B_v3_antes_del_trex.jpg',D+'MINIATURAS/mini_A_v3_se_salvo.jpg',D+'MINIATURAS/mini_B_sin_asteroide.jpg']]
s=Image.new('RGB',(1280,720))
for i,im in enumerate(ims): s.paste(im,((i%2)*640,(i//2)*360))
s.save('/tmp/claude-0/s/559610332127/scratchpad/v/v3.jpg')
