import sys, os
os.environ.setdefault('NB', '1')
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, AQ); os.chdir(AQ)
import montar as MO
mo, _ = MO.motor()
mo.render(sys.argv[1], 0, float(sys.argv[2]), crf=18)
