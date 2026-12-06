# Fast coverage: families with lengths affine in (p,q) only (no extra free length).
import sys, numpy as np, pickle
from famlib import *
from fractions import Fraction as Fr
from math import lcm
P = int(sys.argv[1]); Q = int(sys.argv[2]); files = sys.argv[3:]
fams = []
for f in files:
    for l in open(f):
        T = parse(l); part, basis, free = solve_type(T)
        K = T[0]
        if any(f_ < K for f_ in free): continue
        # l_i = part_i + bp_i p + bq_i q
        bp = basis[free.index(K)]; bq = basis[free.index(K+1)]
        rows = [(part[i], bp[i], bq[i]) for i in range(K)]
        den = lcm(*[x.denominator for r in rows for x in r])
        fams.append((T, np.array([[int(x*den) for x in r] for r in rows]), den))
print(len(fams), "families")
pickle.dump(fams, open("fams.pkl", "wb"))
pp, qq = np.meshgrid(np.arange(P+1), np.arange(1, Q+1), indexing='ij')
cov = np.full(pp.shape, -1)
for idx, (T, M, den) in enumerate(fams):
    ok = np.ones(pp.shape, bool)
    for a, b, c in M:
        v = a + b*pp + c*qq
        ok &= (v % den == 0) & (v >= den)
    cov[(cov < 0) & ok] = idx
for q in range(Q, 0, -1):
    print("%3d " % q + "".join("#" if cov[p, q-1] >= 0 else "." for p in range(P+1)))
print("    " + "".join(str(p % 10) for p in range(P+1)))
np.save("cov.npy", cov)
