"""Brute force over simple structured permutations of [1,n]: identity on a centred core of size n-2al,
rotation by rho along the annulus (outer 2al elements in increasing order, cyclically).
Report which CP(h,u) targets are hit."""
from frame import cp_target
def sums_of(sig): return sorted(i + s for i, s in sig.items())
targets = {}
for h in range(1, 40):
    for u in range(0, h+2):
        n, T = cp_target(h, u); targets[(n, tuple(sorted(T)))] = (h, u)
hits = {}
for n in range(3, 60):
    for al in range(1, n//2+1):
        ann = list(range(1, al+1)) + list(range(n-al+1, n+1))
        core = range(al+1, n-al+1)
        for rho in range(1, 2*al):
            sig = {i: i for i in core}
            for j, x in enumerate(ann): sig[x] = ann[(j+rho) % (2*al)]
            key = (n, tuple(sums_of(sig)))
            if key in targets and len(set(key[1])) == n:
                hits.setdefault(targets[key], []).append((al, rho))
H = {}
for (h, u), v in sorted(hits.items()): H.setdefault(h, []).append(u)
for h in sorted(H)[:30]: print(h, H[h])
