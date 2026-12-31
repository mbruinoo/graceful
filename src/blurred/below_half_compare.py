"""The rows of below_half.py under the older constructions, and the closed-form speeds of the even row.   python3 below_half_compare.py"""
import numpy as np, sys
from below_half import row, ideal, plan, label
import even, fill as B
def parents(sg, hub, c, start):
    par = [-1]; last = [None, None]; first = set(start.tolist())
    for i, s in enumerate(sg):
        k = int(s > 0)
        if i in first: last = [None, None]; par.append(0)
        else: par.append(last[1-k])
        last[k] = i+1
    for h, k in zip(hub, c): par += [h+1]*int(k)
    return par
if __name__ == "__main__":
    bad = 0
    for r in (.001, .1, 1, 5, 30, 300):
        for q in (1, 4, 20):
            w = min(1/8, 1/(8*r))/q; V, vm, CE = ideal(r, w); t = np.linspace(0, 1, 100001); v = np.gradient(V(t), t)   # speeds as shares of the row: v = (spine speed) * R, R=(1+r)/beta
            lo = vm; bad += not (1/lo <= 1.25 and v.max() <= 2.05*(1+r) and v[50:-50].min() >= lo*.999)
    print("even row: middle speed at least 0.8/R, largest speed at most 2(1+r)/R, smallest speed is the middle one:", "ok" if not bad else f"{bad} FAIL")
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    for N in ([N] if N else (60, 120, 200)):                                  # rows with the same clump in every piece
        sg, hub, col, c, st = row(N, N, "same"); par = parents(sg, hub, c, st); n = len(par); m = np.ones(len(c))
        e = label(plan(sg, hub, col, c, m, m, .05), sg, hub, col, c, st)[1]
        old = [even.run(par, h, "random", np.random.default_rng(s))[0] for h, s in ((2, 1), (4, 2), (8, 3))]
        x = B.fill(par, B.best_h(n), check=False)[0]; lo, hi = B.errors(par, x)
        print(f"n={n:8d} sqrt(n)={n**.5:6.0f}  row plan {e:4d}   steady filling (h=2,4,8) {old}   4 sqrt(n) construction {max(-lo, hi)}", flush=True)
