cd /tmp/claude-0/s/239389360154/scratchpad/m2l
python3 gen3dlib.py arca 8895 0 4 > arca/libd_a.log 2>&1 &
python3 gen3dlib.py arca 8896 4 8 > arca/libd_b.log 2>&1 &
wait
python3 gen3d.py arca > arca/gen3d_b.log 2>&1
python3 repass.py arca > arca/repass.log 2>&1; tail -n3 arca/repass.log
python3 repass.py grial > grial/repass.log 2>&1; tail -n3 grial/repass.log
echo AG_DONE
