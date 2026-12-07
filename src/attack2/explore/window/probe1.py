import sys
from core import *
m = int(sys.argv[1])
for k in range(4*m+3, 6*m+5):
    # is some label of [m+1,3m+1] inner?  maximise number of inner labels there
    M, e, o = model(m, k)
    M.Maximize(sum(1-o[x] for x in range(m+1, 3*m+2)))
    legs, opt = solve(M, e, 30)
    O = [v for u, v in legs]
    print(k, k-4*m-2, 'max inner in base', sum(1 for x in range(m+1, 3*m+2) if x not in O), opt, 'O runs', runs(O), flush=True)
