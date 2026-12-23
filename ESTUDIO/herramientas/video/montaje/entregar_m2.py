"""Acabado y entrega de un largo Motor 2.0: LUT del canal + sonoridad −14 LUFS / pico ≤ −1,5 dBTP, y medición final.
Uso: python3 entregar_m2.py ENTRADA.mp4 SALIDA.mp4
"""
import sys, os, json, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import acabado


def medir(f):
    r = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    s = r[r.rfind('Summary'):]
    i = float(s.split('I:')[1].split('LUFS')[0]); p = float(s.split('Peak:')[1].split('dBFS')[0])
    return i, p


def entregar(ent, sal):
    if not os.path.exists(acabado.LUT):
        acabado.lut_codigo_mafia()
    r = subprocess.run(['ffmpeg', '-nostats', '-i', ent, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.74:level=disabled,aresample=48000")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ent, '-vf', f"lut3d='{acabado.LUT}'", '-af', af, '-c:v', 'libx264', '-preset', 'veryfast',
                    '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', sal], check=True)
    i, p = medir(sal)
    print(f'{sal}: {i} LUFS / pico {p} dBFS')
    return i, p


if __name__ == '__main__':
    entregar(sys.argv[1], sys.argv[2])
