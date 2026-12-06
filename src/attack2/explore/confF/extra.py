# families with extra free lengths (dimension >= 3): parametrise and test coverage
import sys, pickle, numpy as np
from famlib import parse, solve_type
from math import lcm
fams = []
for f in sys.argv[3:]:
    for l in open(f):
        try: T = parse(l)
        except Exception: continue
        part, basis, free = solve_type(T); K = T[0]
        ex = [f_ for f_ in free if f_ < K]
        if not ex: continue
        fams.append((T, part, basis, free, ex))
print(len(fams), "families with extra free lengths; dims:", sorted(set(len(x[4]) for x in fams)))
P = int(sys.argv[1]); Q = int(sys.argv[2])
pp, qq = np.meshgrid(np.arange(P+1), np.arange(1, Q+1), indexing='ij')
cov = np.zeros(pp.shape, bool)
for T, part, basis, free, ex in fams:
    if len(ex) > 1: continue
    K = T[0]
    den = lcm(*[x.denominator for i in range(K) for x in [part[i]] + [b[i] for b in basis]])
    fi = {f_: b for f_, b in zip(free, basis)}
    for t in range(1, P+Q+1):
        ok = np.ones(pp.shape, bool)
        for i in range(K):
            v = (part[i] + fi[K][i]*pp + fi[K+1][i]*qq + fi[ex[0]][i]*t) * den
            v = v.astype(np.int64) if hasattr(v, 'astype') else v
            ok &= (np.mod(v, den) == 0) & (v >= den)
        cov |= ok
pickle.dump(cov, open("cov_extra.pkl", "wb"))
for q in range(Q, 0, -1):
    print("%3d " % q + "".join("#" if cov[p, q-1] else "." for p in range(P+1)))
