import sys; from cps import *
# fix lower hubs [k+1, k+(k-1)//2] -> 2k ; rest free
for k in map(int, sys.argv[1:]):
    fix = [(h, 2*k-h) for h in range(k+1, k+(k-1)//2+1)]
    st, P = run(k, fix, secs=40)
    if P is None: print(k, st); continue
    show(k, P, st)
