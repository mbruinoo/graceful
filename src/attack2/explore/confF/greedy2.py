# greedy set cover of a target region by 2D families (exact lengths affine in p,q)
import pickle, sys, numpy as np
from showfam import fmt
from famlib import solve_type
sel, cov = pickle.load(open("cov3.pkl", "rb"))
P, Q = cov.shape[0]-1, cov.shape[1]
DMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 99
region = eval("lambda p, q: " + sys.argv[1])
pp, qq = np.meshgrid(np.arange(P+1), np.arange(1, Q+1), indexing='ij')
R = np.vectorize(region)(pp, qq)
masks = []
for idx, (T, M, den) in enumerate(sel):
    if den > DMAX: continue
    ok = np.ones(pp.shape, bool)
    for a, b, c in M:
        v = a + b*pp + c*qq
        ok &= (v % den == 0) & (v >= den)
    ok &= R
    if ok.any(): masks.append((idx, ok))
left = R.copy(); chosen = []
while left.any():
    best = max(masks, key=lambda m: (m[1] & left).sum())
    gain = (best[1] & left).sum()
    if gain == 0: break
    chosen.append(best[0]); left &= ~best[1]
print("chosen", len(chosen), "uncovered", int(left.sum()), [(p, q+1) for p, q in zip(*np.nonzero(left))][:40])
kn = {0: "D+", 1: "D-", 2: "A"}
for i in chosen:
    T, M, den = sel[i]
    print(T[1], [kn[k] for k in T[2]], "o", T[3], "e", T[4], "::", fmt(T, solve_type(T)))
