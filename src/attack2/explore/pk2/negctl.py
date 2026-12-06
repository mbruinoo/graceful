# negctl.py -- swap two leaves in pk2.pairs(k) at random; every checker must reject.
import sys, random
sys.path.insert(0, '../a4even'); import construct, treecheck, pk2
from verify_pk2 import edges_of, tree_ok
random.seed(1); n = acc = 0
for k in [k for k in range(21, 140) if pk2.classes(k)]:
    for _ in range(6):
        P = pk2.pairs(k); a, b = random.sample(range(len(P)), 2)
        if P[a][1] == P[b][1]: continue
        Q = list(P); Q[a] = (P[a][0], P[b][1]); Q[b] = (P[b][0], P[a][1]); n += 1
        r1 = pk2.check(k, Q)
        try:
            core = construct.core(2*k, Q); r2 = treecheck.hyp(2*k, core); r3 = tree_ok(2*k, 3, *edges_of(2*k, core, 3))
        except Exception as e: r2 = r3 = 'exc'
        if r1 == 'ok' or r2 == 'ok' or r3 == 'ok': acc += 1; print('ACCEPTED', k, r1, r2, r3)
print(n, 'perturbed pairings,', acc, 'accepted by some checker')
