"""Genera la FICHA_v4_3D de un Short 3D.
uso: python3 ficha3d.py cfg.json uploadId url ficha_vigente fecha_hora objeto_txt novedad [desc_cambio]"""
import sys, json, subprocess, os
cfgf, uid, url, vig, fecha, objtxt, nov = sys.argv[1:8]; extra = sys.argv[8] if len(sys.argv) > 8 else ''
C = json.load(open(cfgf)); OUT = C['out']; mp4 = f"{OUT}/{C['name']}.mp4"; plan = json.load(open(f'{OUT}/plan.json'))
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
r = subprocess.run(['ffmpeg', '-nostdin', '-nostats', '-i', mp4, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = [l for l in r.split('\n') if l.strip().startswith('I:')][-1].split()[1]; Pk = [l for l in r.split('\n') if l.strip().startswith('Peak:')][-1].split()[1]
aud = subprocess.run(['python3', '/tmp/claude-0/s/239389360154/scratchpad/m2l/audit_quietos.py', mp4], capture_output=True, text=True).stdout.strip()
mb = os.path.getsize(mp4) / 1e6; n = len(plan['shots'])
movs = ', '.join(dict.fromkeys(x[2] for x in plan['shots']))
txt = f"""FICHA v4_3D · {C['name'].replace('_3D', '')} ({fecha}) · USAR ESTE (sustituye al MP4 anterior)
Preparada por Claude (chat Archivos Sagrados) el {__import__('datetime').date.today().strftime('%d/%m/%Y')} (D-ESTUDIO-047). Título, descripción, hora, etiquetas y vídeo relacionado: los de {vig}, salvo lo que se indica abajo.

ARCHIVO
- {C['name']}.mp4 · 9:16, 1080x1920 · {dur:.1f} s · {mb:.0f} MB · voz y música del largo (0 créditos).
- Audio: {I.replace('.', ',')} LUFS, pico {Pk.replace('.', ',')} dBFS.
- Descarga directa, válida unos 7 días (uploadId {uid}):
{url}
- Portada: portada_{C['name']}.jpg (fotograma del segundo 2, con el gancho).

D-047
- Escena 3D propia: 100 %. Banco: 0 %. {objtxt}, con cámara 3D real y profundidad de campo.
- {n} planos, uno cada {dur / n:.1f} s de media, cortados en la frase. Nunca el mismo movimiento dos veces seguidas ({movs}).
- Auditoría a 5 fps: {aud.split('·')[2].strip()}.
- Acabado: LUT dorada, grano y desenfoque de movimiento. Subtítulo de una palabra cada vez.
- Novedad 3D: {nov}.
- Rótulo fijo: «{C.get('rec', 'RECREACIÓN 3D')}».

CAMBIOS EN LA DESCRIPCIÓN
- Donde diga «imágenes de recurso», poner: «Escenas: recreación 3D ilustrativa, no el objeto real.»
- Contenido alterado o sintético: SÍ (voz IA y recreación 3D).
{extra}"""
out = f"{OUT}/FICHA_v4_3D_{C['name'].replace('_3D', '')}.txt"; open(out, 'w').write(txt)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.0', '-i', mp4, '-frames:v', '1', '-q:v', '2', f"{OUT}/portada_{C['name']}.jpg"])
print(out)
