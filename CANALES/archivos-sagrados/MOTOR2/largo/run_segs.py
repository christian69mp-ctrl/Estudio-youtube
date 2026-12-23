import sys, subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]
P=sys.argv[1]; idx=[int(x) for x in sys.argv[2].split(',')]
import importlib.util
sys.argv=['motor_largo.py',P,'0','0']
spec=importlib.util.spec_from_file_location('M','/tmp/claude-0/s/239389360154/scratchpad/m2l/motor_largo.py'); M=importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
for i in idx: M.render_seg(i); print('seg',i,flush=True)
