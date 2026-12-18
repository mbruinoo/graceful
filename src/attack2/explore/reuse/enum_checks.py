# One pass over every graceful labelled tree with m <= M edges.  Checks, per labelling:
#   C4  parity: the labels on vertices of EVEN degree have an even sum            (from Younso p.53 parity identity)
#   C6  tip identity for alpha-labellings: sum (deg v - 2) z_v = 1 - (a + (l1-l2)^2)/2   (Younso p.4)
# and records, per rooted form seen at label 0 (and at m, by complement):
#   Z[m]  : rooted forms at label 0, one witness labelling each            (used by C1, C5)
#   S3[m] : rooted forms at label 0 whose labelling starts with Dumas's table (3.1)   (C3)
# usage: python3 enum_checks.py M  [pickle-out]
import sys, pickle, time
from common import all_graceful, adjacency, ahu

M = int(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else None
Z = {}; S3 = {}
for m in range(0, M + 1):
    t0 = time.time()
    n = m + 1
    W = {}; start = set()
    cnt = par_bad = alpha = tip_bad = 0
    for E in all_graceful(m):
        cnt += 1
        deg = [0] * n
        for a, b in E:
            deg[a] += 1; deg[b] += 1
        # C4
        if sum(x for x in range(n) if deg[x] % 2 == 0) % 2:
            par_bad += 1
            if par_bad <= 3: print('PARITY FAIL', m, E)
        # C6: alpha iff max low end < min high end
        lo = max(a for a, b in E) if E else 0
        hi = min(b for a, b in E) if E else 1
        if m >= 1 and lo < hi:
            alpha += 1
            l1 = lo + 1                      # low band 0..lo (lambda = lo); every label <= lo is a low end
            l2 = n - l1
            z = [(lo - x) if x <= lo else (x - l1) for x in range(n)]
            assert all(b - a == 1 + z[a] + z[b] for a, b in E)
            lhs2 = 2 * sum((deg[v] - 2) * z[v] for v in range(n))
            rhs2 = 2 - (n + (l1 - l2) ** 2)
            if lhs2 != rhs2:
                tip_bad += 1
                if tip_bad <= 3: print('TIP FAIL', m, E)
        # zero table
        adj = adjacency(E, n)
        for r in (0, m):
            key = ahu(adj, r)
            if key not in W:
                W[key] = E if r == 0 else [(m - b, m - a) for a, b in E]
        # C3: Dumas table (3.1) at root 0, m >= 7
        if m >= 7:
            es = set(E)
            for r in (0, m):
                ee = es if r == 0 else {(m - b, m - a) for a, b in E}
                dg = deg if r == 0 else deg[::-1]
                row1 = {(0, m), (0, m - 1), (3, m), (1, m - 1)} <= ee
                row2 = ({(0, m - 1), (0, m), (2, m - 1), (0, m - 2)} <= ee and dg[m] == 1 and dg[m - 2] == 1)
                if row1 or row2:
                    start.add(ahu(adj, r))
    Z[m] = W; S3[m] = start
    print(f'm={m} n={n} labellings={cnt} parity_fail={par_bad} alpha={alpha} tip_fail={tip_bad} '
          f'rooted_forms_at_0={len(W)} with_table31_start={len(start)}  [{time.time()-t0:.0f}s]', flush=True)
if out:
    with open(out, 'wb') as f:
        pickle.dump({'Z': Z, 'S3': S3}, f)
