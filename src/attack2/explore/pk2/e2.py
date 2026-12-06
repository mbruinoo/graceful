import sys; from cps import *
# fix lower hubs [k+1, k+(k-1)//2] -> 2k and upper hubs [5k/2+.., 3k] -> 6k+3 ; rest free
for k in map(int, sys.argv[1:]):
    fix = [(h, 2*k-h) for h in range(k+1, k+(k-1)//2+1)] + [(h, 6*k+3-h) for h in range((5*k+3)//2, 3*k+1)]
    st, P = run(k, fix, secs=60)
    if P is None: print(k, st); continue
    show(k, P, st)
