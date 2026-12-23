"""Parchea el montar.py de un largo ya producido para que acepte MOTOR2=1 (D-ESTUDIO-043). Idempotente.
Uso: python3 parchear_motor2.py VIDEO_DIR
Con MOTOR2=1: salida en MONTAJE/SALIDA_M2 (la v1 en SALIDA no se toca).
"""
import sys, os, re
vid = sys.argv[1]; p = os.path.join(vid, 'MONTAJE', 'montar.py')
s = open(p).read()
if 'MOTOR2' in s:
    print('ya parcheado'); sys.exit()
s = s.replace("SAL = os.path.join(AQUI, 'SALIDA')", "SAL = os.path.join(AQUI, 'SALIDA_M2' if os.environ.get('MOTOR2') else 'SALIDA')")
s = re.sub(r"(    esc, ev, cues, golpes = ES\.construir\(L\)\n)",
           r"\1    if os.environ.get('MOTOR2'):\n        import motor_v2, motor2_upgrade as M2U\n        esc, ev = M2U.aplicar(L, esc, ev, VID)\n", s)
s = re.sub(r"    return M\.Motor\((.*?)\), cues\n",
           lambda m: "    mo = M.Motor(" + m.group(1) + ")\n    if os.environ.get('MOTOR2'):\n        import motor2_upgrade as M2U\n        mo = M2U.unir_3d(mo)\n    return mo, cues\n", s, flags=re.S)
assert "M2U.aplicar" in s and "unir_3d" in s, 'no se pudo parchear'
open(p, 'w').write(s); print('parcheado', p)
