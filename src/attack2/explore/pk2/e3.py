import sys; from cps import *
# k = 4t+3. fixed: lower [k+1,2k-2t-1]->2k, [2k-2t,2k-4]->2k-2, 2k+1->1, 2k-2->3k+1, upper [2k+W,3k]->6k+3 except listed
W = int(sys.argv[1])
for k in map(int, sys.argv[2:]):
    t = (k-3)//4
    fix = [(h, 2*k-h) for h in range(k+1, 2*k-2*t)] + [(h, 2*k-2-h) for h in range(2*k-2*t, 2*k-3)]
    fix += [(2*k+1, 1), (2*k-2, 3*k+1)]
    fix += [(h, 6*k+3-h) for h in range(2*k+W, 3*k+1)]
    st, P = run(k, fix, secs=30)
    if P is None: print(k, st); continue
    show(k, P, st)
