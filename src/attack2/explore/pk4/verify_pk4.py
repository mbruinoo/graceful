# verify_pk4.py -- pk4.pairs -> exact P(k) check -> construct.core(2k, P) -> treecheck.hyp/tree (../a4even) and the
# independent tree check from the definition in ../pk2/verify_pk2.py (labels, lengths, S(J,4,M) shape, decrease).
# Also a negative control: swapping the leaves of two random pairs must be rejected.
# usage: python3 -B verify_pk4.py KLO KHI KSTEP M1 M2 ...
import sys, random
sys.path.insert(0, '../a4even'); sys.path.insert(0, '../pk2')
import construct, treecheck, pk4
from verify_pk2 import edges_of, tree_ok
klo, khi, kst = map(int, sys.argv[1:4]); Ms = list(map(int, sys.argv[4:]))
ks = [k for k in range(klo, khi + 1, kst) if pk4.classes(k)]
n = 0; bad = []; neg = 0; negbad = 0
for k in ks:
    J = 2*k; P = pk4.pairs(k)
    if pk4.check(k, P) != "ok": bad.append((k, "P")); continue
    core = construct.core(J, P)
    h = treecheck.hyp(J, core)
    if h != "ok": bad.append((k, "hyp " + h)); continue
    for M in Ms:
        t1 = treecheck.tree(J, core, M); t2 = tree_ok(J, M, *edges_of(J, core, M)); n += 1
        if t1 != "ok" or t2 != "ok": bad.append((k, M, t1, t2))
    rnd = random.Random(k); Q = list(P)
    a, b = rnd.sample(range(len(Q)), 2)
    if Q[a][1] != Q[b][1]:
        Q[a], Q[b] = (Q[a][0], Q[b][1]), (Q[b][0], Q[a][1]); neg += 1
        if pk4.check(k, Q) == "ok": negbad += 1
        else:
            try:
                core2 = construct.core(J, Q)
                if treecheck.hyp(J, core2) == "ok" and tree_ok(J, 2, *edges_of(J, core2, 2)) == "ok": negbad += 1
            except Exception: pass
print("%d values of k in [%d, %d] (%d with k = 10 mod 12), M in %s: %d trees, failures: %s; negative control %d swaps, %d accepted"
      % (len(ks), ks[0], ks[-1], sum(k % 12 == 10 for k in ks), Ms, n, bad[:10] if bad else "none", neg, negbad))
