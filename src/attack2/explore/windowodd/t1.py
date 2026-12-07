import sys, time
sys.path.insert(0,'../window')
from core import model, solve, check
for m in range(2,7):
    for k in range(4*m+3, 6*m+2, 2):
        M,e,o = model(m,k); t=time.time()
        legs, opt = solve(M,e,t=60,workers=1)
        print(m,k, legs is not None and check(m,k,legs), round(time.time()-t,1), flush=True)
