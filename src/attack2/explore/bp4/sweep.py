import sys
from bsoft import run
J = int(sys.argv[1]); k = (J - 1) // 2; secs = float(sys.argv[2])
A = [a for a in range(1, 4 * k + 3, 2)]
res = []
for ao in A:
    for ae in A:
        # need disjoint-ish source intervals
        lo, hi = sorted([(ao, ao + 2 * k - 3), (ae, ae + 2 * k - 3)])
        if lo[1] >= hi[0] + 6: continue
        if max(ao, ae) + 2 * k - 3 > 4 * k + 6: continue
        prs, Q, ob, st, S = run(J, ao, ae, secs)
        res.append((ob, ao, ae, st, Q)); print(ob, ao, ae, st, Q, flush=True)
res.sort(reverse=True); print("best", res[:10])
