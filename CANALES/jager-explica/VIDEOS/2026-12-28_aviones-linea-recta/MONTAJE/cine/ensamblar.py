"""Une los fotogramas de un plano cine (renderizados cada 2: 1, 3, 5…) en un MP4 1920×1080 a 25 fps:
interpolación de movimiento (minterpolate, compensado), denoise suave (hqdn3d: el Blender de apt no trae OIDN) y escalado lanczos.
Uso: python3 ensamblar.py carpeta_fotogramas salida.mp4"""
import sys, os, glob, subprocess, tempfile, shutil
src, out = sys.argv[1], sys.argv[2]
fs = sorted(f for f in glob.glob(os.path.join(src, '*.jpg')) if os.path.basename(f)[:-4].isdigit() and int(os.path.basename(f)[:-4]) % 2 == 1)
tmp = tempfile.mkdtemp()
for k, f in enumerate(fs): os.symlink(os.path.abspath(f), os.path.join(tmp, '%05d.jpg' % k))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '12.5', '-i', os.path.join(tmp, '%05d.jpg'),
                '-vf', "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,hqdn3d=3:2:4:3,scale=1920:1080:flags=lanczos",
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out], check=True)
shutil.rmtree(tmp); print('ok', out, len(fs), 'fotogramas →', 2 * len(fs) - 1)
