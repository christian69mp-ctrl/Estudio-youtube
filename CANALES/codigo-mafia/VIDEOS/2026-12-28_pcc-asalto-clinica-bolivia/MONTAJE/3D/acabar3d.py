"""Pasa una secuencia PNG de Blender a MP4 1920x1080 con el acabado de CM: LUT 0,90 + halation (solo 3D), viñeta 0,30, «RECREACIÓN», grano 6."""
import sys, os, glob, subprocess
sys.argv, args = [sys.argv[0]], sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from PIL import Image, ImageDraw
import montar_pcc as M, pcc_graf as G
src, out = args[0], args[1]
fs = sorted(glob.glob(os.path.join(src, '*.png')))
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
                        '-vf', 'noise=alls=6:allf=t+u', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for f in fs:
    im = Image.open(f).convert('RGB').resize((1920, 1080), Image.LANCZOS)
    a = M.aplicar_lut(np.asarray(im, np.float32))
    img = Image.fromarray(a); d = ImageDraw.Draw(img); f = G.font(G.FI, 30); w_ = G.ancho('RECREACIÓN', f)
    d.rectangle((1920 - w_ - 78, 40, 1880, 92), fill=(0, 0, 0)); d.rectangle((1920 - w_ - 78, 40, 1920 - w_ - 70, 92), fill=G.AM); d.text((1920 - w_ - 56, 48), 'RECREACIÓN', font=f, fill=G.BL)
    a = (np.asarray(img, np.float32) * M.mascara_vineta()).astype(np.uint8)
    enc.stdin.write(a.tobytes())
enc.stdin.close(); enc.wait(); print(out, len(fs))
