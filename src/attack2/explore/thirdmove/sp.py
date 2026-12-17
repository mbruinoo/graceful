# sp.py a b c ... : spider edge lines "S_a_b_c u v ..." (centre 0, legs numbered outward), one per argument triple
import sys
a = list(map(int, sys.argv[1:]))
for i in range(0, len(a), 3):
    legs = a[i:i+3]; E = []; nxt = 1
    for L in legs:
        prev = 0
        for _ in range(L): E += [prev, nxt]; prev = nxt; nxt += 1
    print("S_%d_%d_%d" % tuple(legs), *E)
