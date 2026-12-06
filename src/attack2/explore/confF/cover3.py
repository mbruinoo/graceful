# coverage on a large grid using families whose valid region is unbounded-ish (open cone, no bad constants)
import pickle, numpy as np, sys, math
fams = pickle.load(open("fams.pkl", "rb"))
P = int(sys.argv[1]); Q = int(sys.argv[2])
def ok_const(M, den):
    return all(not (b == 0 and c == 0 and a < den) for a, b, c in M)
sel = [(T, M, den) for T, M, den in fams if ok_const(M, den)]
pp, qq = np.meshgrid(np.arange(P+1), np.arange(1, Q+1), indexing='ij')
cov = np.full(pp.shape, -1, dtype=np.int64)
for idx, (T, M, den) in enumerate(sel):
    # quick reject: test region nonempty in grid
    ok = np.ones(pp.shape, bool)
    for a, b, c in M:
        v = a + b*pp + c*qq
        ok &= (v % den == 0) & (v >= den)
        if not ok.any(): break
    cov[(cov < 0) & ok] = idx
pickle.dump((sel, cov), open("cov3.pkl", "wb"))
step = max(1, P // 75)
for q in range(Q, 0, -step):
    print("%3d " % q + "".join("#" if cov[p, q-1] >= 0 else "." for p in range(0, P+1, step)))
unc = [(p, q) for p in range(P+1) for q in range(1, Q+1) if cov[p, q-1] < 0 and p > q]
print("uncovered with p>q:", len(unc), unc[:200])
