# grow2.py r mirror k: LONG_ARMS_10.md section 3, share lost by height (indep.py search).
from indep import run
import time, sys
q, r, mirror, k = 1/8, float(sys.argv[1]), bool(int(sys.argv[2])), int(sys.argv[3])
for H in range(2, 15):
    t = time.time(); s = run(q, r, mirror, H, k, 1)
    print('r %g mirror %d k %d height %d: %.4f  %.0fs' % (r, mirror, k, H, s, time.time()-t), flush=True)
    if s > .999 or time.time()-t > 60: break
