# Choose a small catalogue of 2-parameter block families (from enumtypes/enumdfs output) covering
# as much as possible of the (p,q) grid not covered by the hand-proved constructions of Fproved.py.
# Writes catalogue.txt (one type per line, enumerator format).
import sys, numpy as np
from famlib import parse, solve_type
from Fproved import build_proved
from math import lcm
P = int(sys.argv[1]); Q = int(sys.argv[2]); files = sys.argv[3:]
pp, qq = np.meshgrid(np.arange(P+1), np.arange(1, Q+1), indexing='ij')
resid = np.zeros(pp.shape, bool)
for p in range(P+1):
    for q in range(1, Q+1):
        if build_proved(p, q)[0] is None: resid[p, q-1] = True
print("residual points:", int(resid.sum()), flush=True)
cands = []; seen = 0
for f in files:
    for line in open(f):
        if not line.startswith("T ") or "rank" not in line: continue
        try: T = parse(line)
        except Exception: continue
        seen += 1
        part, basis, free = solve_type(T); K = T[0]
        if any(x < K for x in free) or K not in free or K+1 not in free: continue
        bp = basis[free.index(K)]; bq = basis[free.index(K+1)]
        den = lcm(*[x.denominator for i in range(K) for x in (part[i], bp[i], bq[i])])
        ok = resid.copy()
        for i in range(K):
            v = int(part[i]*den) + int(bp[i]*den)*pp + int(bq[i]*den)*qq
            ok &= (v % den == 0) & (v >= den)
            if not ok.any(): break
        if ok.any(): cands.append((line.strip(), np.flatnonzero(ok)))
print("families read", seen, "useful", len(cands), flush=True)
left = set(np.flatnonzero(resid)); chosen = []
while True:
    best = max(cands, key=lambda c: len(left.intersection(c[1].tolist())), default=None)
    if best is None: break
    g = left.intersection(best[1].tolist())
    if not g: break
    chosen.append(best[0]); left -= g
with open("catalogue.txt", "w") as fo:
    for l in chosen: fo.write(l + "\n")
print("catalogue size", len(chosen), "still uncovered", len(left))
