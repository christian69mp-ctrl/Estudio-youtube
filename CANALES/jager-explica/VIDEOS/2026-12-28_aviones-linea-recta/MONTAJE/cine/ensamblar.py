"""Une los fotogramas de un plano cine (renderizados cada 2: 1, 3, 5…) en un MP4 1920×1080 a 25 fps:
interpolación de movimiento (minterpolate, compensado), denoise suave (hqdn3d: el Blender de apt no trae OIDN) y escalado lanczos.
Uso: python3 ensamblar.py carpeta_fotogramas salida.mp4"""
import sys, os, glob, subprocess, tempfile, shutil
src, out = sys.argv[1], sys.argv[2]
todos = sorted(f for f in glob.glob(os.path.join(src, '*.jpg')) if os.path.basename(f)[:-4].isdigit())
completo = len(todos) > 0 and all(os.path.exists(os.path.join(src, '%04d.jpg' % k)) for k in range(1, len(todos) + 1))   # bpy 5: todos los fotogramas, con OIDN
fs = todos if completo else [f for f in todos if int(os.path.basename(f)[:-4]) % 2 == 1]
tmp = tempfile.mkdtemp()
for k, f in enumerate(fs): os.symlink(os.path.abspath(f), os.path.join(tmp, '%05d.jpg' % k))
vf = "scale=1920:1080:flags=lanczos" if completo else "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,hqdn3d=3:2:4:3,scale=1920:1080:flags=lanczos"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '25' if completo else '12.5', '-i', os.path.join(tmp, '%05d.jpg'),
                '-vf', vf,
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out], check=True)
shutil.rmtree(tmp); print('ok', out, len(fs), 'fotogramas', '(completos)' if completo else '→ %d interpolados' % (2 * len(fs) - 1))
