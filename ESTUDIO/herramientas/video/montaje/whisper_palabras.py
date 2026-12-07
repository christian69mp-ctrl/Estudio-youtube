"""Tiempos palabra a palabra de AUDIO/voz_1..4.mp3 con faster-whisper → AUDIO/palabras_whisper.json.

Uso: HF_HUB_DISABLE_XET=1 python3 whisper_palabras.py VIDEO_DIR [n_bloques=4]
(El audio se decodifica con ffmpeg a float32: el PyAV del entorno no es compatible.)
"""
import os, sys, json, subprocess
import numpy as np
from faster_whisper import WhisperModel


def pcm(ruta):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', ruta, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


if __name__ == '__main__':
    vid = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    m = WhisperModel('small', device='cpu', compute_type='int8')
    out = {}
    for b in range(1, n + 1):
        segs, _ = m.transcribe(pcm(os.path.join(vid, 'AUDIO', f'voz_{b}.mp3')), language='es', word_timestamps=True, beam_size=5)
        out[str(b)] = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
        print('bloque', b, len(out[str(b)]), 'palabras', flush=True)
    json.dump(out, open(os.path.join(vid, 'AUDIO', 'palabras_whisper.json'), 'w'), ensure_ascii=False)
