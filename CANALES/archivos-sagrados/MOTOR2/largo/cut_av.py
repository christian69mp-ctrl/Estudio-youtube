"""Quita un tramo [a,b] de un MP4 (vídeo y audio a la vez) con un fundido corto de 0,06 s en los dos.
uso: python3 cut_av.py IN OUT a b [a2 b2 ...]"""
import sys, subprocess
IN, OUT = sys.argv[1], sys.argv[2]; cuts = [(float(sys.argv[i]), float(sys.argv[i + 1])) for i in range(3, len(sys.argv), 2)]
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', IN], capture_output=True, text=True).stdout)
keep = []; t = 0.0
for a, b in sorted(cuts): keep.append((t, a)); t = b
keep.append((t, dur)); D = 0.06
fc = []
for i, (a, b) in enumerate(keep):
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]")
pv, pa, off = 'v0', 'a0', keep[0][1] - keep[0][0]
for i in range(1, len(keep)):
    fc.append(f"[{pv}][v{i}]xfade=transition=fade:duration={D}:offset={off - D:.3f}[vx{i}];[{pa}][a{i}]acrossfade=d={D}[ax{i}]")
    pv, pa = f'vx{i}', f'ax{i}'; off += (keep[i][1] - keep[i][0]) - D
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', IN, '-filter_complex', ';'.join(fc), '-map', f'[{pv}]', '-map', f'[{pa}]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', OUT + '.tmp.mkv'], check=True)
subprocess.run(['bash', '/tmp/claude-0/s/239389360154/scratchpad/audiook/norm4c.sh', OUT + '.tmp.mkv', OUT], check=True)
print('ok', OUT)
